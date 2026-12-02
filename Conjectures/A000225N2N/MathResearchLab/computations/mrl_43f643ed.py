# MathResearchLab experiment 43f643ed-8f2e-43f6-bc0e-da44acf6fd94
# Compare all boundary candidates and row verdicts
# sha256(code) = e2245066d8da4884f135b2677916c0ec138ba943351a9469fbbf8035fadeeb4b
# parameters: {"last_row": 3}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ["MRL_PARAMS"]))

assert params['last_row'] == 3
# Reference data are used only for comparison. Each triple is (j, k, value).
reference = [[], [(0, 1, 0)], [(0, 1, 4), (0, 2, 2), (1, 2, 1)], [(0, 1, 12), (0, 2, 10), (0, 3, 6), (1, 2, 9), (1, 3, 5), (2, 3, 3)]]
limit = (1 << (params['last_row'] + 1)) - 1
# Generate the multiplication table. Both factors of any composite up to limit are at most limit // 2.
products = {a * b for a in range(2, limit // 2 + 1) for b in range(2, limit // 2 + 1) if a * b <= limit}
assert products == {4, 6, 8, 9, 10, 12, 14, 15}
rows = []
checks = []
for m in range(params['last_row'] + 1):
    width = m + 1
    full = (1 << width) - 1
    triples = []
    # Enumerate values, then recover the two omitted positions from each value's complement.
    for value in range(full + 1):
        missing = full ^ value
        if missing.bit_count() == 2:
            j = (missing & -missing).bit_length() - 1
            k = missing.bit_length() - 1
            assert j < k <= m and value == (1 << width) - (1 << j) - (1 << k) - 1
            triples.append((j, k, value))
    triples.sort()
    values = [v for j, k, v in triples]
    rhs = width.bit_count() == 1 and m != 3
    ordinary = all(v in products for v in values)
    checks.append(triples == reference[m] and ordinary == (m == 0) and rhs == (m in (0, 1)))
    rows.append({'m': m, 'triples': triples, 'ordinary': ordinary, 'rhs': rhs, 'prime_values': [v for v in values if v >= 2 and v not in products]})

failures = [row['m'] for row in rows if row['ordinary'] != row['rhs']]
checks.append(failures == [1])
wrappers = []
for mask in range(4):
    low = [bool(mask & 1), bool(mask & 2)]
    failed = []
    for row in rows:
        accepted = all(low[v] if v < 2 else v in products for j, k, v in row['triples'])
        if accepted != row['rhs']:
            failed.append(row['m'])
    checks.append(failed == ([] if low[0] else [1]))
    wrappers.append({'c0': low[0], 'c1': low[1], 'failure_rows': failed})
result = {'summary': 'All boundary comparisons agree.' if all(checks) else 'Boundary discrepancy found.', 'rows': rows, 'ordinary_failure_rows': failures, 'wrappers': wrappers, 'all_match': all(checks)}
with open('result.json', 'w') as output:
    json.dump(result, output)
