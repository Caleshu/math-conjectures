# MathResearchLab experiment 70ed9e49-60e3-4be2-b2a3-f3168a5866a5
# Eliminate the off-index assumptions symbolically
# sha256(code) = 0111ce569d8f4d12b60bb29842c3a87c38cfd0c7dfe491cb7b1b22815c076c1a
# parameters: {}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json, os
params = json.load(open(os.environ["MRL_PARAMS"]))

# A row records (m == 1, R(m)). All three rows are realizable:
# m = 3 is explicitly excluded, m = 0 has exponent 0, and m = 1 has exponent 1.
rows = [(False, False), (False, True), (True, True)]

def compatible_tables(require_reverse_at_one):
    tables = []
    for outputs in itertools.product([False, True], repeat=len(rows)):
        for (at_one, rhs), lhs in zip(rows, outputs, strict=True):
            if lhs and not rhs:
                break
            if not at_one and lhs != rhs:
                break
            if require_reverse_at_one and at_one and rhs and not lhs:
                break
        else:
            tables.append(list(outputs))
    return tables

without_instance = compatible_tables(False)
with_instance = compatible_tables(True)
# Independent controls: the identity interpretation satisfies the full
# equivalence. The everywhere-false interpretation fails already at m = 0.
identity = [rhs for _, rhs in rows]
assert identity in with_instance
assert [False, False, False] not in without_instance
assert with_instance == [t for t in without_instance if t[2]]

result = {
    'summary': 'Enumerated all eight Boolean assignments on the three realizable rows.',
    'row_fields': ['m_equals_one', 'R_m'],
    'rows': rows,
    'representative_indices': [3, 0, 1],
    'tables_without_reverse_at_one': without_instance,
    'tables_with_reverse_at_one': with_instance,
    'sanity_checks_passed': True
}
with open('result.json', 'w') as out:
    json.dump(result, out)
