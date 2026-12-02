# MathResearchLab experiment 8f7191aa-a63d-4788-8625-6792e6c48632
# Exact comparison with the recorded boundary rows
# sha256(code) = 6aae2aa0fabeac8ac3b236f315345b718fdb3838259c7b495fa627c25801f680
# parameters: {"last_row": 3}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ['MRL_PARAMS']))
if params['last_row'] != 3:
    raise ValueError('The supplied comparison data cover rows 0 through 3.')

# Transcribed reference data in lexicographic pair order.
reference_values = [[], [0], [4, 2, 1], [12, 10, 6, 9, 5, 3]]
reference_classes = [[], ['neither'], ['composite', 'prime', 'neither'], ['composite', 'composite', 'composite', 'composite', 'prime', 'prime']]
reference_rhs = [True, True, False, False]
reference_ordinary = [True, False, False, False]

# Classify by constructing the multiplication table up to the largest possible value.
limit = 2 ** (params['last_row'] + 1) - 1
products = {a * b for a in range(2, limit + 1) for b in range(2, limit // a + 1)}
def classify(value):
    if value < 2:
        return 'neither'
    return 'composite' if value in products else 'prime'

assert [classify(v) for v in (0, 1, 2, 4, 11, 15)] == ['neither', 'neither', 'prime', 'composite', 'prime', 'composite']
rows = []
differences = []
for m in range(params['last_row'] + 1):
    entries = []
    for j in range(m):
        for k in range(j + 1, m + 1):
            value = (2 ** (m + 1) - 2 ** j) - 2 ** k - 1
            entries.append({'pair': [j, k], 'value': value, 'class': classify(value)})
    assert len(entries) == m * (m + 1) // 2
    width = m + 1
    rhs = width.bit_count() == 1 and m != 3
    ordinary = all(e['class'] == 'composite' for e in entries)
    actual = ([e['value'] for e in entries], [e['class'] for e in entries], rhs, ordinary)
    expected = (reference_values[m], reference_classes[m], reference_rhs[m], reference_ordinary[m])
    if actual != expected:
        differences.append({'m': m, 'actual': actual, 'expected': expected})
    rows.append({'m': m, 'entries': entries, 'rhs': rhs, 'ordinary_all_composite': ordinary})

witnesses = []
for m, pair, value, kind in [(1, [0, 1], 0, 'neither'), (2, [0, 2], 2, 'prime'), (3, [1, 3], 5, 'prime')]:
    entry = {'pair': pair, 'value': value, 'class': kind}
    matches = entry in rows[m]['entries']
    witnesses.append({'m': m, **entry, 'matches': matches})
    if not matches:
        differences.append({'missing_witness': entry, 'm': m})

wrappers = []
for c0 in (False, True):
    for c1 in (False, True):
        verdict = {'neither': None, 'prime': False, 'composite': True}
        boundary = {0: c0, 1: c1}
        failures = []
        for row in rows:
            accepts_all = all(boundary.get(e['value'], verdict[e['class']]) for e in row['entries'])
            if accepts_all != row['rhs']:
                failures.append(row['m'])
        expected = [] if c0 else [1]
        wrappers.append({'c0': c0, 'c1': c1, 'failures': failures, 'expected': expected})
        if failures != expected:
            differences.append(wrappers[-1])
ordinary_failures = [r['m'] for r in rows if r['rhs'] != r['ordinary_all_composite']]
result = {'summary': 'All boundary comparisons agree.' if not differences else 'Boundary discrepancies found.', 'rows': rows, 'witnesses': witnesses, 'ordinary_failure_rows': ordinary_failures, 'wrappers': wrappers, 'differences': differences}
with open('result.json', 'w') as out:
    json.dump(result, out)
