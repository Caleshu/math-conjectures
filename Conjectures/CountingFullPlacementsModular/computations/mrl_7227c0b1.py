# MathResearchLab experiment 7227c0b1-9661-41c0-8106-6e2cfec90a17
# Origin-centred order-23 census and completion search
# sha256(code) = b281a7d3552464b186a1aaa524d8e3918de9361d0a3ddd5b91f4d37801cd76a5
# parameters: {"p": 23, "mode": "decide", "start": 0, "seconds": 104, "tuple_cap": 256, "candidate_cap": 100000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import hashlib
import time
from collections import Counter
from functools import lru_cache
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
p = int(params.get('p', 23))
mode = params.get('mode', 'decide')
assert (p in (11, 13, 23) and mode in ('census', 'nine', 'slice', 'both', 'decide')) or (p == 29 and mode == 'positive')
h = (p-1)//2
end = time.monotonic() + min(108, float(params.get('seconds', 104)))
cap = int(params.get('candidate_cap', 100000))
full = (1 << p)-1
out = {'summary':'Search in progress', 'p':p, 'mode':mode, 'status':'OPEN', 'shards':[]}
class Stop(Exception): pass
def clock():
    if time.monotonic() >= end: raise Stop('internal deadline')
def bits(m):
    while m:
        b = m & -m
        yield b.bit_length()-1
        m ^= b
def rot(m,k):
    k %= p
    return ((m << k) | (m >> (p-k))) & full
pair = [(1 << i) | (1 << (-i % p)) for i in range(p)]
def extend(a): return bytes([0, *a, *((-y)%p for y in reversed(a))])
def neg(g): return bytes((-g[-x % p])%p for x in range(p))
def linear(g): return all(g[t] == t*g[1]%p for t in range(p))
def legal(g): return all(len({(y+s*x)%p for x,y in enumerate(g)}) == p for s in (-1,0,1))
def digest(rows): return hashlib.sha256(json.dumps([list(r) for r in rows],separators=(',',':')).encode('ascii')).hexdigest()

def census():
    leaves = []
    prefix = bytearray(h)
    first_counts = {}
    def visit(t, used, plus, minus):
        if t == h+1:
            leaves.append(bytes(prefix)); return
        choices = full & ~(used | rot(plus,-t) | rot(minus,t))
        for y in bits(choices):
            prefix[t-1] = y
            visit(t+1, used|pair[y], plus|pair[(y+t)%p], minus|pair[(y-t)%p])
        if t <= 4: clock()
    for y in range(2,p-1):
        prefix[0] = y
        before = len(leaves)
        visit(2, 1|pair[y], 1|pair[(y+1)%p], 1|pair[y-1])
        first_counts[y] = len(leaves)-before
    seeds = sorted(leaves)
    pending = set(seeds)
    assert len(pending) == len(seeds)
    reps, weights = [], []
    hist = {'linear':Counter(), 'nonlinear':Counter()}
    rays = Counter()
    inv = [0]+[pow(t,-1,p) for t in range(1,p)]
    for a in seeds:
        if a not in pending: continue
        clock(); f = extend(a); assert legal(f)
        fi = bytearray(p)
        for x,y in enumerate(f): fi[y] = x
        orbit = {bytes(sign*k*g[t*inv[k]%p]%p for t in range(1,h+1)) for g in (f,fi) for sign in (1,-1) for k in range(1,h+1)}
        assert min(orbit) == a and orbit <= pending
        pending.difference_update(orbit)
        reps.append(a); weights.append(len(orbit))
        r = len({a[t-1]*inv[t]%p for t in range(1,h+1)})
        hist['linear' if r==1 else 'nonlinear'][len(orbit)] += 1
        rays[r] += len(orbit)
    assert not pending and sum(weights) == len(seeds) == sum(first_counts.values()) and rays[1] == p-3
    if p == 23:
        assert hist['linear'] == {4:5} and set(hist['nonlinear']) <= {11,22,44}
    sha = digest(reps)
    if 'expected_sha256' in params: assert sha == params['expected_sha256']
    # A shard can validate the ordering locally even before an external digest is supplied.
    assert reps == sorted(set(reps)) and digest(sorted(reps)) == sha
    out['census'] = {'seeds':len(seeds),'linear':rays[1],'orbits':len(reps),'orbit_weight_sum':sum(weights),'orbit_sizes':hist,'labelled_ray_counts':rays,'by_first_value':first_counts,'sha256':sha,'serialization':'SHA-256 of compact ASCII JSON array of sorted positive-half arrays, zero-based orbit indices'}
    return seeds,reps,weights

E = [(1,0,0),(0,1,0),(0,0,1)]
def cross(a,b): return tuple((a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3])%p for i in range(3))
def dot(a,b): return sum(x*y for x,y in zip(a,b))%p
def norm(a):
    inv = pow(next(x for x in a if x%p)%p,-1,p)
    return tuple(x*inv%p for x in a)
V = sorted({norm(v) for v in product((-1,0,1), repeat=3) if any(v)})
assert len(V)==13
basis = [(E[0],E[1]),(E[1],E[2]),(E[0],E[2])]
names = ['z=0','x=0','y=0']
for i,j in ((0,1),(0,2),(1,2)):
    for s in (1,-1):
        u = tuple(E[i][k]+s*E[j][k] for k in range(3))
        basis.append((u,E[3-i-j])); names.append('xyz'[j]+'='+('' if s==1 else '-')+'xyz'[i])
normal = [cross(u,v) for u,v in basis]
piv = [(u.index(1),v.index(1)) for u,v in basis]
assert all(norm(cross(a,b)) in V for i,a in enumerate(normal) for b in normal[:i])
def cell(i,t,y):
    u,v = basis[i]
    return tuple((t*a+y*b)%p for a,b in zip(u,v))
def linekey(a,v):
    k = next(i for i in range(3) if v[i]); assert v[k]==1
    return tuple((a[j]-a[k]*v[j])%p for j in range(3) if j!=k)
def verify(S):
    assert len(S)==p*p and (0,0,0) in S and all(tuple(-x%p for x in a) in S for a in S)
    for v in V: assert len({linekey(a,v) for a in S})==p*p

def sections(S):
    rows=[]
    for i,n in enumerate(normal):
        u,v=piv[i]; g=bytearray(p); seen=set()
        for a in S:
            if dot(a,n)==0:
                assert a[u] not in seen
                seen.add(a[u]); g[a[u]]=a[v]
        assert len(seen)==p and legal(g) and g==neg(g)
        rows.append(bytes(g[1:h+1]))
    return rows

@lru_cache(maxsize=None)
def shadows(i,t,y,j):
    # Signed target half-cells hit from the source pair. The negative source has the same signed image.
    a=cell(i,t,y); n=normal[j]; u,w=piv[j]; level=dot(n,a)
    assert level!=0
    hit=set()
    for v in V:
        d=dot(n,v)
        if not d: continue
        k=level*pow(d,-1,p)%p
        b=(a[u]-k*v[u])%p; c=(a[w]-k*v[w])%p
        if b>h: b,c=p-b,-c%p
        if b and c not in (0,b,p-b): hit.add((b,c))
    return hit
@lru_cache(maxsize=8192)
def loads(i,a):
    C=Counter()
    for t,y in enumerate(a,1):
        q=cell(i,t,y)
        for line in {norm(cross(q,v)) for v in V}: C[line]+=1
    return C

def nine_engine(seeds):
    index={a:i for i,a in enumerate(seeds)}
    allmask=(1<<len(seeds))-1
    linmask=sum(1<<i for i,a in enumerate(seeds) if linear(extend(a)))
    occ=[[0]*p for _ in range(h+1)]
    for k,a in enumerate(seeds):
        for t,y in enumerate(a,1): occ[t][y] |= 1<<k
    @lru_cache(maxsize=12288)
    def forbidden_cell(i,t,y,j):
        m=0
        for u,w in shadows(i,t,y,j): m |= occ[u][w]
        return m
    @lru_cache(maxsize=16384)
    def allowed(i,k,j):
        bad=0
        for t,y in enumerate(seeds[k],1): bad |= forbidden_cell(i,t,y,j)
        return allmask & ~bad
    def run(a,rec,retain):
        root=index[a]; selected={0:root}; saved=[]
        rec.update(all_linear=0,nonlinear=0,examples=[],complete=False)
        def visit(dom,load):
            clock()
            if not dom:
                if load is None: rec['all_linear']+=1; return
                rec['nonlinear']+=1
                tup=tuple(seeds[selected[j]] for j in range(9))
                if len(rec['examples'])<5: rec['examples'].append([list(b) for b in tup])
                if retain and len(saved)<=int(params.get('tuple_cap',256)): saved.append(tup)
                return
            j=min(dom,key=lambda j:dom[j].bit_count()); choices=dom[j]
            if len(dom)==1 and load is None:
                rec['all_linear']+=(choices&linmask).bit_count(); choices &= ~linmask
            for k in bits(choices):
                rest={l:m&allowed(j,k,l) for l,m in dom.items() if l!=j}
                if any(m==0 for m in rest.values()): continue
                nxt=load
                if load is not None or not ((linmask>>k)&1):
                    if load is None:
                        nxt=Counter()
                        for l,b in selected.items(): nxt.update(loads(l,seeds[b]))
                    else: nxt=load.copy()
                    nxt.update(loads(j,seeds[k]))
                    if max(nxt.values())>h: continue
                selected[j]=k; visit(rest,nxt); del selected[j]
        visit({j:allowed(0,root,j) for j in range(1,9)},None if (linmask>>root)&1 else loads(0,a))
        rec['complete']=True
        return saved
    return run

# A height is a permutation g with cells (x,g[x],c). A reflected height uses neg(g).
def band(y,k): return (1<<y)|(1<<((y+k)%p))|(1<<((y-k)%p))
bands=[[band(y,k) for y in range(p)] for k in range(p)]
def compatible(g,b,k):
    k%=p
    for x,y in enumerate(g):
        mask=bands[k][y]
        if any((mask>>b[r%p])&1 for r in (x,x-k,x+k)): return False
    return True

def heights(f,c,pins,prefer=None):
    twice=2*c%p; near={0,twice,-twice%p}
    dom=[]
    for x in range(p):
        ban=0
        for r in (x,x-c,x+c): ban |= bands[c][f[r%p]]
        if 2*x%p in near:
            for y in range(p):
                if 2*y%p in near: ban |= 1<<y
        m=full&~ban
        if x in pins: m &= 1<<pins[x]
        dom.append(m)
    vals=bytearray(p); calls=0
    def dfs(rows,d):
        nonlocal calls
        calls+=1
        if calls%256==1: clock()
        if not rows:
            yield bytes(vals); return
        x=min(rows,key=lambda r:d[r].bit_count()); rest=tuple(r for r in rows if r!=x)
        m=d[x]; first=0 if prefer is None else (1<<prefer[x])&m
        for group in (first,m&~first):
            for y in bits(group):
                vals[x]=y; nxt=d.copy()
                for r in rest:
                    ban=bands[(r-x)%p][y]
                    if (r+x)%p in near: ban |= bands[twice][-y%p]
                    nxt[r] &= ~ban
                    if not nxt[r]: break
                else: yield from dfs(rest,nxt)
    yield from dfs(tuple(range(p)),dom)

def make_pins(tup):
    pins=[{} for _ in range(h+1)]
    if tup is None: return pins
    for j,a in enumerate(tup[1:],1):
        for t,y in enumerate(extend(a)):
            x,b,c=cell(j,t,y)
            if 1<=c<=h:
                assert x not in pins[c]; pins[c][x]=b
    assert all(len(d)==8 for d in pins[1:])
    return pins

def fresh_stats(): return {'A':0,'B':0,'planes':0,'completions':0,'profiles':Counter(),'examples':[]}
def inspect(gs,stats,expected=None):
    S={(x,y,c) for c,g in gs.items() for x,y in enumerate(g)}
    S.update(tuple(-z%p for z in a) for a in list(S)); verify(S)
    tup=sections(S)
    if expected is not None: assert list(expected)==tup
    pr=''.join('1' if linear(extend(a)) else '0' for a in tup)
    key='A' if '0' in pr[:3] else 'B' if '0' in pr else 'planes'
    if key=='planes':
        # Direct plane test, independent of the nine-linear implication.
        dirs=[(x,y,z) for x,y,z in S if (x,y,z)!=(0,0,0)]
        n=next(cross(dirs[0],q) for q in dirs if any(cross(dirs[0],q)))
        assert all(dot(n,q)==0 for q in S)
    stats[key]+=1; stats['completions']+=1; stats['profiles'][pr]+=1
    if key!='planes' and len(stats['examples'])<2:
        stats['examples'].append({'profile':pr,'heights_0_through_h':[list(gs[c]) for c in range(h+1)]})

def slice_run(a,tup,stats,detail):
    f=extend(a); pins=make_pins(tup); cand={}; size=detail.setdefault('height_sizes',{}); detail['complete']=False
    affine=linear(f) and tup is None
    cache_count=0
    for c in range(1,h+1):
        clock(); L=[]
        if affine and c>1:
            inv=pow(c,-1,p)
            stream=(bytes(c*g[x*inv%p]%p for x in range(p)) for g in cand[1])
        else: stream=heights(f,c,pins[c])
        for g in stream:
            L.append(g)
            if len(L)+cache_count>cap: raise Stop('height candidate storage limit')
            if len(L)%256==0: clock()
        cand[c]=L; cache_count+=len(L); size[c]=len(L)
        if not L and 'first_empty' not in detail: detail['first_empty']=c
        if not L and tup is not None:
            detail['complete']=True; return
    if 'first_empty' in detail: detail['complete']=True; return
    chosen={0:f}
    def visit(dom):
        clock()
        if not dom: inspect(chosen,stats,tup); return
        c=min(dom,key=lambda i:len(dom[i]))
        for g in dom[c]:
            clock(); opposite=neg(g); rest={}
            for d,L in dom.items():
                if c==d: continue
                keep=[]
                for ix,b in enumerate(L):
                    if ix%128==0: clock()
                    if compatible(b,g,d-c) and compatible(b,opposite,d+c): keep.append(b)
                if not keep: break
                rest[d]=keep
            else:
                chosen[c]=g; visit(rest); del chosen[c]
    visit(cand); detail['complete']=True

# Construct a concrete positive control when the handoff supplies no coordinates.
def positive():
    sq={x*x%p for x in range(1,p)}; assert p-1 in sq
    def dots(a,b): return tuple((z-a*x-b*y)%p for x,y,z in V)
    slopes=[(a,b,dots(a,b)) for a,b in product(range(p),repeat=2) if all(dots(a,b))]
    pair_slopes=next(((a,b,u,v) for i,(a,b,s) in enumerate(slopes) for u,v,t in slopes[:i] if all((x in sq)==(y in sq) for x,y in zip(s,t))),None)
    assert pair_slopes is not None
    a,b,u,v=pair_slopes
    S=set()
    for x,y in product(range(p),repeat=2):
        m=(a*x+b*y)%p; n=(u*x+v*y)%p
        S.add((x,y,m if (m-n)%p in sq else n))
    verify(S); tup=sections(S); assert any(not linear(extend(s)) for s in tup)
    ld=Counter()
    for i,s in enumerate(tup):
        ld.update(loads(i,s))
        for j in range(i):
            cells=set(enumerate(tup[j],1))
            assert all(not (shadows(i,t,y,j)&cells) for t,y in enumerate(s,1))
    assert max(ld.values())<=h
    gs={0:extend(tup[0])}
    for c in range(1,h+1):
        preferred=bytes(y for x,y,z in sorted(S) if z==c)
        g=next(heights(gs[0],c,{},preferred)); assert g==preferred
        assert all(compatible(g,b,c-d) and compatible(g,neg(b),c+d) for d,b in gs.items() if d)
        gs[c]=g
    stats=fresh_stats(); inspect(gs,stats,tup)
    out.update(summary='Verified QR-switch witness retained by both searches',status='COMPLETE',slopes=pair_slopes,centre=[0,0,0],nine_tuple_retained=True,slice_value_order='known witness first, unrestricted row domains',control=stats)

try:
    if mode=='positive': positive()
    else:
        seeds,reps,weights=census()
        start=int(params.get('start',0)); stop=min(len(reps),int(params.get('stop',len(reps))))
        assert 0<=start<=stop<=len(reps)
        out.update(interval=[start,stop],planned_weight=sum(weights[start:stop]),section_order=names)
        if mode=='census': out.update(summary='Seed census and orbit reconciliation complete',status='COMPLETE')
        else:
            nine=nine_engine(seeds) if mode!='slice' else None
            for k in range(start,stop):
                clock(); a=reps[k]; w=weights[k]
                rec={'orbit':k,'weight':w,'complete':False}; out['shards'].append(rec)
                if mode!='slice':
                    nr={}; rec['nine']=nr; kept=nine(a,nr,mode=='decide')
                    nr['weighted_all_linear']=w*nr['all_linear']; nr['weighted_nonlinear']=w*nr['nonlinear']
                if mode in ('slice','both','decide'):
                    stats=fresh_stats(); rec['slice']=stats
                    if mode!='decide' or len(kept)!=nr['nonlinear'] or len(kept)>int(params.get('tuple_cap',256)):
                        det={}; rec['unpinned']=det; slice_run(a,None,stats,det)
                    else:
                        rec['pinned_tuples_complete']=0
                        for tup in kept:
                            det={}; slice_run(a,tup,stats,det); rec['pinned_tuples_complete']+=1
                    rec['weighted_A']=w*stats['A']; rec['weighted_B']=w*stats['B']
                    if 'unpinned' in rec:
                        pr=stats['profiles']
                        rec['rep_lambda_x_zero']=sum(n for s,n in pr.items() if s[1]=='0')
                        rec['rep_lambda_y_zero']=sum(n for s,n in pr.items() if s[2]=='0')
                        rec['twice_weighted_z_linear_x_nonlinear']=w*sum(n*s[1:3].count('0') for s,n in pr.items() if s[0]=='1')
                        rec['twice_weighted_z_nonlinear_x_linear']=w*sum(n*s[1:3].count('1') for s,n in pr.items() if s[0]=='0')
                rec['complete']=True
            out.update(summary='Requested orbit interval exhausted',status='COMPLETE')
except Stop as e:
    out.update(summary='Partial search. Only completed orbit intervals enter the totals.',status='OPEN',stop_reason=str(e))

if mode not in ('positive','census') and 'interval' in out:
    rows=out['shards']; done=[r for r in rows if r['complete']]; nine_done=[r for r in rows if r.get('nine',{}).get('complete')]
    wsum=sum(r['weight'] for r in done); lo,hi=out['interval']
    assert [r['orbit'] for r in done]==list(range(lo,lo+len(done))) and wsum==sum(weights[lo:lo+len(done)])
    out.update(completed_interval=[lo,lo+len(done)],completed_weight=wsum,unresolved_interval_weight=out['planned_weight']-wsum)
    if mode!='slice':
        al=sum(r['nine']['weighted_all_linear'] for r in nine_done); nl=sum(r['nine']['weighted_nonlinear'] for r in nine_done)
        out['nine_totals']={'completed_interval':[lo,lo+len(nine_done)],'weight':sum(r['weight'] for r in nine_done),'weighted_all_linear':al,'weighted_nonlinear':nl}
        if lo==0 and len(nine_done)==len(reps) and p==23: assert al==2329632
    if mode!='nine':
        totals={k:sum(r['weighted_'+k] for r in done) for k in ('A','B')}
        out['contributions']=totals
        ud=[r for r in done if 'unpinned' in r]; empt=[r for r in ud if 'first_empty' in r['unpinned']]
        out['unpinned_totals']={'empty_height_orbits':len(empt),'empty_height_weight':sum(r['weight'] for r in empt),'completed_orbits':len(ud),'weight':sum(r['weight'] for r in ud),'weighted_planes':sum(r['weight']*r['slice']['planes'] for r in ud),'weighted_completions':sum(r['weight']*r['slice']['completions'] for r in ud)}
        if lo==0 and len(ud)==len(reps):
            assert sum(r['twice_weighted_z_linear_x_nonlinear'] for r in ud)==sum(r['twice_weighted_z_nonlinear_x_linear'] for r in ud)
            assert out['unpinned_totals']['weighted_planes']=={11:24,13:48,23:288}[p]
        if lo==0 and len(done)==len(reps):
            assert wsum==len(seeds)
            out['c0']=sum(totals.values())
            if p in (11,13): assert out['c0']==0
            out['summary']='All seed orbits exhausted for the nonlinear-section count'
    elif p==23 and lo==0 and len(done)==len(reps) and out['nine_totals']['weighted_nonlinear']==0:
        assert wsum==len(seeds); out.update(c0=0,summary='No compatible tuple with a nonlinear section; the supplied nine-linear exhaustion closes the count')
with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))