# MathResearchLab experiment bb0bbc81-ad38-43ff-a23d-bbf6abb6ef22
# Exact perfect-power search through index 1000 and strict log-concavity check through index 999
# sha256(code) = 8e06029420b8a861a8241f4f5da25a3b12c7d87108cdc79f3824949904d7399f
# parameters: {"n_max": 1000, "trial_prime_limit": 1000000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from pathlib import Path
from math import comb, gcd, isqrt
from fractions import Fraction
from hashlib import sha256
from time import monotonic

params = json.load(open(os.environ['MRL_PARAMS']))
started = monotonic()
N = params['n_max']
L = params['trial_prime_limit']
assert 5 <= N <= 1000 and 2 <= L <= 10**6
B = N + 2  # degree needed in q*j to obtain c(N+1)


def lean_source():
    root = Path.cwd().resolve()
    for path in root.rglob('S_oeis_a000521.lean'):
        resolved = path.resolve()
        if resolved.is_relative_to(root) and 'OMAStatements' in path.parts:
            return {'path': str(path.relative_to(root)), 'source': resolved.read_text(encoding='utf-8'), 'status': 'source available for inspection'}
    return {'status': 'Lean source absent from working directory; indexing unresolved'}


def primes_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p)//p + 1)
    return [p for p, flag in enumerate(sieve) if flag]


def floor_root(x, p):
    if p == 2:
        return isqrt(x)
    lo = 1
    hi = 1 << ((x.bit_length() + p - 1) // p)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**p <= x:
            lo = mid
        else:
            hi = mid
    return lo


def multiply(a, b):
    return [sum(a[i] * b[s-i] for i in range(s+1)) for s in range(B+1)]


def coefficients():
    s1, s3, s5 = ([0] * (B+1) for _ in range(3))
    for d in range(1, B+1):
        d3, d5 = d**3, d**5
        for t in range(d, B+1, d):
            s1[t] += d
            s3[t] += d3
            s5[t] += d5
    e4 = [1] + [240*x for x in s3[1:]]
    numerator = multiply(multiply(e4, e4), e4)

    # Direct finite product for D = Delta/q. Descending indices ensure
    # that every coefficient on the right belongs to the previous product.
    D = [1] + [0]*B
    binomial = [(-1)**k * comb(24, k) for k in range(25)]
    for r in range(1, B+1):
        for s in range(B, r-1, -1):
            D[s] += sum(binomial[k] * D[s-k*r] for k in range(1, min(24, s//r)+1))
    assert D[:4] == [1, -24, 252, -1472]
    quotient = [1]
    for s in range(1, B+1):
        quotient.append(numerator[s] - sum(D[k]*quotient[s-k] for k in range(1, s+1)))

    # Independent recurrence for q*j from E4*(q*dj/dq) = -E6*j.
    # This path uses neither Delta, series division, nor the cubed numerator.
    differential = [1]
    for s in range(1, B+1):
        total = sum((504*s5[k] - 240*(s-k-1)*s3[k])*differential[s-k] for k in range(1, s+1))
        value, remainder = divmod(total, s)
        assert remainder == 0, ('j recurrence', s, remainder)
        differential.append(value)

    # Also check the reciprocal-product recursion, obtained by taking
    # the logarithmic derivative of product (1-q^r)^(-24).
    reciprocal = [1]
    for s in range(1, B+1):
        total = 24 * sum(s1[k]*reciprocal[s-k] for k in range(1, s+1))
        value, remainder = divmod(total, s)
        assert remainder == 0, ('reciprocal recurrence', s, remainder)
        reciprocal.append(value)
    third = multiply(numerator, reciprocal)
    for s, values in enumerate(zip(quotient, differential, third)):
        assert values[0] == values[1] == values[2], ('coefficient disagreement', s-1, values)
    assert quotient[:7] == [1, 744, 196884, 21493760, 864299970, 20245856256, 333202640600]
    assert all(x > 1 for x in quotient[1:])
    return quotient[1:]


def run():
    for p in (2, 3, 5, 11, 97):
        for m in (2, 3, 17):
            for offset, expected in ((-1, m-1), (0, m), (1, m)):
                assert floor_root(m**p + offset, p) == expected
    source = lean_source()
    c = coefficients()
    congruences = []
    for p, slope, shift in ((2,3,8), (3,2,3), (5,1,1), (7,1,0), (11,1,0)):
        failures = []
        for n in range(p, N+1, p):
            t, v = n, 0
            while t % p == 0:
                t //= p
                v += 1
            modulus = p**(slope*v + shift)
            if c[n] % modulus:
                failures.append([n, modulus, c[n] % modulus])
        congruences.append({'p': p, 'exponent_slope': slope, 'exponent_offset': shift, 'tested_multiples': N//p, 'failures_n_modulus_remainder': failures})

    minimum, minimizers, nonpositive = None, [], []
    for n in range(N):
        product = c[n]*c[n+2]
        gap = c[n+1]**2 - product
        margin = Fraction(gap, product)
        if gap <= 0:
            nonpositive.append(n)
        if minimum is None or margin < minimum:
            minimum, minimizers = margin, [n]
        elif margin == minimum:
            minimizers.append(n)

    primes = primes_to(L)
    if L == 10**6:
        assert len(primes) == 78498 and primes[-1] == 999983
    # A block gcd of 1 certifies that every trial prime in the block misses.
    blocks = []
    for i in range(0, len(primes), 128):
        block = primes[i:i+128]
        product = 1
        for p in block:
            product *= p
        blocks.append((product, block))
    exponents = primes_to(max(c[:N+1]).bit_length()-1)
    valuations_gcd, exceptional, equalities = [], [], []
    root_tests = 0
    for n, x in enumerate(c[:N+1]):
        if monotonic() - started > 95:
            break
        R, g, factors = x, 0, []
        for product, block in blocks:
            common = gcd(R, product)
            if common == 1:
                continue
            for p in block:
                if common % p:
                    continue
                v = 0
                while R % p == 0:
                    R //= p
                    v += 1
                assert v > 0
                factors.append([p, v])
                g = gcd(g, v)
                common //= p
                if common == 1:
                    break
            if R == 1:
                break
        reconstructed = R
        for p, v in factors:
            reconstructed *= p**v
        assert reconstructed == x
        valuations_gcd.append(g if factors else None)
        if g != 1:
            exceptional.append({'n': n, 'g': g if factors else None, 'small_prime_valuations': factors, 'remaining_cofactor': str(R)})
        # Test the full exponent range, including exponents excluded by g.
        for p in exponents:
            if p > x.bit_length()-1:
                break
            m = floor_root(x, p)
            y = m**p
            assert y <= x < (m+1)**p, ('invalid root bracket', n, p, m)
            root_tests += 1
            if y == x:
                assert all(v % p == 0 for _, v in factors)
                equalities.append({'n': n, 'c_n': str(x), 'm': str(m), 'p': p, 'verified_power': str(y)})
    checked = len(valuations_gcd)
    return {'summary': f'Checked every prime exponent for {checked} consecutive coefficients starting at index 0 and found {len(equalities)} prime-exponent equalities. Checked {N} log-concavity inequalities and found {len(nonpositive)} nonpositive gaps.', 'author_support': 'proved_here', 'justification': 'All three exact coefficient arrays agree, including the coefficient needed at the final log-concavity endpoint. For a positive integer x greater than 1, any representation as an integer power of exponent k at least 2 gives a positive-base representation of prime exponent p dividing k, by taking the absolute value of the base and raising it to k/p. Its base is at least 2, so p is at most floor(log2 x). For every such prime the program verifies both sides of the integer root bracket and records equality. The reported relative margins are compared as exact fractions.', 'lean_source': source, 'coefficient_range': [-1, N+1], 'coefficient_methods_agree': True, 'c_0_through_5': c[:6], 'sha256_of_comma_separated_decimal_c_0_through_N_plus_1': sha256(','.join(map(str,c)).encode('ascii')).hexdigest(), 'congruence_checks_for_positive_v_p_n': congruences, 'power_range_complete': checked == N+1, 'last_index_power_checked': checked-1, 'prime_root_tests': root_tests, 'trial_prime_limit': L, 'g_by_n_null_means_no_small_factor': valuations_gcd, 'exceptional_indices_and_factorizations': exceptional, 'perfect_power_witnesses': equalities, 'log_concavity': {'range': [0,N-1], 'nonpositive_gap_indices': nonpositive, 'minimum_relative_margin_numerator': str(minimum.numerator), 'minimum_relative_margin_denominator': str(minimum.denominator), 'minimizers': minimizers, 'coefficient_triples_at_minimum': [[str(x) for x in c[n:n+3]] for n in minimizers]}}

try:
    result = run()
except Exception as error:
    result = {'summary': 'Computation stopped before certification.', 'error_type': type(error).__name__, 'detail': str(error)}
with open('result.json', 'w', encoding='utf-8') as output:
    json.dump(result, output)
