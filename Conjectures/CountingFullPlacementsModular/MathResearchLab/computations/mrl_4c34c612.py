# MathResearchLab experiment 4c34c612-d84c-4f4b-895a-643d6921b995
# Decide the 33 normalized height-array roots with Hall certificates
# sha256(code) = 402f4bb477a4e9b97fc7cba0619e705ec2e2ddd29aeba6a40fa91a4cd71aa390
# parameters: {"total_seconds": 78, "seconds_per_root": 1.7, "ticks_per_root": 12000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import hashlib
import time
import zipfile
from collections import deque
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
p = 23
N = p*p
ALL = (1 << p) - 1
E = (-1, 0, 1)

def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit

def rot(mask, step):
    step %= p
    return ((mask << step) | (mask >> (p-step))) & ALL

def cell(x, y):
    return (y % p)*p + x % p

# A base line is parameterized by t. The label on its lifted line is z-s*t.
groups = []
incident = [[] for _ in range(N)]
for dx, dy in ((1,0), (0,1), (1,1), (1,-1)):
    for offset in range(p):
        x0, y0 = (0, offset) if dx else (offset, 0)
        for s in E:
            group = [(cell(x0+dx*t, y0+dy*t), s*t % p) for t in range(p)]
            gid = len(groups)
            groups.append(group)
            for v, shift in group:
                incident[v].append(gid)
assert len(groups) == 276 and all(len(g) == 12 for g in incident)

# Permanent intensional blockers, one for every labelled admissible plane.
# B(a,d,k) requires at least one v=(x,y) with height != a*x+d*y+k.
directions = [v for v in product(E, repeat=3) if any(v) and next(t for t in v if t) == 1]
planes = [(a,d,k) for a in range(p) for d in range(p)
          if all((a*dx+d*dy-dz) % p for dx,dy,dz in directions) for k in range(p)]
plane_set = set(planes)
assert len(directions) == 13 and len(planes) == len(plane_set) == 6624

def plane_height(P, v):
    a,d,k = P
    return (a*(v%p) + d*(v//p) + k) % p

def blocking_plane(h):
    # These three cells uniquely identify any blocker that could fail.
    k = h[0]
    P = ((h[1]-k)%p, (h[p]-k)%p, k)
    if P in plane_set and all(h[v] == plane_height(P,v) for v in range(N)):
        return P
    return None

def independent_line_check(h):
    if len(h) != N or any(type(z) is not int or not 0 <= z < p for z in h):
        return False
    points = [(i%p, i//p, z) for i,z in enumerate(h)]
    for direction in directions:
        pivot = next(j for j,t in enumerate(direction) if t)
        keys = {tuple((q[j]-q[pivot]*direction[j]) % p for j in range(3) if j != pivot) for q in points}
        if len(keys) != N:
            return False
    return True

def matching_step(A):
    # Output (deficient set, grouped unsupported edges). All masks use local indices.
    if all(m == ALL for m in A):
        return 0, []
    owner = [-1]*p
    free = ALL
    unmatched = []
    for i,m in enumerate(A):
        avail = free & m
        if avail:
            z = (avail & -avail).bit_length()-1
            owner[z] = i
            free ^= 1 << z
        else:
            unmatched.append(i)
    for root in unmatched:
        seen = 0
        def augment(i):
            nonlocal seen, free
            if seen & (1 << i):
                return False
            seen |= 1 << i
            avail = free & A[i]
            if avail:
                z = (avail & -avail).bit_length()-1
                owner[z] = i
                free ^= 1 << z
                return True
            for z in bits(A[i]):
                if augment(owner[z]):
                    owner[z] = i
                    return True
            return False
        if not augment(root):
            return seen, []
    # In label space, z reaches all alternatives of the variable matched to z.
    reach = [A[i] for i in owner]
    for k in range(p):
        flag, extension = 1 << k, reach[k]
        for z in range(p):
            if reach[z] & flag:
                reach[z] |= extension
    cuts = []
    for z,m in enumerate(reach):
        if m == ALL:
            continue
        W = sum(1 << owner[t] for t in bits(m))
        bad = sum(1 << i for i in bits(ALL ^ W) if A[i] & (1 << z))
        if bad:
            cuts.append([z, W, bad])
    return 0, cuts

def hall_replay(A, W, excluded=0):
    assert 0 < W <= ALL
    union = 0
    for i in bits(W):
        union |= A[i]
    assert (union & ~excluded).bit_count() < W.bit_count()

def labels(D, gid):
    return [rot(D[v], -shift) for v,shift in groups[gid]]

def apply_cuts(D, gid, cuts):
    changed = set()
    for z,W,targets in cuts:
        for i in bits(targets):
            v,shift = groups[gid][i]
            D[v] &= ~(1 << ((z+shift)%p))
            changed.add(v)
    return changed

# Controls include unsupported edges with no singleton cause, an infeasible
# matching, and a legal height array that must fail exactly its own blocker.
control = [3,3,7] + [1 << i for i in range(3,p)]
defect, cuts = matching_step(control)
assert not defect and {(i,z) for z,W,T in cuts for i in bits(T)} == {(2,0),(2,1)}
for z,W,T in cuts:
    assert not W & T
    hall_replay(control, W, 1 << z)
control[2] = 3
W, _ = matching_step(control)
hall_replay(control, W)
P0 = (3,6,0)
h0 = [plane_height(P0,v) for v in range(N)]
assert independent_line_check(h0) and blocking_plane(h0) == P0
assert all(len({(h0[v]-s)%p for v,s in group}) == p for group in groups)

roots = [(b,c) for b in (3,4) for c in range(p) if c not in {0,2,p-2,b,b-1,b+1,2*b}]
assert [sum(b == s for b,c in roots) for s in (3,4)] == [17,16]

def initial(b,c):
    D = [ALL]*N
    D[:3] = [1, 1 << b, 1 << c]
    return D

# Proof nodes are [events, tag, ...]. Null is a wholly open subtree.
# Each event [gid,cuts] shares one snapshot. [z,W,T] records the exact
# forced edge (i,z) and deficient set W for EACH i whose bit occurs in T.
# A split stores its full domain and one child per set bit, in increasing order.
def search_root(b,c,until,limit,already_found):
    used = 0
    solution = None
    def tick():
        nonlocal used
        if used >= limit or time.monotonic() >= until:
            return False
        used += 1
        return True
    def visit(D, seeds):
        nonlocal solution
        if solution is not None or already_found or not tick():
            return None
        events = []
        queue = deque(sorted(set(seeds)))
        pending = set(queue)
        while queue:
            if not tick():
                return [events, 'O']
            gid = queue.popleft()
            pending.remove(gid)
            W,cuts = matching_step(labels(D,gid))
            if W:
                return [events, 'H', gid, W]
            if cuts:
                events.append([gid,cuts])
                changed = apply_cuts(D,gid,cuts)
                more = {j for v in changed for j in incident[v] if j != gid}
                for j in sorted(more - pending):
                    queue.append(j)
                    pending.add(j)
        v = min((v for v,m in enumerate(D) if m.bit_count() > 1), key=lambda v: D[v].bit_count(), default=None)
        if v is None:
            assert all(m.bit_count() == 1 for m in D)
            h = [m.bit_length()-1 for m in D]
            P = blocking_plane(h)
            if P is not None:
                return [events, 'P', list(P)]
            assert independent_line_check(h)
            solution = h
            return [events, 'S', h]
        mask = D[v]
        children = []
        for z in bits(mask):
            child = D.copy()
            child[v] = 1 << z
            children.append(visit(child, incident[v]))
        return [events, 'B', v, mask, children]
    tree = visit(initial(b,c), [g for v in (0,1,2) for g in incident[v]])
    return tree,used,solution

# This checker does not call the matching algorithm, trust the split heuristic,
# or require a propagation fixed point. It reconstructs every domain from root units.
def verify(tree,b,c):
    stat = dict(open=0, splits=0, hall_leaves=0, deletions=0, plane_leaves=0, witnesses=0)
    def read(node,D):
        if node is None:
            stat['open'] += 1
            return
        events,tag,*tail = node
        for gid,cuts in events:
            assert 0 <= gid < len(groups)
            group = groups[gid]
            A = labels(D,gid)
            deleted = set()
            for z,W,T in cuts:
                assert 0 <= z < p and 0 < T <= ALL and not (W & T)
                hall_replay(A,W,1 << z)
                for i in bits(T):
                    assert A[i] & (1 << z) and (i,z) not in deleted
                    deleted.add((i,z))
            for i,z in deleted:
                v,shift = group[i]
                height = (z+shift)%p
                assert D[v] & (1 << height)
                D[v] ^= 1 << height
            stat['deletions'] += len(deleted)
        if tag == 'O':
            assert not tail
            stat['open'] += 1
        elif tag == 'H':
            gid,W = tail
            assert 0 <= gid < len(groups)
            hall_replay(labels(D,gid), W)
            stat['hall_leaves'] += 1
        elif tag == 'B':
            v,m,children = tail
            assert 0 <= v < N and D[v] == m and m.bit_count() >= 2
            assert len(children) == m.bit_count()
            stat['splits'] += 1
            for z,child in zip(bits(m),children,strict=True):
                after = D.copy()
                after[v] = 1 << z
                read(child,after)
        elif tag == 'P':
            P = tuple(tail[0])
            assert P in plane_set and all(D[v] == 1 << plane_height(P,v) for v in range(N))
            stat['plane_leaves'] += 1
        elif tag == 'S':
            h, = tail
            assert independent_line_check(h) and all(D[v] & (1 << h[v]) for v in range(N))
            assert all(any(h[v] != plane_height(P,v) for v in (0,1,2)) for P in planes)
            stat['witnesses'] += 1
        else:
            raise ValueError('unknown proof tag')
    read(tree,initial(b,c))
    return stat

# Every blocker already has a true literal on the three units at each search
# root. Keep the full blocker relation and check this discharge for every P.
for b,c in roots:
    assert all(any(plane_height(P,v) != z for v,z in enumerate((0,b,c))) for P in planes)

# An archive contains the literal trees. The compact replay_work vector also
# regenerates them without that file. Each tick is one node entry or group pop.
# Set params['replay_work'] to the output vector to regenerate a timed prefix.
# The SHA-256 is over each uncompressed JSON tree, before verifying its parsed bytes.
replay_work = params.get('replay_work')
if replay_work is not None:
    assert len(replay_work) == len(roots) and all(type(t) is int and t >= 0 for t in replay_work)
end = start + min(91.0, float(params.get('total_seconds',78)))
rows = []
work = []
witness = None
with zipfile.ZipFile('hall23.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as archive:
    for idx,(b,c) in enumerate(roots):
        now = time.monotonic()
        if replay_work is None:
            until = now + min(float(params.get('seconds_per_root',1.7)), max(0.0,(end-now)/(len(roots)-idx)))
            limit = int(params.get('ticks_per_root',12000))
        else:
            until,limit = end,replay_work[idx]
        tree,used,found = search_root(b,c,until,limit,witness is not None)
        encoded = json.dumps(tree,separators=(',',':')).encode('ascii')
        name = f'b{b}_c{c}.json'
        archive.writestr(name,encoded)
        stat = verify(json.loads(encoded),b,c)
        assert stat['witnesses'] == int(found is not None)
        if found is not None:
            witness = {'b':b,'c':c,'heights_y_then_x':found}
        rows.append(dict(b=b,c=c,ticks=used,sha256=hashlib.sha256(encoded).hexdigest(),**stat))
        work.append(used)
        del tree,encoded
open_count = sum(r['open'] for r in rows)
status = 'FEASIBLE' if witness is not None else ('UNKNOWN' if open_count else 'INFEASIBLE')
summary = {'FEASIBLE':'A normalized nonplanar witness passed all 13 coset checks.', 'UNKNOWN':'The replayed forest has open leaves. The union is undecided.', 'INFEASIBLE':'All 33 roots replayed to contradiction.'}[status]
result = dict(summary=summary,status=status,author_support='proved_here',justification='Each emitted tree was replayed from its three root units. Open leaves count as unresolved. A witness is checked by quotienting every occupied point along each attack direction.',scope={'p':23,'dimension':3,'roots':33,'plane_blockers':len(planes),'all_different_groups':len(groups)},sanity={'legal_plane':list(P0),'matching_controls_passed':True},open_leaves=open_count,closed_infeasible_roots=sum(r['open']==0 and r['witnesses']==0 for r in rows),witness=witness,F3_23=6624 if status=='INFEASIBLE' else None,proof_archive='hall23.zip',replay_work=work,requested_replay_work_matched=(None if replay_work is None else work==replay_work),roots=rows)
with open('result.json','w') as out:
    json.dump(result,out,separators=(',',':'))