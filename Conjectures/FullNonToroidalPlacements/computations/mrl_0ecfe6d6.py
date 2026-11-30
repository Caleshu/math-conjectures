# MathResearchLab experiment 0ecfe6d6-9306-4bad-acb2-6865adac2826
# Successor graph, exact prefix counts, and full placements by first-row orbit
# sha256(code) = 985096e7bd7fbb1354134dfc1a98cfebdc1c712ac401257eba958d6fe9853063
# parameters: {"seconds": 106, "jobs": [{"n": 5, "seconds": 1}, {"n": 12, "seconds": 73}, {"n": 7, "seconds": 1}, {"n": 8, "seconds": 2}, {"n": 9, "seconds": 3}, {"n": 10, "seconds": 5}, {"n": 11, "seconds": 20}]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from collections import Counter
from functools import lru_cache
from itertools import combinations
params = json.load(open(os.environ['MRL_PARAMS']))
clock = time.monotonic
end = clock() + min(108.0, float(params.get('seconds', 108)))
out = {'summary': 'Finite row-orbit enumeration. Totals cover only the listed completed roots unless complete is true.', 'runs': []}
def save():
    with open('result.json', 'w') as f: json.dump(out, f)
class Expired(Exception): pass
def check(t):
    if clock() >= t: raise Expired

def legal(points):
    return len(set(points)) == len(points) and all(len({abs(a-b) for a,b in zip(u,v) if a != b}) > 1 for u,v in combinations(points,2))
def witness(h):
    return [(x,y,z) for x,row in enumerate(h) for y,z in enumerate(row)]
def orbit(p):
    n = len(p)
    inv = [0]*n
    for j,z in enumerate(p): inv[z] = j
    return {tuple(n-1-z if flip else z for z in r) for q in (p,tuple(inv)) for r in (q,q[::-1]) for flip in (False,True)}

def run(n, limit, start, take, record, sanity=False):
    full = (1<<n)-1
    rows = []
    def queens(p, used, left, right, hit, anti):
        y = len(p)
        if y == n:
            if hit and anti: rows.append(p)
            return
        free = full & ~(used|left|right)
        while free:
            b = free & -free
            free -= b
            queens(p+(b.bit_length()-1,), used|b, (left|b)<<1, (right|b)>>1, hit or b == 1<<y, anti or b == 1<<(n-1-y))
    queens((),0,0,0,False,False)
    m = len(rows)
    byrow = {p:i for i,p in enumerate(rows)}
    reps = []
    seen = set()
    for i,p in enumerate(rows):
        if i in seen: continue
        ids = {byrow[q] for q in orbit(p)}
        seen.update(ids)
        reps.append((i,len(ids)))
    record.update(n=n, vertices=m, representatives=len(reps), orbit_sizes=dict(Counter(w for _,w in reps)))
    if n == 12: assert m == 9440 and len(reps) == 1180 and all(w == 8 for _,w in reps)
    # Bit j denotes row permutation j. Index each possible queen cell once.
    cells = [[bytearray((m+7)//8) for z in range(n)] for y in range(n)]
    for i,p in enumerate(rows):
        for y,z in enumerate(p): cells[y][z][i//8] |= 1<<(i%8)
    cells = [[int.from_bytes(v,'little') for v in line] for line in cells]
    universe = (1<<m)-1
    forbidden = {}
    for s in range(1,n):
        table = []
        for y in range(n):
            line = []
            for z in range(n):
                bad = 0
                for j in (y,y-s,y+s):
                    for k in (z,z-s,z+s):
                        if 0 <= j < n and 0 <= k < n: bad |= cells[j][k]
                line.append(bad)
            table.append(line)
        forbidden[s] = table
    @lru_cache(maxsize=4096)
    def allowed(i,s):
        bad = 0
        for y,z in enumerate(rows[i]): bad |= forbidden[s][y][z]
        return universe ^ bad
    adjacent = [allowed(i,1) for i in range(m)]
    degrees = Counter(a.bit_count() for a in adjacent)
    twice = sum(k*v for k,v in degrees.items())
    assert twice%2 == 0 and all((a>>i)&1 == 0 for i,a in enumerate(adjacent))
    record.update(edges=twice//2, degree_distribution=dict(sorted(degrees.items())), degree_zero=degrees[0], degree_at_most_one=degrees[0]+degrees[1])
    if sanity:
        assert n == 5 and m > 0
        for i,p in enumerate(rows):
            for j,q in enumerate(rows):
                for s in range(1,n):
                    direct = all(abs(q[b]-p[a]) not in (0,s) for a in range(n) for b in range(n) if abs(b-a) in (0,s))
                    assert direct == bool((allowed(i,s)>>j)&1)
    counts = [0]*n
    central = affine = 0
    roots = []
    record.update(completed_roots=roots, root_start=start, complete=False)
    for rid in range(start,min(len(reps),start+take)):
        t0 = clock()
        if t0 >= limit: break
        root,weight = reps[rid]
        nodes = [0]*n
        viable = [0]*n
        special = [0,0]
        def visit(path, domains):
            k = len(path)
            nodes[k-1] += 1
            if nodes[k-1] % 128 == 1: check(limit)
            if k == n:
                h = [rows[i] for i in path]
                sym = all(h[x][y]+h[n-1-x][n-1-y] == n-1 for x in range(n) for y in range(n))
                special[0] += sym
                if n == 11:
                    c = h[0][0]
                    a,b = h[1][0]-c,h[0][1]-c
                    special[1] += all((a*x+b*y+c)%n == h[x][y] for x in range(n) for y in range(n))
                key = 'central_witness' if sym else 'noncentral_witness'
                if key not in record:
                    assert legal(witness(h))
                    record[key] = h
                viable[k-1] += 1
                return
            future = []
            for s,old in enumerate(domains,1):
                new = old & (adjacent[path[-1]] if s == 1 else allowed(path[-1],s))
                if not new: break
                future.append(new)
            if len(future) == n-k: viable[k-1] += 1
            if not future: return
            cand = future[0]
            while cand:
                bit = cand & -cand
                cand -= bit
                visit(path+(bit.bit_length()-1,),future[1:])
        try: visit((root,),[universe]*(n-1))
        except Expired:
            record['interrupted_root'] = {'id':rid,'nodes_so_far':nodes,'seconds':clock()-t0}
            break
        roots.append({'id':rid,'row':rows[root],'weight':weight,'A':nodes,'all_future_domains_nonempty':viable,'central':special[0],'affine':special[1] if n == 11 else None,'seconds':clock()-t0})
        for k,v in enumerate(nodes): counts[k] += weight*v
        central += weight*special[0]
        affine += weight*special[1]
    record.update(complete=start == 0 and len(roots) == len(reps), next_root=start+len(roots), weighted_A=counts, F=sum(r['A'][-1] for r in roots), labeled_full=counts[-1], labeled_central=central, labeled_noncentral=counts[-1]-central)
    if n == 11: record.update(labeled_affine=affine, labeled_nonaffine=counts[-1]-affine)
    allowed.cache_clear()

save()
p13 = [[(2*x+4*y)%13 for y in range(13)] for x in range(13)]
assert legal(witness(p13))
out['verified_order_13_witness'] = p13
for job in params['jobs']:
    if clock() >= end: break
    r = {}
    out['runs'].append(r)
    t = clock()
    run(job['n'],min(end,t+job['seconds']),job.get('start',0),job.get('take',1000000),r,job['n']==5)
    r['elapsed'] = clock()-t
    save()
