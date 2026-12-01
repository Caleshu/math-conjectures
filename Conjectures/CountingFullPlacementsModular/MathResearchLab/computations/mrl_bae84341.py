# MathResearchLab experiment bae84341-fe05-4d95-9a6e-e83377f28cf8
# Periodic counts by quotient direction and unrestricted centered count at order eleven
# sha256(code) = 194b884de1637406a0b46de31cc856892cdbb02f93f92dd6b1ee6e7d5ee45c99
# parameters: {"primes": [11, 13, 29], "seconds": 102, "class_seconds": 8}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from collections import Counter
from itertools import permutations, product
from math import factorial

params = json.load(open(os.environ['MRL_PARAMS']))
end = time.monotonic()+min(107,float(params.get('seconds',102)))
class Cutoff(Exception):
    pass

def norm(v,p):
    v = tuple(t%p for t in v)
    a = next(t for t in v if t)
    return tuple(t*pow(a,-1,p)%p for t in v)

def action_orbit(v,p):
    return {norm(tuple(a*b for a,b in zip(w,e)),p) for w in permutations(v) for e in product((-1,1),repeat=3)}

def geometry(p):
    lines = {(1,i,j) for i in range(p) for j in range(p)} | {(0,1,j) for j in range(p)} | {(0,0,1)}
    attack = {norm(v,p) for v in product((-1,0,1),repeat=3) if any(v)}
    assert len(attack)==13
    def safe(n):
        return all(sum(a*b for a,b in zip(n,v))%p for v in attack)
    normal_orbits = []
    unseen = set(lines)
    while unseen:
        n = min(unseen)
        orb = action_orbit(n,p)
        unseen -= orb
        if safe(n):
            assert all(safe(w) for w in orb)
            normal_orbits.append([n,len(orb)])
    planes = sum(z for n,z in normal_orbits)
    assert planes==(p-5)*(p-7)
    classes = []
    unseen = lines-attack
    while unseen:
        u = min(unseen)
        orb = action_orbit(u,p)
        assert orb<=unseen
        unseen -= orb
        i = next(i for i,t in enumerate(u) if t)
        indices = [j for j in range(3) if j!=i]
        def project(v):
            return tuple((v[j]-v[i]*u[j])%p for j in indices)
        slopes = {norm(project(v),p) for v in attack}
        # Use a quotient basis containing a forbidden direction as the vertical.
        vert = min(slopes)
        horiz = next(w for w in sorted(slopes) if w!=vert)
        def det(a,b):
            return (a[0]*b[1]-a[1]*b[0])%p
        # If w=X*horiz+Y*vert, slope Y/X=det(horiz,w)/det(w,vert).
        finite = sorted(det(horiz,w)*pow(det(w,vert),-1,p)%p for w in slopes if w!=vert)
        assert 0 in finite and len(finite)+1==len(slopes)
        classes.append({'u':u,'weight':len(orb),'finite_slopes':finite,'vertical':True,'size':len(slopes)})
    assert sum(c['weight'] for c in classes)==p*p+p-12
    return planes,normal_orbits,classes

# Bitset Algorithm X. Every column has one lane, one bit for each of its p options.
def cover(p,ks,deadline,collect=False):
    width=p+1
    ncols=p*(1+len(ks))
    unit=((1<<(width*ncols))-1)//((1<<width)-1)
    guard=unit<<p
    mask=(1<<p)-1
    members=[[] for _ in range(ncols)]
    groups=[0]*ncols
    columns=[]
    hits=[]
    for x,y in product(range(p),repeat=2):
        cs=[x]+[p*(j+1)+(y-k*x)%p for j,k in enumerate(ks)]
        bits=sum(1<<(width*c+len(members[c])) for c in cs)
        i=p*x+y
        for c in cs:
            members[c].append(i)
            groups[c]|=bits
        columns.append(cs)
        hits.append(sum(1<<(width*c+p) for c in cs))
    clear=[]
    for cs in columns:
        bad=0
        for c in cs:
            bad|=groups[c]
        clear.append(~bad)
    assert all(len(m)==p for m in members)
    live=unit*mask
    row=[0]*p
    count=nodes=0
    solutions=[]
    linear=set()
    finished=[]
    def dfs(live,need):
        nonlocal count,nodes
        nodes+=1
        if nodes%1024==0 and time.monotonic()>=deadline:
            raise Cutoff
        if not need:
            count+=1
            a=row[1]
            if all(y==a*x%p for x,y in enumerate(row)):
                linear.add(a)
            if collect:
                solutions.append(tuple(row))
            return
        work=live
        while True:
            less=(work|guard)-unit
            empty=need & ~less
            if empty:
                break
            work &= less
        c=((empty & -empty).bit_length()-1)//width
        opts=(live>>(width*c))&mask
        while opts:
            b=opts & -opts
            opts-=b
            i=members[c][b.bit_length()-1]
            x,y=divmod(i,p)
            row[x]=y
            dfs(live & clear[i],need ^ hits[i])
    status='EXHAUSTED'
    try:
        for a in range(p):
            if a in ks:
                continue
            if time.monotonic()>=deadline:
                raise Cutoff
            i=p+a
            row[1]=a
            dfs(live & clear[0] & clear[i],guard ^ hits[0] ^ hits[i])
            finished.append(a)
    except Cutoff:
        status='PARTIAL'
    if status=='EXHAUSTED':
        assert linear==set(range(p))-set(ks)
    return {'status':status,'centered_found':count,'nodes':nodes,'finished_f1':finished,'affine_found':sorted(linear)},solutions

sanity,_=cover(5,[0],end)
assert sanity['status']=='EXHAUSTED' and sanity['centered_found']==factorial(4)
sanity2,_=cover(5,[0,1,4],end)
assert sanity2['status']=='EXHAUSTED' and sanity2['centered_found']==2
primes=list(dict.fromkeys([11]+list(params.get('primes',[11,13,29]))))
assert set(primes)<={11,13,29}
ans={'primes':{},'sanity_centered_counts':[sanity['centered_found'],sanity2['centered_found']]}
for p in primes:
    planes,normal_orbits,classes=geometry(p)
    if p==11:
        sl,rows=cover(p,[0,1,p-1],end,True)
        nonlinear=[r for r in rows if any(y!=r[1]*x%p for x,y in enumerate(r))]
        classified=sl['status']=='EXHAUSTED' and not nonlinear
        ans['unrestricted_11']={'status':'EXHAUSTED' if classified else 'PARTIAL','slice_search':sl,'nonlinear_slice_witness':next(iter(nonlinear),None),'valid_centered_plane_orbits':normal_orbits,'C0':planes if classified else None,'F3':p*planes if classified else None,'labeled_with_nonzero_period':p*planes if classified else None}
    distribution=Counter()
    for c in classes:
        distribution[c['size']]+=c['weight']
    # Identical slope lists have literally identical quotient cover problems.
    cache={}
    weighted=0
    weighted_lower=0
    complete=True
    filt=params.get('only_u',None)
    for c in sorted(classes,key=lambda c:(-c['size'],c['u'])):
        ks=tuple(c['finite_slopes'])
        if ks not in cache and time.monotonic()<end and (filt is None or list(c['u']) in filt):
            limit=min(end,time.monotonic()+float(params.get('class_seconds',8)))
            cache[ks]=cover(p,ks,limit)[0]
        rec=cache.get(ks,{'status':'PENDING','centered_found':0})
        c['search']=rec
        # Distinct centered affine graphs are known even if the search stops early.
        affine=p-len(ks)
        lower=rec['centered_found']+affine-len(rec.get('affine_found',[]))
        weighted_lower+=c['weight']*p*lower
        if rec['status']=='EXHAUSTED':
            c['T']=p*rec['centered_found']
            weighted+=c['weight']*c['T']
        else:
            c['T']=None
            complete=False
    correction=p*p*planes
    value=weighted-correction if complete else None
    ans['primes'][p]={'status':'EXHAUSTED' if complete else 'PARTIAL','slope_size_distribution':dict(distribution),'orbits':classes,'centered_planes':planes,'overcount_subtracted':correction,'periodic_labeled':value,'periodic_lower_bound':weighted_lower-correction,'at_least_196968':value>=196968 if p==29 and complete else None}
    if p==11 and complete and ans['unrestricted_11']['status']=='EXHAUSTED':
        assert value==ans['unrestricted_11']['F3']
ans['summary']='Quotient counts are exact for EXHAUSTED orbits. Unfinished orbits have T=null. The separate origin-centered slice test determines whether the unrestricted order-eleven classification closed.'
with open('result.json','w') as out:
    json.dump(ans,out,separators=(',',':'))