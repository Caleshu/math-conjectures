# MathResearchLab experiment e9427f24-8e19-406a-bcb5-4d69b6a839d3
# Witness-preserving local search from the order-13 restriction
# sha256(code) = a1095f38a5a8fb325ff3e3f63ecf0c255f9a2a192e67821ddedfbb3ec46130c9
# parameters: {"seconds": 55, "seed": 20261130, "restart_after": 180}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import random
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
rng = random.Random(int(params.get('seed',20261130)))
start = time.monotonic()
end = start + min(float(params.get('seconds',55)),105)
n = 12
points = list(itertools.product(range(n),repeat=3))
index = {p:i for i,p in enumerate(points)}
size = len(points)
all_points = (1 << size)-1

def indices(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b

def validate(mask):
    pts = [points[i] for i in indices(mask)]
    assert len(pts) == len({p[:2] for p in pts})
    for p,q in itertools.combinations(pts,2):
        assert len({abs(a-b) for a,b in zip(p,q) if a != b}) >= 2
    return pts

neighbors = [0]*size
for v in itertools.product((-1,0,1),repeat=3):
    if next((a for a in v if a),0) != 1:
        continue
    d = v.index(1)
    lines = {}
    for i,p in enumerate(points):
        key = tuple(p[j]-p[d]*v[j] for j in range(3) if j != d)
        lines.setdefault(key,[]).append(i)
    for ids in lines.values():
        line = sum(1 << i for i in ids)
        for i in ids:
            neighbors[i] |= line ^ (1 << i)
# Independent geometric check of the conflict graph, including boundary rays.
for i,p in enumerate(points):
    for j in range(i):
        q = points[j]
        dx,dy,dz = (abs(p[a]-q[a]) for a in range(3))
        k = max(dx,dy,dz)
        real = dx in (0,k) and dy in (0,k) and dz in (0,k)
        assert ((neighbors[i] >> j) & 1) == real
        assert ((neighbors[j] >> i) & 1) == real

seeds = []
for c in range(13):
    mask = 0
    for x,y in itertools.product(range(n),repeat=2):
        z = (2*x+4*y+c)%13
        if z < n:
            mask |= 1 << index[x,y,z]
    validate(mask)
    assert mask.bit_count() == 133-int((2*12+4*12+c)%13 == 12)
    seeds.append(mask)
best = max(seeds,key=int.bit_count)
assert best.bit_count() == 133
steps = restarts = 0
history = [{'k': 133, 'step': 0}]

def save():
    witness = validate(best)
    k = len(witness)
    result = {'summary': f'Verified {k} queens in the ordinary order-12 cube. Search upper bound from vertical lines is 144.', 'status': 'OPTIMAL' if k == 144 else 'FEASIBLE', 'author_support': 'proved_here', 'justification': 'All witness points are distinct board points. Every pair has at least two distinct positive absolute coordinate differences. This certifies the reported lower bound.', 'lower_bound': k, 'upper_bound': 144, 'warm_start_sizes_by_c': [s.bit_count() for s in seeds], 'coordinates_zero_based': witness, 'improvements': history, 'iterations': steps, 'restarts': restarts, 'random_seed': int(params.get('seed',20261130)), 'elapsed_seconds': time.monotonic()-start}
    Path('result.json').write_text(json.dumps(result))

save()
current = best
stale = 0
tabu = [0]*size
while time.monotonic() < end and best.bit_count() < 144:
    steps += 1
    stale += 1
    if stale >= int(params.get('restart_after',180)):
        restarts += 1
        stale = 0
        current = best if rng.randrange(4) else rng.choice(seeds)
        for i in rng.sample(list(indices(current)),rng.randrange(3,11)):
            current ^= 1 << i
        tabu = [0]*size
    # Insert a point that ejects as few queens as possible. A short tabu tenure
    # prevents the immediately ejected queen from reversing a plateau move.
    minimum = size+1
    choices = []
    for i in indices(all_points ^ current):
        k = (current & neighbors[i]).bit_count()
        if tabu[i] > steps and current.bit_count()+1-k <= best.bit_count():
            continue
        if k < minimum:
            minimum = k
            choices = [i]
        elif k == minimum:
            choices.append(i)
    if not choices:
        stale = int(params.get('restart_after',180))
        continue
    i = rng.choice(choices)
    lost = current & neighbors[i]
    for j in indices(lost):
        tabu[j] = steps+rng.randrange(4,16)
    current = (current ^ lost) | (1 << i)
    if current.bit_count() > best.bit_count():
        validate(current)
        best = current
        history.append({'k': best.bit_count(), 'step': steps})
        stale = 0
        save()
save()