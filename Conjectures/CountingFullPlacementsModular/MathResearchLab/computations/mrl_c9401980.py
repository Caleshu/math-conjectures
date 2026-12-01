# MathResearchLab experiment c9401980-1b57-441a-bcdd-00262545d5f1
# E1–E3. Root manifest and unrestricted row-clique counts
# sha256(code) = 3ec81294ca531dc3206d07eebd41fdf8c0ce3bd9dcd0ada9c9c01a08a2391b7d
# parameters: {"seconds": 78}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import base64, hashlib, time, zlib
from functools import lru_cache
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
end = time.monotonic() + min(94, max(1, float(params.get('seconds', 78))))
p = 19
M = (1 << p) - 1
ALL = (1 << (p*p)) - 1
slopes = (2, 3, 4, 7)
classes = ({2,17,10,9}, {3,16,13,6}, {4,15,5,14}, {7,12,11,8})

def read(v):
    if isinstance(v, str):
        return json.load(open(v))
    return v

def pack(b):
    return base64.b64encode(zlib.compress(b, 2)).decode()

def unpack(s):
    return zlib.decompress(base64.b64decode(s))

def legal(g):
    return all(len({(z+k*x)%p for x,z in enumerate(g)}) == p for k in (-1,0,1))

def affine(g):
    return all(z == x*g[1]%p for x,z in enumerate(g))

# Optional interchange, all choices of origin on the graph, common scale,
# and sign on the ordinate. Vertical recentering is included in the formula.
ix = np.arange(p)
inv = np.array([pow(k,-1,p) for k in range(1,p)])
source = (ix[None,:,None] + inv[:,None,None]*ix[None,None,:]) % p
scale = np.arange(1,p)[:,None,None]
def orbit(g):
    base = np.array(list(g))
    out = set()
    for f in (base, np.argsort(base)):
        h = scale*(f[source]-f[None,:,None])
        for sign in (1,-1):
            block = (sign*h % p).astype('u1').reshape(-1,p)
            out.update(row.tobytes() for row in block)
    return out

def initial_stack():
    stack = []
    for a in reversed(slopes):
        b = 1 << a
        up, down = 2|b, (1 << (p-1))|b
        state = [1|b, ((up<<1)|(up>>(p-1)))&M, (down>>1)|((down&1)<<(p-1)), a<<5, 0]
        stack.append((2,np.array([state],dtype='<u8')))
    return stack

def listing(old):
    if old:
        stack = [(x,np.frombuffer(unpack(s),dtype='<u8').reshape(-1,5)) for x,s in old['stack']]
        hits = bytearray(unpack(old['hits']))
    else:
        stack, hits = initial_stack(), bytearray()
    bits = np.left_shift(np.uint64(1),np.arange(p,dtype='uint64'))
    while stack and time.monotonic()<end:
        x,t = stack.pop()
        if x == p:
            for lo,hi in t[:,3:].tolist():
                hits.extend(((lo>>(5*i))&31) for i in range(12))
                hits.extend(((hi>>(5*i))&31) for i in range(7))
            continue
        free = M ^ (t[:,0] | t[:,1] | t[:,2])
        parent,z = np.nonzero(free[:,None] & bits)
        if not len(z):
            continue
        child = t[parent].copy()
        b = bits[z]
        child[:,0] |= b
        u = child[:,1] | b
        v = child[:,2] | b
        child[:,1] = ((u<<1)|(u>>(p-1))) & M
        child[:,2] = (v>>1)|((v&1)<<(p-1))
        child[:,3+int(x>=12)] |= z.astype('uint64') << (5*(x%12))
        for j in range(0,len(child),4096):
            stack.append((x+1,child[j:j+4096]))
    if stack:
        return None, {'stack':[[x,pack(t.astype('<u8',copy=False).tobytes())] for x,t in stack], 'hits':pack(hits)}
    seeds = {bytes(hits[i:i+p]) for i in range(0,len(hits),p)}
    assert len(seeds)*p == len(hits)
    covered, manifest = set(), []
    for seed in sorted(seeds):
        if seed in covered:
            continue
        o = orbit(seed)
        assert o.isdisjoint(covered) and seed in o
        covered.update(o)
        r = min(o)
        size = p*len(o)
        assert 25992 % size == 0
        manifest.append(dict(id=r.hex(),rep=list(r),size=size,stabilizer=25992//size,weight=len(o),affine=affine(r),slope_set=sorted({g[1] for g in o}) if affine(r) else []))
    assert all(g[0]==0 and legal(g) for g in covered)
    assert seeds == {g for g in covered if g[1] in slopes}
    return sorted(manifest,key=lambda t:t['id']), None

def make_catalog(manifest):
    all_rows = set()
    for t in manifest:
        g = bytes(t['rep'])
        o = orbit(g)
        assert t['id']==g.hex() and min(o)==g and o.isdisjoint(all_rows)
        assert t['weight']==len(o) and t['size']==p*len(o) and t['size']*t['stabilizer']==25992
        assert t['affine']==affine(g)
        all_rows.update(o)
    a = [t for t in manifest if t['affine']]
    assert len(all_rows)==43184 and sum(t['size'] for t in manifest)==820496
    assert sum(t['size'] for t in a)==304 and len(a)==4
    assert all(t['size']==76 for t in a) and [set(t['slope_set']) for t in a]==list(classes)
    assert all(legal(g) and g[0]==0 for g in all_rows)
    rows = sorted(all_rows)
    return rows, np.frombuffer(b''.join(rows),dtype='u1').reshape(-1,p)

def rot(v,k,w):
    return ((v<<k)|(v>>(w-k))) & ((1<<w)-1)

low = [sum(((1<<k)-1)<<(p*x) for x in range(p)) for k in range(p)]
def zrot(v,k):
    return ((v<<k)&(ALL^low[k])) | ((v>>(p-k))&low[k])

def run_shard(t,old,rows,table):
    @lru_cache(maxsize=32768)
    def graph(i):
        g = rows[i//p]
        return sum(1<<(p*x+(z+i%p)%p) for x,z in enumerate(g))
    @lru_cache(maxsize=8192)
    def forbidden(i,d):
        v = graph(i)
        w = v | rot(v,d*p,p*p) | rot(v,(p-d)*p,p*p)
        return w | zrot(w,d) | zrot(w,p-d)
    from bisect import bisect_left
    r = bytes(t['rep'])
    root = p*bisect_left(rows,r)
    assert rows[root//p]==r
    D = {}
    for d in range(1,10):
        f = forbidden(root,d)
        # Check the packed nine-shift operation against literal root cells.
        literal = 0
        for x,z in enumerate(r):
            for e in (-1,0,1):
                for k in (-1,0,1):
                    literal |= 1 << (p*((x+e*d)%p)+(z+k*d)%p)
        assert f==literal
        allowed = np.full(len(rows),M,dtype='uint32')
        for x in range(p):
            ok = M ^ ((f>>(p*x))&M)
            lut = np.array([rot(ok,(p-z)%p,p) for z in range(p)],dtype='uint32')
            allowed &= lut[table[:,x]]
        ids = []
        for j in np.flatnonzero(allowed).tolist():
            b = int(allowed[j])
            while b:
                q = b & -b
                ids.append(p*j+q.bit_length()-1)
                b ^= q
        D[d] = D[p-d] = tuple(ids)
    sizes = [len(D[h]) for h in range(1,p)]
    @lru_cache(maxsize=64)
    def domains(path):
        if not path:
            return D
        h,i = path[-1]
        prev = domains(path[:-1])
        assert i in prev[h]
        nxt = {}
        for j in sorted(prev):
            if j!=h:
                m = (j-h)%p
                f = forbidden(i,min(m,p-m))
                nxt[j] = tuple(v for v in prev[j] if not (graph(v)&f))
        return nxt
    def classify(path):
        ids = dict(path)
        ids[0] = root
        g = [[(z+ids[y]%p)%p for z in rows[ids[y]//p]] for y in range(p)]
        for e in (-1,0,1):
            for k in (-1,0,1):
                assert len({((x-e*y)%p,(g[y][x]-k*y)%p) for x in range(p) for y in range(p)})==p*p
        a,b = g[0][1],g[1][0]
        if all(g[y][x]==(a*x+b*y)%p for y in range(p) for x in range(p)):
            return 0,g
        for dy in range(p):
            for dx in range(p):
                if (dx or dy) and all((g[(y+dy)%p][(x+dx)%p]-g[y][x])%p==g[dy][dx] for y in range(p) for x in range(p)):
                    return 1,g
        return 2,g
    todo = [tuple(map(tuple,path)) for path in old['pending']] if old else [()]
    tape = bytearray(unpack(old['tape'])) if old else bytearray()
    counts = old['counts'][:] if old else [0,0,0]
    witness = dict(old.get('witness',{})) if old else {}
    while todo and time.monotonic()<end:
        path = todo.pop()
        cur = domains(path)
        if not cur:
            k,g = classify(path)
            counts[k] += 1
            if k:
                witness.setdefault(str(k),g)
            tape.append(64+k)
            continue
        h = min(cur,key=lambda j:(len(cur[j]),j))
        if not cur[h]:
            tape.append(32+h)
        else:
            tape.append(h)
            todo.extend(path+((h,i),) for i in reversed(cur[h]))
    result = dict(done=not todo,domain_sizes=sizes,min_domain=min(sizes),min_height=sizes.index(min(sizes))+1,nodes=len(tape),counts=counts,completions=sum(counts),witness=witness,tape=pack(tape),sha256=hashlib.sha256(tape).hexdigest(),pending=todo)
    domains.cache_clear()
    graph.cache_clear()
    forbidden.cache_clear()
    return result

def main():
    old = read(params.get('resume',{}))
    parts = [old]+[read(x) for x in params.get('parts',[])]
    manifest = next((s['manifest'] for s in parts if s.get('manifest')),None)
    if manifest is None:
        manifest, cp = listing(old.get('listing'))
        if cp is not None:
            return dict(summary='PARTIAL orbit census. Resume the saved enumeration frontier.',listing=cp)
    rows,table = make_catalog(manifest)
    ids = {t['id'] for t in manifest}
    shards = {}
    for part in parts:
        if part.get('manifest'):
            assert part['manifest']==manifest
        for key,s in part.get('row_shards',{}).items():
            assert key in ids
            if key in shards:
                a,b = sorted((shards[key],s),key=lambda v:v['nodes'])
                assert unpack(b['tape']).startswith(unpack(a['tape']))
                if a['done']:
                    assert a==b
                s = b
            shards[key] = s
    only = set(params.get('only',ids))
    assert only<=ids
    for t in sorted(manifest,key=lambda t:(not t['affine'],t['id'])):
        key = t['id']
        if time.monotonic()>=end:
            break
        if key in only and not shards.get(key,{}).get('done'):
            shards[key] = run_shard(t,shards.get(key),rows,table)
    complete = all(shards.get(key,{}).get('done') for key in ids)
    out = dict(summary='COMPLETE row search' if complete else 'PARTIAL row search. Orbit manifest complete.',manifest=manifest,orbit_count=len(manifest),centred_rows=len(rows),labelled_rows=p*len(rows),affine_labelled_rows=304,row_shards=shards,completed_shards=sum(s['done'] for s in shards.values()),trace_format='Base64 of zlib-compressed preorder bytes. 1..18 split at that height, 33..50 close at empty height byte-32, 64..66 are plane, periodic nonplane, aperiodic leaves. Children use increasing row ID = 19 times zero-based lexicographic centred index plus vertical intercept. Replaying domains determines each branch path. No in-shard symmetry pruning.')
    if complete:
        c = [sum(t['weight']*shards[t['id']]['counts'][i] for t in manifest) for i in range(3)]
        assert c[0]==168 and c[2]%(p*p)==0
        out.update(weighted_centred_by_type=c,weighted_centred_total=sum(c),F3=p*sum(c),m19=c[2]//(p*p),all_planar=(sum(c)==168),affine_controls_match=all(shards[t['id']]['counts']==[12 if t['rep'][1]==2 else 10,0,0] for t in manifest if t['affine']))
    return out

with open('result.json','w') as f:
    # Compute before opening the output when resuming from result.json itself.
    pass
