# MathResearchLab experiment c3287115-076b-479c-a81c-fde36e186900
# Decide the scalar-invariant nonperiodic case at order 29
# sha256(code) = 0ecf8dc6acd03a971906e0971b0a9391df85f76f256fb5f852c1206c7a063222
# parameters: {"seconds": 90, "certificate_nodes_per_line": 30000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from collections import Counter
from itertools import combinations, permutations, product

params = json.load(open(os.environ["MRL_PARAMS"]))
start = time.monotonic()
p = 29
wall = min(98.0, float(params.get('seconds', 90)))
node_cap = int(params.get('certificate_nodes_per_line', 30000))

def ray(v, q):
    v = tuple(x % q for x in v)
    lead = next(x for x in v if x)
    inv = pow(lead, -1, q)
    return tuple(x * inv % q for x in v)

def dot(v, w):
    return sum(a*b for a, b in zip(v, w))

N = sorted({ray(v, p) for v in product((-1, 0, 1), repeat=3) if any(v)})
assert len(N) == 13

def pgpoints(q):
    return [(1, i, j) for i in range(q) for j in range(q)] + [(0, 1, i) for i in range(q)] + [(0, 0, 1)]

normals = {l for l in pgpoints(p) if all(dot(l, u) % p for u in N)}
remaining = normals.copy()
orbits = []
while remaining:
    l = min(remaining)
    orb = {ray(tuple(s[i]*l[perm[i]] for i in range(3)), p) for perm in permutations(range(3)) for s in product((-1, 1), repeat=3)}
    assert orb <= remaining
    remaining -= orb
    orbits.append((l, len(orb)))
assert sum(n for _, n in orbits) == len(normals)

def chart(l):
    k = next(i for i, a in enumerate(l) if a)
    i, j = [h for h in range(3) if h != k]
    def lift(x, y, level):
        v = [0, 0, 0]
        v[i], v[j] = x, y
        v[k] = (level-l[i]*x-l[j]*y)*pow(l[k], -1, p) % p
        return tuple(v)
    U = []
    for u in N:
        inv = pow(dot(l, u) % p, -1, p)
        U.append((u[i]*inv % p, u[j]*inv % p))
    return U, lift, [i, j]

def direction(a, b, q):
    x, y = (a[0]-b[0]) % q, (a[1]-b[1]) % q
    assert x or y
    return y*pow(x, -1, q) % q if x else q

def prepare(q, U):
    B = {direction(a, b, q) for a, b in combinations(U, 2)}
    V = {}
    for w in product(range(q), repeat=2):
        if w in U:
            continue
        ds = tuple(direction(w, u, q) for u in U)
        if B.isdisjoint(ds):
            assert len(set(ds)) == len(U)
            V[w] = ds
    return B, V

def prune(q, U, B, V):
    V = dict(V)
    rounds = []
    while V:
        used = set(j for ds in V.values() for j in ds)
        by_nucleus = [set(ds[i] for ds in V.values()) for i in range(len(U))]
        empty = {j: next(i for i, seen in enumerate(by_nucleus) if j not in seen) for j in sorted(used) if any(j not in seen for seen in by_nucleus)}
        if not empty:
            break
        keep = {w: ds for w, ds in V.items() if empty.keys().isdisjoint(ds)}
        rounds.append({'empty_direction_and_nucleus_index': sorted(empty.items()), 'deleted': len(V)-len(keep)})
        assert len(keep) < len(V)
        V = keep
    return V, rounds

class SearchLimit(Exception):
    pass

def decide(q, U, B, V, deadline, limit):
    # Option order is lexicographic affine coordinates, then increasing infinity direction.
    W = sorted(V)
    J = sorted(set(range(q+1))-B)
    stride = q+1
    def column_mask(ds):
        return sum(1 << (stride*i+j) for i, j in enumerate(ds))
    inc = [column_mask(V[w]) for w in W] + [column_mask([j]*len(U)) for j in J]
    available = (1 << len(inc))-1
    full = 0
    colrows = [0]*(len(U)*stride)
    for r, mask in enumerate(inc):
        full |= mask
        while mask:
            bit = mask & -mask
            colrows[bit.bit_length()-1] |= 1 << r
            mask ^= bit
    assert full.bit_count() == len(J)*len(U)
    conflict = []
    for mask in inc:
        bad = 0
        while mask:
            bit = mask & -mask
            bad |= colrows[bit.bit_length()-1]
            mask ^= bit
        conflict.append(bad)
    proof = []
    nodes = 0
    path = []
    def visit(todo, live):
        nonlocal nodes
        nodes += 1
        if nodes > limit or (nodes % 64 == 1 and time.monotonic() >= deadline):
            raise SearchLimit
        if not todo:
            return tuple(path)
        scan = todo
        least = len(inc)+1
        while scan:
            b = scan & -scan
            c = b.bit_length()-1
            opts = live & colrows[c]
            size = opts.bit_count()
            if size < least:
                least, best, choices = size, c, opts
                if size == 0:
                    break
            scan ^= b
        proof.append(best)
        while choices:
            b = choices & -choices
            choices ^= b
            r = b.bit_length()-1
            path.append(r)
            ans = visit(todo & ~inc[r], live & ~conflict[r])
            path.pop()
            if ans is not None:
                return ans
        return None
    closed = 0
    end = 0
    status = 'INFEASIBLE'
    solution = None
    for seed in range(len(W)):
        path = [seed]
        live = available & ~((1 << seed)-1) & ~conflict[seed]
        try:
            ans = visit(full & ~inc[seed], live)
        except SearchLimit:
            status = 'UNKNOWN'
            break
        if ans is not None:
            status = 'FEASIBLE'
            solution = ([W[r] for r in ans if r < len(W)], sorted(B | {J[r-len(W)] for r in ans if r >= len(W)}))
            break
        closed += 1
        end = len(proof)
    return {'status': status, 'visited_nodes': nodes, 'closed_initial_seeds': closed, 'preorder_columns_for_closed_seeds': proof[:end]}, solution

def audit(R):
    assert len(R) == len(set(R)) == p+1
    cells = {(0, 0, 0)} | {tuple(t*x % p for x in r) for r in R for t in range(1, p)}
    assert len(cells) == p*p
    cosets = []
    for u in N:
        k = next(i for i in range(3) if u[i])
        i, j = [h for h in range(3) if h != k]
        # u[k] is one in the canonical ray representative.
        labels = {((v[i]-v[k]*u[i]) % p, (v[j]-v[k]*u[j]) % p) for v in cells}
        cosets.append(len(labels))
    assert cosets == [p*p]*len(N)
    f = {(x, y): z for x, y, z in cells}
    assert len(f) == p*p
    stabilizer = [(0, 0, 0)]
    counts = Counter()
    for a, b in product(range(p), repeat=2):
        if a == b == 0:
            continue
        values = {(f[(x+a) % p, (y+b) % p]-z) % p for (x, y), z in f.items()}
        counts[len(values)] += 1
        if len(values) == 1:
            stabilizer.append((a, b, next(iter(values))))
    return {'cell_count': len(cells), 'coset_counts_in_nucleus_order': cosets, 'nonzero_input_displacements_by_number_of_differences': dict(sorted(counts.items())), 'translation_stabilizer': stabilizer}

# Positive exact-cover control with three collinear nuclei and a planted parallel line.
toy_u = [(0, 0), (1, 0), (2, 0)]
toy_b, toy_v = prepare(5, toy_u)
assert toy_b == {0}
planted = {w: ds for w, ds in toy_v.items() if w[1] == 1}
survive, _ = prune(5, toy_u, toy_b, planted)
toy_res, toy_sol = decide(5, toy_u, toy_b, survive, time.monotonic()+2, 1000)
assert toy_res['status'] == 'FEASIBLE' and set(toy_sol[0]) == set(planted) and toy_sol[1] == [0]
single = {min(planted): planted[min(planted)]}
assert not prune(5, toy_u, toy_b, single)[0]
negative, _ = decide(5, toy_u, toy_b, single, time.monotonic()+2, 1000)
assert negative['status'] == 'INFEASIBLE' and negative['closed_initial_seeds'] == 1

control_l = (1, 2, 4)
assert control_l in normals
control = audit([r for r in pgpoints(p) if dot(control_l, r) % p == 0])
assert len(control['translation_stabilizer']) == p*p
out = {'p': p, 'nuclei': N, 'admissible_lines': len(normals), 'representative_count': len(orbits), 'matches_requested_22': len(orbits) == 22, 'controls': {'planted_status': toy_res['status'], 'single_candidate_status': negative['status'], 'plane_coset_counts': control['coset_counts_in_nucleus_order'], 'plane_stabilizer_size': len(control['translation_stabilizer'])}, 'direction_encoding': 'j < 29 denotes (1,j), and 29 denotes (0,1), in the two free chart coordinates in the reported order.', 'certificate_replay': 'Rebuild V and apply each simultaneous pruning round. Each listed empty line has no current candidate. For exact cover, number affine options lexicographically on surviving (x,y), followed by infinity options in increasing direction outside B. Column 30*i+j is the line from nucleus i in direction j. For each closed initial seed in order starting at zero, select the seed and forbid all earlier affine options. Read one preorder column, require it to be uncovered, then recurse once per available incident option in increasing order, removing options sharing any covered column. Zero choices close the branch. A completed cover cannot be certified closed. Consume exactly the entire stream across the reported closed seeds.', 'instances': []}
for index, (l, orbit_size) in enumerate(orbits):
    U, lift, free = chart(l)
    B, V = prepare(p, U)
    survivors, rounds = prune(p, U, B, V)
    now = time.monotonic()
    deadline = now + max(0.0, start+wall-now)/(len(orbits)-index)
    decision, sol = decide(p, U, B, survivors, deadline, node_cap)
    rec = {'normal': l, 'orbit_size': orbit_size, 'free_coordinate_indices': free, 'affine_nuclei': U, 'B_forced_at_infinity': sorted(B), 'B_size': len(B), 'complement_size': p+1-len(B), 'V_initial_size': len(V), 'pruning_rounds': rounds, 'V_final_size': len(survivors), 'decision': decision}
    if sol is not None:
        finite, infinite = sol
        rays = [ray(lift(x, y, 1), p) for x, y in finite]
        for j in infinite:
            x, y = (1, j) if j < p else (0, 1)
            rays.append(ray(lift(x, y, 0), p))
        rec['rays'] = sorted(rays)
        rec['audit'] = audit(rays)
        assert rec['audit']['translation_stabilizer'] == [(0, 0, 0)]
    out['instances'].append(rec)
statuses = Counter(r['decision']['status'] for r in out['instances'])
out['statuses'] = dict(statuses)
out['status'] = 'FEASIBLE' if statuses['FEASIBLE'] else ('UNKNOWN' if statuses['UNKNOWN'] else 'INFEASIBLE')
out['summary'] = {'FEASIBLE': 'At least one scalar-invariant placement passed both direct witness checks.', 'UNKNOWN': 'No witness found in the completed work. Some representative searches remain open.', 'INFEASIBLE': 'Every representative closed. No scalar-invariant full placement with trivial translation stabilizer exists at order 29.'}[out['status']]
out['seconds'] = time.monotonic()-start
with open('result.json', 'w') as fp:
    json.dump(out, fp, separators=(',', ':'))