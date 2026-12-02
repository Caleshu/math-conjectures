# MathResearchLab experiment b4d968d1-db59-4f5a-af10-a6324c6d2241
# Proper divisors in power-of-two widths
# sha256(code) = 670f2335a4e230f6b895ee2979164b3b04b1e4f6d8069a3154490ea982d26877
# parameters: {"a_min": 3, "a_max": 8}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import comb, gcd
params = json.load(open(os.environ['MRL_PARAMS']))
lo, hi = params['a_min'], params['a_max']
if not 3 <= lo <= hi <= 8:
    raise ValueError('Require 3 <= a_min <= a_max <= 8.')

def factor_data(width, j, k):
    value = (1 << width) - 1 - (1 << j) - (1 << k)
    divisor = (1 << gcd(k - j, width)) + 1
    quotient, remainder = divmod(value, divisor)
    return value, divisor, quotient, remainder

assert factor_data(4, 1, 3) == (5, 5, 1, 0)
assert factor_data(8, 1, 5) == (221, 17, 13, 0)
rows = []
first_failure = None
for a in range(lo, hi + 1):
    width = 1 << a
    counts = {}
    minimum_quotient = None
    minimum_value = None
    failures = 0
    for gap in range(1, width):
        for j in range(width - gap):
            k = j + gap
            value, divisor, quotient, remainder = factor_data(width, j, k)
            counts[divisor] = counts.get(divisor, 0) + 1
            if minimum_quotient is None or quotient < minimum_quotient:
                minimum_quotient = quotient
            if minimum_value is None or value < minimum_value:
                minimum_value = value
            if remainder != 0 or quotient <= 1 or divisor <= 1:
                failures += 1
                if first_failure is None:
                    first_failure = {'a': a, 'j': j, 'k': k, 'value': value, 'divisor': divisor, 'quotient': quotient, 'remainder': remainder}
    tested = sum(counts.values())
    assert tested == comb(width, 2)
    expected_min = (1 << (width - 2)) - 1
    rows.append({'a': a, 'm': width - 1, 'pairs': tested, 'divisor_frequencies': counts, 'minimum_quotient': minimum_quotient, 'minimum_value': minimum_value, 'expected_minimum_value': expected_min, 'factor_failures': failures})
agrees = first_failure is None and all(r['minimum_value'] == r['expected_minimum_value'] for r in rows)
result = {'summary': 'The divisor and minimum-value formulas agree throughout the tested range.' if agrees else 'A formula differs in the tested range.', 'rows': rows, 'first_factor_failure': first_failure}
with open('result.json', 'w') as out:
    json.dump(result, out)
