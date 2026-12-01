# MathResearchLab experiment 658965f0-74d9-4a6b-99b2-10d376f0489c
# Unrestricted order-19 row cliques with replay certificates and independent cell DLX
# sha256(code) = 8549ae7886852395500f4759db5f951bc0e185e52ace42e848657c2903f8f479
# parameters: {"seconds": 110, "start": 0, "dlx_all": false}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64, collections, functools, itertools, json, os, signal, zlib
import numpy as np
params = json.load(open(os.environ['MRL_PARAMS']))
p = 19; m = (1<<p)-1; area = p*p; slab = (1<<area)-1
out = {'status':'PARTIAL','scope':'d=3, p=19, labeled boards','shards':[],'proofs':{},'dlx':{}}
class Deadline(Exception): pass
def expire(*args): raise Deadline()
signal.signal(signal.SIGALRM,expire)
signal.setitimer(signal.ITIMER_REAL,min(112,max(1,float(params.get('seconds',110)))))

def bits(mask):
    while mask:
        b = mask & -mask; mask ^= b; yield b.bit_length()-1

def catalog():
    # Expand bitboard DFS frontiers in bounded NumPy batches. Lookup lists contain
    # every set bit in each possible 19-bit domain, ordered by height.
    masks = np.arange(m+1,dtype=np.int32); pc = np.zeros(m+1,dtype=np.uint8)
    for j in range(p): pc += ((masks>>j)&1).astype(np.uint8)
    off = np.cumsum(pc,dtype=np.int32)-pc; cursor = off.copy(); digits = np.empty(int(pc.sum()),dtype=np.uint8)
    for j in range(p):
        ii = masks[(masks & (1<<j)) != 0]; digits[cursor[ii]] = j; cursor[ii] += 1
    powers = np.array([1<<z for z in range(p)],dtype=np.int32); found = set()
    def add(g, expand):
        if g in found: return
        if not expand: found.add(g); return
        for k in range(1,p):
            ki = pow(k,-1,p)
            for a in range(p): found.add(bytes(k*(g[(a+ki*x)%p]-g[a])%p for x in range(p)))
    def bucket(slopes,prefix,expand):
        def roll(q,s):
            s %= p
            return q if not s else ((q<<s)&m)|(q>>(p-s))
        state = [np.zeros(1,dtype=np.int32) for s in slopes]; prefix_word = 0
        for x,z in enumerate(prefix):
            assert all(not (int(q[0]) & (1<<z)) for q in state)
            state = [roll(q|(1<<z),s) for q,s in zip(state,slopes)]; prefix_word |= z<<(5*x)
        def visit(x,state,lo,hi):
            if x == p:
                for l,h in zip(lo.tolist(),hi.tolist()):
                    g = bytes(((l if j<12 else h)>>(5*(j if j<12 else j-12)))&31 for j in range(p)); add(g,expand)
                return
            if len(lo)>48000:
                for i in range(0,len(lo),24000):
                    cut = slice(i,i+24000); visit(x,[q[cut] for q in state],lo[cut],hi[cut])
                return
            occ = state[0].copy()
            for q in state[1:]: occ |= q
            opt = m ^ occ; cnt = pc[opt]; starts = np.cumsum(cnt,dtype=np.int32)-cnt
            parent = np.repeat(np.arange(len(lo),dtype=np.int32),cnt)
            if not len(parent): return
            z = digits[(off[opt]-starts)[parent]+np.arange(len(parent),dtype=np.int32)]
            b = powers[z]; l = lo[parent]; h = hi[parent]; zz = z.astype(np.uint64)
            if x<12: l |= zz << (5*x)
            else: h |= zz << (5*(x-12))
            visit(x+1,[roll(q[parent]|b,s) for q,s in zip(state,slopes)],l,h)
        visit(len(prefix),state,np.array([prefix_word],dtype=np.uint64),np.zeros(1,dtype=np.uint64))
    for slopes,prefix,expand in [((0,1,-1),(0,2),True),((0,1,-1,2),(0,3),True),((0,1,-1,2,3),(0,),False)]:
        bucket(slopes,prefix,expand)
    assert all(g[0] == 0 and all(len({(z-s*x)%p for x,z in enumerate(g)}) == p for s in (-1,0,1)) for g in found)
    return sorted(found)

def images(g, translated):
    inv = bytearray(p)
    for x,z in enumerate(g): inv[z] = x
    for swap,h in enumerate((g,inv)):
        for a in (range(p) if translated else (0,)):
            for k in range(1,p):
                ki = pow(k,-1,p); v = bytes(k*(h[(a+ki*x)%p]-h[a])%p for x in range(p))
                yield v,(swap,a,k,1)
                yield bytes((-z)%p for z in v),(swap,a,k,-1)

def graph(g): return sum(1<<(p*x+z) for x,z in enumerate(g))
lane = sum(1<<(p*x) for x in range(p))
def zrot(q,t):
    top = lane*(((1<<t)-1)<<(p-t)); return ((q & ~top)<<t)|((q & top)>>(p-t))
def xrot(q,t): return ((q<<(p*t))&slab)|(q>>(area-p*t))
@functools.lru_cache(maxsize=32768)
def blocked(q,t):
    h = q|zrot(q,t)|zrot(q,p-t); return h|xrot(h,t)|xrot(h,p-t)
def dist(t):
    t %= p; return min(t,p-t)
dirs = [v for v in itertools.product((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]
assert len(dirs)==13
projection = []
for v in dirs:
    i = next(j for j,h in enumerate(v) if h); j,k = [a for a in range(3) if a!=i]; projection.append((i,j,k,v[j],v[k]))
def columns(x,y,z):
    c = (x,y,z)
    return tuple(1+t*area+p*((c[j]-a*c[i])%p)+(c[k]-b*c[i])%p for t,(i,j,k,a,b) in enumerate(projection))

def classify(rs):
    for i,j,k,a,b in projection:
        labels = set()
        for y,r in enumerate(rs):
            for x,z in enumerate(r):
                c = (x,y,z); labels.add(((c[j]-a*c[i])%p,(c[k]-b*c[i])%p))
        assert len(labels)==area
    plane = all(z == (rs[0][1]*x+rs[1][0]*y)%p for y,r in enumerate(rs) for x,z in enumerate(r))
    if plane: return 1,1
    for b,a in itertools.product(range(p),repeat=2):
        if not (a or b): continue
        c = rs[b][a]
        if all((rs[(y+b)%p][(x+a)%p]-z)%p==c for y,r in enumerate(rs) for x,z in enumerate(r)): return 0,1
    return 0,0

def row_engine(centered):
    translations = [bytes((v+c)%p for v in range(256)) for c in range(p)]
    @functools.lru_cache(maxsize=16384)
    def row(j): return centered[j//p].translate(translations[j%p])
    arr = np.frombuffer(b''.join(centered),dtype=np.uint8).reshape(-1,p); offsets = np.arange(p,dtype=np.uint8)
    index = []
    for x in range(p):
        values = (arr[:,x,None]+offsets)%p
        for z in range(p): index.append(int.from_bytes(np.packbits(values==z,bitorder='little').tobytes(),'little'))
    allids = (1<<(p*len(centered)))-1
    def domain(q,t):
        excluded = 0
        for i in bits(blocked(q,t)): excluded |= index[i]
        return tuple(bits(allids ^ excluded))
    control = bytes(2*x%p for x in range(p))
    for t in range(1,p):
        assert set(bits(blocked(graph(control),dist(t)))) == {p*((x+e*t)%p)+(z+c*t)%p for x,z in enumerate(control) for e in (-1,0,1) for c in (-1,0,1)}
    def solve(g):
        half = {t:domain(graph(g),t) for t in range(1,10)}; ids = [half[dist(y)] for y in range(1,p)]
        graphs = [[graph(row(j)) for j in js] for js in ids]; initial = [(1<<len(js))-1 for js in ids]; n = len(ids)
        @functools.lru_cache(maxsize=65536)
        def support(i,k,j):
            bad = blocked(graphs[i][k],dist(i-j)); return sum(1<<h for h,q in enumerate(graphs[j]) if not (bad&q))
        def lost(d,i,j): return sum(1<<k for k in bits(d[i]) if not (support(i,k,j)&d[j]))
        post = []; nodes = 0; sample = []
        def search(d,root=False):
            nonlocal nodes
            nodes += 1; log = []; queue = collections.deque(sorted(((i,j) for i in range(n) for j in range(n) if i!=j),key=lambda ij:d[ij[1]].bit_count()))
            while all(d) and queue:
                i,j = queue.popleft(); gone = lost(d,i,j)
                if gone:
                    log.append(i*n+j); d[i] ^= gone
                    queue.extend((h,i) for h in range(n) if h!=i and h!=j)
            if root: post.extend(q.bit_count() for q in d)
            if not all(d): return [log,'E',d.index(0)]
            cand = [i for i,q in enumerate(d) if q.bit_count()>1]
            if not cand: return [log,'L',[q.bit_length()-1 for q in d]]
            i = min(cand,key=lambda j:d[j].bit_count()); kids = []
            for k in bits(d[i]):
                child = d.copy(); child[i]=1<<k; kids.append([k,search(child)])
            return [log,'B',i,kids]
        tree = search(initial.copy(),True)
        def replay(d,node):
            log,tag = node[:2]
            for arc in log:
                i,j = divmod(arc,n); assert i!=j; gone = lost(d,i,j); assert gone; d[i] ^= gone
            if tag=='E':
                assert d[node[2]]==0; return (0,0,0)
            if tag=='L':
                assert d==[1<<k for k in node[2]]
                rs = [g]+[row(ids[i][k]) for i,k in enumerate(node[2])]; plane,per = classify(rs)
                if not per and not sample: sample.extend(r.hex() for r in rs)
                return (1,plane,per)
            assert tag=='B'; i,kids = node[2:]; assert [k for k,ch in kids]==list(bits(d[i])); nums = [0,0,0]
            for k,ch in kids:
                child=d.copy(); child[i]=1<<k
                for j,v in enumerate(replay(child,ch)): nums[j]+=v
            return nums
        counts = replay(initial.copy(),tree); support.cache_clear()
        affine = all(z==x*g[1]%p for x,z in enumerate(g)); a=g[1]
        plane_control = sum(all((b+e*a-c)%p for e in (-1,0,1) for c in (-1,0,1)) for b in range(p)) if affine else 0
        assert counts[1]==plane_control
        data = json.dumps(tree,separators=(',',':')).encode()
        return {'counts':counts,'initial':[len(js) for js in ids],'post_AC':post,'nodes':nodes,'replayed':True,'certificate':base64.b64encode(zlib.compress(data,6)).decode(),'aperiodic_witness':sample or None}
    return solve

class DLX:
    def __init__(self):
        n = len(dirs)*area; self.base=n+1; self.L=[(i-1)%(n+1) for i in range(n+1)]; self.R=[(i+1)%(n+1) for i in range(n+1)]
        self.U=list(range(n+1)); self.D=self.U.copy(); self.C=self.U.copy(); self.signatures=[]; self.vert=dirs.index((0,0,1)); self.vcols=[]
        for y,x,z in itertools.product(range(p),repeat=3):
            cols=columns(x,y,z); first=len(self.C); self.signatures.append(sum(1<<c for c in cols))
            if z==0: self.vcols.append(cols[self.vert])
            for t,c in enumerate(cols):
                h=len(self.C); up=self.U[c]; self.L.append(first+(t-1)%13); self.R.append(first+(t+1)%13); self.C.append(c)
                self.U.append(up); self.D.append(c); self.D[up]=h; self.U[c]=h
    def change(self,cell,undo):
        L,R,U,D,C=self.L,self.R,self.U,self.D,self.C; first=self.base+13*cell
        for h in (range(first+12,first-1,-1) if undo else range(first,first+13)):
            c=C[h]
            if undo:
                i=U[c]
                while i!=c:
                    j=L[i]
                    while j!=i:
                        D[U[j]]=j; U[D[j]]=j; j=L[j]
                    i=U[i]
                R[L[c]]=c; L[R[c]]=c
            else:
                assert R[L[c]]==c and L[R[c]]==c
                R[L[c]]=R[c]; L[R[c]]=L[c]; i=D[c]
                while i!=c:
                    j=R[i]
                    while j!=i:
                        D[U[j]]=D[j]; U[D[j]]=U[j]; j=R[j]
                    i=D[i]
    def cells(self,c):
        i=self.D[c]
        while i!=c:
            yield (i-self.base)//13; i=self.D[i]
    def cover_root(self,g):
        root=[p*x+z for x,z in enumerate(g)]
        for cell in root: self.change(cell,False)
        cache={}; dom=[]; nodes=0
        for y in range(1,p):
            allowed=tuple(sum(1<<(cell%p) for cell in self.cells(self.vcols[p*y+x])) for x in range(p))
            if allowed not in cache:
                patterns=[]; pattern=bytearray(p)
                def gen(x,used,up,down):
                    if x==p: patterns.append(bytes(pattern)); return
                    opts=allowed[x] & ~(used|up|down)
                    while opts:
                        b=opts & -opts; opts^=b; pattern[x]=b.bit_length()-1; a=up|b; c=down|b
                        gen(x+1,used|b,((a<<1)&m)|(a>>(p-1)),(c>>1)|((c&1)<<(p-1)))
                gen(0,0,0,0); cache[allowed]=patterns
            layer=[]
            for r in cache[allowed]:
                cells=tuple(y*area+x*p+z for x,z in enumerate(r)); sig=0
                for cell in cells: sig |= self.signatures[cell]
                assert sig.bit_count()==13*p; layer.append((cells,sig))
            dom.append(layer)
            if not layer: break
        def solve(ds):
            nonlocal nodes
            nodes+=1
            if not ds:
                assert self.R[0]==0; return 1
            if any(not layer for layer in ds): return 0
            # Here support means disjointness of actual DLX column sets.
            order=sorted(range(len(ds)),key=lambda i:len(ds[i])); ds=ds.copy()
            for i in order:
                for j in order:
                    if i==j: continue
                    ds[i]=[(cs,s) for cs,s in ds[i] if any(not (s&t) for _,t in ds[j])]
                    if not ds[i]: return 0
            i=min(range(len(ds)),key=lambda i:len(ds[i])); options=ds.pop(i); total=0
            for cells,sig in options:
                left=[[(cs,t) for cs,t in layer if not (t&sig)] for layer in ds]
                if any(not layer for layer in left): continue
                for cell in cells: self.change(cell,False)
                total+=solve(left)
                for cell in reversed(cells): self.change(cell,True)
            return total
        count=solve(dom)
        for cell in reversed(root): self.change(cell,True)
        return {'centered_completions':count,'nodes':nodes}

def run():
    centered=catalog(); affine=sum(all(z==x*g[1]%p for x,z in enumerate(g)) for g in centered); assert affine==16
    left=set(centered); roots=[]
    for g in centered:
        if g in left:
            orb={h for h,_ in images(g,False)}; assert orb<=left and 72%len(orb)==0; left-=orb; roots.append((g,len(orb)))
    assert not left
    out['catalog']={'legal_rows':p*len(centered),'centered':len(centered),'centered_affine':affine,'root_orbits_order_72':len(roots)}
    out['roots']=[[g.hex(),w] for g,w in roots]
    rootid={g:i for i,(g,w) in enumerate(roots)}; assigned=set(); jobs=[]
    for i,(g,w) in enumerate(roots):
        if i in assigned: continue
        transfers={}
        for h,op in images(g,True):
            if h in rootid: transfers.setdefault(rootid[h],op)
        assert not (assigned & transfers.keys()); assigned.update(transfers); jobs.append((i,transfers))
    assert assigned==set(range(len(roots)))
    start=max(0,int(params.get('start',0))); stop=min(len(roots),int(params.get('stop',len(roots)))); requested=set(range(start,stop)); out['requested_interval']=[start,stop]
    out['certificate_format']='Each proof uses the listed order-72 representative, rows sorted by centered bytes then intercept 0..18. In layer y=1..18 local bits index increasing compatible row IDs. Inflate base64/zlib JSON. At each logged arc divmod(arc,18)=(i,j), delete all options of zero support in j, using zero-based layers. E records an empty domain, B partitions a domain over the listed bits, L specifies all singleton indices. Each transferred shard lists (swap,a,k,e) mapping the proof root h (inverted first if swap) to e*k*(h(a+x/k)-h(a)). Counts are ordered completions, planes, periodic.'
    solve=row_engine(centered); live=[]; finished=set(); totals=[0,0,0]
    for base,ops in jobs:
        members=sorted(requested & ops.keys())
        if not members: continue
        out['current_row_proof']=base; proof=solve(roots[base][0]); out['proofs'][str(base)]=proof
        for i in members:
            w=roots[i][1]; counts=proof['counts']; out['shards'].append({'id':i,'weight':w,'proof_root':base,'transfer':ops[i],'completions':counts[0],'planes':counts[1],'periodic':counts[2]}); finished.add(i)
            for j,v in enumerate(counts): totals[j]+=w*v
        if all(proof['post_AC']) or params.get('dlx_all',False): live.append((base,members))
    assert finished==requested; out['row_interval_status']='COMPLETE'; out['interval_centered_counts']=totals
    if len(finished)==len(roots):
        assert totals[1]==168; out.update(F3=p*totals[0],Per3_direct=p*totals[2],aperiodic=p*(totals[0]-totals[2]))
    matrix=DLX(); control=[y*area+x*p+(2*x+4*y)%p for y,x in itertools.product(range(p),repeat=2)]
    for c in control: matrix.change(c,False)
    assert matrix.R[0]==0
    for c in reversed(control): matrix.change(c,True)
    assert all(sum(1 for _ in matrix.cells(c))==p for c in range(1,matrix.base))
    cross=0
    for base,members in live:
        out['current_dlx_proof']=base; r=matrix.cover_root(roots[base][0]); r['shards']=members; out['dlx'][str(base)]=r
        assert r['centered_completions']==out['proofs'][str(base)]['counts'][0]
        cross+=sum(roots[i][1] for i in members)*r['centered_completions']
    assert cross==totals[0]; out['DLX_weighted_centered']=cross; out['dlx_scope']='All requested order-72 shards with nonempty post-AC domains, via the recorded isometries; all shards if dlx_all=true.'
    out['status']='COMPLETE' if len(finished)==len(roots) else 'SHARD_INTERVAL_COMPLETE'
try:
    run()
except Deadline:
    out['cutoff']=True
finally:
    signal.setitimer(signal.ITIMER_REAL,0)
    out['summary']='Closed %d order-72 shards. F3=%s, periodic=%s, aperiodic=%s. DLX weighted centered count=%s. Status %s.' % (len(out['shards']),out.get('F3','pending'),out.get('Per3_direct','pending'),out.get('aperiodic','pending'),out.get('DLX_weighted_centered','pending'),out['status'])
    with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))