# MathResearchLab experiment ff567ba0-0ebd-41d8-82c4-930d06b0ceed
# Cell-level exact cover at order 23 with all plane blockers and an independent proof replayer
# sha256(code) = 5a1620fe1b19bbeef1d456fa2ac985083a83d1d36dc8de9abdc8ba01dee2930b
# parameters: {"seconds": 85, "new_nodes_per_shard": 4000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import time

params = json.load(open(os.environ['MRL_PARAMS']))
started = time.monotonic()
p = 23
B = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20]
coords = list(itertools.product(range(p), repeat=3))
N = len(coords)

def index(t):
    x, y, z = t
    return (x*p + y)*p + z

directions = [v for v in itertools.product((-1, 0, 1), repeat=3) if next((s for s in v if s), 0) == 1]
lines = []
incident = [[] for _ in coords]
masks = []
for v in directions:
    k = v.index(1)
    for base in coords:
        if base[k] != 0:
            continue
        line = sorted(index(tuple((base[j] + t*v[j]) % p for j in range(3))) for t in range(p))
        lid = len(lines)
        for i in line:
            incident[i].append(lid)
        lines.append(line)
        masks.append(sum(1 << i for i in line))
assert len(lines) == 13*529 and all(len(s) == 13 for s in incident)
kill = []
for s in incident:
    bits = 0
    for lid in s:
        bits |= masks[lid]
    assert bits.bit_count() == 1 + 13*22
    kill.append(bits)
all_cells = (1 << N) - 1
slopes = [(a, b) for a in range(p) for b in range(p) if all((a*u+b*v-w) % p for u, v, w in directions)]
slope_set = set(slopes)
assert len(slopes)*p == 6624

def plane(a, b, c):
    return [index((x, y, (a*x+b*y+c) % p)) for x in range(p) for y in range(p)]

# Canonical CNF generator. Signed DIMACS literals use cell ID + 1.
# Each yielded tuple is one clause. There are no auxiliary variables.
def cnf(units):
    for line in lines:
        yield tuple(i+1 for i in line)
        for i, j in itertools.combinations(line, 2):
            yield (-i-1, -j-1)
    for a, b in slopes:
        for c in range(p):
            yield tuple(-i-1 for i in plane(a, b, c))
    for i in units:
        yield (i+1,)

def plane_key(cells):
    f = {(coords[i][0], coords[i][1]): coords[i][2] for i in cells}
    c = f[0, 0]
    a, b = (f[1, 0]-c) % p, (f[0, 1]-c) % p
    if (a, b) in slope_set and all((a*x+b*y+c-z) % p == 0 for (x,y), z in f.items()):
        return [a, b, c]
    return None

# A proof node [lid, children] branches on a positive line clause.
# Child order is increasing cell ID after dropping cells already false by
# a binary clause. [-1,a,b,c] cites a falsified plane blocker.
# An empty eligible line is a contradiction with zero children.
# None or a missing suffix of children denotes an open frontier.
class ReplayDeadline(Exception):
    pass

def replay(tree, units, deadline):
    used = set()
    chosen = set(units)
    for i in units:
        assert used.isdisjoint(incident[i])
        used.update(incident[i])
    verified = set()
    def visit(node):
        if time.monotonic() >= deadline:
            raise ReplayDeadline
        if node is None:
            return False
        lid = node[0]
        if lid == -1:
            _, a, b, c = node
            assert (a,b) in slope_set and 0 <= c < p
            assert all(i in chosen for i in plane(a,b,c))
        else:
            assert len(node) == 2 and 0 <= lid < len(lines) and lid not in used
            children = node[1]
            options = [i for i in lines[lid] if used.isdisjoint(incident[i])]
            assert len(children) <= len(options)
            closed = len(children) == len(options)
            for j, child in enumerate(children):
                i = options[j]
                chosen.add(i)
                used.update(incident[i])
                child_closed = visit(child)
                chosen.remove(i)
                used.difference_update(incident[i])
                if not child_closed:
                    assert j == len(children)-1
                    closed = False
            if not closed:
                return False
        verified.add(id(node))
        return True
    return visit(tree), verified

# Test both proof rules on an admissible plane with one queen removed.
# The missing queen is the only eligible cell on its x-direction line.
control = plane(2,4,0)
assert plane_key(control) == [2,4,0]
assert len({j for i in control for j in incident[i]}) == 13*529
x_line = next(j for j in incident[control[0]] if all(coords[i][1:] == (0,0) for i in lines[j]))
control_proof = [x_line, [[-1,2,4,0]]]
assert replay(control_proof, control[1:], float('inf'))[0]
assert not replay([x_line, []], control[1:], float('inf'))[0]

class Witness(Exception):
    pass

def search(units, tree, verified, deadline, node_limit):
    chosen = list(units)
    used = {j for i in units for j in incident[i]}
    alive = all_cells
    for i in units:
        alive &= ~kill[i]
    new_nodes = 0
    def visit(node, available):
        nonlocal new_nodes
        if node is not None and id(node) in verified:
            return node, True
        if time.monotonic() >= deadline or new_nodes >= node_limit:
            return node, False
        if node is None:
            new_nodes += 1
            if len(chosen) == 529:
                key = plane_key(chosen)
                if key is None:
                    raise Witness(tuple(chosen))
                return [-1, *key], True
            best = p+1
            pivot = None
            for j, mask in enumerate(masks):
                if j in used:
                    continue
                size = (available & mask).bit_count()
                if size < best:
                    best, pivot = size, j
                    if size <= 1:
                        break
            assert pivot is not None
            node = [pivot, []]
        pivot, children = node
        bits = available & masks[pivot]
        j = 0
        while bits:
            bit = bits & -bits
            bits ^= bit
            i = bit.bit_length()-1
            old = children[j] if j < len(children) else None
            chosen.append(i)
            used.update(incident[i])
            child, closed = visit(old, available & ~kill[i])
            used.difference_update(incident[i])
            chosen.pop()
            if child is not None and j == len(children):
                children.append(child)
            if not closed:
                return node, False
            j += 1
        return node, True
    return visit(tree, alive)

def check_witness(ids, units):
    cells = sorted(coords[i] for i in ids)
    S = set(cells)
    assert len(S) == len(cells) == 529 and set(units) <= set(ids)
    # Use quotient coordinates, independently of the line incidence table.
    for v in directions:
        k = v.index(1)
        keys = {tuple((q[j]-q[k]*v[j]) % p for j in range(3) if j != k) for q in cells}
        assert len(keys) == 529
    assert plane_key(ids) is None
    periods = []
    for h in coords:
        if all(tuple((q[j]+h[j]) % p for j in range(3)) in S for q in cells):
            periods.append(h)
    return {'cells': cells, 'translation_stabilizer': periods, 'aperiodic': len(periods) == 1, 'exactly_once_lines': 13*529}

specified = params.get('units_by_b')
if specified is not None:
    assert set(specified) == {str(b) for b in B}
mode = 'supplied three units' if specified is not None else 'independent two-unit normalization'
prior = params.get('continuation_trees', {})
rows = {}
search_end = started + min(91.0, float(params.get('seconds', 85)))
replay_end = started + 106.0
node_limit = min(10000, int(params.get('new_nodes_per_shard', 4000)))
for pos, b in enumerate(B):
    raw = specified[str(b)] if specified is not None else [[0,0,0],[1,0,b]]
    assert len(raw) == (3 if specified is not None else 2)
    assert all(len(q) == 3 and all(type(v) is int and 0 <= v < p for v in q) for q in raw)
    units = [index(q) for q in raw]
    assert len(set(units)) == len(units)
    row = {'units': raw, 'status': 'UNKNOWN', 'cnf_variables': N, 'cnf_clauses': len(lines)*(1+p*(p-1)//2)+6624+len(units)}
    rows[str(b)] = row
    # Direct two-unit contradiction, if the supplied coordinates require it.
    clash = next(((i,j) for i,j in itertools.combinations(units,2) if not set(incident[i]).isdisjoint(incident[j])), None)
    if clash is not None:
        i,j = clash
        lid = next(k for k in incident[i] if j in lines[k])
        assert i in lines[lid] and j in lines[lid] and i in units and j in units
        row.update(status='INFEASIBLE', replay='passed', proof={'binary_conflict_line':lid,'positive_cell_ids':[i,j]})
        continue
    now = time.monotonic()
    deadline = now + max(0.0, search_end-now)/(len(B)-pos)
    tree = prior.get(str(b))
    try:
        _, verified = replay(tree, units, replay_end)
        tree, closed = search(units, tree, verified, deadline, node_limit)
        replay_closed, _ = replay(tree, units, replay_end)
        assert replay_closed == closed
        if closed:
            row.update(status='INFEASIBLE', proof=tree, replay='passed')
        else:
            row.update(continuation_tree=tree, replay='open frontier')
    except Witness as e:
        row.update(status='FEASIBLE', **check_witness(e.args[0], units))
    except ReplayDeadline:
        row.update(continuation_tree=tree, replay='deadline')

closed_all = all(r['status'] == 'INFEASIBLE' for r in rows.values())
witnessed = any(r.get('aperiodic', False) for r in rows.values())
if witnessed:
    summary = 'A checked 529-cell witness has trivial translation stabilizer.'
elif closed_all and specified is None:
    summary = 'All default shards replayed as infeasible. The normalization proves F_3(23)=6624 and m_23=0.'
elif closed_all:
    summary = 'All supplied three-unit instances replayed as infeasible. Global exclusion requires coverage by these particular triples.'
else:
    summary = 'The output gives the individual shard dispositions. The global aperiodic existence question remains open.'
with open('result.json','w') as f:
    json.dump({'summary':summary,'scope':'d=3, p=23, labelled subsets','mode':mode,'plane_blockers':6624,'sanity':'one-hole plane proof accepted and omitted child rejected','shards':rows}, f, separators=(',',':'))