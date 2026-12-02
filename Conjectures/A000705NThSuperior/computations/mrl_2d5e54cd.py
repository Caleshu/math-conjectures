# MathResearchLab experiment 2d5e54cd-90fe-4019-ba7b-b7de70afd57d
# Independently sort all breakpoints at the $1/20$ cutoff
# sha256(code) = 52a2d65be6ed5989b7074625d61ea2d834cb7b17eb68bd3d18ba07f7db06997a
# parameters: {"denominator": 20}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from decimal import Decimal, getcontext
from functools import lru_cache
from math import isqrt
from pathlib import Path
from time import monotonic

params = json.load(open(os.environ['MRL_PARAMS']))
start = monotonic()
d = params['denominator']
assert d == 20
getcontext().prec = 90
D = 72
S = 10**D

def ceildiv(x, y):
    return -((-x)//y)

@lru_cache(maxsize=65536)
def log_box(n):
    if n == 1:
        return (0, 0)
    y = Decimal(n).ln()
    lo = y.next_minus().scaleb(D).to_integral_value(rounding='ROUND_FLOOR')
    hi = y.next_plus().scaleb(D).to_integral_value(rounding='ROUND_CEILING')
    return int(lo), int(hi)

def cutoffs(d):
    k = 1
    while (cap := (k+1)**d // k**d) >= 2:
        yield k, cap
        k += 1

def prime_flags(n):
    flags = bytearray([1])*(n+1)
    flags[0:2] = bytes(2)
    for i in range(2, isqrt(n)+1):
        if flags[i]:
            flags[i*i::i] = bytes(1+(n-i*i)//i)
    return flags

def breakpoint(p, k, numerator):
    if (p, k) == (2, 1):
        return S, S
    a, b = numerator
    c, e = log_box(p)
    assert a > 0 and c > 0
    return a*S//e, ceildiv(b*S, c)

def rounded(box):
    ends = [format(Decimal(t).scaleb(-D), '.49E') for t in box]
    return ends[0] if ends[0] == ends[1] else {'rounding_unresolved': ends}

def lean_source():
    # Work only with files physically inside the supplied working directory.
    root = Path.cwd().resolve()
    sources = []
    for directory, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [s for s in dirs if s != '.git' and not (Path(directory)/s).is_symlink()]
        for name in files:
            if name.lower() != 's_oeis_a000705.lean':
                continue
            path = Path(directory)/name
            if path.is_symlink() or not path.is_file():
                continue
            sources.append({'path': str(path.relative_to(root)), 'source': path.read_text(encoding='utf-8')})
    return {'status': 'source_returned_for_inspection' if sources else 'module_source_unavailable', 'sources': sources}

# At d=2 there are exactly three eligible pairs: (2,1), (3,1), (2,2).
small = prime_flags(4)
assert [(p,k) for k,cap in cutoffs(2) for p in range(2,cap+1) if small[p]] == [(2,1),(3,1),(2,2)]
assert list(cutoffs(20))[-1] == (28, 2)
# log(3)/log(2) lies strictly between 3/2 and 8/5 as 3^2>2^3 and 3^5<2^8.
u,v = log_box(3)
a,b = log_box(2)
assert 2*u > 3*b and 5*v < 8*a

flags = prime_flags(2**d)
limits = list(cutoffs(d))
expected = sum(flags.count(1, 2, cap+1) for k, cap in limits)
rows = []
timed_out = False
for k,cap in limits:
    u,v = log_box(k+1)
    a,b = log_box(k)
    numerator = (u-b, v-a)
    for p in range(2, cap+1):
        if p % 4096 == 0 and monotonic()-start > 98:
            timed_out = True
            break
        if flags[p]:
            lo,hi = breakpoint(p, k, numerator)
            rows.append((lo,hi,p,k))
    if timed_out:
        break
rows.sort()
complete = len(rows) == expected
all_separated = True
best = None
other_lower = S+1
for left,right in zip(rows, rows[1:]):
    gap = (right[0]-left[1], right[1]-left[0])
    if gap[0] <= 0:
        all_separated = False
    if left[2] == right[2]:
        continue
    if best is None or gap[1] < best[1]:
        if best is not None:
            other_lower = min(other_lower, best[0])
        best = gap
        pair = [left[2:], right[2:]]
    else:
        other_lower = min(other_lower, gap[0])

entries = [[p,k,rounded((lo,hi))] for lo,hi,p,k in rows]
result = {'summary': 'Direct breakpoint enumeration. Each listed row gives the prime, exponent index, and breakpoint in increasing order when the order certificate succeeds.', 'author_support': 'proved_here', 'justification': 'Integer comparisons impose the cutoff exactly. Correctly rounded Decimal logarithms are widened before integer interval subtraction and division. Positive lower bounds on successive gaps certify the sort. Each printed 50-digit value is checked at both interval endpoints.', 'sanity_checks_passed': True, 'expected_count': expected, 'listed_count': len(rows), 'complete': complete, 'order_certified_over_listed': all_separated, 'all_roundings_certified': all(isinstance(row[2],str) for row in entries), 'breakpoints_p_k_epsilon': entries, 'lean': lean_source()}
if complete and all_separated:
    result['optimizer_count_including_one'] = len(rows)+1
    assert best is not None
    result['minimum_cross_prime_adjacent_gap'] = [str(Decimal(t).scaleb(-D)) for t in (min(best[0],other_lower),best[1])]
    result['best_pair_p_k_in_increasing_order'] = pair
    result['unique_pair_certified'] = best[1] < other_lower
    result['other_eligible_gaps_lower_bound'] = str(Decimal(other_lower).scaleb(-D))
with open('result.json', 'w') as out:
    json.dump(result, out, separators=(',',':'))
