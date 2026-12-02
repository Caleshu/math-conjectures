# MathResearchLab experiment 6b52889a-1d89-45c8-8c46-6698d39fd537
# Exact Fourier coefficients, eleven integer gaps, and interval certificates
# sha256(code) = 689a68647790ef656a280344b79b17da2ca1ed6198a2515aa8d0d2b1f40eee73
# parameters: {"n_max": 20, "zeta_terms": 16384}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import comb
from mpmath import iv  # dependency of sympy

params = json.load(open(os.environ['MRL_PARAMS']))
iv.dps = 60
N = 12  # q^12 in q*j is c(11)

def multiply(a, b):
    return [sum(a[i] * b[j-i] for i in range(j+1)) for j in range(N+1)]

e4 = [1] + [240 * sum(d**3 for d in range(1, j+1) if j % d == 0) for j in range(1, N+1)]
numerator = multiply(multiply(e4, e4), e4)
denominator = [1] + [0]*N
for d in range(1, N+1):
    factor = [0]*(N+1)
    for r in range(min(24, N//d)+1):
        factor[r*d] = (-1)**r * comb(24, r)
    denominator = multiply(denominator, factor)
c = []
for j in range(N+1):
    c.append(numerator[j] - sum(denominator[i]*c[j-i] for i in range(1, j+1)))
assert multiply(c, denominator) == numerator
assert c[:4] == [1, 744, 196884, 21493760]
gaps = [c[i+1]**2 - c[i]*c[i+2] for i in range(11)]
expected = [356652, 22771952016, 291814883644120, 311854862781038340, 121907663264113555536, 24938147171906401359424, 3199873798531990122048216, 287098514703323522035668225, 19344659556482345699313747300, 1029169784009482155456673136400, 44853843029137631576065910360520]

one = iv.mpf(1)
# The integral test encloses the entire omitted tail between two explicit integrals.
cut = params['zeta_terms']
partial = sum((one/(j*iv.sqrt(j)) for j in range(1, cut+1)), iv.mpf(0))
lo = partial + 2/iv.sqrt(cut+1)
hi = partial + 2/iv.sqrt(cut)
zeta = iv.mpf([lo.a, hi.b])
S = zeta**2 - 1 - one/iv.sqrt(2)
assert S.a > 5 and S.b < 6

def envelope(n):
    x = 4*iv.pi*iv.sqrt(n)
    return iv.sqrt(2*iv.pi)*x*iv.sqrt(x)*(iv.exp(-x/2)/8 + S*iv.exp(-2*x/3)/2)/(1-3/(4*x))

def curvature(t):
    return (4*iv.pi*iv.sqrt(t)-one*7/2)/(4*t*t)

rows = []
for n in range(1, params['n_max']+1):
    b = envelope(n)
    assert b.a > 0 and b.b < 1
    error = 4*b/(1-b)
    g = curvature(n+2)
    margin = g-error
    rows.append({'n': n, 'B': str(b), 'g': str(g), 'error_cost': str(error), 'margin': str(margin), 'strict': bool(margin.a > 0)})
# The denominator contributes a negative log derivative. The slower exponential gives the larger numerator log derivative throughout the half-line.
slope = 9/(8*iv.pi*iv.sqrt(2))-one/2
checks = {'gap_list_matches': gaps == expected, 'all_gaps_positive': min(gaps) > 0, 'B1_lt_0.0976': bool(envelope(1).b < one*976/10000), 'g3_gt_0.5073': bool(curvature(3).a > one*5073/10000), 'all_margins_positive': all(row['strict'] for row in rows), 'uniform_slope_negative': bool(slope.b < 0)}
result = {'summary': 'All certificates passed.' if all(checks.values()) else 'At least one comparison failed. Inspect the raw values.', 'checks': checks, 'coefficient_start': -1, 'coefficients': c, 'gap_start': -1, 'gaps': gaps, 'S': str(S), 'uniform_log_derivative_upper_bound': str(slope), 'rows': rows}
with open('result.json', 'w') as f:
    json.dump(result, f)
