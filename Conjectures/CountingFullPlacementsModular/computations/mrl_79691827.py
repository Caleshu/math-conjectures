# MathResearchLab experiment 79691827-3ce7-4d95-8610-f89d71c64b57
# Exhaust the toroidal row permutations and count the affine slope pairs
# sha256(code) = ba7e86ca7b29be16dc1e4f8beb87d7fbf321ac0259ce6c821eb5b82a04506994
# parameters: {"row_primes": [11, 13], "expected_rows": {"11": 88, "13": 4524}, "plane_primes": [11, 13, 17, 19, 23, 29], "seconds": 95}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import time

params = json.load(open(os.environ['MRL_PARAMS']))
deadline = time.monotonic() + params['seconds']


def normalized_rows(p):
    # The three masks record used values of s(j), s(j)+j, and s(j)-j.
    full = (1 << p) - 1
    row = [0] * p

    def rotate(mask, k):
        k %= p
        return ((mask << k) | (mask >> (p - k))) & full

    def extend(j, values, sums, diffs):
        if time.monotonic() >= deadline:
            raise TimeoutError
        if j == p:
            yield tuple(row)
            return
        free = full & ~(values | rotate(sums, -j) | rotate(diffs, j))
        while free:
            bit = free & -free
            free ^= bit
            row[j] = bit.bit_length() - 1
            yield from extend(j + 1, values | bit, sums | rotate(bit, j), diffs | rotate(bit, -j))

    yield from extend(1, 1, 1, 1)


def direct_valid(row):
    p = len(row)
    return all(len({(value + sign*j) % p for j, value in enumerate(row)}) == p for sign in (-1, 0, 1))


def plane_slopes(p):
    forbidden = {0, 1, p - 1}
    return [(a, b) for a in range(p) for b in range(p)
            if all(v % p not in forbidden for v in (a, b, a+b, a-b))]


small = {s for s in itertools.permutations(range(5)) if s[0] == 0 and direct_valid(s)}
assert set(normalized_rows(5)) == small == {tuple(a*j % 5 for j in range(5)) for a in (2, 3)}
result = {'sanity': 'Exact normalized row set matched direct enumeration of all 5! permutations.', 'rows': {}, 'plane_slopes': {}}
for p in params['plane_primes']:
    pairs = plane_slopes(p)
    result['plane_slopes'][str(p)] = {'pairs': pairs, 'count': len(pairs), 'matches_formula': len(pairs) == (p-5)*(p-7)}

for p in params['row_primes']:
    count = 0
    slopes = []
    witness = None
    complete = True
    try:
        for row in normalized_rows(p):
            assert direct_valid(row)
            count += 1
            a = row[1]
            if all(value == a*j % p for j, value in enumerate(row)):
                slopes.append(a)
            elif witness is None:
                witness = row
    except TimeoutError:
        complete = False
    expected = params['expected_rows'].get(str(p))
    result['rows'][str(p)] = {
        'search_status': 'COMPLETE' if complete else 'PARTIAL_DEADLINE',
        'normalized_found': count, 'all_translates_found': p*count,
        'affine_found_with_translates': p*len(slopes), 'normalized_affine_slopes_found': sorted(slopes),
        'non_affine_found_with_translates': p*(count-len(slopes)), 'first_normalized_non_affine': witness,
        'all_affine': (witness is None) if complete else (False if witness is not None else None),
        'matches_expected_row_count': p*count == expected if complete and expected is not None else None}

result['summary'] = 'Complete row searches count every permutation using its unique translate with s(0)=0. Partial counts are lower bounds. Plane slope lists are exhaustive.'
with open('result.json', 'w') as out:
    json.dump(result, out)
