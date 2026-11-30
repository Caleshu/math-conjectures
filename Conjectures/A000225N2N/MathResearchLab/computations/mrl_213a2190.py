# MathResearchLab experiment 213a2190-262a-4b13-8ec4-70e6dce74685
# Search four positive indices with independently checkable factor and primality certificates
# sha256(code) = 9ec738443461bc09edb9fce55057354447c00dde65d2ff34ec4241a9ae6686ba
# parameters: {"exponents": [7, 8, 9, 10], "seconds_per_index": 18}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import gcd, isqrt
from time import monotonic

params = json.load(open(os.environ['MRL_PARAMS']))


def trace_of_power(P, exponent, modulus):
    # Consecutive traces V_h and V_(h+1), where V_h = x^h + x^(-h).
    a, b = 2, P % modulus
    for bit in bin(exponent)[2:]:
        middle = (a * b - P) % modulus
        if bit == '0':
            a, b = (a * a - 2) % modulus, middle
        else:
            a, b = middle, (b * b - 2) % modulus
    return a


def direct_prime_check(N, P):
    two_part = (N + 1) & -(N + 1)
    if N < 3 or N % 2 == 0 or (two_part - 1) ** 2 <= N:
        return False
    if gcd(P * P - 4, N) != 1:
        return False
    # Coefficients of a + b*x with x^2 = P*x - 1.
    a, b = 1, 0
    for bit in bin((N + 1) // 2)[2:]:
        b_squared = b * b
        a, b = (a * a - b_squared) % N, (2 * a * b + P * b_squared) % N
        if bit == '1':
            a, b = (-b) % N, (a + P * b) % N
    return (a, b) == (N - 1, 0)


def make_primorial(limit):
    product = 1
    for value in range(2, limit + 1):
        if all(value % d for d in range(2, isqrt(value) + 1)):
            product *= value
    return product


def remaining_pairs(q):
    # Larger j first, so the prime-divisor bound is strongest at the start.
    for gap in (q, 2 * q):
        for j in range(3 * q - gap - 1, 0, -1):
            yield j, j + gap


def search(s, primorial, deadline):
    q = 1 << s
    length = 3 * q
    mask = (1 << length) - 1
    records = []
    unresolved = []
    visited = 0
    row = {'s': s, 'm': length - 1, 'pairs_requiring_certificates': 3 * q - 2}
    for j, k in remaining_pairs(q):
        if monotonic() >= deadline:
            break
        N = mask - (1 << j) - (1 << k)
        visited += 1
        divisor = gcd(N, primorial)
        if 1 < divisor < N:
            records.append([j, k, 'divisor', hex(divisor)])
            continue
        # Each failed Fermat congruence certifies compositeness on its own.
        for base in (2, 3, 5, 7):
            if pow(base, N - 1, N) != 1:
                records.append([j, k, 'fermat_base', base])
                break
        else:
            if ((1 << j) - 1) ** 2 > N and j >= 2:
                for P in range(3, 24):
                    if monotonic() >= deadline:
                        break
                    if gcd(P * P - 4, N) != 1:
                        continue
                    if trace_of_power(P, (N + 1) // 4, N) == 0:
                        assert direct_prime_check(N, P)
                        return dict(row, status='prime_witness', j=j, k=k, P=P, visited=visited)
            unresolved.append([j, k])
    if len(records) == 3 * q - 2:
        # Check coverage against the pair bounds in ascending index order.
        expected = {(j, j + gap) for j in range(1, length) for gap in (q, 2 * q) if j + gap < length}
        assert {(r[0], r[1]) for r in records} == expected
        return dict(row, status='all_composite_counterexample', certificates=records)
    return dict(row, status='unresolved', visited=visited, certified_composite=len(records), unvisited=3 * q - 2 - visited, undecided_visited_pairs=unresolved)


# Known positive certificate, composite controls, and a brute-force audit of the pair reduction.
assert trace_of_power(3, 2, 7) == 0 and direct_prime_check(7, 3)
for N in range(9, 250, 2):
    if any(N % p == 0 for p in range(2, isqrt(N) + 1)):
        assert all(not direct_prime_check(N, P) for P in range(3, 12))
q_test = 4
L_test = 3 * q_test
left = set(remaining_pairs(q_test))
for k in range(1, L_test):
    for j in range(k):
        if (j, k) in left:
            continue
        N = (1 << L_test) - 1 - (1 << j) - (1 << k)
        gap = k - j
        divisor = 2 if j == 0 else (1 << (gap & -gap)) + 1
        assert 1 < divisor < N and N % divisor == 0
assert len(left) == 3 * q_test - 2

exponents = params['exponents']
assert 1 <= len(exponents) <= 4 and all(7 <= s <= 10 for s in exponents)
primorial = make_primorial(2000)
seconds = min(18.0, max(0.1, float(params['seconds_per_index'])))
rows = []
for s in exponents:
    row = search(s, primorial, monotonic() + seconds)
    rows.append(row)
    if row['status'] == 'all_composite_counterexample':
        break
with open('result.json', 'w') as out:
    json.dump({'summary': 'Each prime_witness rules out its index. Each all_composite_counterexample includes certificates for both remaining gaps. An unresolved index has no verdict.', 'requested_exponents': exponents, 'seconds_per_index': seconds, 'sanity_checks_passed': True, 'findings': rows}, out)
