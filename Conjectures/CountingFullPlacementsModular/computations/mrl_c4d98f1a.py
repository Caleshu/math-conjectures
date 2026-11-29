# MathResearchLab experiment c4d98f1a-6dce-4c59-bdf6-7c674dfab62c
# Exact slope comparisons using projective equivalence and anchored pairs
# sha256(code) = 1afba4389a99a2b9c835d56cb7cfc8079d0f03ea6ea266727f6463f9d99a2dd2
# parameters: {"seconds": 90, "three": [[0, 1, 2], [0, 1, 3], [0, 1, 5], [-1, 0, 1]], "four": [[-1, 0, 1, 2], [0, 1, 3, 7], [0, 1, 4, 10]]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import math
import time
from collections import Counter
from fractions import Fraction
from itertools import permutations

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
stop = start + min(95.0, float(params.get('seconds', 90)))

# Use coordinates (x,-h(x)). Forbidden directions then have slopes in M,
# together with the vertical direction. Every p-point avoiding set is a graph.
def projective_key(p, slopes):
    points = [(1, m) for m in sorted({a % p for a in slopes})] + [(0, 1)]
    def det(u, v):
        return (u[0]*v[1] - u[1]*v[0]) % p
    if len(points) < 3:
        return (p, tuple(range(len(points))))
    images = []
    for a, b, c in permutations(points, 3):
        # Map a,b,c to infinity,0,1. Encode infinity as p.
        image = []
        for x in points:
            den = det(x, a)*det(c, b) % p
            num = det(x, b)*det(c, a) % p
            image.append(p if den == 0 else num*pow(den, -1, p) % p)
        images.append(tuple(sorted(image)))
    return (p, min(images))

# Partition non-affine graphs by the first realized slope s outside M.
# Translations and simultaneous nonzero scalings act transitively on ordered
# ambient pairs of slope s. If a graph has D ordered pairs of that slope,
# its contribution is recovered by weighting anchored hits by p^2(p-1)/D.
def enumerate_graphs(p, slopes, state):
    forbidden = {a % p for a in slopes}
    allowed = sorted(set(range(p)) - forbidden)
    full = (1 << p) - 1
    mid = pow(2, -1, p) if p > 2 else None
    for index in reversed(range(len(allowed))):
        s = allowed[index]
        excluded = forbidden.union(allowed[:index])
        conflicts = []
        for dx in range(p):
            base = sum(1 << a for a in {(dx*m) % p for m in excluded})
            conflicts.append([((base << z) | (base >> (p-z))) & full for z in range(p)])
        rows = []
        center = s*mid % p if mid is not None else None
        for x in range(2, p):
            mask = full & ~(conflicts[x][0] | conflicts[x-1][s])
            if x == mid:
                # Reflection in the midpoint of the two anchors preserves the instance.
                mask &= sum(1 << ((center+j) % p) for j in range((p+1)//2))
            rows.append((x, mask))
        freq = [0]*p
        freq[0] = 2
        def visit(pending, ordered_pairs, weight):
            state['nodes'] += 1
            if state['nodes'] % 1024 == 0:
                yield None
            if not pending:
                if ordered_pairs != p*(p-1):
                    state['hist'][ordered_pairs] += weight
                return
            pivot = min(range(len(pending)), key=lambda i: pending[i][1].bit_count())
            x, mask = pending[pivot]
            rest = pending[:pivot] + pending[pivot+1:]
            while mask:
                bit = mask & -mask
                mask ^= bit
                z = bit.bit_length()-1
                child = []
                for y, choices in rest:
                    remaining = choices & ~conflicts[(y-x) % p][z]
                    if not remaining:
                        break
                    child.append((y, remaining))
                else:
                    intercept = (z-s*x) % p
                    increment = 2*freq[intercept]
                    freq[intercept] += 1
                    factor = 2 if x == mid and z != center else 1
                    yield from visit(child, ordered_pairs+increment, weight*factor)
                    freq[intercept] -= 1
        yield from visit(rows, 2, 1)
        state['finished_slopes'].append(s)
        yield None
    state['done'] = True

def new_state():
    return {'nodes': 0, 'hist': Counter(), 'finished_slopes': [], 'done': False}

def recovered(p, slopes, state):
    affine = p*(p-len({m % p for m in slopes}))
    return affine + sum((Fraction(w*p*p*(p-1), d) for d, w in state['hist'].items()), Fraction(0))

# Independent sanity check with non-affine graphs, using just one constraint.
test = new_state()
for _ in enumerate_graphs(7, [0], test):
    pass
assert test['done'] and recovered(7, [0], test) == math.factorial(7)
assert projective_key(11, [0, 1, 2]) == projective_key(11, [-1, 0, 1])

# Inputs provided in the prompt for the toroidal (three consecutive slopes) case.
toroidal = {2: 0, 3: 0, 5: 10, 7: 28, 11: 88, 13: 4524, 17: 140692, 19: 820496, 23: 128850048}
known = {projective_key(p, [-1, 0, 1]): n for p, n in toroidal.items()}
requests = [(p, tuple(m)) for p in toroidal for m in params['three']]
requests += [(p, tuple(m)) for p in (23, 29, 31) for m in params['four']]
jobs = {}
keys = {}
for p, m in requests:
    key = projective_key(p, m)
    keys[p, m] = key
    if key not in known and key not in jobs:
        state = new_state()
        jobs[key] = (m, state, enumerate_graphs(p, m, state))

active = sorted(jobs, key=lambda key: (key[0], key[1]))
while active and time.monotonic() < stop:
    for key in active.copy():
        if time.monotonic() >= stop:
            break
        gen = jobs[key][2]
        until = min(stop, time.monotonic()+0.35)
        try:
            while time.monotonic() < until:
                next(gen)
        except StopIteration:
            active.remove(key)

out = []
for p, m in requests:
    key = keys[p, m]
    r = len(set(a % p for a in m))
    affine = p*(p-r)
    row = {'p': p, 'M': list(m), 'effective_r': r, 'projective_key': list(key[1]), 'affine': affine}
    if key in known:
        n = known[key]
        row['status'] = 'supplied toroidal count transferred by projective equivalence'
    else:
        rep, state, _ = jobs[key]
        value = recovered(p, rep, state)
        row.update(representative=list(rep), nodes=state['nodes'], finished_first_realized_slopes=state['finished_slopes'])
        if state['done']:
            assert value.denominator == 1
            n = int(value)
            row['status'] = 'exhaustive'
        else:
            n = None
            row.update(status='partial exhaustive traversal', N_lower=math.ceil(value), nonaffine_lower=math.ceil(value)-affine)
    row['N'] = n
    row['nonaffine'] = None if n is None else n-affine
    if n is not None:
        assert n >= affine and n % p == 0
    if r == len(m):
        scale = Fraction(p**((r-1)*p), p**math.comb(r, 2)*math.factorial(p)**r)
        prediction = math.exp(-math.comb(r, 2)/2)
        row['prediction'] = prediction
        if n is not None:
            ratio = n*scale
            row.update(R_exact=str(ratio), R=float(ratio), R_minus_prediction=float(ratio)-prediction)
        else:
            row['R_lower'] = float(row['N_lower']*scale)
    else:
        row['comparison'] = 'slopes coalesce modulo p; nominal r comparison inapplicable'
    out.append(row)

with open('result.json', 'w') as f:
    json.dump({'summary': 'Counts are labeled. Identical projective keys describe a single comparison. Partial rows give rigorous lower bounds only.', 'solver': 'direct enumeration, no external solver', 'sanity': 'single slope at p=7 agrees with 7!', 'rows': out}, f)
