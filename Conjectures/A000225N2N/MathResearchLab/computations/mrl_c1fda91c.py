# MathResearchLab experiment c1fda91c-c3b3-42f9-9ef1-0a0e2e602f56
# Check divisibility and properness separately at power-of-two widths
# sha256(code) = 7ec92da2e067300a14930c0be5c45821255400e45d1d1def7c2dc57a296495a4
# parameters: {"first_exponent": 3, "last_exponent": 9}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import gcd
params = json.load(open(os.environ["MRL_PARAMS"]))

first, last = params['first_exponent'], params['last_exponent']
assert 3 <= first <= last <= 9

def evaluate(width, full, j, k):
    value = full ^ ((1 << j) | (1 << k))
    divisor = (1 << gcd(k - j, width)) + 1
    quotient, remainder = divmod(value, divisor)
    return value, divisor, quotient, remainder

# Control for confusing divisibility with properness, and a positive control at width eight.
assert evaluate(4, 15, 1, 3) == (5, 5, 1, 0)
assert evaluate(8, 255, 3, 7) == (119, 17, 7, 0)
rows = []
for a in range(first, last + 1):
    width = 1 << a
    full = (1 << width) - 1
    tested = 0
    nondivisions = 0
    improper = 0
    first_failure = None
    least_quotient = None
    for gap in range(1, width):
        for j in range(width - gap):
            k = j + gap
            value, divisor, quotient, remainder = evaluate(width, full, j, k)
            tested += 1
            nondivisions += int(remainder != 0)
            improper += int(not (1 < divisor < value))
            if remainder == 0 and (least_quotient is None or quotient < least_quotient):
                least_quotient = quotient
            if first_failure is None and (remainder or not (1 < divisor < value)):
                first_failure = {'j': j, 'k': k, 'N': value, 'D': divisor, 'quotient': quotient, 'remainder': remainder}
    assert tested == width * (width - 1) // 2
    rows.append({'a': a, 'width': width, 'pairs_tested': tested, 'nondivisions': nondivisions, 'failed_properness_inequalities': improper, 'least_exact_quotient': least_quotient, 'first_failure': first_failure})
passed = all(r['first_failure'] is None for r in rows)
with open('result.json', 'w') as output:
    json.dump({'summary': 'Every tested pair has the stated proper divisor.' if passed else 'A divisor comparison failed.', 'all_match': passed, 'rows': rows}, output)
