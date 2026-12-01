# MathResearchLab experiment 9447af39-0bc1-4bc7-a5fd-8b1da3cb6563
# Independent periodic table from the thirteen board projections
# sha256(code) = c32c4a5e7a89720d8b5680b33aab7ddba23a42dcd4ede00d2923feaca5938177
# parameters: {"seconds": 104}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from collections import deque
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(108.0, float(params.get('seconds', 104)))
p = 29
F = range(p)
J = (-1, 0, 1)
H = {x*x % p for x in range(1, p)}
assert 1 in H and 2 not in H and len(H) == 14

def root_row(r, s):
    return tuple((r if x in H else s)*x % p for x in F)

def valid(g):
    return all(len({(g[x]-k*x) % p for x in F}) == p for k in J)

roots = {(r, s) for r in F for s in F if valid(root_row(r, s))}

def orbit(seed):
    seen = {seed}
    todo = deque([seed])
    while todo:
        r, s = todo.popleft()
        for q in ((s, r), ((-r) % p, (-s) % p), (pow(r, -1, p), pow(s, -1, p))):
            assert q in roots
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return sorted(seen)

orbits = []
remaining = set(roots)
while remaining:
    members = orbit(min(remaining))
    orbits.append(members)
    remaining.difference_update(members)

# X,Y index all base points in lexicographic order. Each row of Z below
# contains the 841 actual heights for one parameter pair.
field = np.arange(p, dtype=np.intp)
X = np.repeat(field, p)
Y = np.tile(field, p)
square_y = np.array([int(y) in H for y in Y])
second_parameter = field[:, None]
# Offset the image codes of different boards before counting fibers.
board_offsets = (p*p*field)[:, None]
base_x = {a: p*((X-a*Y) % p) for a in J}

def image_sizes(codes):
    counts = np.bincount((board_offsets+codes).ravel(), minlength=p**3)
    return np.count_nonzero(counts.reshape(p, p*p), axis=1)

def projections(Z):
    # Direction (0,0,1) has projection (X,Y) independent of Z.
    vertical = np.unique(p*X+Y).size
    sizes = [np.full(p, vertical)]
    for k in J:
        sizes.append(image_sizes(p*Y+(Z-k*X) % p))
    for a in J:
        for k in J:
            sizes.append(image_sizes(base_x[a]+(Z-k*Y) % p))
    return np.stack(sizes, axis=1)

# A plane and a plane containing the attack direction (0,1,1).
control = projections((2*X+second_parameter*Y) % p)
assert np.all(control[4] == p*p)
assert control[1].min() == p and control[1].max() == p*p

table = {}
tested = 0
partial = None
for r, s in sorted(roots):
    g = np.asarray(root_row(r, s), dtype=np.intp)
    accepted = []
    plane_count = 0
    for first in F:
        if time.monotonic() >= deadline:
            partial = {'root': [r, s], 'finished_first_parameters': first, 'accepted_so_far': accepted, 'planes_so_far': plane_count}
            break
        if r == s:
            Z = (r*X + np.where(square_y, first*Y, second_parameter*Y)) % p
        else:
            Z = (g[(X-first*Y) % p] + second_parameter*Y) % p
        sizes = projections(Z)
        tested += p
        for value in np.flatnonzero(np.all(sizes == p*p, axis=1)):
            second = int(value)
            z = Z[second]
            is_plane = np.array_equal(z, (r*X+int(z[1])*Y) % p)
            assert is_plane == (r == s and first == second)
            accepted.append([first, second])
            plane_count += int(is_plane)
    if partial is not None:
        break
    table[r, s] = {'root': [r, s], 'N': len(accepted), 'plane_count': plane_count, 'parameter_order': 'b,c' if r == s else 'm,b', 'parameters': accepted}

complete = len(table) == len(roots)
total = sum(row['N'] for row in table.values()) if complete else None
planes = sum(row['plane_count'] for row in table.values()) if complete else None
orbit_table = []
for members in orbits:
    counts = {table[q]['N'] for q in members if q in table}
    assert len(counts) <= 1
    orbit_table.append({'representative': members[0], 'members': members, 'N_per_member': next(iter(counts)) if all(q in table for q in members) else None})
result = {'summary': (f'Exhausted {len(roots)} valid ordered roots in {len(orbits)} orbits. Found {total} periodic graphs, including {planes} planes.' if complete else f'Partial periodic table. Finished {len(table)} of {len(roots)} valid ordered roots.'), 'status': 'EXHAUSTED' if complete else 'PARTIAL', 'ordered_root_count': len(roots), 'orbit_count': len(orbits), 'orbits': orbit_table, 'table': list(table.values()), 'candidates_tested': tested, 'total': total, 'plane_count': planes, 'predictions_match': {'roots_98': len(roots) == 98, 'orbits_21': len(orbits) == 21, 'periodic_744': (total == 744) if complete else None, 'planes_528': (planes == 528) if complete else None}, 'partial_root': partial, 'sanity': {'plane_projection_sizes': control[4].tolist(), 'attacking_plane_projection_sizes': control[1].tolist()}, 'elapsed_seconds': time.monotonic()-start}
with open('result.json', 'w') as out:
    json.dump(result, out, separators=(',', ':'))