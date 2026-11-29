# MathResearchLab experiment 190e083d-5efe-48ac-a5a2-380296c60800
# Unrestricted row cliques with replayable arc-consistency certificates
# sha256(code) = 391f2e40b9bad80b4bcb822742e4c23eeb1d98fffea31fe89b47233d3854f035
# parameters: {"seconds": 103, "start": 0}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64, collections, functools, hashlib, itertools, json, os, signal, zlib
params = json.load(open(os.environ['MRL_PARAMS']))
p = 17
m = (1 << p) - 1
area = p*p
board = (1 << area) - 1
out = {'summary':'Pending', 'shards':[], 'status':'PARTIAL', 'scope':'p=17, d=3, labeled subsets'}
class Deadline(Exception): pass
def expire(*args): raise Deadline()
signal.signal(signal.SIGALRM, expire)
signal.setitimer(signal.ITIMER_REAL, min(105, max(1, float(params.get('seconds', 103)))))

def bits(n):
    while n:
        b = n & -n
        yield b.bit_length()-1
        n ^= b

def root_catalog():
    g = bytearray(p)
    found = []
    def visit(x, used, plus, minus):
        if x == p:
            found.append(bytes(g))
            return
        options = m & ~(used | plus | minus)
        while options:
            b = options & -options
            options ^= b
            g[x] = b.bit_length()-1
            a, c = plus | b, minus | b
            visit(x+1, used|b, ((a<<1)&m)|(a>>(p-1)), (c>>1)|((c&1)<<(p-1)))
    visit(1,1,2,1<<(p-1))
    return found

def orbit(g):
    inv = bytearray(p)
    for x,z in enumerate(g): inv[z] = x
    ans = set()
    for h in (g,inv):
        for k in range(1,p):
            ki = pow(k,-1,p)
            a = bytes(k*h[x*ki%p]%p for x in range(p))
            ans.update((a,bytes((-z)%p for z in a)))
    return ans

def linear(g): return all(z == g[1]*x%p for x,z in enumerate(g))

def graph(g): return sum(1<<(p*x+z) for x,z in enumerate(g))

lane = sum(1<<(p*x) for x in range(p))
def zrot(q,t):
    top = lane * (((1<<t)-1)<<(p-t))
    return ((q & ~top)<<t) | ((q & top)>>(p-t))

def xrot(q,t):
    s = t*p
    return ((q<<s)&board) | (q>>(area-s))

@functools.lru_cache(maxsize=8192)
def forbidden(q,t):
    h = q | zrot(q,t) | zrot(q,p-t)
    return h | xrot(h,t) | xrot(h,p-t)

def dist(t):
    t %= p
    return min(t,p-t)

dirs = [v for v in itertools.product((-1,0,1), repeat=3) if next((a for a in v if a),0)==1]
assert len(dirs)==13

def validate(rs):
    cells = [(x,y,z) for y,r in enumerate(rs) for x,z in enumerate(r)]
    for v in dirs:
        i = next(k for k in range(3) if v[k]); j,k = [h for h in range(3) if h!=i]
        labels = {((q[j]-v[j]*q[i])%p,(q[k]-v[k]*q[i])%p) for q in cells}
        assert len(labels)==area
    plane = all(rs[y][x] == (rs[0][1]*x+rs[1][0]*y)%p for y in range(p) for x in range(p))
    for b in range(p):
        for a in range(p):
            if not (a or b): continue
            c = (rs[b][a]-rs[0][0])%p
            if all((rs[(y+b)%p][(x+a)%p]-rs[y][x])%p==c for x,y,z in cells): return plane,(a,b,c)
    return plane,None

def run():
    centered = sorted(root_catalog())
    remaining = set(centered)
    assert len(remaining)==len(centered)
    roots = []
    for g in centered:
        if g in remaining:
            group = orbit(g)
            assert min(group)==g and group<=remaining and 64%len(group)==0
            remaining -= group
            roots.append((g,len(group)))
    assert not remaining
    out['orbits'] = [[g.hex(),w] for g,w in roots]
    out['orbit_encoding'] = 'One height per byte, hexadecimal, x increasing from 0. Shard IDs are zero-based indices in this list.'
    translations = [bytes((z+c)%p for z in range(256)) for c in range(p)]
    rows = [g.translate(tab) for g in centered for tab in translations]
    qrows = [graph(r) for r in rows]
    affine = sum(map(linear,centered))
    assert affine==p-3 and all(len({(r[x]+s*x)%p for x in range(p)})==p for r in centered for s in (-1,0,1))
    out['row_counts'] = {'total':len(rows),'affine':p*affine,'centered':len(centered),'nonaffine_centered':len(centered)-affine,'root_orbits':len(roots)}
    nbytes = (len(rows)+7)//8
    columns = [bytearray(nbytes) for _ in range(area)]
    for i,r in enumerate(rows):
        offset,flag = i>>3,1<<(i&7)
        for x,z in enumerate(r): columns[p*x+z][offset] |= flag
    index = [int.from_bytes(v,'little') for v in columns]
    del columns
    allids = (1<<len(rows))-1
    def domain(q,t):
        excluded = 0
        for cell in bits(forbidden(q,t)): excluded |= index[cell]
        return tuple(bits(allids ^ excluded))
    # A direct nine-translate implementation checks the packed mask convention on a legal control.
    control = bytes(2*x%p for x in range(p))
    for t in range(1,p):
        ref = {p*((x+e*t)%p)+(z+c*t)%p for x,z in enumerate(control) for e in (-1,0,1) for c in (-1,0,1)}
        assert set(bits(forbidden(graph(control),dist(t))))==ref
    start = max(0,int(params.get('start',0))); stop = min(len(roots),int(params.get('stop',len(roots))))
    out['requested_interval'] = [start,stop]
    for rid in range(start,stop):
        out['next_shard'] = rid
        g,w = roots[rid]
        half = {t:domain(graph(g),t) for t in range(1,9)}
        ids = [half[dist(y)] for y in range(1,p)]
        graphs = [[qrows[j] for j in a] for a in ids]
        initial = [(1<<len(a))-1 for a in ids]
        rec = {'id':rid,'weight':w,'initial':[len(a) for a in ids],'nodes':0,'completions':0,'planes':0,'periodic':0}
        @functools.lru_cache(maxsize=65536)
        def support(i,k,j):
            bad = forbidden(graphs[i][k],dist(j-i))
            return sum(1<<l for l,q in enumerate(graphs[j]) if q & bad == 0)
        def ac(d,log):
            queue = collections.deque((i,j) for i in range(16) for j in range(16) if i!=j)
            while queue:
                i,j = queue.popleft()
                lost = 0
                for k in bits(d[i]):
                    if not (support(i,k,j)&d[j]): lost |= 1<<k
                if lost:
                    log.append([i+1,j+1,format(lost,'x')]); d[i] ^= lost
                    if not d[i]: return i
                    queue.extend((h,i) for h in range(16) if h!=i and h!=j)
            return None
        def search(d,at_root=False):
            rec['nodes'] += 1
            log = []
            empty = next((i for i in range(16) if not d[i]),None)
            if empty is None: empty = ac(d,log)
            if at_root: rec['post_AC'] = [0]*16 if empty is not None else [a.bit_count() for a in d]
            if empty is not None: return [log,'empty',empty+1]
            choices = [i for i in range(16) if d[i].bit_count()>1]
            if not choices:
                local = [a.bit_length()-1 for a in d]
                rs = [g]+[rows[ids[i][k]] for i,k in enumerate(local)]
                plane,period = validate(rs)
                rec['completions'] += 1; rec['planes'] += int(plane); rec['periodic'] += int(period is not None)
                if period is None and 'aperiodic_witness_rows_hex' not in out: out['aperiodic_witness_rows_hex'] = [r.hex() for r in rs]
                return [log,'leaf',local,period]
            i = min(choices,key=lambda h:(d[h].bit_count(),h))
            children = []
            for k in bits(d[i]):
                child = d.copy(); child[i] = 1<<k
                children.append([k,search(child)])
            return [log,'split',i+1,children]
        tree = search(initial.copy(),True)
        plane_control = sum(all((b+e*g[1]-c)%p for e in (-1,0,1) for c in (-1,0,1)) for b in range(p)) if linear(g) else 0
        assert rec['planes']==plane_control
        raw = json.dumps(tree,separators=(',',':')).encode()
        rec['certificate'] = base64.b64encode(zlib.compress(raw,9)).decode(); rec['sha256_uncompressed'] = hashlib.sha256(raw).hexdigest()
        out['shards'].append(rec); out['next_shard'] = rid+1
        support.cache_clear()
    out['status'] = 'COMPLETE' if start==0 and stop==len(roots) else 'SHARD_INTERVAL_COMPLETE'
    if out['status']=='COMPLETE':
        for key in ('completions','planes','periodic'):
            out['centered_'+key] = sum(s['weight']*s[key] for s in out['shards'])
        out['F3'] = p*out['centered_completions']; out['Per3_direct'] = p*out['centered_periodic']
        out['aperiodic_labeled'] = out['F3']-out['Per3_direct']; out['equals_periodic'] = out['aperiodic_labeled']==0

out['certificate_format'] = 'Base64 of zlib-compressed JSON. Rebuild row IDs in lexicographic centered order, then intercept 0..16. Local bits index the increasing root-compatible IDs for that layer. At a node replay [i,j,lost_hex] in order, checking that each deleted bit has no surviving support in j. Empty gives a wiped layer (the other domains then also close to empty). Split lists every surviving bit once. Leaf gives all singleton indices and one period or null. Nodes count search entries, including the root. Layers are numbered 1..16.'
try:
    run()
except Deadline:
    out['cutoff'] = True
finally:
    signal.setitimer(signal.ITIMER_REAL,0)
    out['summary'] = ('Unrestricted labeled count %d, including %d aperiodic placements.'%(out['F3'],out['aperiodic_labeled'])) if out['status']=='COMPLETE' else ('Closed %d root shards. Global count pending.'%len(out['shards']))
    with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))
