# MathResearchLab experiment 18e9484f-06f0-414f-81c1-bdfe005e53ec
# Certified 50-term Rademacher–Petersson partial sums and a composite-modulus audit
# sha256(code) = bcb6f5be185188bdf9e2c35cabe47817556d30cd6a0f5e8d436d896bdf052987
# parameters: {"K": 50, "k_max": 2000, "n_max": 50}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from math import gcd
from mpmath import iv
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
iv.dps = 80
K, kmax, nmax = (params[name] for name in ('K', 'k_max', 'n_max'))
assert K == 50 and 1 <= kmax <= 2000 and 1 <= nmax <= 50
one = iv.mpf(1)

def units(k):
    return [(h, pow(h, -1, k)) for h in range(1, k) if gcd(h, k) == 1]

def bessel1(y):
    term = y/2
    total = term
    for j in range(1, 141):
        term = term*(y*y)/(4*j*(j+1))
        total += term
    ratio = y*y/(4*141*142)
    assert ratio.b < 1
    tail = term*ratio/(1-ratio)
    return iv.mpf([total.a, (total+tail).b])

def rounded30(v):
    if v.b < 0:
        return '-' + rounded30(-v)
    assert v.a >= 0
    scale = 10**30
    shifted = v*scale + one/2
    left, right = int(shifted.a), int(shifted.b)
    assert left == right, 'interval straddles a rounding boundary'
    whole, frac = divmod(left, scale)
    return f'{whole}.{frac:030d}'

exact = [196884, 21493760, 864299970, 20245856256, 333202640600]
sums = [iv.mpf(0) for _ in exact]
for k in range(1, K+1):
    residues = units(k)
    cosines = [iv.cos(2*iv.pi*t/k) for t in range(k)]
    for n in range(1, 6):
        # Pairing h with -h cancels all imaginary parts exactly.
        A = one if k == 1 else sum((cosines[(n*h-hi) % k] for h, hi in residues), iv.mpf(0))
        if k == 2 or (k == 3 and n == 1):
            known = (-1)**(n+1) if k == 2 else 2
            assert A.a <= known <= A.b and (A.b-A.a) < one/10**60
        sums[n-1] += A*bessel1(4*iv.pi*iv.sqrt(n)/k)/k

partial_rows = []
for n, (s, c) in enumerate(zip(sums, exact), 1):
    value = 2*iv.pi*s/iv.sqrt(n)
    residual = value-c
    bound = 72*iv.pi/iv.sqrt(n)*iv.sqrt(iv.sqrt(iv.mpf(K)**3))*bessel1(4*iv.pi*iv.sqrt(n)/K)
    partial_rows.append({'n': n, 'exact_c': c, 'partial_sum': rounded30(value), 'partial_minus_exact': rounded30(residual), 'partial_interval': str(value), 'residual_interval': str(residual), 'Johansson_bound': str(bound), 'inside_bound': bool(abs(residual).b < bound.a)})

# Integer fixed-point cosine table. All products in the recurrence use Python integers.
# For z=exp(2*pi*i/k) the certified step w has |w-z| <= 3/R. Each coordinate truncation in a rotation adds less than 1/R. Consequently e_(j+1) <= (1+3/R)*e_j+5/R and e_j <= 6*j/R by induction since 18*k <= R.
R = 1 << 50
assert 18*kmax <= R and kmax*(R+6*kmax) < 2**63

def cosine_table(k):
    angle = 2*iv.pi/k
    re, im = R*iv.cos(angle), R*iv.sin(angle)
    a, b = int(re.a), int(im.a)
    assert abs(re-a).b <= 2 and abs(im-b).b <= 2
    x, y = R, 0
    table = np.empty(k, dtype=np.int64)
    for j in range(k):
        table[j] = x
        x, y = (a*x-b*y)//R, (a*y+b*x)//R
    assert abs(x-R) <= 6*k and abs(y) <= 6*k
    return table

def direct_interval(k, n, residues):
    return sum((iv.cos(2*iv.pi*((n*h-hi) % k)/k) for h, hi in residues), iv.mpf(0))

divisors = [0]*(kmax+1)
for d in range(1, kmax+1):
    for k in range(d, kmax+1, d):
        divisors[k] += 1
indices = np.arange(1, nmax+1, dtype=np.int64)[:, None]
rows = [{'k': 1, 'd': 1, 'certified': nmax, 'equality': True}]
unresolved = []
violations = []
for k in range(2, kmax+1):
    if time.monotonic()-start > 97:
        break
    residues = units(k)
    h, hi = np.array(residues, dtype=np.int64).T
    table = cosine_table(k)
    centers = table[(indices*h-hi) % k].sum(axis=1, dtype=np.int64)
    radius = 6*k*len(residues)
    rhs_squared = divisors[k]**2*k
    threshold = rhs_squared*R**2
    worst = int(np.argmax(np.abs(centers)))
    count = 0
    for n, center in enumerate(centers, 1):
        upper = abs(int(center))+radius
        if upper**2 <= threshold:
            count += 1
        else:
            v = abs(direct_interval(k, n, residues))**2
            if v.b <= rhs_squared:
                count += 1
            elif v.a > rhs_squared:
                violations.append([k, n, str(v)])
            else:
                unresolved.append([k, n, str(v)])
    rows.append({'k': k, 'd': divisors[k], 'certified': count, 'largest_center_at_n': worst+1, 'max_abs_center_plus_radius': abs(int(centers[worst]))+radius, 'squared_rhs_times_scale_squared': threshold})

last = rows[-1]['k']
complete = last == kmax and not unresolved and not violations
prime_powers = {}
for p in (2, 3):
    group = []
    k = p
    while k <= last:
        group.append({'k': k, 'certified_n': rows[k-1]['certified']})
        k *= p
    prime_powers[str(p)] = group
result = {'summary': ('Every requested modulus pair was certified.' if complete else 'Partial audit. See coverage and exceptions.'), 'K': K, 'partial_sums': partial_rows, 'requested_rectangle': [kmax, nmax], 'last_complete_modulus': last, 'pairs_certified': sum(row['certified'] for row in rows), 'violations': violations, 'unresolved': unresolved, 'scale': R, 'prime_power_coverage': prime_powers, 'per_modulus': rows}
with open('result.json', 'w') as f:
    json.dump(result, f)
