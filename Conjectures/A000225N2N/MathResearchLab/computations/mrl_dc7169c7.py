# MathResearchLab experiment dc7169c7-be19-464c-a21f-2cd9070747ad
# Exhaustive comparison of the four boundary rows
# sha256(code) = af64b67cc26d35266bb1c680b9e2088b8469861e2df067693179c52c787c12ea
# parameters: {"rows": [0, 1, 2, 3]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from itertools import combinations, product
from math import comb, isqrt

params = json.load(open(os.environ["MRL_PARAMS"]))
if params['rows'] != [0, 1, 2, 3]:
    raise ValueError('This comparison requires all four boundary rows.')

def classify(value):
    if value < 2:
        return 'neither'
    for divisor in range(2, isqrt(value) + 1):
        if value % divisor == 0:
            return 'composite'
    return 'prime'

assert [classify(v) for v in (0, 1, 2, 5, 9)] == ['neither', 'neither', 'prime', 'prime', 'composite']
rows = []
for m in params['rows']:
    width = m + 1
    pairs = []
    for j, k in combinations(range(width), 2):
        # Construct the candidate from the surviving bits.
        value = sum(1 << i for i in range(width) if i != j and i != k)
        assert value == 2**width - 2**j - 2**k - 1
        pairs.append({'pair': [j, k], 'value': value, 'class': classify(value)})
    assert len(pairs) == comb(width, 2)
    # If 2**n equals width, n is strictly less than width.bit_length().
    exponents = [n for n in range(width.bit_length()) if 2**n == width]
    rhs = bool(exponents) and m != 3
    ordinary = all(p['class'] == 'composite' for p in pairs)
    rows.append({'m': m, 'pairs': pairs, 'mersenne_exponents': exponents, 'rhs': rhs, 'ordinary_all_composite': ordinary})

expected = [(1, [0, 1], 0, 'neither'), (2, [0, 2], 2, 'prime'), (3, [1, 3], 5, 'prime')]
witness_checks = []
for m, pair, value, kind in expected:
    witness_checks.append({'m': m, 'pair': pair, 'matches': {'pair': pair, 'value': value, 'class': kind} in rows[m]['pairs']})
ordinary_failures = [r['m'] for r in rows if r['rhs'] != r['ordinary_all_composite']]
wrappers = []
for c0, c1 in product((False, True), repeat=2):
    failure_rows = []
    for row in rows:
        def accepts(p):
            if p['value'] < 2:
                return (c0, c1)[p['value']]
            return p['class'] == 'composite'
        if all(accepts(p) for p in row['pairs']) != row['rhs']:
            failure_rows.append(row['m'])
    wrappers.append({'c0': c0, 'c1': c1, 'failure_rows': failure_rows, 'matches': failure_rows == ([] if c0 else [1])})
agrees = (not rows[0]['pairs'] and len(rows[1]['pairs']) == 1 and ordinary_failures == [1] and all(w['matches'] for w in witness_checks + wrappers))
result = {'summary': 'All boundary comparisons agree.' if agrees else 'A boundary comparison differs.', 'rows': rows, 'ordinary_failure_rows': ordinary_failures, 'reported_witness_checks': witness_checks, 'wrapper_comparisons': wrappers}
with open('result.json', 'w') as output:
    json.dump(result, output)
