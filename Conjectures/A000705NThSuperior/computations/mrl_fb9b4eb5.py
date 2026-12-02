# MathResearchLab experiment fb9b4eb5-161e-4dd4-b4ae-198255e86c5a
# Certify every possible collision using only the larger exponent index
# sha256(code) = ac58bc9d3dea71e818d0ab77b41d37b4020da70656bfe7a5887862105a91afba
# parameters: {"denominators": [20, 30, 40]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from bisect import bisect_right
from decimal import Decimal, getcontext
from functools import lru_cache
from math import isqrt
from time import monotonic

params = json.load(open(os.environ['MRL_PARAMS']))
start = monotonic()
ds = params['denominators']
assert ds and all(type(d) is int and 2 <= d <= 40 for d in ds)
getcontext().prec = 90
D = 68
S = 10**D

def ceildiv(x, y):
    return -((-x)//y)

def decimal_box(y):
    # ln and exp are correctly rounded to nearest by Decimal. Adjacent
    # representable numbers enclose the exact value. scaleb here is exact.
    lo = y.next_minus().scaleb(D)
    hi = y.next_plus().scaleb(D)
    return int(lo.to_integral_value(rounding='ROUND_FLOOR')), int(hi.to_integral_value(rounding='ROUND_CEILING'))

@lru_cache(maxsize=32768)
def log_int(n):
    return (0, 0) if n == 1 else decimal_box(Decimal(n).ln())

@lru_cache(None)
def b(k):
    u, v = log_int(k+1), log_int(k)
    return u[0]-v[1], u[1]-v[0]

@lru_cache(None)
def exponent(l, k):
    u, v = b(l), b(k)
    assert min(u[0], v[0]) > 0
    return S*u[0]//v[1], ceildiv(S*u[1], v[0])

def exact_box(p, a):
    u, v = log_int(p)
    low = u*a[0]//S
    high = ceildiv(v*a[1], S)
    left = Decimal(low).scaleb(-D).exp()
    right = Decimal(high).scaleb(-D).exp()
    return decimal_box(left)[0], decimal_box(right)[1]

# Fast certified filter for the large k=2, l=1 row. Write p=B(1+t),
# retaining the leading ten bits in B, so 0 <= t < 1/512. Use the
# fifth Taylor polynomial for (1+t)^a. For 1<a<2, |binom(a,6)|<=1
# and (1+t)^(a-6)<=1, so the absolute remainder is <= t^6.
a2 = exponent(1, 2)
assert S < a2[0] <= a2[1] < 2*S
coeff = [(S, S)]
for j in range(5):
    products = [c*(a-j*S) for c in coeff[-1] for a in a2]
    denominator = (j+1)*S
    coeff.append((min(products)//denominator, ceildiv(max(products), denominator)))
remainder = ceildiv(S, 512**6)

@lru_cache(maxsize=16384)
def anchor(B):
    return exact_box(B, a2)

def filter_box(p):
    shift = max(0, p.bit_length()-10)
    B = (p >> shift) << shift
    r = p-B
    base = anchor(B)
    if r == 0:
        return base
    assert 512*r < B
    lo, hi = coeff[-1]
    for j in range(4, -1, -1):
        lo = coeff[j][0] + lo*r//B
        hi = coeff[j][1] + ceildiv(hi*r, B)
    lo -= remainder
    hi += remainder
    assert lo > 0
    return base[0]*lo//S, ceildiv(base[1]*hi, S)

def distance(box):
    lo, hi = box
    def at(t):
        r = t % S
        return min(r, S-r)
    ends = at(lo), at(hi)
    hits_integer = ceildiv(lo, S) <= hi//S
    hits_half = ceildiv(lo-S//2, S) <= (hi-S//2)//S
    return (0 if hits_integer else min(ends), S//2 if hits_half else max(ends))

def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % j for j in range(3, isqrt(n)+1, 2))

def bounds(d):
    k = 2
    limits = []
    while (limit := (k+1)**d // k**d) >= 2:
        limits.append(limit)
        k += 1
    return limits

def sieve(n):
    flags = bytearray([1])*(n+1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes(1+(n-p*p)//p)
    return [i for i, flag in enumerate(flags) if flag]

def display(box):
    return [format(Decimal(x).scaleb(-D), 'f') for x in box]

assert bounds(2) == [2] and len(bounds(20)) == 27
assert sieve(12) == [2, 3, 5, 7, 11]
assert distance((S-1, S+1)) == (0, 1)
assert distance((S//2-1, S//2+1)) == (S//2-1, S//2)
assert exact_box(2, (3*S, 3*S))[0] <= 8*S <= exact_box(2, (3*S, 3*S))[1]
for p in (2053, 65537, 10000019):
    f, g = filter_box(p), exact_box(p, a2)
    assert max(f[0], g[0]) <= min(f[1], g[1])
primes = sieve(max(bounds(max(ds))))

class TimeLimit(Exception):
    pass

def investigate(d):
    limits = bounds(d)
    expected = sum((k-1)*bisect_right(primes, cap) for k, cap in enumerate(limits, 2))
    count = 0
    best = None
    other_lower = S+1
    hits = []
    try:
        for k, cap in enumerate(limits, 2):
            for i in range(bisect_right(primes, cap)):
                if i % 128 == 0 and monotonic()-start > 103:
                    raise TimeLimit
                p = primes[i]
                for l in range(1, k):
                    a = exponent(l, k)
                    if k == 2:
                        box = filter_box(p)
                        gap = distance(box)
                        if best is None or gap[0] <= best[1]:
                            box = exact_box(p, a)
                            gap = distance(box)
                    else:
                        box = exact_box(p, a)
                        gap = distance(box)
                    key = [p, k, l]
                    if gap[0] == 0:
                        for q in range(ceildiv(box[0], S), box[1]//S+1):
                            if prime(q):
                                hits.append({'triple': key, 'q': q, 'x': display(box)})
                    if best is None or gap[1] < best[1]:
                        if best is not None:
                            other_lower = min(other_lower, best[0])
                        best = gap
                        winner = key
                        winner_box = box
                    else:
                        other_lower = min(other_lower, gap[0])
                    count += 1
    except TimeLimit:
        pass
    complete = count == expected
    result = {'d': d, 'max_k': len(limits)+1, 'expected_triples': expected, 'checked_triples': count, 'complete': complete, 'prime_enclosure_hits': hits, 'distinctness_certified': complete and not hits}
    if best is not None:
        result.update({'minimum_distance_enclosure_over_checked': display((min(best[0], other_lower), best[1])), 'best_triple_p_k_l': winner, 'best_x': display(winner_box), 'unique_minimizer_certified': complete and best[1] < other_lower})
        if count > 1:
            result['lower_bound_for_every_other_checked_distance'] = display((other_lower, other_lower))[0]
    return result

rows = [investigate(d) for d in ds]
with open('result.json', 'w') as out:
    json.dump({'summary': 'Certified integer-interval collision checks. Each cutoff has its own completion and uniqueness flags.', 'author_support': 'proved_here', 'justification': 'Integer cutoff tests enumerate the full indicated scope. Outward interval operations enclose each power and its distance from the integers. Every enclosed prime is retained. A winning upper bound strictly below all competing lower bounds certifies a unique minimizer.', 'sanity_checks_passed': True, 'cutoffs': rows}, out)
