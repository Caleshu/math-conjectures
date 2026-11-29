# MathResearchLab experiment a581d04b-6e3e-4239-8ecd-7de31ef79015
# Count separable graphs by exact cover with two fixed points
# sha256(code) = df9431fcf874c79b29915373a6410ce82fd490d42d56e741fefa104f65e38a7c
# parameters: {"primes": [17, 19, 23, 29, 31], "cumulative_seconds": [8, 17, 39, 74, 109]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from functools import lru_cache
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()

def run(p,deadline):
    inv = [0]+[pow(i,-1,p) for i in range(1,p)]
    A = {0,1,p-1}
    def forbidden(b):
        return {(i+b*j)%p for i in (-1,0,1) for j in (-1,0,1)}
    def valid(f,M):
        return all(len({(y-m*x)%p for x,y in enumerate(f)})==p for m in M)
    if p==29:
        assert valid([11*pow(x,15,p)%p for x in range(p)],forbidden(2))
    @lru_cache(None)
    def canonical(w):
        best = None
        for r in w:
            shifted = [(u-r)%p for u in w]
            for k in shifted:
                if k:
                    key = tuple(sorted(t*inv[k]%p for t in shifted))
                    if best is None or key<best[0]:
                        best = (key,r,k)
        return best
    fibers = {}
    for b in range(2,p-1):
        M = forbidden(b)
        for s in sorted(set(range(p))-M):
            w = tuple(sorted([0]+[inv[(m-s)%p] for m in M]))
            key,r,k = canonical(w)
            fibers.setdefault(key,[]).append((b,s,r,k))
    save = p==23
    rows = {b:{'affine':p*(p-len(forbidden(b))),'nonaffine_found':0,'incomplete_slopes':[]} for b in range(2,p-1)}
    if save:
        for row in rows.values():
            row['normalized_nonaffine_vectors'] = []
    keys = sorted(fibers,key=lambda key:(-len(key),-len(fibers[key]),key))
    def enumerate_key(K,limit):
        # Each point covers one line label in each direction class.
        P = p*p
        lines = [0]*(len(K)*p)
        cover = [0]*P
        for X in range(p):
            for Y in range(p):
                v = X*p+Y
                flag = 1<<v
                for i,m in enumerate(K):
                    L = i*p+(Y-m*X)%p
                    lines[L] |= flag
                    cover[v] |= 1<<L
        banned = [0]*P
        for v in range(P):
            X,Y = divmod(v,p)
            for i,m in enumerate(K):
                banned[v] |= lines[i*p+(Y-m*X)%p]
        chosen = [0,1]
        solutions = []
        count = nodes = 0
        def visit(live,uncovered,off_axis):
            nonlocal count,nodes
            nodes += 1
            if nodes%256==1 and time.monotonic()>=limit:
                raise TimeoutError
            if not uncovered:
                assert len(chosen)==p
                if off_axis:
                    count += 1
                    if save:
                        solutions.append(tuple(chosen))
                return
            todo = uncovered
            bestsize = p+1
            while todo:
                bit = todo & -todo
                opts = live & lines[bit.bit_length()-1]
                size = opts.bit_count()
                if size<bestsize:
                    if not size:
                        return
                    bestsize,branch = size,opts
                    if size==1:
                        break
                todo ^= bit
            while branch:
                bit = branch & -branch
                v = bit.bit_length()-1
                chosen.append(v)
                visit(live & ~banned[v],uncovered & ~cover[v],off_axis or v>=p)
                chosen.pop()
                branch ^= bit
        try:
            visit(((1<<P)-1) & ~(banned[0]|banned[1]),((1<<len(lines))-1) & ~(cover[0]|cover[1]),False)
            complete = True
        except TimeoutError:
            complete = False
        return count,solutions,complete,nodes
    stats = []
    for pos,key in enumerate(keys):
        now = time.monotonic()
        limit = now+max(0,deadline-now)/(len(keys)-pos)
        if limit>now:
            count,sols,complete,nodes = enumerate_key(key,limit)
        else:
            count,sols,complete,nodes = 0,[],False,0
        stats.append({'canonical_slopes':key,'fibers':len(fibers[key]),'nodes':nodes,'completed':complete,'nonaffine_leaves':count})
        for b,s,r,k in fibers[key]:
            row = rows[b]
            row['nonaffine_found'] += p*count
            if not complete:
                row['incomplete_slopes'].append(s)
            if save:
                for sol in sols:
                    f = [None]*p
                    for point in sol:
                        X,Y = divmod(point,p)
                        d = X*inv[k]%p
                        x = (Y+r*d)%p
                        assert f[x] is None
                        f[x] = (s*x+d)%p
                    assert f[0]==0 and f[1]==s and valid(f,forbidden(b)) and any(y!=s*x%p for x,y in enumerate(f))
                    row['normalized_nonaffine_vectors'].append(f)
    for row in rows.values():
        row['C_lower'] = row['affine']+row['nonaffine_found']
        row['C_exact'] = None if row['incomplete_slopes'] else row['C_lower']
    affine = sum(v['affine'] for v in rows.values())
    assert affine==p*(p-5)*(p-7)
    exact = all(v['C_exact'] is not None for v in rows.values())
    sep = 2*sum(v['C_lower'] for v in rows.values())-affine
    target = {17:2040,19:3192}.get(p)
    return {'by_beta':rows,'Sep_lower':sep,'Sep_exact':sep if exact else None,'agrees_with_proposed_total':(sep==target) if exact and target is not None else None,'searches':stats}

# Independent tiny instance: on five rows, three forbidden slopes leave exactly two possible affine slopes. Exhaust all permutations with g(0)=0 and check the line convention.
from itertools import permutations
small = [(0,)+v for v in permutations(range(1,5)) if all(len({(y-m*x)%5 for x,y in enumerate((0,)+v)})==5 for m in (-1,0,1))]
assert set(small)=={tuple(a*x%5 for x in range(5)) for a in (2,3)}
# Run the actual shared-fiber search on an independent small board as well.
sanity = run(11,start+2)
assert sanity['Sep_exact']==264 and all(row['nonaffine_found']==0 for row in sanity['by_beta'].values())
out = {'summary':'Labeled counts or certified lower bounds at cutoff. At 23 each listed vector represents exactly its 23 output translates, obtained by adding c modulo 23 for c=0,...,22.','sanity_Sep_11':sanity['Sep_exact'],'primes':{}}
for p,elapsed in zip(params['primes'],params['cumulative_seconds']):
    out['primes'][p] = run(p,start+elapsed)
with open('result.json','w') as f:
    json.dump(out,f)