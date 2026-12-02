# MathResearchLab experiment 2af4ee1d-d97f-4a6f-891a-d6b54d8a8027
# Count coefficients excluded by a valuation of exactly one
# sha256(code) = 9c5b873d200b6bd999b59ba53114a6c2e94e35a7bb05f8757aaf0cc28098cdfe
# parameters: {"n_max": 1000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from fractions import Fraction

params = json.load(open(os.environ['MRL_PARAMS']))
n_max = int(params.get('n_max', 1000))
if not 0 <= n_max <= 1000:
    raise ValueError('n_max must be between 0 and 1000 inclusive')
# q*j = E4^3 * P, with P = product over d >= 1 of (1-q^d)^(-24).
# The extra degree accounts for the leading q^(-1) of j.
limit = max(n_max + 1, 4)
sigma1 = [0] * (limit + 1)
sigma3 = [0] * (limit + 1)
for d in range(1, limit + 1):
    cube = d ** 3
    for multiple in range(d, limit + 1, d):
        sigma1[multiple] += d
        sigma3[multiple] += cube

def multiply(left, right):
    return [sum(left[i] * right[k-i] for i in range(k+1)) for k in range(limit+1)]

e4 = [1] + [240 * x for x in sigma3[1:]]
p = [1] + [0] * limit
# q P'/P = 24 * sum_{d>=1} sigma_1(d) q^d.
for k in range(1, limit + 1):
    numerator = 24 * sum(sigma1[d] * p[k-d] for d in range(1, k+1))
    p[k], remainder = divmod(numerator, k)
    assert remainder == 0 and p[k] > 0
qj = multiply(multiply(multiply(e4, e4), e4), p)
assert qj[:5] == [1, 744, 196884, 21493760, 864299970]

def valuation(value, prime):
    assert value > 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent

primes = (2, 3, 5)
assert [valuation(744, prime) for prime in primes] == [3, 1, 0]
rows = []
hits = 0
by_prime = {str(prime): 0 for prime in primes}
for n in range(n_max + 1):
    value = qj[n + 1]
    v = [valuation(value, prime) for prime in primes]
    residue = value % 4
    assert (v[0] == 1) == (residue == 2)
    for prime, exponent in zip(primes, v):
        by_prime[str(prime)] += int(exponent == 1)
    hits += int(1 in v)
    rows.append([n, residue, *v])

total = len(rows)
proportion = Fraction(hits, total)
assert max(by_prime.values()) <= hits <= min(total, sum(by_prime.values()))
result = {'summary': f'{hits} of {total} coefficients have valuation exactly one at 2, 3, or 5. The exact proportion is {proportion}.', 'range_inclusive': [0, n_max], 'column_names': ['n', 'c_mod_4', 'v2', 'v3', 'v5'], 'rows': rows, 'count_by_prime_with_overlaps': by_prime, 'union_count': hits, 'total': total, 'proportion_reduced': [proportion.numerator, proportion.denominator], 'author_support': 'proved_here', 'justification': 'Truncation through degree n_max+1 retains every requested coefficient of q*j. Logarithmic differentiation of the product P gives the integer recurrence used above. Each valuation counts exact divisions by its prime. The union counts each qualifying index once.'}
with open('result.json', 'w') as out:
    json.dump(result, out)
