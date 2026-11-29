# MathResearchLab experiment 3a90149e-9b2e-4c27-927f-bee2c7c60a51
# Periodic line sum and independent cell exact cover
# sha256(code) = e11ccba593c307ec4ca6a9e4e7213e31ad81578e18bc93c9ac836cb0ecc7ca48
# parameters: {"seconds": 104, "mode": "both", "start": 0}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import collections, itertools, json, os, signal
params = json.load(open(os.environ['MRL_PARAMS']))
p = 17
N = p*p
M = (1<<p)-1
slab = (1<<N)-1
out = {'summary':'Pending','quotient_status':'PENDING','cover_status':'PENDING','quotient_orbits':[],'cover_shards':[]}
class Deadline(Exception): pass
def expire(*args): raise Deadline()
signal.signal(signal.SIGALRM,expire)
signal.setitimer(signal.ITIMER_REAL,min(106,max(1,float(params.get('seconds',104)))))

def norm(v):
    k = pow(next(t%p for t in v if t%p),-1,p)
    return tuple(k*a%p for a in v)
attack = sorted({norm(v) for v in itertools.product((-1,0,1),repeat=3) if any(v)})
assert len(attack)==13

def signed_orbit(u):
    return {norm(tuple(a*b for a,b in zip(v,s))) for v in itertools.permutations(u) for s in itertools.product((-1,1),repeat=3)}

def project(u,v):
    i = next(j for j,t in enumerate(u) if t); a,b = [j for j in range(3) if j!=i]
    return (v[a]-v[i]*u[a])%p,(v[b]-v[i]*u[b])%p

def slope_data(u):
    slopes = set()
    for v in attack:
        x,z = project(u,v)
        assert x or z
        slopes.add(z*pow(x,-1,p)%p if x else p)
    assert p in slopes
    finite = sorted(slopes-{p}); classes = collections.Counter()
    for a in range(p):
        if a not in finite: classes[tuple(pow((a-s)%p,8,p) for s in finite)] += 1
    return finite,sum(v*(v-1)//2 for v in classes.values())

def quotient_count(F):
    # Given a chosen height at x, precompute forbidden heights a distance d away.
    bad = [[sum(1<<v for v in {(z+d*s)%p for s in F}) for z in range(p)] for d in range(p)]
    nodes = 0; slopes_found = set(); values = [0]*p
    def visit(todo,dom):
        nonlocal nodes
        nodes += 1
        if not todo:
            if all(values[x]==x*values[1]%p for x in range(p)): slopes_found.add(values[1])
            return 1
        x = min(todo,key=lambda i:dom[i].bit_count()); left = tuple(i for i in todo if i!=x)
        opts = dom[x]; total = 0
        while opts:
            bit = opts & -opts; opts ^= bit; z = bit.bit_length()-1; values[x] = z
            new = dom.copy()
            for i in left:
                new[i] &= ~bad[(i-x)%p][z]
                if new[i]==0: break
            else: total += visit(left,new)
        return total
    centered = visit(tuple(range(1,p)),[M & ~bad[d][0] for d in range(p)])
    assert slopes_found==set(range(p))-set(F)
    return p*centered,nodes

def quotient():
    points = {(1,a,b) for a in range(p) for b in range(p)}|{(0,1,a) for a in range(p)}|{(0,0,1)}
    points -= set(attack); assert len(points)==294
    data = {u:slope_data(u) for u in points}
    critical = set.union(*(signed_orbit(u) for u in ((0,1,2),(1,1,2),(1,1,3))))
    small = {u for u,(f,r) in data.items() if len(f)+1==8}
    out['all_line_data'] = [[*u,len(data[u][0])+1,data[u][1]] for u in sorted(points)]
    hist = collections.Counter(len(f)+1 for f,r in data.values())
    out['size_histogram'] = dict(sorted(hist.items())); out['minimum_size'] = min(hist)
    out['critical_orbits_exact'] = critical==small and len(small)==36
    out['no_size_nine'] = hist[9]==0; out['all_R_zero'] = all(r==0 for f,r in data.values())
    total = 0; left = points.copy()
    while left:
        u = min(left); orb = signed_orbit(u); assert orb<=left
        f,r = data[u]; assert all((len(data[v][0]),data[v][1])==(len(f),r) for v in orb)
        T,nodes = quotient_count(f); total += len(orb)*T
        out['quotient_orbits'].append({'u':u,'members':sorted(orb),'finite_slopes':f,'R':r,'T_each':T,'nodes':nodes,'only_lines':T==p*(p-len(f))})
        left -= orb
    normals = [(a,b) for a in range(p) for b in range(p) if all((z-a*x-b*y)%p for x,y,z in attack)]
    out['sum_T'] = total; out['centered_plane_count'] = len(normals); out['correction'] = N*len(normals)
    out['Per3'] = total-out['correction']; out['quotient_status'] = 'COMPLETE'

# Actual dancing links. Each cell has 13 horizontally linked nodes, one in each of its line columns.
class DLX:
    def __init__(self,inc,ncols):
        self.L = [(i-1)%(ncols+1) for i in range(ncols+1)]; self.R = [(i+1)%(ncols+1) for i in range(ncols+1)]
        self.U = list(range(ncols+1)); self.D = self.U.copy(); self.C = self.U.copy(); self.base = ncols+1
        for cols in inc:
            first = len(self.C)
            for t,c in enumerate(cols):
                k = len(self.C); up = self.U[c]
                self.L.append(first+(t-1)%13); self.R.append(first+(t+1)%13); self.C.append(c)
                self.U.append(up); self.D.append(c); self.D[up] = k; self.U[c] = k
    def change(self,cell,undo):
        L,R,U,D,C = self.L,self.R,self.U,self.D,self.C
        k = self.base+13*cell
        if not undo:
            for h in range(k,k+13):
                c = C[h]; assert R[L[c]]==c
                R[L[c]] = R[c]; L[R[c]] = L[c]; i = D[c]
                while i!=c:
                    j = R[i]
                    while j!=i:
                        D[U[j]] = D[j]; U[D[j]] = U[j]; j = R[j]
                    i = D[i]
        else:
            for h in reversed(range(k,k+13)):
                c = C[h]; i = U[c]
                while i!=c:
                    j = L[i]
                    while j!=i:
                        D[U[j]] = j; U[D[j]] = j; j = L[j]
                    i = U[i]
                R[L[c]] = c; L[R[c]] = c
    def candidates(self,c):
        i = self.D[c]
        while i!=c:
            yield (i-self.base)//13
            i = self.D[i]

def root_images(row):
    ans = set()
    for swap in (False,True):
        for sx in range(1,p):
            for sz in (sx,-sx):
                a = bytearray(p)
                for x,z in enumerate(row):
                    i,j = (z,x) if swap else (x,z)
                    a[sx*i%p] = sz*j%p
                ans.add(bytes(a))
    return ans

def cover():
    size = p**3; universe = (1<<size)-1; ncols = 13*N
    linebits = [0]*(ncols+1); inc = []
    for y,x,z in itertools.product(range(p),repeat=3):
        cell = len(inc); cols = []
        for d,v in enumerate(attack):
            a,b = project(v,(x,y,z)); c = 1+d*N+a*p+b
            linebits[c] |= 1<<cell; cols.append(c)
        inc.append(cols)
    assert all(b.bit_count()==p for b in linebits[1:])
    kill = []
    for cols in inc:
        mask = 0
        for c in cols: mask |= linebits[c]
        kill.append(mask)
    vertical = attack.index((0,0,1)); dlx = DLX(inc,ncols)
    # On the vertical line through the origin, vertical translations identify its 17 choices. Fix cell 0.
    local = [slab & ~mask for mask in kill[:N]]; centered = {}; row = bytearray(p)
    def layers(x,free,pattern):
        if x==p:
            centered[bytes(row)] = pattern
            return
        opts = (free>>(p*x))&M
        while opts:
            bit = opts & -opts; opts ^= bit; z = bit.bit_length()-1; row[x] = z; j = p*x+z
            layers(x+1,free&local[j],pattern|(1<<j))
    layers(1,local[0],1)
    top = sum(1<<(p*x+p-1) for x in range(p)); catalog = []
    for q in centered.values():
        orig = q
        for _ in range(p):
            catalog.append(q); q = ((q&~top)<<1)|((q&top)>>(p-1))
        assert q==orig
    remaining = set(centered); roots = []
    for row0 in sorted(centered):
        if row0 in remaining:
            orb = root_images(row0); assert orb<=remaining
            roots.append((row0,len(orb))); remaining -= orb
    assert not remaining
    # Exercise reversible cover/uncover on a known legal plane before counting shards.
    plane = [y*N+x*p+(2*x+4*y)%p for y in range(p) for x in range(p)]
    assert len({c for i in plane for c in inc[i]})==ncols
    for i in plane: dlx.change(i,False)
    assert dlx.R[0]==0
    for i in reversed(plane): dlx.change(i,True)
    assert all(len(list(dlx.candidates(c)))==p for c in range(1,ncols+1))
    out['cover_catalog'] = {'layers':len(catalog),'centered':len(centered),'orbits':len(roots),'columns':ncols,'cells':size}
    start = max(0,int(params.get('start',0))); stop = min(len(roots),int(params.get('stop',len(roots))))
    out['cover_interval'] = [start,stop]
    for rid in range(start,stop):
        out['cover_next_shard'] = rid
        g,w = roots[rid]; queens = [x*p+z for x,z in enumerate(g)]
        free = universe
        for i in queens: free &= ~kill[i]
        domains = {}; cache = {}; dead = None
        for y in range(1,p):
            blocked = slab ^ ((free>>(N*y))&slab)
            if blocked not in cache: cache[blocked] = [q for q in catalog if not q&blocked]
            domains[y] = cache[blocked]
            if not domains[y]: dead = y; break
        nodes = 0
        def search(available,dom):
            nonlocal nodes
            if not dom:
                assert dlx.R[0]==0
                return 1
            reduced = {}
            for y,patterns in dom.items():
                blocked = slab ^ ((available>>(N*y))&slab)
                good = [q for q in patterns if not q&blocked]
                if not good: return 0
                reduced[y] = good
            y = min(reduced,key=lambda i:(len(reduced[i]),i)); patterns = reduced.pop(y)
            def fill(x,avail,opts):
                nonlocal nodes
                if x==p: return search(avail,reduced)
                groups = {}
                for q in opts:
                    z = ((q>>(p*x))&M).bit_length()-1
                    groups.setdefault(z,[]).append(q)
                col = inc[y*N+x*p][vertical]; total = 0
                candidates = list(dlx.candidates(col)); supported = [i for i in candidates if i%p in groups]
                assert len(supported)==len(groups)
                for i in supported:
                    nodes += 1; dlx.change(i,False)
                    total += fill(x+1,avail&~kill[i],groups[i%p]); dlx.change(i,True)
                return total
            return fill(0,available,patterns)
        if dead is None:
            for i in queens: dlx.change(i,False)
            count = search(free,domains)
            for i in reversed(queens): dlx.change(i,True)
        else: count = 0
        out['cover_shards'].append({'id':rid,'root_hex':g.hex(),'weight':w,'empty_layer':dead,'dlx_cell_branches':nodes,'count':count})
        out['cover_next_shard'] = rid+1
    out['cover_status'] = 'COMPLETE' if start==0 and stop==len(roots) else 'SHARD_INTERVAL_COMPLETE'
    if out['cover_status']=='COMPLETE':
        out['centered_DLX'] = sum(s['weight']*s['count'] for s in out['cover_shards']); out['F3_DLX'] = p*out['centered_DLX']
        if 'Per3' in out:
            out['aperiodic_labeled'] = out['F3_DLX']-out['Per3']; assert out['aperiodic_labeled']>=0
            out['equals_periodic'] = out['aperiodic_labeled']==0

try:
    mode = params.get('mode','both'); assert mode in ('both','quotient','cover')
    if mode in ('both','quotient'): quotient()
    if mode in ('both','cover'): cover()
except Deadline:
    out['cutoff'] = True
finally:
    signal.setitimer(signal.ITIMER_REAL,0)
    out['summary'] = 'Periodic line sum '+str(out.get('Per3','pending'))+'. Independent labeled exact-cover count '+str(out.get('F3_DLX','pending'))+'.'
    with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))
