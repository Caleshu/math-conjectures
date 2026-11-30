# MathResearchLab experiment fda31b4c-85e0-4054-b916-41b98f3cf4ac
# Search in increasing gap for a prime witness at each eligible index
# sha256(code) = d8d5d573aeefbd1842a3346f47c34ce4b5ddbc5e258a4d7bfb57eda4220136c9
# parameters: {"m_min": 0, "m_max": 3000, "seconds": 85}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import math
import time
from sympy import isprime, primerange

params = json.load(open(os.environ['MRL_PARAMS']))
lo = int(params.get('m_min', 0))
hi = int(params.get('m_max', 3000))
assert 0 <= lo <= hi <= 3000
seconds = min(90.0, max(1.0, float(params.get('seconds', 85))))
small_primes = list(map(int, primerange(2, 1000)))
wheel = math.prod(small_primes)

def eligible(m):
    length = m + 1
    return (length & (length - 1)) != 0

def search(m, deadline):
    base = (1 << (m + 1)) - 1
    for gap in range(1, m + 1):
        if time.monotonic() >= deadline:
            return {'status': 'interrupted', 'gap': gap, 'next_j': 0}
        coefficient = (1 << gap) + 1
        # Every candidate is base - coefficient * 2^j. A common divisor
        # eliminates the gap only if even its smallest candidate exceeds it.
        common = math.gcd(base, coefficient)
        minimum = base - (coefficient << (m - gap))
        if 1 < common < minimum:
            continue
        for j in range(m - gap + 1):
            if time.monotonic() >= deadline:
                return {'status': 'interrupted', 'gap': gap, 'next_j': j}
            candidate = base - (coefficient << j)
            if candidate < 2:
                continue
            if candidate > small_primes[-1] and math.gcd(candidate, wheel) > 1:
                continue
            if isprime(candidate):
                kind = 'prime' if candidate < (1 << 64) else 'probable_prime'
                return {'status': kind, 'j': j, 'k': j + gap, 'minimal_passing_gap': gap}
    return {'status': 'exhausted_without_prime'}

# Independent trial division and literal enumeration test the filters,
# first-pair ordering, prime-equals-divisor exception, and empty domain.
def trial_prime(v):
    return v >= 2 and all(v % d != 0 for d in range(2, math.isqrt(v) + 1))

for m in range(13):
    witnesses = []
    for k in range(m + 1):
        for j in range(k):
            v = 2**(m + 1) - 2**j - 2**k - 1
            if trial_prime(v):
                witnesses.append((k - j, j, k))
    check = search(m, math.inf)
    if witnesses:
        assert check['status'] == 'prime'
        assert (check['minimal_passing_gap'], check['j'], check['k']) == min(witnesses)
    else:
        assert check['status'] == 'exhausted_without_prime'
assert [m for m in range(8) if eligible(m)] == [2, 4, 5, 6]

indices = [m for m in range(lo, hi + 1) if eligible(m)]
deadline = time.monotonic() + seconds
rows = []
for m in indices:
    row = search(m, deadline)
    rows.append({'m': m, **row})
    if row['status'] == 'interrupted':
        break
unstarted = indices[len(rows):]
counts = {status: sum(row['status'] == status for row in rows) for status in
          ('prime', 'probable_prime', 'exhausted_without_prime', 'interrupted')}
out = {'summary': f"Witnesses at {counts['prime']} certified-prime and {counts['probable_prime']} probable-prime indices; {counts['exhausted_without_prime']} exhausted, {counts['interrupted']} interrupted, {len(unstarted)} unstarted.",
       'm_range_inclusive': [lo, hi], 'time_budget_seconds': seconds, 'eligible_count': len(indices),
       'counts': counts, 'rows': rows, 'unstarted_indices': unstarted,
       'primality_test': 'sympy.isprime; positive results at or above 2^64 conservatively labeled probable_prime',
       'interruption_convention': 'All smaller gaps have been rejected, as have all j below next_j at the indicated gap.'}
with open('result.json', 'w') as f:
    json.dump(out, f)
