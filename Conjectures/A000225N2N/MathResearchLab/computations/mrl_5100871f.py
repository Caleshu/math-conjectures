# MathResearchLab experiment 5100871f-6033-4887-bc58-6c5909196eca
# Certify the first distinguishing witness coordinate
# sha256(code) = 0f431971f18c98ffa970d5dfd21e705c52ec0f73e134b408a63042f2be53e6bd
# parameters: {"bound": 16}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import factorial

params = json.load(open(os.environ["MRL_PARAMS"]))
bound = params['bound']
if type(bound) is not int or not 0 <= bound <= 64:
    raise ValueError('bound must be an integer from 0 through 64')

# Expand the product independently of the factorial identity.
coefficients = [1]
for root in range(bound + 1):
    expanded = [0] * (len(coefficients) + 1)
    for degree, coefficient in enumerate(coefficients):
        expanded[degree] -= root * coefficient
        expanded[degree + 1] += coefficient
    coefficients = expanded

def evaluate_polynomial(x):
    value = 0
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value

def generator(a, b, u, inner):
    return (a + 2) * (b + 2) * ((u - 1) ** 2 + u ** 2 * inner ** 2)

# Sanity checks exercise the composite-producing branch and both zero tests.
assert generator(1, 3, 0, 17) == 15
assert generator(0, 0, 1, 0) == 0
assert generator(0, 0, 2, 0) == 4
assert evaluate_polynomial(-1) == (-1) ** (bound + 1) * factorial(bound + 1)

constant = factorial(bound + 1)
rows = []
for x in range(bound + 2):
    product = evaluate_polynomial(x)
    rows.append({'x': x, 'product': product, 'f': constant, 'g': constant - product})
assert all(row['f'] == row['g'] != 0 for row in rows[:-1])
last = rows[-1]
assert last['g'] == 0 and last['f'] > 0
outputs = [generator(0, 0, 1, last[key]) for key in ('f', 'g')]
assert outputs == [4 * constant ** 2, 0]

result = {
    'summary': 'Exact inner-polynomial evaluations certify agreement through the bound and a zero witness at the next coordinate.',
    'bound': bound,
    'product_coefficients_ascending': coefficients,
    'evaluations': rows,
    'first_distinguishing_input': {'a': 0, 'b': 0, 'u': 1, 'x': bound + 1},
    'outputs_in_f_g_order': outputs
}
with open('result.json', 'w') as stream:
    json.dump(result, stream)
