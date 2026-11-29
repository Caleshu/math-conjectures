# MathResearchLab experiment 953ee122-27b1-4cea-a21a-23cb74a04ec1
# Rational joint-moment elimination and a nine-slice Gram certificate
# sha256(code) = 856eb857b87ca8b79a36e3e771ca7f2d822102bb15c7adac2a09c04f4aa9716f
# parameters: {"seconds": 90, "pool_cap": 6, "random_trials": 48, "row_width": 3, "row_cap": 32}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import random
import time
from fractions import Fraction
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(105.0, float(params.get('seconds', 90)))
p = 23
n = p**3
coords = np.indices((p,p,p), dtype=np.int32).reshape(3,-1).T.copy()

def ids(a):
    return (a[...,0]*p + a[...,1])*p + a[...,2]

def cell(x,j,z):
    return (x*p+j)*p+z

def rowpoint(a):
    return a//(p*p), a%p

# A line ID is its row number in lines, using lexicographic directions,
# first nonzero component +1, then lexicographic pivot-zero base point.
dirs = [v for v in itertools.product((-1,0,1), repeat=3) if next((a for a in v if a),0)==1]
line_blocks = []
steps = np.arange(p, dtype=np.int32)
for v in dirs:
    k = next(i for i in range(3) if v[i])
    bases = coords[coords[:,k]==0]
    points = (bases[:,None,:]+steps[None,:,None]*np.array(v))%p
    line_blocks.append(ids(points).astype(np.int16))
lines = np.concatenate(line_blocks)
assert lines.shape == (6877,23)
# Small first scan, followed by all remaining cells of every candidate line.
front = np.ascontiguousarray(lines[:,[0,4,8,12,16,20]])
shifts = [(j*np.array(v))%p for v in dirs for j in range(1,p)]
near = np.empty((n,len(shifts)), dtype=np.int16)
for k,delta in enumerate(shifts):
    near[:,k] = ids((coords+delta)%p)

def shadow(points):
    out = np.zeros(n, dtype=bool)
    out[near[list(points)].ravel()] = True
    return out

def empty_line(mask):
    cand = np.flatnonzero(mask[front].all(axis=1))
    if cand.size:
        hit = np.flatnonzero(mask[lines[cand]].all(axis=1))
        if hit.size:
            return int(cand[hit[0]])
    return None

def legal_row_pair(a,b):
    x,z = rowpoint(a)
    xx,zz = rowpoint(b)
    dx,dz = (xx-x)%p,(zz-z)%p
    return dx != 0 and dz not in (0,dx,(-dx)%p)

def accumulate(dst, src, factor):
    for k,v in src.items():
        z = dst.get(k,0)+factor*v
        if z:
            dst[k] = z
        else:
            dst.pop(k,None)

def sparse_contradiction(rows):
    # Column -1 denotes the shared pair moment w. Eliminate cell columns
    # first. The tape uses original line IDs and exact rational numbers.
    basis = {}
    for line_id, source in rows:
        r = dict(source)
        tape = {line_id: Fraction(1)}
        while r:
            q = max(r)
            if q == -1:
                return {k: v/r[-1] for k,v in tape.items() if v}
            if q not in basis:
                scale = Fraction(1,r[q])
                basis[q] = ({k:v*scale for k,v in r.items()}, {k:v*scale for k,v in tape.items()})
                break
            old, proof = basis[q]
            scale = -r[q]
            accumulate(r,old,scale)
            accumulate(tape,proof,scale)
    return None

def reduced_row(line_id,mask,forced):
    r = {-1:-1}
    for a in lines[line_id]:
        q = int(a)
        if q in forced:
            r[-1] += 1
        elif not mask[q]:
            r[q] = 1
    return {k:v for k,v in r.items() if v}

def replay_line(tape,mask,forced):
    total = {}
    for k,v in tape.items():
        accumulate(total,reduced_row(k,mask,forced),v)
    return total == {-1:1}

# Controls. The second one requires two rows sharing a cell column.
assert sparse_contradiction([(0,{-1:-1,7:1}),(1,{-1:-1,8:1})]) is None
assert sparse_contradiction([(3,{-1:-1,7:1}),(9,{7:1})]) == {3:Fraction(-1),9:Fraction(1)}
plane = (coords[:,2]-2*coords[:,0]-4*coords[:,1])%p==0
assert np.all(plane[lines].sum(axis=1)==1)
control = np.flatnonzero(plane)[:8]
assert not shadow(control)[control].any() and empty_line(shadow(control)) is None
mask_control = np.zeros(n,dtype=bool)
mask_control[lines[37]] = True
assert empty_line(mask_control)==37 and replay_line({37:Fraction(-1)}, mask_control, set())

class Budget(Exception):
    pass

roots = [(b,t) for b in (3,4) for t in range(p) if t not in {0,2,p-2,b-1,b,b+1,2*b} and (b,t) not in {(4,1),(4,7)}]
slopes = [s for s in range(p) if s not in {0,1,p-1,2,p-2,12,11}]
assert len(roots)==31 and len(slopes)==16
cases = [(b,t,s) for b,t in roots for s in slopes]
if 'cases' in params:
    wanted = {tuple(x) for x in params['cases']}
    assert wanted <= set(cases)
    cases = [x for x in cases if x in wanted]

# Width and row caps restrict the dual search only. All line IDs are eligible.
width = int(params.get('row_width',3))
row_cap = int(params.get('row_cap',32))
random_trials = int(params.get('random_trials',48))
pool_cap = max(1,int(params.get('pool_cap',6)))

def examine(b,t,s,stop):
    root = (cell(0,0,0),cell(1,0,b),cell(2,0,t))
    fixed = set(root)
    base_mask = shadow(root)
    assert not base_mask[list(root)].any()
    rng = random.Random((b*p+t)*p+s)
    blocked_edges = {}
    pools = {}
    complete = set()
    tests = 0
    chosen = []
    owners = []
    evidence = {'root':[b,t], 's':s, 'status':'UNKNOWN'}

    def tick():
        if time.monotonic()>=stop:
            raise Budget()

    def triple(j,x,z,k,cx,cz):
        a = cell(x,j,z)
        bb = cell((x+k)%p,j,(z+s*k)%p)
        c = cell(cx,j,cz)
        if base_mask[a] or base_mask[bb] or base_mask[c]:
            return None
        if (cz-z-s*(cx-x))%p==0 or not legal_row_pair(a,c) or not legal_row_pair(bb,c):
            return None
        return a,bb,c

    def all_triples(j):
        # Orient each unordered s-chord by k in 1,...,11. In slice zero
        # choose the first forced root point off it. The root is noncollinear.
        def candidates(x,z,k):
            if j==0:
                for c in root:
                    cx,cz = rowpoint(c)
                    if (cz-z-s*(cx-x))%p:
                        yield cx,cz
                        break
            else:
                yield from itertools.product(range(p),repeat=2)
        seen = set()
        for _ in range(random_trials):
            x,z,k = rng.randrange(p),rng.randrange(p),rng.randint(1,11)
            if j==0 and rng.randrange(2)==0:
                x,z = rowpoint(rng.choice(root))
            cx,cz = next(candidates(x,z,k)) if j==0 else (rng.randrange(p),rng.randrange(p))
            T = triple(j,x,z,k,cx,cz)
            if T is not None and T not in seen:
                seen.add(T)
                yield T
        for x,z,k in itertools.product(range(p),range(p),range(1,12)):
            tick()
            for cx,cz in candidates(x,z,k):
                T = triple(j,x,z,k,cx,cz)
                if T is not None and T not in seen:
                    yield T

    def pool(j):
        if j not in pools:
            part = list(itertools.islice(all_triples(j),pool_cap+1))
            if len(part)<=pool_cap:
                complete.add(j)
            pools[j] = part[:pool_cap]
        return pools[j]

    def pair_test(i,h):
        nonlocal tests
        tick()
        tests += 1
        # Explicit zero product for mutually attacking endpoints.
        a = np.asarray(i,dtype=np.intp)
        for q in h:
            if (near[a]==q).any():
                return ['incompatible',list(i),list(h)]
        forced = fixed.union(i,h)
        mask = shadow(forced)
        assert not mask[list(forced)].any()
        hit = empty_line(mask)
        if hit is not None:
            proof = {hit: Fraction(-1)}
        elif row_cap and width>=0:
            # An unforced surviving cell among the first six is already a
            # distinct column. This prefilter cannot drop a row of width <=width.
            unavailable = mask.copy()
            unavailable[list(forced)] = True
            cand = np.flatnonzero((~unavailable[front]).sum(axis=1)<=width)
            rows = []
            if cand.size:
                sizes = (~unavailable[lines[cand]]).sum(axis=1)
                small = np.flatnonzero(sizes<=width)
                for ix in small[np.argsort(sizes[small],kind='stable')]:
                    lid = int(cand[ix])
                    r = reduced_row(lid,mask,forced)
                    if r:
                        rows.append((lid,r))
                        if len(rows)>=row_cap:
                            break
            proof = sparse_contradiction(rows)
        else:
            proof = None
        if proof is None:
            return None
        assert replay_line(proof,mask,forced)
        return ['line_identity',list(i),list(h),[[k,str(v)] for k,v in sorted(proof.items())]]

    def get_groups():
        removed = [j for j in range(1,p) if (0,j) in blocked_edges]
        active = [j for j in range(p) if j not in removed]
        groups = []
        for j in active:
            for g in groups:
                if all(tuple(sorted((j,k))) in blocked_edges for k in g):
                    g.append(j)
                    break
            else:
                groups.append([j])
        return removed,groups

    try:
        # Try to falsify this dual ansatz cheaply before enumerating an edge.
        # All pairs in a reported ten-tuple have been checked, including the
        # pairs containing its slice-zero witness. No extension is inferred.
        for j in range(p):
            for T in pool(j):
                if all(pair_test(U,T) is None for U in chosen):
                    chosen.append(T)
                    owners.append(j)
                    break
            if len(chosen)==10 and owners[0]==0:
                evidence['pair_search_obstruction'] = [list(T) for T in chosen]
                break
        else:
            # A sampled empty domain or an exhausted sample of pairs is not
            # an exclusion. An edge proof requires both enumerations to finish.
            for j,k in itertools.combinations(range(p),2):
                tick()
                P,Q = pool(j),pool(k)
                if j not in complete or k not in complete:
                    continue
                proofs = []
                for i,h in itertools.product(P,Q):
                    proof = pair_test(i,h)
                    if proof is None:
                        break
                    proofs.append(proof)
                else:
                    blocked_edges[j,k] = proofs
                removed,groups = get_groups()
                if len(groups)<=9:
                    assert all((u,v) in blocked_edges for g in groups for u,v in itertools.combinations(g,2))
                    needed = {(0,v) for v in removed} | {(u,v) for g in groups for u,v in itertools.combinations(g,2)}
                    evidence.update(status='INFEASIBLE', certificate={
                        'removed_using_Z0_equals_one':removed,
                        'groups':groups,
                        'edge_proofs':[[u,v,blocked_edges[u,v]] for u,v in sorted(needed)],
                        'basis':['1']+['Z'+str(v) for v in range(p)],
                        'B':[[1]+[-int(v in g) for v in range(p)] for g in groups],
                        'D_diagonal':[str(Fraction(1,10-len(groups)))]*len(groups),
                        'identity':'-1 = sum_a D[a]*(1-sum_{j in group[a]} Z_j)^2 modulo replayed equations'
                    })
                    break
    except Budget:
        evidence['budget_stop'] = True
    evidence['joint_pairs_tested'] = tests
    evidence['largest_constructed_tuple'] = len(chosen)
    return evidence

out = []
for idx,(b,t,s) in enumerate(cases):
    now = time.monotonic()
    if now>=deadline:
        out.append({'root':[b,t],'s':s,'status':'UNKNOWN','budget_stop':True,'joint_pairs_tested':0})
        continue
    stop = now+(deadline-now)/(len(cases)-idx)
    out.append(examine(b,t,s,stop))
closed = {(r['root'][0],r['root'][1],r['s']) for r in out if r['status']=='INFEASIBLE'}
with open('result.json','w') as f:
    json.dump({'summary':f'{len(closed)} rational root-slope exclusions among {len(cases)} requested cases. UNKNOWN includes every case without a replayed Gram bound.', 'sanity':'plane transversal, consistent rows, shared-column contradiction and empty-line identity checked', 'root_exclusions':[list(r) for r in roots if all((*r,s) in closed for s in slopes)], 'generic_slopes':slopes, 'records':out},f,separators=(',',':'))