# MathResearchLab experiment 8b60477d-4c1c-411d-85e9-5c578bc3dfb7
# Exhaust every cell displacement and recover even-order witnesses
# sha256(code) = 233d3642464a25e96187c6ba1b0403206b625e52cc9d17ce12caad9369b6d300
# parameters: {"dimensions": [2, 3, 4], "orders": [3, 5, 7, 9, 15, 4, 6]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from collections import Counter, defaultdict
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
rows = []
for d in params['dimensions']:
    directions = [v for v in product((-1, 0, 1), repeat=d) if next((a for a in v if a), 0) == 1]
    assert len(directions) == (3**d - 1) // 2
    for n in params['orders']:
        origin = (0,) * d
        lines_at = defaultdict(list)
        for v in directions:
            points = {tuple(j * a % n for a in v) for j in range(1, n)}
            assert origin not in points and len(points) == n - 1
            for delta in points:
                lines_at[delta].append(v)
        histogram = Counter(len(vectors) for vectors in lines_at.values())
        histogram[0] = n**d - 1 - len(lines_at)
        assert sum(histogram.values()) == n**d - 1
        assert sum(t * freq for t, freq in histogram.items()) == (n - 1) * len(directions)
        maximum = max(t for t, freq in histogram.items() if freq)
        row = {'d': d, 'n': n, 'max_shared_lines': maximum, 'displacement_histogram': dict(sorted(histogram.items()))}
        if n % 2:
            assert maximum == 1, (d, n, next((z, vs) for z, vs in lines_at.items() if len(vs) > 1))
            if n == 3:
                assert histogram[0] == 0  # Every residue is 0, 1 or -1.
        else:
            delta = (n // 2, n // 2) + (0,) * (d - 2)
            pos = (1, 1) + (0,) * (d - 2)
            neg = (1, -1) + (0,) * (d - 2)
            assert pos in lines_at[delta] and neg in lines_at[delta]
            row['witness'] = {'cells': [origin, delta], 'directions': [pos, neg], 'steps': [n // 2, n // 2]}
        rows.append(row)

with open('result.json', 'w') as out:
    json.dump({'summary': f'Exhausted nonzero displacements for {len(rows)} boards, checking line sizes and total incidences.', 'boards': rows}, out)
