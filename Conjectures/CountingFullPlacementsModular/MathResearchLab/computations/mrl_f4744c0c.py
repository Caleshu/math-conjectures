# MathResearchLab experiment f4744c0c-f7b0-41f8-9b11-5f57d21ae1e7
# Exact two-row join with eight free partner heights
# sha256(code) = fe89ff0d5a47c3c07df81e26482d57a6ae88676f6da38c590378fa67a222b2f7
# parameters: {"roots": [3, 4, 5, 8, 9, 12], "seconds": 100}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from itertools import product
from hashlib import sha256

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(105.0, float(params.get('seconds', 100)))
p = 29
F = range(p)
K = (0, 1, -1)
H = {x*x % p for x in range(1, p)}
inv = [0] + [pow(x, -1, p) for x in range(1, p)]
assert 2 not in H and len(H) == 14
roots = params.get('roots', [3, 4, 5, 8, 9, 12])
assert len(roots) == len(set(roots)) and set(roots) <= {3, 4, 5, 8, 9, 12}


def indices(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


def interpolation():
    # Each equation has columns B[0:29], A[0:29], r, and right side zero.
    equations = []
    for j in range(3):
        equations.append([pow(t, j, p) for t in F] + [0]*30)
    for a, c, j in product(K, (1, 2), range(3)):
        row = [0]*59
        row[-1] = c if j == 0 else 0
        for y in range(1, p):
            t = (a + c*inv[y]) % p
            col = t + (p if y in H else 0)
            row[col] = pow(y, j+1, p)
        equations.append(row)
    pivots = []
    for col in F:
        i = len(pivots)
        k = next((k for k in range(i, len(equations)) if equations[k][col]), None)
        if k is None:
            continue
        equations[i], equations[k] = equations[k], equations[i]
        pivot = [(v*inv[equations[i][col]]) % p for v in equations[i]]
        equations[i] = pivot
        for k, row in enumerate(equations):
            if k != i and row[col]:
                s = row[col]
                equations[k] = [(v-s*u) % p for v, u in zip(row, pivot)]
        pivots.append(col)
    free = [t for t in F if t not in pivots]
    assert len(pivots) == 21 and len(free) == 8
    return pivots, free, equations


pivots, free, equations = interpolation()
free_coeffs = [[row[t] for t in free] for row in equations]


def constants(r, A):
    return [(-row[-1]*r - sum(v*w for v, w in zip(row[p:2*p], A))) % p for row in equations]


def fill_partner(const, heights):
    B = [0]*p
    for t, w in zip(free, heights):
        B[t] = w
    for t, c, coeff in zip(pivots, const, free_coeffs):
        B[t] = (c - sum(v*w for v, w in zip(coeff, heights))) % p
    return B


def direct(r, A, B):
    board = [(x, 0, r*x % p) for x in F]
    for y in range(1, p):
        row = A if y in H else B
        board.extend(((t*y) % p, y, (y*row[t]) % p) for t in F)
    coverage = {'vertical': len({(x, y) for x, y, z in board})}
    for k in K:
        coverage[str((1, 0, k))] = len({(y, (z-k*x) % p) for x, y, z in board})
    for a, k in product(K, repeat=2):
        coverage[str((a, 1, k))] = len({((x-a*y) % p, (z-k*y) % p) for x, y, z in board})
    return coverage


def rank_certificate(r, A, B):
    reps = [(1, 0, r)] + [(t, 1, A[t]) for t in F] + [(2*t % p, 2, 2*B[t] % p) for t in F]
    basis = {}
    independent = []
    for x, y, z in reps:
        original = [v % p for v in (x*x, x*y, y*y, x*z, y*z, z*z)]
        row = original[:]
        for col in sorted(basis):
            s = row[col]
            if s:
                row = [(v-s*u) % p for v, u in zip(row, basis[col])]
        col = next((i for i, v in enumerate(row) if v), None)
        if col is not None:
            basis[col] = [v*inv[row[col]] % p for v in row]
            independent.append({'point': [x, y, z], 'quadratic_row': original})
            if len(basis) == 6:
                break
    return independent


class Cutoff(Exception):
    pass


def run_root(r, stop):
    dirs = list(product(K, repeat=2))
    options = []
    lookup = {}
    primary = [0]*(4*p)
    buckets = [[0]*60 for _ in dirs]
    primary_ids = []
    orbit_keys = []
    for t, w in product(F, repeat=2):
        if any((w-k-r*(t-a)) % p == 0 for a, k in dirs):
            continue
        i = len(options)
        bit = 1 << i
        lookup[t, w] = i
        options.append((t, w))
        ids = [t] + [h*p + (w-k*t) % p for h, k in enumerate(K, 1)]
        primary_ids.append(ids)
        for col in ids:
            primary[col] |= bit
        keys = []
        for h, (a, k) in enumerate(dirs):
            x, z = (t-a) % p, (w-k) % p
            key = 2*(z*inv[x] % p) + int(x not in H) if x else 58 + int(z not in H)
            keys.append(key)
            buckets[h][key] |= bit
        orbit_keys.append(keys)
    all_live = (1 << len(options))-1
    need_all = (1 << (4*p))-1
    clear = []
    cross = []
    used = []
    for ids, keys in zip(primary_ids, orbit_keys):
        bad = 0
        for col in ids:
            bad |= primary[col]
        other = 0
        for bucket, key in zip(buckets, keys):
            bad |= bucket[key]
            other |= bucket[key ^ 1]
        clear.append(~bad)
        cross.append(~other)
        used.append(sum(1 << col for col in ids))

    def row_fits(row, live):
        for t, w in enumerate(row):
            i = lookup.get((t, w))
            if i is None or not (live >> i) & 1:
                return False
            live &= clear[i]
        return True

    # Pass a plane independently through every stage, including the masks for B.
    b = next(b for b in F if all((r*a+b-k) % p for a, k in dirs))
    plane = [(r*t+b) % p for t in F]
    partner_live = all_live
    for t, w in enumerate(plane):
        partner_live &= cross[lookup[t, w]]
    assert row_fits(plane, all_live) and row_fits(plane, partner_live)
    assert fill_partner(constants(r, plane), [plane[t] for t in free]) == plane
    assert set(direct(r, plane, plane).values()) == {p*p}
    assert len(rank_certificate(r, plane, plane)) == 3

    counts = dict(first_nodes=0, surviving_first_rows=0, completed_joins=0, eight_height_tuples=0, full_pairs=0, deviating_full_pairs=0, rank6_pairs=0)
    digest = sha256()
    shards = []
    witness = None
    assignment = [0]*p
    path = []

    def check_time():
        if time.monotonic() >= stop:
            raise Cutoff

    def join():
        nonlocal witness
        A = assignment
        counts['surviving_first_rows'] += 1
        digest.update(bytes(A))
        live = all_live
        for i in path:
            live &= cross[i]
        if all(live & primary[t] for t in F):
            domains = [[options[i][1] for i in indices(live & primary[t])] for t in free]
            const = constants(r, A)
            for heights in product(*domains):
                counts['eight_height_tuples'] += 1
                if counts['eight_height_tuples'] % 128 == 0:
                    check_time()
                B = fill_partner(const, heights)
                if not row_fits(B, live):
                    continue
                coverage = direct(r, A, B)
                assert len(coverage) == 13 and set(coverage.values()) == {p*p}
                cert = rank_certificate(r, A, B)
                deviation = next(([t, j] for j, row in ((1, A), (2, B)) for t in range(1, p) if (row[t]-r*t-row[0]) % p), None)
                counts['full_pairs'] += 1
                counts['deviating_full_pairs'] += int(deviation is not None)
                if len(cert) == 6:
                    assert deviation is not None
                    counts['rank6_pairs'] += 1
                    if witness is None:
                        t, j = deviation
                        witness = {'r': r, 'A': A[:], 'B': B, 'f_x_2': [2*B[x*inv[2] % p] % p for x in F], 'deviation_xy': [t*j % p, j], 'coverage': coverage, 'independent_rows': cert}
        counts['completed_joins'] += 1

    def dfs(live, need):
        counts['first_nodes'] += 1
        if counts['first_nodes'] % 256 == 0:
            check_time()
        if not need:
            join()
            return
        best_size = p+1
        choices = 0
        for col in indices(need):
            mask = live & primary[col]
            size = mask.bit_count()
            if size == 0:
                return
            if size < best_size:
                best_size, choices = size, mask
                if size == 1:
                    break
        for i in indices(choices):
            t, w = options[i]
            assignment[t] = w
            path.append(i)
            dfs(live & clear[i], need ^ used[i])
            path.pop()

    legal = [options[i][1] for i in indices(primary[0])]
    requested = params.get('first_heights', legal)
    selected = [w for w in legal if w in requested]
    interrupted = False
    for w in selected:
        initial = counts.copy()
        try:
            check_time()
            i = lookup[0, w]
            assignment[0] = w
            path[:] = [i]
            dfs(all_live & clear[i], need_all ^ used[i])
        except Cutoff:
            interrupted = True
        shard = {'A0': w, 'status': 'PARTIAL' if interrupted else 'EXHAUSTED', 'counts': {k: v-initial[k] for k, v in counts.items()}}
        if interrupted:
            shard['active_path'] = [list(options[i]) for i in path]
        shards.append(shard)
        if interrupted:
            break
    whole = not interrupted and selected == legal
    if not interrupted:
        assert counts['completed_joins'] == counts['surviving_first_rows']
    return {'r': r, 'status': 'EXHAUSTED' if whole else 'PARTIAL', 'counts': counts, 'legal_A0': legal, 'shards': shards, 'first_row_stream_sha256': digest.hexdigest(), 'witness': witness, 'sanity_plane_intercept': b}


results = []
for i, r in enumerate(roots):
    now = time.monotonic()
    stop = now + max(0, deadline-now)/(len(roots)-i)
    results.append(run_root(r, stop))
closed = [item['r'] for item in results if item['status'] == 'EXHAUSTED' and item['counts']['rank6_pairs'] == 0]
positive = [item['r'] for item in results if item['witness'] is not None]
output = {'summary': f'Exhausted roots with zero rank-6 pairs: {closed}. Roots with a directly verified witness: {positive}. Partial counts cover only visited branches.', 'free_partner_indices': free, 'pivot_indices': pivots, 'roots': results, 'elapsed_seconds': time.monotonic()-start}
with open('result.json', 'w') as out:
    json.dump(output, out, separators=(',', ':'))