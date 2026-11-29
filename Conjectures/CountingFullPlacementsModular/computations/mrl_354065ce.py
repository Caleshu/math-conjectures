# MathResearchLab experiment 354065ce-17c2-4289-9e6a-74d02d4d6785
# Resumable exact covers for full cones and quadratic-residue cones
# sha256(code) = 977cb22dc1ab3874113437789db4e23e80b27fbc6439c4a0234b51f53b3964a3
# parameters: {"seconds": 94, "jobs": [[23, 0], [23, 1], [29, 1], [29, 0], [31, 0], [37, 0], [41, 0], [43, 0], [47, 0]]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import product, permutations
from collections import defaultdict
import numpy as np
params=json.load(open(os.environ['MRL_PARAMS']))
start=time.monotonic(); end=start+min(100,params.get('seconds',94))
D=((1,0),(0,1),(1,1),(1,-1))

def verify(f,p):
    assert len(f)==p and all(len(r)==p and all(type(z) is int and 0<=z<p for z in r) for r in f)
    checks=0
    for dx,dy in D:
        for k in range(p):
            x,y=(0,k) if dx else (k,0)
            for c in (-1,0,1):
                assert len({(f[(y+t*dy)%p][(x+t*dx)%p]-c*t)%p for t in range(p)})==p
                checks+=1
    # Enumerate every unordered pair once in blocks. In balanced residues, the nonzero magnitudes of an attack are equal.
    q=np.array([(x,y,z) for y,r in enumerate(f) for x,z in enumerate(r)],dtype=np.int32); N=len(q); pairs=0; ids=np.arange(N)
    for i in range(0,N,24):
        rows=ids[i:i+24]; diff=np.abs((q[None,:,:]-q[rows,None,:]+p//2)%p-p//2)
        top=diff.max(axis=2); mask=ids[None,:]>rows[:,None]; pairs+=int(mask.sum())
        assert not np.any(mask & np.all((diff==0)|(diff==top[:,:,None]),axis=2))
    assert pairs==N*(N-1)//2
    periods=[]; a=np.array(f); gradients=[]
    for dx,dy in D[:2]: gradients.append(len(np.unique((np.roll(a,(-dy,-dx),(0,1))-a)%p)))
    for dy in range(p):
        for dx in range(p):
            dz=(f[dy][dx]-f[0][0])%p
            if np.all((np.roll(a,(-dy,-dx),(0,1))-a)%p==dz): periods.append([dx,dy,dz])
    non=sum(any((z-r[0]-x*(r[1]-r[0]))%p for x,z in enumerate(r)) for r in f)
    return dict(line_checks=checks,pair_checks=pairs,attacks=0,gradient_range_sizes=gradients,nonplanar=max(gradients)>1,nonaffine_slices=non,stabilizer=periods)

def rooted(f):
    p=23; cells=[(x,y,z) for y,r in enumerate(f) for x,z in enumerate(r)]
    for P in permutations(range(3)):
        g=[[0]*p for _ in range(p)]
        for q in cells: g[q[P[1]]][q[P[0]]]=q[P[2]]
        for y,r in enumerate(g):
            for x,z in enumerate(r):
                for h in range(1,p):
                    for sign in (1,-1):
                        m=sign*pow(h,-1,p); b=m*(r[(x+h)%p]-z)%p; t=m*(r[(x+2*h)%p]-z)%p
                        if b in (3,4) and t not in {0,2,p-2,b-1,b,b+1,2*b} and (b,t) not in {(4,7),(4,1)}:
                            return [[m*(g[(y+h*j)%p][(x+h*i)%p]-z)%p for i in range(p)] for j in range(p)]
    return None

def job(p,half,state,deadline):
    Q={i*i%p for i in range(1,p)}; ns=next(i for i in range(1,p) if i not in Q); scales=[1,ns] if half else [1]; H=sorted(Q) if half else list(range(1,p))
    def canon(v):
        u=next(x%p for x in v if x%p); inv=pow(u,-1,p); return tuple(x*inv%p for x in v)
    V=sorted({canon(v) for v in product((-1,0,1),repeat=3) if any(v)})
    pg=[(1,x,y) for x in range(p) for y in range(p)]+[(0,1,x) for x in range(p)]+[(0,0,1)]
    rays=[v for v in pg if v not in V]; points=[tuple(k*x%p for x in v) for v in rays for k in scales]
    assert len(V)==13 and len(points)==len(scales)*(p*p+p+1-13)
    # Quotient coordinates are obtained by killing the first nonzero coordinate of v. The leading quotient coordinate supplies the coset bit.
    proj=[]
    for v in V:
        i=next(i for i,x in enumerate(v) if x); j,k=[s for s in range(3) if s!=i]; proj.append((i,j,k,v[j],v[k]))
    rowcols=[]; columns={}; masks=[]
    for r,w in enumerate(points):
        entry=[]
        for d,(i,j,k,a,b) in enumerate(proj):
            u=(w[j]-a*w[i])%p; v=(w[k]-b*w[i])%p; lead=u or v; assert lead
            direction=v*pow(u,-1,p)%p if u else p
            key=(d,direction,int(half and lead not in Q))
            if key not in columns: columns[key]=len(masks); masks.append(0)
            c=columns[key]; masks[c]|=1<<r; entry.append(c)
        rowcols.append(entry)
    width=13*(p+1)*len(scales); assert len(masks)==width
    colbits=[sum(1<<c for c in entry) for entry in rowcols]; conflicts=[]
    for entry in rowcols:
        mask=0
        for c in entry: mask|=masks[c]
        conflicts.append(mask)
    allcols=(1<<width)-1; allrows=(1<<len(points))-1
    def check_rows(rs):
        used=0
        for r in rs:
            assert used & colbits[r]==0; used|=colbits[r]
        assert used==allcols and len(rs)==len(scales)*(p+1)
    planes=[(a,b) for a in range(p) for b in range(p) if all((a*x+b*y-c)%p for x,y in D for c in (-1,0,1))]
    plane_rows=set()
    for a,b in planes:
        rs=tuple(i for i,(x,y,z) in enumerate(points) if (a*x+b*y-z)%p==0); check_rows(rs); plane_rows.add(rs)
    assert len(plane_rows)==len(planes) and (p!=23 or len(planes)==288)
    def materialize(rs):
        f=[[None]*p for _ in range(p)]; f[0][0]=0
        for r in rs:
            x,y,z=points[r]
            for h in H:
                xx,yy=h*x%p,h*y%p; assert f[yy][xx] is None; f[yy][xx]=h*z%p
        return f
    def inspect(rs):
        check_rows(rs); f=materialize(rs); audit=verify(f,p); assert audit['nonplanar']
        full=not half or all((r^1) in set_rs for set_rs in [set(rs)] for r in rs)
        hit=dict(array_yx=f,audit=audit,rows=list(rs),category='full_nonplane' if full else 'qr_only')
        if p==23 and len(audit['stabilizer'])==1:
            g=rooted(f)
            if g is not None: hit.update(rooted_array_yx=g,root=g[0][:3],rooted_audit=verify(g,p))
        return hit
    # Plant one independently constructed QR cylinder at 29. Slopes with the same character signature are candidates; exact cover and both attack tests decide acceptance.
    seed_hit=None; seed_rows=None
    if half and p==29:
        signatures={}
        for a,b in planes:
            key=tuple((a*x+b*y-c)%p in Q for x,y in D for c in (-1,0,1))
            if key not in signatures: signatures[key]=(a,b); continue
            A,B=signatures[key]
            def height(x,y):
                m=((a-A)*x+(b-B)*y)%p
                return ((A*x+B*y) if m==0 or m in Q else (a*x+b*y))%p
            seed_rows=tuple(i for i,(x,y,z) in enumerate(points) if z==height(x,y)); seed_hit=inspect(seed_rows)
            assert seed_hit['category']=='qr_only' and len(seed_hit['audit']['stabilizer'])==p
            break
        assert seed_hit is not None,'QR cylinder positive control failed'
    stack=state['frontier'][:] if state else [[]]; counts=(state['dfs_counts'].copy() if state else dict(plane=0,full_nonplane=0,qr_only=0)); nodes=state['nodes'] if state else 0
    seen_seed=state['seen_control'] if state else False; prior_ap=state.get('aperiodic_found',False) if state else False; new_hits=[]
    while stack and time.monotonic()<deadline:
        path=stack.pop(); nodes+=1; left=allcols; avail=allrows
        for r in path:
            assert avail>>r&1; left^=colbits[r]; avail &= ~conflicts[r]
        if not left:
            rs=tuple(sorted(path))
            if rs in plane_rows: counts['plane']+=1
            elif rs==seed_rows: seen_seed=True; counts['qr_only']+=1
            else:
                hit=inspect(rs); counts[hit['category']]+=1; new_hits.append(hit); prior_ap |= len(hit['audit']['stabilizer'])==1
            continue
        rest=left; best=len(points)+1; choices=0
        while rest:
            bit=rest & -rest; rest^=bit; opts=masks[bit.bit_length()-1]&avail; n=opts.bit_count()
            if n<best:
                best=n; choices=opts
                if n==0: break
        while choices:
            bit=choices & -choices; choices^=bit; stack.append(path+[bit.bit_length()-1])
    complete=not stack
    if complete: assert counts['plane']==len(planes) and (seed_hit is None or seen_seed)
    lower=dict(counts); lower['plane']=len(planes); lower['qr_only']+=int(seed_hit is not None and not seen_seed)
    full=lower['plane']+lower['full_nonplane']; total=full+lower['qr_only']
    return dict(status='EXHAUSTED' if complete else 'PARTIAL',rows=len(points),columns=width,rows_per_cover=len(scales)*(p+1),plane_count_exact=len(planes),total_exact=total if complete else None,full_including_planes_exact=full if complete else None,qr_only_exact=lower['qr_only'] if complete else None,distinct_lower_bounds=dict(total=total,full_including_planes=full,**lower),aperiodic_exists=True if prior_ap else (False if complete else None),new_nonplanar_covers=new_hits,control_cylinder=seed_hit,resume=dict(frontier=stack,dfs_counts=counts,nodes=nodes,seen_control=seen_seed,aperiodic_found=prior_ap))

schedule=params.get('jobs',[[23,0],[23,1],[29,1],[29,0],[31,0],[37,0],[41,0],[43,0],[47,0]])
states=params.get('resume',{}); reports={}; resume=dict(states)
for i,(p,half) in enumerate(schedule):
    assert (half==0 and p in (23,29,31,37,41,43,47)) or (half==1 and p in (23,29))
    tag=f'{p}-{half}'; now=time.monotonic()
    if now>=end-2: reports[tag]={'status':'DEFERRED'}; continue
    limit=now+(end-now)/(len(schedule)-i)
    report=job(p,bool(half),states.get(tag),limit); resume[tag]=report.pop('resume'); reports[tag]=report
result=dict(summary='Exact cone-cover counts are present only for exhausted jobs. All plane counts use direct enumeration of admissible normals.',jobs=reports,resume=resume)
with open('result.json','w') as out: json.dump(result,out)
