# MathResearchLab experiment 7c3cd3e4-9e2a-424a-8e7c-d15fc08029fb
# Direct ordered-root joins and exact images under the three board maps
# sha256(code) = 8cf44d6e88cca5c5c2a152eaba9914333d4028db49e4252fec00905e2d730ed0
# parameters: {"batch": "all", "reuse_14": true, "seconds": 95}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from itertools import product
from hashlib import sha256
from tempfile import NamedTemporaryFile

cfg = json.load(open(os.environ['MRL_PARAMS']))
P = 29
sq = {t*t % P for t in range(1,P)}
def h(t):
    return 4*((t-1)%P in sq) + 2*(t in sq) + ((t+1)%P in sq)
allroots = sorted((r,s) for r in range(2,28) for s in range(2,28) if h(r)==h(s))
assert len(allroots)==98
orbits = []
left = set(allroots)
while left:
    orbit = {min(left)}
    while True:
        more = orbit | {(s,r) for r,s in orbit} | {(-r%P,-s%P) for r,s in orbit} | {(pow(r,-1,P),pow(s,-1,P)) for r,s in orbit}
        if more == orbit:
            break
        orbit = more
    assert orbit <= left
    left -= orbit
    orbits.append(sorted(orbit))
assert sorted(map(len,orbits)) == [2]+[4]*16+[8]*4
capacities = (16,16,16,14,12,12,12)
bins = [[] for _ in capacities]
by_size = sorted(orbits,key=lambda o:(-len(o),o[0]))
def pack(i):
    if i == len(by_size):
        return True
    o = by_size[i]
    tried = set()
    for j,cap in enumerate(capacities):
        room = cap-len(bins[j])
        if room < len(o) or room in tried:
            continue
        tried.add(room)
        bins[j].extend(o)
        if pack(i+1):
            return True
        del bins[j][-len(o):]
    return False
assert pack(0) and tuple(map(len,bins))==capacities
# These parameter lists are data from the supplied complete 14-root table.
old = {(2,2):[(b,b) for b in range(4,26)]+[(11,18),(18,11)], (2,10):[(1,12),(28,17)], (2,14):[], (2,17):[], (2,26):[], (3,19):[(1,22),(7,1),(22,28),(28,7)], (4,22):[(1,26),(1,27),(2,27),(2,28),(3,28),(26,1),(27,1),(27,2),(28,2),(28,3)], (5,6):[(12,17),(17,12)], (5,23):[(1,27),(2,1),(27,28),(28,2)], (5,24):[(8,0),(9,0),(20,0),(21,0)], (8,21):[(0,11),(0,18),(2,0),(27,0)], (9,13):[(4,4),(10,10),(19,19),(25,25)], (9,16):[(14,14),(14,15),(15,14),(15,15)], (9,20):[(0,13),(0,14),(0,15),(0,16)]}
assert len(old)==14 and sum(map(len,old.values()))==66
prior = {tuple(v['root']):v for v in cfg.get('prior',[]) if v.get('status')=='EXHAUSTED'}
assert set(prior)<=set(allroots)
reuse = cfg.get('reuse_14',True)
batch = cfg.get('batch','all')
selected = allroots if batch=='all' else sorted(bins[int(batch)])
if 'only' in cfg:
    only = {tuple(q) for q in cfg['only']}
    assert only <= set(selected)
    selected = [q for q in selected if q in only]
selected = [q for q in selected if q not in prior and not (reuse and q in old)]
# Supply the original program with its original parameter interface.
param_path = os.environ['MRL_PARAMS']
with NamedTemporaryFile(mode='w',dir='.',delete=False) as tmp:
    json.dump({'roots':selected,'seconds':min(98,float(cfg.get('seconds',95)))},tmp)
os.environ['MRL_PARAMS'] = tmp.name

import json, os
import time
from hashlib import sha256
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(110.0, float(params.get('seconds', 108)))
p = 29
F = range(p)
J = (-1, 0, 1)
dirs = list(product(J, repeat=2))
H = {x*x % p for x in range(1, p)}
inv = [0]+[pow(x, -1, p) for x in range(1, p)]
assert len(H) == 14 and 28 in H and 2 not in H
roots = [tuple(q) for q in params['roots']]
assert len(roots) == len(set(roots))

class Cutoff(Exception):
    pass

def check_time():
    if time.monotonic() >= deadline:
        raise Cutoff

def label(x, z):
    x, z = x % p, z % p
    if x:
        return 2*(z*inv[x] % p)+int(x not in H)
    return 58+int(z not in H) if z else -1

# For each side, calculate the nine orbit labels of every option once.
option_labels = {j: [[label(j*(t-a), j*(w-k)) for a,k in dirs] for t,w in product(F, repeat=2)] for j in (1, 2)}

def rank(rows):
    basis = {}
    selected = []
    for i, row in enumerate(rows):
        v = [x % p for x in row]
        for c in sorted(basis):
            if v[c]:
                v = [(x-v[c]*y) % p for x,y in zip(v, basis[c])]
        c = next((k for k,x in enumerate(v) if x), None)
        if c is not None:
            basis[c] = [x*inv[v[c]] % p for x in v]
            selected.append(i)
    return len(basis), selected

def verify_board(g, A, B):
    board = [(x,0,g[x]) for x in F]
    for y in range(1,p):
        U = A if y in H else B
        board.extend((y*t % p, y, y*w % p) for t,w in enumerate(U))
    sizes = [len({(x,y) for x,y,z in board})]
    sizes.extend(len({(y,(z-k*x) % p) for x,y,z in board}) for k in J)
    sizes.extend(len({((x-a*y) % p,(z-k*y) % p) for x,y,z in board}) for a,k in dirs)
    return sizes

def ranks(r, s, A, B):
    tw = [(t,w) for U in (A,B) for t,w in enumerate(U)]
    if r != s:
        small = [(t,1,w,(w-r*t)*(w-s*t)) for t,w in tw]
        fixed = [(1,0,r),(2,0,2*s % p)]
    else:
        small = [(t,1,w,t*(w-r*t),(w-r*t)**2) for t,w in tw]
        fixed = [(1,0,r)]
    reduced = len(fixed)+rank(small)[0]
    points = fixed+[(j*t % p,j,j*w % p) for j,U in ((1,A),(2,B)) for t,w in enumerate(U)]
    direct, selected = rank((x*x,x*y,y*y,x*z,y*z,z*z) for x,y,z in points)
    assert direct == reduced
    return direct, [points[i] for i in selected]

def same_class(u, v):
    u, v = u % p, v % p
    return u != 0 and v != 0 and (u in H) == (v in H)

def periodic_controls(r, s, g):
    controls = {}
    for u,v in product(F, repeat=2):
        if r == s:
            # On x=a*y+c the two y-slopes of f-k*y must map H and 2H to disjoint cosets.
            if not all(same_class(r*a+u-k, r*a+v-k) for a,k in dirs):
                continue
            A,B = (bytes((r*t+i) % p for t in F) for i in (u,v))
        else:
            # Substitute q=x-u*y on x=a*y+c. For a=u, the test reduces to v!=k.
            if not all(same_class(r*(a-u)+v-k, s*(a-u)+v-k) for a,k in dirs):
                continue
            A,B = (bytes((v+inv[j]*g[j*(t-u) % p]) % p for t in F) for j in (1,2))
        assert (A,B) not in controls
        assert verify_board(g,A,B) == [p*p]*13
        controls[A,B] = [u,v]
    return controls

# Each required column has a 32-bit lane, at most 29 options, and a spare high bit.
# Each option appears in four lanes. A single AND deletes it from all four copies.
ncols = 4*p
ones = ((1 << (32*ncols))-1)//((1 << 32)-1)
guard = ones << 31
lane_mask = (1 << 31)-1

def row_model(j, r, s):
    forbidden = {-1,2*r,2*s+1}
    members = [[] for _ in range(ncols)]
    groups = [0]*ncols
    buckets = [[0]*60 for _ in dirs]
    loc = {}
    options = []
    descriptors = []
    hit = []
    initial = 0
    for t,w in product(F, repeat=2):
        labs = option_labels[j][p*t+w]
        if any(k in forbidden for k in labs):
            continue
        cols = (t,p+w,2*p+(w-t) % p,3*p+(w+t) % p)
        i = len(options)
        loc[t,w] = i
        options.append((t,w))
        mask = 0
        need_bits = 0
        for c in cols:
            mask |= 1 << (32*c+len(members[c]))
            members[c].append(i)
            need_bits |= 1 << (32*c+31)
        for c in cols:
            groups[c] |= mask
        for bucket,k in zip(buckets,labs):
            bucket[k] |= mask
        initial |= mask
        hit.append(need_bits)
        descriptors.append((cols,labs))
    clear = []
    for cols,labs in descriptors:
        bad = 0
        for c in cols:
            bad |= groups[c]
        for bucket,k in zip(buckets,labs):
            bad |= bucket[k]
        clear.append(~bad)
    assert not (initial & guard)
    return members,loc,options,hit,initial,clear

def signature(j, U, available):
    masks = [0]*9
    for t,w in enumerate(U):
        for d,k in enumerate(option_labels[j][p*t+w]):
            assert k >= 0
            bit = 1 << k
            assert available & bit and not masks[d] & bit
            masks[d] |= bit
    assert all(mask.bit_count() == p for mask in masks)
    return tuple(masks)

def new_record(q):
    return {'root': q, 'status': 'PENDING', 'parameter_order': 'b,c' if q[0] == q[1] else 'm,b', 'controls': None, 'full_count': None, 'rank6_count': None, 'rank_histogram': None, 'verified_pairs': [], 'branches': [], 'nodes': 0, 'tree_sha256': None}

def search_root(q, rec):
    r,s = q
    g = [(r if x in H else s)*x % p for x in F]
    assert all(len({(g[x]-k*x) % p for x in F}) == p for k in J)
    assert {label(x,g[x]) for x in F} == {-1,2*r,2*s+1}
    available = ((1 << 60)-1) ^ (1 << (2*r)) ^ (1 << (2*s+1))
    controls = periodic_controls(r,s,g)
    rec['controls'] = sorted(controls.values())
    rec['status'] = 'PARTIAL'
    indexed = {}
    recovered = set()
    joined = set()
    counts = {}
    digest = sha256(bytes(q))
    def accept(j,U):
        sig = signature(j,U,available)
        if j == 1:
            indexed.setdefault(sig,[]).append(U)
            return
        for A in indexed.get(tuple(available ^ m for m in sig), ()):
            key = (A,U)
            assert key not in joined
            joined.add(key)
            assert verify_board(g,A,U) == [p*p]*13
            rk,pts = ranks(r,s,A,U)
            counts[rk] = counts.get(rk,0)+1
            item = {'rank': rk}
            if key in controls:
                item['parameters'] = controls[key]
                recovered.add(key)
            else:
                item.update(A=list(A), B=list(U))
            if rk == 6:
                item.update(A=list(A), B=list(U), independent_points=pts)
            rec['verified_pairs'].append(item)
    for j in (1,2):
        members,loc,options,hit,initial,clear = row_model(j,r,s)
        legal = [w for w in F if (0,w) in loc]
        assert 0 not in legal and set(legal) == {(-w) % p for w in legal}
        row = [0]*p
        for b in legal:
            if b > p-b:
                continue
            check_time()
            tape = bytearray()
            emitted = sha256()
            nodes = edges = dead = leaves = 0
            def dfs(live,need):
                nonlocal nodes,edges,dead,leaves
                nodes += 1
                if nodes & 4095 == 0:
                    check_time()
                if not need:
                    tape.append(ncols)
                    leaves += 1
                    original = bytes(row)
                    reflected = bytes((-row[-t % p]) % p for t in F)
                    for U in (original,reflected):
                        emitted.update(U)
                        accept(j,U)
                    return
                # In each lane, (x|guard)-1 has its high bit set iff x is nonzero.
                # Repeatedly clear one bit per nonempty lane until a required lane empties.
                # That lane has minimum original size, including zero-size dead ends.
                work = live
                while True:
                    less = (work | guard)-ones
                    empty = need & ~less
                    if empty:
                        break
                    work &= less
                c = ((empty & -empty).bit_length()-1) >> 5
                tape.append(c)
                choices = (live >> (32*c)) & lane_mask
                if not choices:
                    dead += 1
                    return
                edges += choices.bit_count()
                while choices:
                    bit = choices & -choices
                    choices ^= bit
                    i = members[c][bit.bit_length()-1]
                    t,w = options[i]
                    row[t] = w
                    dfs(live & clear[i], need ^ hit[i])
            forced = loc[0,b]
            row[0] = b
            done = False
            try:
                dfs(initial & clear[forced], guard ^ hit[forced])
                assert nodes == edges+1 and nodes == len(tape)
                done = True
            finally:
                tree = sha256(tape).digest()
                digest.update(bytes((j,b,int(done)))+tree)
                rec['nodes'] += nodes
                rec['tree_sha256'] = digest.hexdigest()
                rec['branches'].append({'j': j, 'initial_heights': [b,p-b], 'status': 'EXHAUSTED' if done else 'PARTIAL', 'nodes': nodes, 'dead_leaves': dead, 'completed_leaves_before_reflection': leaves, 'declared_edges': edges, 'tree_sha256': tree.hex(), 'emitted_rows_sha256': emitted.hexdigest()})
            yield
    assert recovered == set(controls)
    rec.update(status='EXHAUSTED', full_count=len(joined), rank6_count=counts.get(6,0), rank_histogram=counts, first_rows_indexed=sum(map(len,indexed.values())))

# Sanity checks include the full encoding at both an equal and an unequal root.
for r,s,m,b in ((2,2,0,4),(3,12,1,15)):
    g = [(r if x in H else s)*x % p for x in F]
    A,B = (bytes((b+inv[j]*g[j*(t-m) % p]) % p for t in F) for j in (1,2))
    E = ((1 << 60)-1) ^ (1 << (2*r)) ^ (1 << (2*s+1))
    assert signature(1,A,E) == tuple(E ^ z for z in signature(2,B,E))
    assert verify_board(g,A,B) == [841]*13
    assert ranks(r,s,A,B)[0] == (3 if r == s else 5)
    for j,U in ((1,A),(2,B)) for t,w in []:
        pass
