# MathResearchLab experiment 255f5e1c-fb1d-481f-9691-5dc2ee6d98a2
# Replayable cutting-planes search over the 31 root triples
# sha256(code) = 78d39a18be9efb400b71e4fca49e467a9a1962a99e8cf61b0adb28972169bfe1
# parameters: {"seconds": 70, "nodes_per_root": 160}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import product
from functools import lru_cache
from math import gcd

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
p = 23
V = p**3
ALL = (1 << V) - 1

def cell(x, y, z):
    return (y*p + x)*p + z

def xyz(i):
    return ((i//p) % p, i//(p*p), i % p)

def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit

def put(cells):
    return sum(1 << i for i in cells)

dirs = [v for v in product((-1,0,1), repeat=3) if next((a for a in v if a), 0) == 1]
lines = []
inc = [[] for _ in range(V)]
for v in dirs:
    pivot = next(i for i,a in enumerate(v) if a)
    for u,w in product(range(p), repeat=2):
        base = [u,w]
        base.insert(pivot, 0)
        ids = [cell(*[(base[k]+j*v[k]) % p for k in range(3)]) for j in range(p)]
        lid = len(lines)
        lines.append(put(ids))
        for i in ids:
            inc[i].append(lid)
assert len(lines) == 13*p*p and all(len(a) == 13 for a in inc)
kill = []
for a in inc:
    mask = 0
    for lid in a:
        mask |= lines[lid]
    kill.append(mask)
assert all(mask.bit_count() == 1+13*(p-1) for mask in kill)

def verify_witness(ids, root):
    # Independently project onto the two invariants of every attack direction.
    if len(ids) != p*p or len(set(ids)) != p*p or not set(root) <= set(ids):
        return False
    pts = [xyz(i) for i in ids]
    for v in dirs:
        a = next(k for k in range(3) if v[k])
        ij = [k for k in range(3) if k != a]
        keys = {tuple((q[k]-q[a]*v[k]) % p for k in ij) for q in pts}
        if len(keys) != p*p:
            return False
    return True

plane = [cell(x,y,(2*x+4*y) % p) for x,y in product(range(p), repeat=2)]
assert verify_witness(plane, []) and all((put_plane & line).bit_count() == 1 for put_plane in [put(plane)] for line in lines)
assert not verify_witness([cell(0,0,1)] + plane[1:], [])

@lru_cache(None)
def groups(s):
    return [[put(cell(x,j,(s*x+h) % p) for x in range(p)) for h in range(p)] for j in range(p)]

@lru_cache(None)
def chord(s, h0):
    D = {(c-s*a) % p for a,c in product((-1,0,1), repeat=2)}
    U = sorted(set(range(p))-D)
    K = {(0,h0):1}
    for d in U:
        temp = {}
        for (j,h),w in K.items():
            for q,dw in [((j+1,h),w), ((j,(h-d) % p),-w)]:
                temp[q] = temp.get(q,0) + dw
        K = {q:w for q,w in temp.items() if w}
    assert sum(K.values()) == 0 and {h:w for (j,h),w in K.items() if j == 0} == {h0:1}
    # Replay signed line additions in the quotient and check every coefficient.
    replay = [[0]*p for _ in range(p)]
    rhs = 0
    for d in [None] + list(range(p)):
        weights = [0]*p
        for (j,h),w in K.items():
            weights[j if d is None else (h-d*j) % p] += w
        if d is not None and d not in D:
            assert not any(weights)
            continue
        rhs += p*sum(weights)
        for j in range(p):
            for h in range(p):
                replay[j][h] += weights[j if d is None else (h-d*j) % p]
    assert rhs == 0 and all(replay[j][h] == p*K.get((j,h),0) for j,h in product(range(p), repeat=2))
    # Keep zero coefficients too: the optimizing slice totals include all cells.
    rows = [sorted([(-K.get((j,h),0), groups(s)[j][h]) for h in range(p)], key=lambda pair:-pair[0]) for j in range(1,len(U)+1)]
    assert sum(w for row in rows for w,_ in row) == 1
    return rows

def obstruction(rows, chosen, free, want_disjunction=False):
    # Each free value has upper bound 1; chosen values have equal lower/upper bounds.
    # On each slice take the largest remaining coefficients up to its total of 23.
    # Equivalently, subtract the last used coefficient times the slice equality,
    # then sum the appropriate Boolean upper/lower bounds with integer multipliers.
    upper = 0
    repeated_possible = False
    for row in rows:
        fixed = 0
        caps = []
        for w,mask in row:
            lo = (chosen & mask).bit_count()
            extra = (free & mask).bit_count()
            repeated_possible |= lo+extra >= 2
            upper += w*lo
            fixed += lo
            caps.append((w,extra))
        need = p-fixed
        if need < 0:
            return True
        for w,cap in caps:
            take = min(need,cap)
            need -= take
            upper += w*take
            if not need:
                break
        if need:
            return True
    return not repeated_possible if want_disjunction else upper < 2

# When only a small residual is left, eliminate its equalities over Q using
# integer row combinations. The returned multipliers address ORIGINAL line IDs.
def rational_reason(chosen, free):
    if free.bit_count() > 32:
        return None
    basis = {}
    def combine(a,b,u,v):
        out = {i:u*w for i,w in a.items()}
        for i,w in b.items():
            out[i] = out.get(i,0)+v*w
        return {i:w for i,w in out.items() if w}
    for lid,line in enumerate(lines):
        a = {i:1 for i in bits(line & free)}
        rhs = 1-(line & chosen).bit_count()
        if not a and not rhs:
            continue
        reason = {lid:1}
        while a:
            col = min(a)
            if col not in basis:
                basis[col] = a,rhs,reason
                break
            b,r0,r1 = basis[col]
            g = gcd(a[col],b[col])
            u,v = b[col]//g,-a[col]//g
            a,rhs,reason = combine(a,b,u,v),u*rhs+v*r0,combine(reason,r1,u,v)
        if not a and rhs:
            return [[i,w] for i,w in sorted(reason.items())]
    return None

def check_linear(reason, chosen, free):
    coeff = {}
    rhs = 0
    for lid,w in reason:
        assert 0 <= lid < len(lines) and isinstance(w,int)
        line = lines[lid]
        rhs += w*(1-(line & chosen).bit_count())
        for i in bits(line & free):
            coeff[i] = coeff.get(i,0)+w
    return rhs != 0 and not any(coeff.values())

# Tree syntax: null is open. 'split' entries cover a prefix of the available
# cells in increasing ID order. Every omitted sibling is open. A split on
# a line uses its lower bound; unavailable cells are zero by a selected
# attack neighbour and the common line's upper bound. These are CP reasons.
# To discharge Boolean cases, let R be the sum of complements of the path
# choices. Each closed child gives R+(1-X_i)>=1. Adding these to the split
# inequality gives kR>=1 and division gives R>=1. Under path assumptions,
# a linear contradiction lifts to this path clause by relaxing each assumed
# bound by R, summing its integer reasons, then dividing the resulting MR>=1.

def replay(tree, chosen, free, cuts, root):
    if tree is None:
        return 'UNKNOWN'
    tag,*arg = tree
    if tag == 'witness':
        assert verify_witness(arg[0],root)
        return 'FEASIBLE'
    if tag == 'empty':
        assert not (lines[arg[0]] & (chosen|free))
    elif tag in ('cut','second'):
        assert obstruction(cuts[arg[0]],chosen,free,tag=='second')
    elif tag == 'linear':
        assert check_linear(arg[0],chosen,free)
    elif tag == 'split':
        lid,children = arg
        assert not (chosen & lines[lid])
        options = list(bits(free & lines[lid]))
        assert len(children) <= len(options)
        closed = len(children) == len(options)
        for i,child in zip(options,children):
            status = replay(child,chosen|(1<<i),free & ~kill[i],cuts,root)
            if status == 'FEASIBLE':
                return status
            closed &= status == 'INFEASIBLE'
        return 'INFEASIBLE' if closed else 'UNKNOWN'
    else:
        raise ValueError(tag)
    return 'INFEASIBLE'

allowed = [(b,t) for b in (3,4) for t in range(p) if t not in {0,2,p-2,b-1,b,b+1,2*b}]
reps = [r for r in allowed if r not in [(4,7),(4,1)]]
assert len(allowed) == 33 and len(reps) == 31
assert all((e*(t-b)%p,e*t%p) in reps for b,t,e in [(4,7,1),(4,1,-1)])
second_line = next(lid for lid,line in enumerate(lines) if line == put(cell(1,1,z) for z in range(p)))
limit = start + min(85,max(1,float(params.get('seconds',70))))
node_cap = max(1,int(params.get('nodes_per_root',160)))
records = []
any_witness = False
for pos,(b,t) in enumerate(reps):
    root = [cell(0,0,0),cell(1,0,b),cell(2,0,t)]
    chosen = put(root)
    free = ALL
    for i in root:
        assert (free >> i) & 1
        free &= ~kill[i]
    specs = [(b,0),((t-b)%p,(2*b-t)%p),(t*pow(2,-1,p)%p,0)]
    cuts = [chord(s,h) for s,h in specs]
    for (s,h),cut in zip(specs,cuts):
        assert (groups(s)[0][h] & chosen).bit_count() >= 2
        # Control: force one candidate per intercept in every later slice.
        uniform = put(cell(0,j,z) for j in range(1,len(cut)+1) for z in range(p))
        assert obstruction(cut,0,uniform) and obstruction(cut,0,uniform,True)
    now = time.monotonic()
    deadline = now + max(0,limit-now)/(len(reps)-pos)
    stats = {'nodes':0,'empty':0,'cut':0,'second':0,'linear':0}
    witness = []
    def search(ch,fr,depth):
        if stats['nodes'] >= node_cap or time.monotonic() >= deadline:
            return None
        stats['nodes'] += 1
        if ch.bit_count() == p*p:
            ids = list(bits(ch))
            assert verify_witness(ids,root)
            witness.extend(ids)
            return ['witness',ids]
        if depth % 5 == 0:
            for k,cut in enumerate(cuts):
                for tag in ('second','cut'):
                    if obstruction(cut,ch,fr,tag=='second'):
                        stats[tag] += 1
                        return [tag,k]
        reason = rational_reason(ch,fr)
        if reason is not None:
            stats['linear'] += 1
            return ['linear',reason]
        lid = second_line
        if depth:
            best = p+1
            for l,line in enumerate(lines):
                if line & ch:
                    continue
                size = (line & fr).bit_count()
                if size < best:
                    lid,best = l,size
                    if size == 0:
                        break
        opts = fr & lines[lid]
        if not opts:
            stats['empty'] += 1
            return ['empty',lid]
        children = []
        for i in bits(opts):
            child = search(ch|(1<<i),fr & ~kill[i],depth+1)
            if child is None:
                break
            children.append(child)
            if witness or stats['nodes'] >= node_cap or time.monotonic() >= deadline:
                break
        return ['split',lid,children]
    tree = None if any_witness else search(chosen,free,0)
    status = replay(tree,chosen,free,cuts,root)
    any_witness |= status == 'FEASIBLE'
    records.append({'b':b,'t':t,'slope_intercepts':specs,'status':status,'proof':tree,'stats':stats})

closed = sum(r['status']=='INFEASIBLE' for r in records)
status = 'FEASIBLE' if any_witness else ('INFEASIBLE' if closed == len(reps) else 'UNKNOWN')
result = {'summary':f'{status}. Checked contradictions for {closed} of 31 representative triples. Every missing split child is open.', 'status':status,'representatives':records,'omitted_equivalents':[[[4,7],[3,7]],[[4,1],[3,22]]],'cell_id':'(23*y+x)*23+z','controls':{'planted_plane':True,'damaged_plane_rejected':True,'recurrence_replay_and_uniform_slice_tests':'passed for every root chord'}}
with open('result.json','w') as out:
    json.dump(result,out,separators=(',',':'))