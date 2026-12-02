# MathResearchLab experiment 537300e2-fdbe-4307-83a5-6fb7d43bd540
# Lexicographically first prime candidates and exact certificates for the four power-of-two lengths
# sha256(code) = 235cffbe87a65e865266d69455730a28f72aa7ce0d4a74b6f460d2d4cd2b3b9e
# parameters: {"L_min": 5, "L_max": 3000, "seconds": 90}
# environment: {}

import json, os
import time
from math import isqrt

params = json.load(open(os.environ['MRL_PARAMS']))
started = time.monotonic()
lo, hi = params['L_min'], params['L_max']
assert 5 <= lo <= hi <= 4096
stop = started + min(95, max(1, params.get('seconds', 90)))
bases = (2, 3, 5, 7)


def trial_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def strong_pass(n, a):
    # Called for odd n > a.
    d = n - 1
    s = (d & -d).bit_length() - 1
    x = pow(a, d >> s, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


assert strong_pass(2047, 2) and not strong_pass(2047, 3)
assert all(all(strong_pass(n, a) for a in bases) == trial_prime(n)
           for n in range(11, 500, 2))

# For each small odd prime p, store all positions k of each residue 2^k mod p.
residue_tables = []
for p in range(3, 252, 2):
    if trial_prime(p):
        positions = {}
        residue = 1
        for k in range(max(hi, 12)):
            positions[residue] = positions.get(residue, 0) | (1 << k)
            residue = 2 * residue % p
        residue_tables.append((p, positions))


def scan(L, deadline):
    ones = (1 << L) - 1
    sieve_safe = (1 << (L - 2)) - 1 > 251
    tests = 0
    # At j=0 all entries are even and exceed 2 for L >= 5.
    for j in range(1, L - 1):
        if time.monotonic() >= deadline:
            return dict(status='partial', next_pair=[j, j + 1], tested_after_sieve=tests)
        target = ones - (1 << j)
        remaining = ones ^ ((1 << (j + 1)) - 1)
        if sieve_safe:
            for p, positions in residue_tables:
                remaining &= ~positions.get(target % p, 0)
        while remaining:
            bit = remaining & -remaining
            k = bit.bit_length() - 1
            if time.monotonic() >= deadline:
                return dict(status='partial', next_pair=[j, k], tested_after_sieve=tests)
            remaining ^= bit
            n = target - bit
            tests += 1
            if n < (1 << 32):
                if not trial_prime(n):
                    continue
                status = 'prime_by_trial_division'
            else:
                if not all(strong_pass(n, a) for a in bases):
                    continue
                status = 'strong_probable_prime'
            return dict(status=status, pair=[j, k], candidate_hex=hex(n), tested_after_sieve=tests)
    return dict(status='exhausted_all_composite', tested_after_sieve=tests)


# Cross-check pair ordering against direct enumeration without the bit sieve.
for L in (5, 10, 12):
    expected = next(([j, k] for j in range(L) for k in range(j + 1, L)
                     if trial_prime((1 << L) - 1 - (1 << j) - (1 << k))), None)
    assert scan(L, float('inf')).get('pair') == expected

power_rows = {}
for L in (8, 16, 32, 64):
    counts = {}
    for j in range(L):
        for k in range(j + 1, L):
            gap = k - j
            divisor = (1 << (gap & -gap)) + 1
            n = (1 << L) - 1 - (1 << j) - (1 << k)
            assert 1 < divisor < n and n % divisor == 0
            counts[divisor] = counts.get(divisor, 0) + 1
    assert sum(counts.values()) == L * (L - 1) // 2
    power_rows[L] = dict(status='exhausted_all_composite', proper_divisor_counts=counts)

lengths = [L for L in range(lo, hi + 1) if L & (L - 1)]
rows = {}
# Give the upper endpoint a bounded attempt, then build a contiguous prefix.
if lengths:
    last = lengths[-1]
    rows[last] = scan(last, min(stop, time.monotonic() + 6))
    for L in lengths[:-1]:
        if time.monotonic() >= stop:
            break
        rows[L] = scan(L, stop)
    if rows[last]['status'] == 'partial' and time.monotonic() + 7 < stop:
        rows[last] = scan(last, stop)
none = [L for L in lengths if rows.get(L, {}).get('status') == 'exhausted_all_composite']
partial = [L for L in lengths if rows.get(L, {}).get('status') == 'partial']
unstarted = [L for L in lengths if L not in rows]
result = dict(summary=f'{len(rows) - len(partial)} of {len(lengths)} requested non-power rows finished, {len(partial)} partial, {len(unstarted)} unstarted. All four power rows checked exhaustively.', interval=[lo, hi], bases=list(bases), power_rows=power_rows, non_power_rows=rows, exhausted_without_prime=none, partial=partial, unstarted=unstarted)
with open('result.json', 'w') as out:
    json.dump(result, out)
