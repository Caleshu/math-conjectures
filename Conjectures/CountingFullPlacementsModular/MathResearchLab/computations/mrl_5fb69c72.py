# MathResearchLab experiment 5fb69c72-0b78-488c-b516-15ef1e1b9957
# Enumerate normalized full graphs by exact compatibility between rows
# sha256(code) = d9d8b3aac93733c28452a133d7c56901ff81373ce3f5571c9e70fe79c11fd4d9
# parameters: {"primes": [11, 13], "seconds": 100}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import time
from functools import lru_cache

params = json.load(open(os.environ['MRL_PARAMS']))
deadline = time.monotonic() + params['seconds']


def check_time():
    if time.monotonic() >= deadline:
        raise TimeoutError


def generate_rows(p):
    # Generate all translates directly. Each used bit has an absolute residue index.
    rows = []
    prefix = [0] * p
    full = (1 << p) - 1
    plus = [[1 << ((z+y) % p) for z in range(p)] for y in range(p)]
    minus = [[1 << ((z-y) % p) for z in range(p)] for y in range(p)]

    def visit(y, values, sums, diffs):
        if y == p:
            rows.append(tuple(prefix))
            return
        if y <= 3:
            check_time()
        choices = full ^ values
        while choices:
            bit = choices & -choices
            choices ^= bit
            z = bit.bit_length() - 1
            s, d = plus[y][z], minus[y][z]
            if s & sums or d & diffs:
                continue
            prefix[y] = z
            visit(y+1, values | bit, sums | s, diffs | d)

    visit(0, 0, 0, 0)
    return rows


directions = [v for v in itertools.product((-1, 0, 1), repeat=3) if next((u for u in v if u), 0) == 1]
assert len(directions) == 13


def line_check(graph, p):
    # Subtract the pivot coordinate times v. The two remaining coordinates label the line.
    for v in directions:
        pivot = next(i for i in range(3) if v[i])
        i, j = [k for k in range(3) if k != pivot]
        seen = set()
        for x, row in enumerate(graph):
            for y, z in enumerate(row):
                cell = (x, y, z)
                t = cell[pivot]
                line = ((cell[i]-t*v[i]) % p, (cell[j]-t*v[j]) % p)
                if line in seen:
                    return False
                seen.add(line)
        assert len(seen) == p*p
    return True


def enumerate_graphs(p):
    record = {'search_status': 'PARTIAL_DEADLINE', 'stage': 'row_generation', 'normalized_found': 0,
              'non_affine_found': 0, 'first_normalized_non_affine': None, 'first_rows_exhausted': 0}
    affine = set()
    compatibility = None
    try:
        rows = generate_rows(p)
        record['row_count'] = len(rows)
        record['stage'] = 'row_search'
        full = (1 << len(rows)) - 1
        # buckets[y][z] has a bit for each row taking value z at y.
        buckets = [[0] * p for _ in range(p)]
        for idx, row in enumerate(rows):
            bit = 1 << idx
            for y, z in enumerate(row):
                buckets[y][z] |= bit
        near = {d: [[col[z] | col[(z-d) % p] | col[(z+d) % p] for z in range(p)] for col in buckets]
                for d in range(1, p)}

        @lru_cache(maxsize=32768)
        def compatibility(idx, d):
            # With x increment d, an attack has y and z increments independently in {0,d,-d}.
            old = rows[idx]
            possible = full
            for y, masks in enumerate(near[d]):
                forbidden = masks[old[y]] | masks[old[(y-d) % p]] | masks[old[(y+d) % p]]
                possible &= ~forbidden
                if not possible:
                    break
            return possible

        model = [tuple((2*x + 4*y) % p for y in range(p)) for x in range(p)]
        assert line_check(model, p)
        broken = list(model)
        broken[1] = broken[0]
        assert not line_check(broken, p)
        ids = [rows.index(row) for row in model]
        for x, idx in enumerate(ids):
            for k in range(x+1, p):
                assert compatibility(idx, k-x) & (1 << ids[k])
                assert not compatibility(idx, k-x) & (1 << idx)

        chosen = []

        def visit(domains):
            check_time()
            if not domains:
                graph = [rows[idx] for idx in chosen]
                assert graph[0][0] == 0 and line_check(graph, p)
                a, b = graph[1][0], graph[0][1]
                if all(z == (a*x+b*y) % p for x, row in enumerate(graph) for y, z in enumerate(row)):
                    assert (a, b) not in affine
                    affine.add((a, b))
                else:
                    record['non_affine_found'] += 1
                    if record['first_normalized_non_affine'] is None:
                        record['first_normalized_non_affine'] = graph
                record['normalized_found'] += 1
                return
            choices = domains[0]
            while choices:
                check_time()
                bit = choices & -choices
                choices ^= bit
                idx = bit.bit_length() - 1
                remaining = []
                for d, domain in enumerate(domains[1:], start=1):
                    allowed = domain & compatibility(idx, d)
                    if not allowed:
                        break
                    remaining.append(allowed)
                else:
                    chosen.append(idx)
                    visit(remaining)
                    chosen.pop()
                if len(domains) == p:
                    record['first_rows_exhausted'] += 1

        record['first_rows_to_search'] = buckets[0][0].bit_count()
        visit([buckets[0][0]] + [full] * (p-1))
        record['search_status'] = 'COMPLETE'
        record['stage'] = 'finished'
    except TimeoutError:
        pass
    finally:
        if compatibility is not None:
            compatibility.cache_clear()
    record['affine_pairs_found'] = sorted(affine)
    record['placements_found_with_translates'] = p * record['normalized_found']
    record['affine_total_predicted'] = p * (p-5) * (p-7)
    record['equals_affine_total'] = (record['placements_found_with_translates'] == record['affine_total_predicted']) if record['search_status'] == 'COMPLETE' else None
    return record


small = generate_rows(5)
assert set(small) == {tuple((a*y+b) % 5 for y in range(5)) for a in (2, 3) for b in range(5)}
results = {str(p): enumerate_graphs(p) for p in params['primes']}
with open('result.json', 'w') as out:
    json.dump({'summary': 'Every completed search exhausts all normalized graphs. Each leaf passed independent projection checks in all 13 directions. Counts from any partial search are lower bounds.', 'sanity': 'All 10 rows at p=5 recovered. At each searched prime the compatibility masks accept the graph with slopes (2,4), and the line check rejects a duplicated row.', 'boards': results}, out)
