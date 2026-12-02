# MathResearchLab experiment b40ff58a-5507-494e-a47a-833ee7029fb4
# Audit of the proposed proper divisor
# sha256(code) = 14d226798aa3979391dfa135d350e701fae192aacf3da0cc4fb793c3fb08e4a8
# parameters: {"a_max": 8}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import comb

params = json.load(open(os.environ["MRL_PARAMS"]))
a_max = params['a_max']
if not 3 <= a_max <= 8:
    raise ValueError('Use an upper exponent between 3 and 8.')

def proposed_divisor(gap):
    odd_part = gap
    while odd_part % 2 == 0:
        odd_part //= 2
    h = gap // odd_part
    return (1 << h) + 1

def candidate(mask, j, k):
    return mask ^ (1 << j) ^ (1 << k)

control = candidate(15, 1, 3)
assert control == proposed_divisor(2) == 5
rows = []
first_failure = None
for a in range(3, a_max + 1):
    width = 1 << a
    mask = (1 << width) - 1
    minimum = mask
    pair_count = 0
    failure_count = 0
    for gap in range(1, width):
        divisor = proposed_divisor(gap)
        for j in range(width - gap):
            k = j + gap
            value = candidate(mask, j, k)
            minimum = min(minimum, value)
            pair_count += 1
            if value % divisor != 0 or not 1 < divisor < value:
                failure_count += 1
                if first_failure is None:
                    first_failure = {'a': a, 'j': j, 'k': k, 'value': value, 'divisor': divisor, 'remainder': value % divisor}
    assert pair_count == comb(width, 2)
    predicted_minimum = (1 << (width - 2)) - 1
    top_pair_value = candidate(mask, width - 2, width - 1)
    rows.append({'a': a, 'm': width - 1, 'pairs_checked': pair_count, 'divisor_failures': failure_count, 'observed_minimum': minimum, 'predicted_minimum': predicted_minimum, 'top_pair_value': top_pair_value, 'minimum_matches': minimum == predicted_minimum == top_pair_value})
agrees = first_failure is None and all(row['minimum_matches'] for row in rows)
result = {'summary': 'Every tested divisor and minimum agrees.' if agrees else 'A divisor or minimum comparison differs.', 'excluded_row_control': {'m': 3, 'pair': [1, 3], 'value': control, 'divisor': proposed_divisor(2)}, 'rows': rows, 'first_divisor_failure': first_failure}
with open('result.json', 'w') as output:
    json.dump(result, output)
