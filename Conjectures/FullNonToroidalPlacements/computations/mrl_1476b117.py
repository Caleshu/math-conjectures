# MathResearchLab experiment 1476b117-e16b-496e-b4b5-4cfd7fe460e9
# Constrained row generation and direct-CNF LRAT certification
# sha256(code) = eae3d1a6bb685e547c94989a7e5a3489feb638a1fe6ed87d214d9f10ea01fa6c
# parameters: {"seconds": 110, "jobs": [["dfs", 5], ["dfs", 7], ["dfs", 8], ["dfs", 9], ["dfs", 10], ["dfs", 11], ["sat", 9], ["sat", 10], ["dfs", 14], ["dfs", 13]]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import hashlib
from bisect import bisect_left
from functools import lru_cache
from itertools import combinations, product
from time import monotonic

params = json.load(open(os.environ['MRL_PARAMS']))
start = monotonic()
end = start + min(112, params.get('seconds', 110))
out = {'summary': 'Implementation I. Only arrays marked complete are full enumerations.', 'orders': {}, 'sat': {}}

def check_time():
    if monotonic() >= end:
        raise TimeoutError

def sym(p):
    n = len(p)
    inv = bytearray(n)
    for y,z in enumerate(p):
        inv[z] = y
    ans = set()
    for a in (p, bytes(inv)):
        b = bytes(n-1-v for v in a)
        ans.update((a, a[::-1], b, b[::-1]))
    return ans

def verify(path):
    n = len(path)
    pts = [(x,y,z) for x,p in enumerate(path) for y,z in enumerate(p)]
    dirs = {v for v in product((-1,0,1), repeat=3) if next((t for t in v if t),0) == 1}
    assert len(dirs) == 13 and len(set(pts)) == n*n
    count = 0
    for a,b in combinations(pts,2):
        delta = tuple(j-i for i,j in zip(a,b))
        scale = next(t for t in delta if t)
        if all(t in (0,scale,-scale) for t in delta):
            assert tuple(t//scale for t in delta) not in dirs, (a,b)
        count += 1
    assert count == n*n*(n*n-1)//2
    return count

def enumerate_order(n, rec):
    full = (1<<n)-1
    rows = []
    work = bytearray(n)
    def initial(y, used, left, right, hit1, hit2):
        if y == 3:
            check_time()
        if y == n:
            if hit1 and hit2:
                p = bytes(work)
                rows.append(p)
                if 2*p[0] != n-1:
                    rows.append(bytes(n-1-z for z in p))
            return
        choices = full & ~(used|left|right)
        if y == 0:
            choices &= (1<<((n+1)//2))-1
        while choices:
            b = choices & -choices
            choices ^= b
            z = b.bit_length()-1
            work[y] = z
            initial(y+1, used|b, (left|b)<<1, (right|b)>>1, hit1 or y==z, hit2 or y+z==n-1)
    initial(0,0,0,0,False,False)
    rows.sort()
    reps, weights, seen = [], [], set()
    for p in rows:
        if p not in seen:
            orb = sym(p)
            seen.update(orb)
            reps.append(p)
            weights.append(len(orb))
    assert len(seen) == len(rows) == sum(weights)
    del seen
    A = [0]*(n+1)
    A[1] = len(rows)
    rec.update(R=len(rows), exact_prefix=[A[1]], orbit_count=len(reps))
    # A bit position is one search for an actual first slice. Intersection
    # performs the same row-domain test for many first slices at once.
    size = (len(reps)+7)//8
    packed = [[bytearray(size) for z in range(n)] for y in range(n)]
    for i,p in enumerate(reps):
        for y,z in enumerate(p):
            packed[y][z][i//8] |= 1<<(i%8)
    occ = [[int.from_bytes(b,'little') for b in row] for row in packed]
    del packed
    all_reps = (1<<len(reps))-1
    allow = []
    for y in range(n):
        line = []
        for z in range(n):
            forbidden = 0
            for u in range(max(0,y-1),min(n,y+2)):
                for v in range(max(0,z-1),min(n,z+2)):
                    forbidden |= occ[u][v]
            line.append(all_reps ^ forbidden)
        allow.append(line)
    edges = [[] for _ in reps]
    stack = [all_reps]+[0]*n
    previous = None
    j = 0
    ticks = 0
    while j < len(rows):
        ticks += 1
        if ticks%1024 == 0:
            check_time()
        q = rows[j]
        y = 0
        while previous is not None and y<n and previous[y]==q[y]:
            y += 1
        previous = q
        while y<n:
            stack[y+1] = stack[y] & allow[y][q[y]]
            if not stack[y+1]:
                j = bisect_left(rows, q[:y]+bytes([q[y]+1]), j+1)
                break
            y += 1
        else:
            members = stack[n]
            while members:
                b = members & -members
                members ^= b
                i = b.bit_length()-1
                edges[i].append(q)
                A[2] += weights[i]
            j += 1
    rec['exact_prefix'] = A[1:3]
    del allow, occ, rows
    @lru_cache(maxsize=8192)
    def domains(p,s):
        allowed = []
        for y in range(n):
            blocked = 0
            for u in (y-s,y,y+s):
                if 0<=u<n:
                    b = 1<<p[u]
                    blocked |= b | (b<<s) | (b>>s)
            allowed.append(full & ~blocked)
        return tuple(allowed)
    affine = 0
    verified = 0
    def extend(path, wt):
        nonlocal affine, verified, ticks
        ticks += 1
        if ticks%128 == 0:
            check_time()
        k = len(path)
        if k == n:
            pairs = verify(path)
            verified += 1
            g = path[0][0]
            a,b = (path[1][0]-g)%n,(path[0][1]-g)%n
            linear = all(z==(a*x+b*y+g)%n for x,p in enumerate(path) for y,z in enumerate(p))
            affine += wt*int(linear)
            if 'witness' not in rec or (not linear and 'non_affine_witness' not in rec):
                key = 'witness' if 'witness' not in rec else 'non_affine_witness'
                rec[key] = {'slices':[list(p) for p in path], 'pairs_verified':pairs, 'affine':linear}
            return
        available = [full]*n
        for s,p in enumerate(reversed(path),1):
            old = domains(p,s)
            for y in range(n):
                available[y] &= old[y]
                if not available[y]:
                    return
        q = bytearray(n)
        def fill(y,cols,up,down,h1,h2):
            if y==n:
                if h1 and h2:
                    A[k+1] += wt
                    extend(path+[bytes(q)],wt)
                return
            choices = available[y] & ~(cols|up|down)
            while choices:
                b = choices & -choices
                choices ^= b
                z = b.bit_length()-1
                q[y] = z
                fill(y+1,cols|b,(up|b)<<1,(down|b)>>1,h1 or z==y,h2 or y+z==n-1)
        fill(0,0,0,0,False,False)
    for i,p in enumerate(reps):
        if i%256==0:
            check_time()
        for q in edges[i]:
            extend([p,q],weights[i])
    domains.cache_clear()
    if n%2==0:
        assert all(v%8==0 for v in A)
    if n in (11,13):
        assert affine >= n
    rec.update(status='complete', A=A[1:], F=A[n], affine=affine, representatives_verified=verified)

def sat(n, rec):
    # Direct encoding: one ALO per (x,y) and one binary clause per attacking pair.
    V = n**3
    rows = [tuple(range(1+r*n,1+(r+1)*n)) for r in range(n*n)]
    base = list(rows)
    attack = [dict() for _ in range(V+1)]
    directions = [v for v in product((-1,0,1),repeat=3) if next((t for t in v if t),0)==1]
    for x,y,z in product(range(n), repeat=3):
        v = 1+(x*n+y)*n+z
        for dx,dy,dz in directions:
            i,j,k = x+dx,y+dy,z+dz
            while 0<=i<n and 0<=j<n and 0<=k<n:
                w = 1+(i*n+j)*n+k
                base.append((-v,-w))
                attack[v][w] = attack[w][v] = len(base)
                i,j,k = i+dx,j+dy,k+dz
    block = [sum(1<<(w-1) for w in table) for table in attack]
    ids = [((1<<n)-1)<<(r*n) for r in range(n*n)]
    cnf, proof = f'cube{n}.cnf', f'cube{n}.lrat'
    with open(cnf,'w') as f:
        f.write(f'p cnf {V} {len(base)}\n')
        for c in base:
            f.write(' '.join(map(str,c))+' 0\n')
    last = len(base)
    selected = []
    with open(proof,'w') as f:
        def derive(todo,free):
            nonlocal last
            if last%512==0:
                check_time()
            if not todo:
                raise ValueError('SAT witness '+str(selected))
            layer = todo[0]//n
            r = min((i for i in todo if i//n==layer),key=lambda i:(ids[i]&free).bit_count())
            rest = tuple(i for i in todo if i!=r)
            hints = []
            for v in rows[r]:
                if free & (1<<(v-1)):
                    selected.append(v)
                    hints.append(derive(rest,free & ~block[v]))
                    selected.pop()
                else:
                    hints.append(next(attack[v][w] for w in selected if w in attack[v]))
            hints.append(r+1)
            last += 1
            line = [last,*(-w for w in selected),0,*hints,0]
            f.write(' '.join(map(str,line))+'\n')
            return last
        derive(tuple(range(n*n)),(1<<V)-1)
    # Independent replay from disk. Check exact input against the pairwise
    # definition, then check each hint as unit propagation or final conflict.
    del base, attack, block
    db = [None]
    with open(cnf) as f:
        hdr = f.readline().split()
        assert hdr[:3]==['p','cnf',str(V)]
        for line in f:
            c = tuple(map(int,line.split()))
            assert c[-1]==0
            db.append(c[:-1])
    B = len(db)-1
    assert int(hdr[3])==B and db[1:n*n+1]==rows
    coords = list(product(range(n),repeat=3))
    actual = set(db[n*n+1:])
    assert len(actual)==B-n*n
    for i,a in enumerate(coords):
        if i%32==0:
            check_time()
        for j in range(i+1,V):
            dif = {abs(u-v) for u,v in zip(a,coords[j])} - {0}
            if len(dif)==1:
                actual.remove((-i-1,-j-1))
    assert not actual
    digest = hashlib.sha256()
    with open(proof,'rb') as f:
        for line in f:
            digest.update(line)
            t = list(map(int,line.split()))
            cid = t[0]
            if cid%512==0:
                check_time()
            assert cid==len(db) and t[-1]==0
            split = t.index(0,1)
            clause,hints = tuple(t[1:split]),t[split+1:-1]
            assert hints and all(0<abs(v)<=V for v in clause)
            true = {-v for v in clause}
            for index,h in enumerate(hints):
                assert 0<h<cid
                unit = 0
                for v in db[h]:
                    assert v not in true
                    if -v not in true:
                        assert unit==0
                        unit=v
                if index==len(hints)-1:
                    assert unit==0
                else:
                    assert unit!=0
                    true.add(unit)
            db.append(clause)
    assert len(db)>B+1 and db[-1]==()
    rec.update(status='INFEASIBLE', checker_output='VERIFIED EMPTY CLAUSE (positive-hint LRAT replay)', variables=V, input_clauses=B, proof_steps=len(db)-1-B, cnf=cnf, lrat=proof, lrat_sha256=digest.hexdigest())

control = [bytes((2*x+4*y)%11 for y in range(11)) for x in range(11)]
out['sanity_pairs_at_11'] = verify(control)
try:
    for job,n in params['jobs']:
        rec = {'status':'incomplete'}
        out['sat' if job=='sat' else 'orders'][str(n)] = rec
        then = monotonic()
        try:
            if job=='sat':
                sat(n,rec)
            else:
                enumerate_order(n,rec)
        finally:
            rec['seconds'] = round(monotonic()-then,3)
except TimeoutError:
    out['stopped'] = 'wall-clock guard; unfinished jobs have no decision'
with open('result.json','w') as f:
    json.dump(out,f)
