# MathResearchLab experiment 0ba21b8d-6d0e-41ef-b490-e4e3d7d99104
# Cube-symmetry validation and bounded central searches through order 40
# sha256(code) = 469c72a0062f2a45d83047d5e83c4c1ddb7cc6ddab60fefb384c9f33951cce7f
# parameters: {"wall_seconds": 110, "control_seconds": 9}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools, json, math, os, time
from collections import Counter
from pathlib import Path
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
end = start + min(112.0,float(params.get('wall_seconds',110)))
dirs = [v for v in itertools.product((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]
assert len(dirs)==13

def verify(h):
    n=len(h)
    assert all(len(row)==n and all(0<=z<n for z in row) for row in h)
    for v in dirs:
        pivot=next(j for j in range(3) if v[j])
        a,b=[j for j in range(3) if j!=pivot]
        used=set()
        for x,row in enumerate(h):
            for y,z in enumerate(row):
                p=(x,y,z)
                key=(p[a]-v[a]*p[pivot],p[b]-v[b]*p[pivot])
                if key in used: return False
                used.add(key)
    return True

def cells(h):
    return tuple((x,y,z) for x,row in enumerate(h) for y,z in enumerate(row))

group=list(itertools.product(itertools.permutations(range(3)),itertools.product((1,-1),repeat=3)))
identity=((0,1,2),(1,1,1))
inversion=((0,1,2),(-1,-1,-1))
def transform(points,n,g):
    perm,sign=g
    h=[[-1]*n for _ in range(n)]
    for p in points:
        x,y,z=(p[j] if s==1 else n-1-p[j] for j,s in zip(perm,sign))
        assert h[x][y]==-1
        h[x][y]=z
    return tuple(map(tuple,h))

def affine_validation(n,reported_total):
    # A vertical direction cannot attack a graph. For any other modular direction,
    # a unit coefficient on the line parameter rules out all nonzero steps.
    family=set()
    for a,b in itertools.product(range(n),repeat=2):
        if any(math.gcd(a*u+b*v-w,n)!=1 for u,v,w in dirs if u or v): continue
        for c in range(n):
            h=tuple(tuple((a*x+b*y+c)%n for y in range(n)) for x in range(n))
            assert verify(h)
            family.add(h)
    left=set(family)
    records=[]
    while left:
        h=min(left)
        pts=cells(h)
        acts=[transform(pts,n,g) for g in group]
        orbit=set(acts)
        stabilizer=[g for g,k in zip(group,acts) if k==h]
        assert orbit<=left and len(orbit)*len(stabilizer)==48
        left-=orbit
        b=(h[0][1]-h[0][0])%n
        a=(h[1][0]-h[0][0])%n
        records.append({'abc':[a,b,h[0][0]],'size':len(orbit),'stabilizer':stabilizer})
    sizes=Counter(q['size'] for q in records)
    # Check order three explicitly among the 48 signed permutations. Flips on a
    # coordinate 3-cycle have product +1 exactly when its cube is the identity.
    has_three=any(perm in ((1,2,0),(2,0,1)) and math.prod(s)==1 for q in records for perm,s in q['stabilizer'])
    central=sum(all(h[n-1-x][n-1-y]==n-1-z for x,row in enumerate(h) for y,z in enumerate(row)) for h in family)
    return {'verified_placements':len(family),'equals_supplied_total':len(family)==reported_total,'orbits':records,'size_histogram':dict(sizes),'number_central':central,'any_order_three_stabilizer':has_three,'predicted_sizes_match':dict(sizes)==({48:5,24:1} if n==11 else {48:12,24:2}),'predicted_stabilizers_match':all(set(q['stabilizer']) in ({identity},{inversion},{identity,inversion}) and identity in q['stabilizer'] for q in records)}

def attack(p,q):
    delta={abs(a-b) for a,b in zip(p,q) if a!=b}
    return len(delta)==1

def cyclic(n):
    survivors=[]
    for i in (0,1):
        ok=[]
        for z in range(n):
            p=(i,i,z); q=(i,z,i)
            if p==q or not attack(p,q): ok.append(z)
        survivors.append(ok)
    assert survivors==[[0],[1]] and attack((0,0,0),(1,1,1))
    return {'status':'INFEASIBLE','exhausted':True,'allowed_heights_over_00_and_11':survivors}

class Limit(Exception): pass
class Found(Exception): pass

def central_search(n,seconds,enumerate_all):
    t0=time.monotonic(); deadline=t0+max(0,seconds)
    full=(1<<n)-1; mid=n//2; c=n-1
    layers={}; nodes=0; count=0; witness=None; complete=False
    def tick():
        nonlocal nodes
        nodes+=1
        if nodes%128==1 and time.monotonic()>=deadline: raise Limit
    def reflected(row): return tuple(c-z for z in reversed(row))
    def compatible(p,q,s):
        for r,z in enumerate(p):
            for j in (r-s,r,r+s):
                if 0<=j<n and abs(z-q[j]) in (0,s): return False
        return True
    def extend(x):
        nonlocal count,witness
        tick()
        if x==n:
            h=tuple(layers[j] for j in range(n))
            assert verify(h) and all(reflected(h[j])==h[c-j] for j in range(n))
            count+=1
            if witness is None: witness=h
            if not enumerate_all: raise Found
            return
        dom=[full]*n
        for i,p in layers.items():
            s=x-i
            for r in range(n):
                mask=1<<p[r]
                if r>=s: mask|=1<<p[r-s]
                if r+s<n: mask|=1<<p[r+s]
                dom[r]&=~(mask|(mask<<s)|(mask>>s))
        if any(not d for d in dom): return
        row=[-1]*n
        def fill(r,cols,d1,d2,hits):
            tick()
            if r==n:
                if hits!=3: return
                p=tuple(row); q=reflected(p); j=c-x
                if not compatible(p,q,x-j): return
                layers[x]=p; layers[j]=q
                extend(x+1)
                del layers[j],layers[x]
                return
            avail=dom[r]&~(cols|d1|d2)
            while avail:
                b=avail&-avail; avail-=b; z=b.bit_length()-1; row[r]=z
                fill(r+1,cols|b,((d1|b)<<1)&full,(d2|b)>>1,hits|int(r==z)|(2*int(r+z==c)))
        fill(0,0,0,0,0)
    def centre(r,row,cols,minus,plus):
        tick()
        if r==mid:
            layers[mid]=tuple(row); extend(mid+1); del layers[mid]; return
        rr=c-r
        free=full&~cols
        while free:
            b=free&-free; free-=b; z=b.bit_length()-1; zz=c-z
            if z==zz or cols&(1<<zz): continue
            a,b1=r-z+c,rr-zz+c; e,f=r+z,rr+zz
            dm=(1<<a)|(1<<b1); dp=(1<<e)|(1<<f)
            if a==b1 or e==f or dm&minus or dp&plus: continue
            row[r]=z; row[rr]=zz
            centre(r+1,row,cols|(1<<z)|(1<<zz),minus|dm,plus|dp)
    try:
        if n%2:
            row=[-1]*n; row[mid]=mid
            centre(0,row,1<<mid,1<<c,1<<c)
        else: extend(mid)
        complete=True
    except (Found,Limit): pass
    return {'status':'FEASIBLE' if count else ('INFEASIBLE' if complete else 'UNKNOWN'),'exhausted':complete,'solutions_seen':count,'nodes':nodes,'seconds':round(time.monotonic()-t0,4),'raw_direction_classes_checked_per_witness':13 if count else 0,'h':witness}

orders=params.get('orders',[n for n in range(15,41) if math.gcd(n,210)>1])
assert all(15<=n<=40 and math.gcd(n,210)>1 for n in orders)
out={'summary':'Direct orbit decompositions, exact cyclic exclusions and bounded central searches. UNKNOWN means the central search stopped before exhaustion.','affine_validation':{},'central_controls':{},'central':{},'cyclic':{n:cyclic(n) for n in orders}}
def save(): Path('result.json').write_text(json.dumps(out))
save()
assert verify(((0,),)) and not verify(((0,1),(1,0)))
for n,total,expected in ((11,264,24),(13,624,48)):
    out['affine_validation'][n]=affine_validation(n,total)
    row=central_search(n,min(float(params.get('control_seconds',9)),max(0,end-time.monotonic())),True)
    row['expected']=expected
    row['count_matches']=row['solutions_seen']==expected if row['exhausted'] else None
    out['central_controls'][n]=row
    save()
for j,n in enumerate(orders):
    seconds=max(0,(end-time.monotonic()-0.6)/(len(orders)-j))
    out['central'][n]=central_search(n,seconds,False)
    save()
out['wall_seconds']=round(time.monotonic()-start,4)
save()