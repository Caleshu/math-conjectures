# MathResearchLab experiment 87e43ac5-a2c9-481a-ad1c-d23ba9c34752
# Lexicographically first probable primes and an exhaustive Fermat-divisor check
# sha256(code) = 21f3320011a37827501b4cd092607a72471cac32a87caa8a878d9031edc46af1
# parameters: {"m_min": 4, "m_max": 3000, "seconds": 96}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import math
import time
from sympy import isprime, primerange

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(102, params['seconds'])
lo, hi = params['m_min'], params['m_max']
assert 4 <= lo <= hi <= 3000
limit = 499
primes = list(map(int, primerange(3, limit + 1)))
product = math.prod(primes)
report = {'summary': '', 'test': 'For odd n greater than 499, exclude multiples of odd primes through 499, then require sympy.isprime(n). For n at most 499 use sympy.isprime(n) directly.', 'requested_interval': [lo, hi], 'fermat_checks': [], 'witnesses_m_j_k': [], 'completed_rows_without_a_passing_pair': []}

# Each fixed gap has exactly L-d translations. Its two modular identities
# cover all translations, and the row minimum bounds every candidate.
for a in range(3, 12):
    L = 1 << a
    minimum = (1 << (L - 2)) - 1
    pairs = 0
    failures = []
    for d in range(1, L):
        s = d & -d
        f = (1 << s) + 1
        if not (1 < f < minimum and pow(2, L, f) == 1 and pow(2, d, f) == f - 1):
            failures.append(d)
        pairs += L - d
    assert pairs == L * (L - 1) // 2
    report['fermat_checks'].append({'a': a, 'gaps_checked': L - 1, 'pairs_covered': pairs, 'failed_gaps': failures})

# Check the proper-divisor exception at L=4 and compare the gap test
# against direct remainders on every pair for L=8.
assert (1 << 4) - 1 - (1 << 1) - (1 << 3) == 5
for j in range(8):
    for k in range(j + 1, 8):
        f = (1 << ((k - j) & -(k - j))) + 1
        n = 255 - (1 << j) - (1 << k)
        assert 1 < f < n and n % f == 0

# masks[p][r] marks all k with 2^k = r modulo p. Whole blocks of k
# can be discarded before doing a multiprecision primality test.
masks = {}
for p in primes:
    table = {}
    r = 1
    for k in range(max(hi, 12) + 1):
        table[r] = table.get(r, 0) | (1 << k)
        r = 2 * r % p
    masks[p] = table

class BudgetReached(Exception):
    pass

cursor = {}
def first_pair(m):
    top = (1 << (m + 1)) - 1
    use_masks = (1 << (m - 1)) - 1 > limit
    # j=0 gives only even numbers, all greater than 2 for m>=4.
    for j in range(1, m):
        cursor.update(m=m, j=j, next_k_lower_bound=j + 1)
        if time.monotonic() >= deadline:
            raise BudgetReached
        base = top - (1 << j)
        alive = (1 << (m + 1)) - (1 << (j + 1))
        if use_masks:
            for p, table in masks.items():
                alive &= ~table.get(base % p, 0)
                if not alive:
                    break
        while alive:
            bit = alive & -alive
            k = bit.bit_length() - 1
            cursor['next_k_lower_bound'] = k
            if time.monotonic() >= deadline:
                raise BudgetReached
            n = base - bit
            if (use_masks or n <= limit or math.gcd(n, product) == 1) and isprime(n):
                assert n <= limit or math.gcd(n, product) == 1
                return (j, k)
            alive ^= bit
    return None

def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))

for m in (4, 12):
    direct = next(((j, k) for j in range(m) for k in range(j + 1, m + 1) if trial_prime((1 << (m + 1)) - 1 - (1 << j) - (1 << k))), None)
    assert first_pair(m) == direct
report['sanity'] = 'Direct trial division agreed with the lexicographic search at 4 and 12, exercising both sieve branches. Direct divisor checks passed at L=8.'
eligible = [m for m in range(lo, hi + 1) if (m + 1) & m]
finished = 0
report['first_unfinished'] = None
for m in eligible:
    try:
        pair = first_pair(m)
    except BudgetReached:
        report['first_unfinished'] = dict(cursor)
        break
    if pair is None:
        report['completed_rows_without_a_passing_pair'].append(m)
    else:
        report['witnesses_m_j_k'].append([m, *pair])
    finished += 1
rows = report['witnesses_m_j_k']
largest = max((row[2] for row in rows), default=None)
report.update(eligible_rows=len(eligible), completed_rows=finished, last_completed_m=eligible[finished-1] if finished else None, maximum_k_seen=largest, maximizing_rows=[row for row in rows if row[2] == largest], full_interval_scanned=finished == len(eligible))
failed = sum(len(rec['failed_gaps']) for rec in report['fermat_checks'])
report['summary'] = f'Fermat-factor check for a=3 through 11: {failed} failed gaps. Completed {finished} of {len(eligible)} eligible rows. Maximum k among reported witnesses: {largest}. Rows without a passing pair: {len(report["completed_rows_without_a_passing_pair"])}.'
if finished < len(eligible):
    report['summary'] += ' The maximum is for the completed prefix only.'
report['elapsed_seconds'] = round(time.monotonic() - start, 3)
with open('result.json', 'w') as f:
    json.dump(report, f)
