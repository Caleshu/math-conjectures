# MathResearchLab experiment 8d421180-620f-44d8-867b-730dfd77a2ef
# Exact row search for a seventeenth-order board outside the 120 planes
# sha256(code) = 92e6d639cca4f8f15210e24b43d34081e8c00b1646d15bbf3b337aa06bd5844d
# parameters: {"seconds": 100}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64
import json
import os
import time
from functools import lru_cache
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
import numpy as np

p = 17
P = range(p)
mask = (1 << p) - 1
deadline = start + min(106, float(params.get('seconds', 100)))
out = {'p': p, 'complete': False, 'witnesses': {}, 'finished_roots': 0}
keys = {True: set(), False: set()}
proofs = []
row_nodes = 0
cover_nodes = 0
stage = 'sanity check'

class StopSearch(Exception):
    pass

def clock():
    if time.monotonic() >= deadline:
        raise StopSearch('wall-clock guard')

def audit(board):
    cells = [(x, y, board[x][y]) for x in P for y in P]
    sizes = []
    for v in product((-1, 0, 1), repeat=3):
        pivot = next((i for i in range(3) if v[i]), None)
        if pivot is None or v[pivot] != 1:
            continue
        i, j = [k for k in range(3) if k != pivot]
        lines = {((q[i] - v[i]*q[pivot]) % p, (q[j] - v[j]*q[pivot]) % p) for q in cells}
        sizes.append([list(v), len(lines)])
    assert len(sizes) == 13 and all(n == p*p for _, n in sizes)
    return sizes

def affine(a, b):
    return tuple(bytes((a*x + b*y) % p for y in P) for x in P)

slopes = [(a, b) for a in P for b in P if all((a*u+b*v-c) % p for u,v in ((1,0),(0,1),(1,1),(1,-1)) for c in (-1,0,1))]
assert len(slopes) == 120
control = affine(2, 4)
out['sanity_line_counts'] = audit(control)
out['origin_planes'] = len(slopes)

def rot(bits, step):
    return ((bits << step) & mask) | (bits >> (p-step))

def row_orbit(r):
    ans = set()
    for t in range(1, p):
        for e in (-1, 1):
            k = e*pow(t, -1, p)
            for s in P:
                ans.add(bytes((k*(r[(s+t*y) % p]-r[s])) % p for y in P))
    return ans

normalized = set()
roots = []

def make_catalogue():
    row = bytearray(p)
    for m in range(2, 9):
        def visit(y, used, plus, minus, plus2, minus2):
            global row_nodes
            row_nodes += 1
            if row_nodes % 8192 == 0:
                clock()
            if y == p:
                r = bytes(row)
                if r not in normalized:
                    orb = row_orbit(r)
                    normalized.update(orb)
                    if any(r[i] != i*r[1] % p for i in P):
                        roots.append(min(orb))
                return
            free = mask & ~(used | plus | minus | plus2 | minus2)
            if y == 1:
                free &= 1 << m
            while free:
                bit = free & -free
                free ^= bit
                row[y] = bit.bit_length()-1
                visit(y+1, used|bit, rot(plus|bit, 1), rot(minus|bit, 16), rot(plus2|bit, 2) if m > 2 else 0, rot(minus2|bit, 15) if m > 2 else 0)
        visit(1, 1, 2, 1 << 16, 4 if m > 2 else 0, (1 << 15) if m > 2 else 0)
    roots.sort()
    return sorted(normalized)

shift_value = [bytes((z-c) % p for z in range(256)) for c in P]

def canonical(board):
    # The leading row usually decides almost all 289 lex comparisons.
    first = None
    ties = []
    for x, r in enumerate(board):
        for y, c in enumerate(r):
            top = (r[y:] + r[:y]).translate(shift_value[c])
            if first is None or top < first:
                first = top
                ties = []
            if top == first:
                ties.append((x,y,c))
    def word(x,y,c):
        rows = board[x:] + board[:x]
        return b''.join(r[y:] + r[:y] for r in rows).translate(shift_value[c])
    return min(word(*q) for q in ties)

def period_or_none(board):
    # Negating each conjunction below is the explicit cylinder-blocking clause for b.
    for b in P:
        c = (board[1][b] - board[0][0]) % p
        if all((board[(x+1) % p][(y+b) % p] - board[x][y]) % p == c for x in P for y in P):
            return [1,b,c]
    return None

def record(board):
    period = period_or_none(board)
    cyl = period is not None
    name = 'cylinder' if cyl else 'non_cylinder'
    if name not in out['witnesses']:
        line_counts = audit(board)
        diffs = [(board[0][(y+1) % p] - board[0][y]) % p for y in P]
        assert len(set(diffs)) > 1
        # Independent stabilizer check using all normalized input translations.
        stab = [[i,j,board[i][j]] for i in P for j in P if all((board[(x+i) % p][(y+j) % p]-board[x][y]) % p == board[i][j] for x in P for y in P)]
        assert len(stab) == (p if cyl else 1)
        out['witnesses'][name] = {'cells': [[x,y,board[x][y]] for x in P for y in P], 'line_counts': line_counts, 'nonlinear_row_x': 0, 'cyclic_first_differences': diffs, 'translation_stabilizer': stab}
    for flip in (False, True):
        src = tuple(bytes(board[y][x] for y in P) for x in P) if flip else board
        for t in range(1,p):
            clock()
            for e in (-1,1):
                k = e*pow(t,-1,p)
                image = tuple(bytes(k*src[t*x % p][t*y % p] % p for y in P) for x in P)
                keys[cyl].add(canonical(image))
        if sum(map(len, keys.values())) > 30000:
            raise StopSearch('projection memory guard')

try:
    stage = 'row catalogue'
    cat = make_catalogue()
    assert all(bytes(b*y % p for y in P) in normalized for b in range(2,16))
    cat_index = {r:i for i,r in enumerate(cat)}
    raw = np.frombuffer(b''.join(cat), dtype=np.uint8).reshape(-1,1,p)
    rows = ((raw + np.arange(p,dtype=np.uint8)[None,:,None]) % p).reshape(-1,p)
    allrows = (1 << len(rows))-1
    eq = [[int.from_bytes(np.packbits(rows[:,y] == z, bitorder='little').tobytes(), 'little') for z in P] for y in P]
    out.update(normalized_row_count=len(cat), absolute_row_count=len(rows), nonlinear_root_count=len(roots))
    @lru_cache(None)
    def allowed(d, y, z):
        bad = 0
        for j in ((y-d) % p, y, (y+d) % p):
            bad |= eq[j][(z-d) % p] | eq[j][z] | eq[j][(z+d) % p]
        return allrows ^ bad
    def restrict(bits, r, delta):
        d = min(delta % p, (-delta) % p)
        for y,z in enumerate(r):
            bits &= allowed(d,y,z)
            if not bits:
                break
        return bits
    def row_id(r):
        return p*cat_index[r.translate(shift_value[r[0]])]+r[0]
    for x in range(1,p):
        assert restrict(1 << row_id(control[x]), control[0], x)
        assert not restrict(1 << row_id(control[0]), control[0], x)
    stage = 'exact cover'
    assigned = [None]*p
    def search(x, r, domains, proof):
        global cover_nodes
        cover_nodes += 1
        clock()
        if cover_nodes > 2000000:
            raise StopSearch('proof size guard')
        assigned[x] = r
        remaining = {}
        best = None
        least = len(rows)+1
        for j, bits in domains.items():
            if j == x:
                continue
            bits = restrict(bits, r, j-x)
            remaining[j] = bits
            n = bits.bit_count()
            if n < least:
                least, best = n, j
            if n == 0:
                proof.append(j)
                return
        if best is None:
            proof.append(0)
            record(tuple(assigned))
            return
        proof.append(best)
        bits = remaining[best]
        while bits:
            bit = bits & -bits
            bits ^= bit
            rid = bit.bit_length()-1
            search(best, rows[rid].tobytes(), remaining, proof)
    for root in roots:
        # Each plane blocker has a true literal on this fixed row.
        assert all(any(root[y] != b*y % p for y in P) for a,b in slopes)
        proof = bytearray()
        search(0,root,{j:allrows for j in range(1,p)},proof)
        proofs.append({'root':list(root),'preorder_b64':base64.b64encode(proof).decode('ascii')})
        out['finished_roots'] += 1
    out['complete'] = True
except StopSearch as exc:
    out['stop_reason'] = str(exc)

complete = out['complete']
w = out['witnesses']
out['plane_excluded_status'] = 'FEASIBLE' if w else ('INFEASIBLE' if complete else 'UNKNOWN')
out['non_cylinder_status'] = 'FEASIBLE' if 'non_cylinder' in w else ('INFEASIBLE' if complete else 'UNKNOWN')
out['count_status'] = 'OPTIMAL' if complete else 'UNKNOWN'
kc, kn = len(keys[True]), len(keys[False])
out['distinct_projected_keys_found'] = {'non_affine_cylinder':kc,'non_cylinder':kn}
out['K'] = kc+kn if complete else None
out['F3_17'] = p*len(slopes)+p*p*kc+p**3*kn if complete else None
out['certificate'] = {'row_id_convention':'Sort all zero-intercept valid rows lexicographically as unsigned residue sequences. Row ID 17*i+c adds c modulo 17 to row i. Each root is the lex minimum of its stated row orbit.', 'finished_root_trees':proofs}
out.update(stage=stage, row_nodes=row_nodes, cover_nodes=cover_nodes, seconds=time.monotonic()-start)
out['summary'] = ('Exhausted every nonlinear root orbit.' if complete else 'Partial search. Only emitted witnesses, completed root trees and lower counts are certified.')
with open('result.json','w') as fp:
    json.dump(out,fp,separators=(',',':'))