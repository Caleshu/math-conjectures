# MathResearchLab experiment 1c120027-a98e-43c6-b752-de8f8efaeab1
# Noncollinear first-point shards with independent labelled reconciliation
# sha256(code) = 0664f44a5d798a1d6e15d122cd5870d901b35b2c66a8df13afd6433ab23056ea
# parameters: {"root_start": 0, "root_stop": 20, "seconds": 106, "solver_seconds": 3}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from ortools.sat.python import cp_model

params = json.load(open(os.environ['MRL_PARAMS']))
p=23; h=11; end=time.monotonic()+min(109,float(params.get('seconds',106)))
class Deadline(Exception): pass
def clock():
    if time.monotonic()>=end: raise Deadline()
def bits(s):
    while s:
        b=s&-s; yield b.bit_length()-1; s^=b
def mask(xs): return sum(1<<x for x in set(xs))
P=[(1,i,j) for i in range(p) for j in range(p)]+[(0,1,j) for j in range(p)]+[(0,0,1)]
ids={a:i for i,a in enumerate(P)}; B=len(P); ALL=(1<<B)-1
inv=[0]+[pow(i,-1,p) for i in range(1,p)]
def idx(a):
    a=tuple(x%p for x in a); k=inv[next(x for x in a if x)]; return ids[tuple(x*k%p for x in a)]
def join(i,j):
    a,b,c=P[i]; x,y,z=P[j]; return idx((b*z-c*y,c*x-a*z,a*y-b*x))
inc=[mask(i for i,(x,y,z) in enumerate(P) if (a*x+b*y+c*z)%p==0) for a,b,c in P]
V=sorted({idx(v) for v in product((-1,0,1),repeat=3) if any(v)}); VM=mask(V)
L=[idx(v) for v in ((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1))]
D=[inc[l]&~VM for l in L]; roots=list(bits(D[0])); bad=[z for z in inc if z&VM]
assert B==553 and len(V)==13 and len(roots)==20 and max((z&VM).bit_count() for z in inc)==4
assert all(d.bit_count()==20 and all(not d&e for e in D[:i]) for i,d in enumerate(D))
K=[0]*B
for x in bits(ALL&~VM):
    gone=VM|(1<<x)
    for v in V: gone |= inc[join(x,v)]
    K[x]=ALL&~gone
free=[l for l,z in enumerate(inc) if not z&VM]; assert len(free)==288
col_by_root=Counter(join(m,L[0]) for m in free)
# Explicit plane control of the original line sums.
assert all((z&inc[free[0]]).bit_count()==1 for z in bad)
group=[]
for perm in permutations(range(3)):
    for s,t in product((1,-1),repeat=2):
        g=tuple(idx((a[perm[0]],s*a[perm[1]],t*a[perm[2]])) for a in P)
        dest=[g[l] for l in L]; pull=tuple(dest.index(l) for l in L)
        assert max(pull[:3])==2 and {g[v] for v in V}==set(V)
        group.append((pull,g))
assert len({g for _,g in group})==24

# Independent meet-in-the-middle count. Each suffix is one labelled choice in sections 6,7,8.
suffix=[(a,b,c) for a in bits(D[6]) for b in bits(D[7]&K[a]) for c in bits(D[8]&K[a]&K[b])]
allow={x:mask(i for i,(a,b,c) in enumerate(suffix) if ((K[x]>>a)&1) and ((K[x]>>b)&1) and ((K[x]>>c)&1)) for d in D[:6] for x in bits(d)}
ticks=0
def tick():
    global ticks
    ticks+=1
    if ticks%2048==0: clock()
def labelled(k,available,tails):
    tick()
    if k==5: return sum((tails&allow[x]).bit_count() for x in bits(available&D[k]))
    return sum(labelled(k+1,available&K[x],tails&allow[x]) for x in bits(available&D[k]))

def clique(s,k):
    if k==0: return True
    while s.bit_count()>=k:
        b=s&-s; s^=b
        if clique(s&K[b.bit_length()-1],k-1): return True
    return False
assert clique(inc[free[0]],15) and not clique(D[0],2)

# Exact phase I. An infeasible return requires a checked yA<=0, yb>0 certificate.
def rational(eq,n):
    rows=[dict.fromkeys(r,1) for r in eq]; b=[h]*len(rows)
    tab=[dict(r) for r in rows]; rhs=b[:]; base=list(range(n,n+len(rows)))
    for i,j in enumerate(base): tab[i][j]=1
    def add(r,s,c):
        for j,v in s.items():
            a=r.get(j,0)+c*v
            if a: r[j]=a
            else: r.pop(j,None)
    while True:
        clock(); rc={n+i:1 for i in range(len(rows))}; z=0
        for i,j in enumerate(base):
            if j>=n: add(rc,tab[i],-1); z+=rhs[i]
        if z==0:
            x=[0]*n
            for i,j in enumerate(base):
                if j<n: x[j]=rhs[i]
            assert all(a>=0 for a in x) and all(sum(x[j] for j in r)==h for r in eq)
            return True
        ent=min((j for j,v in rc.items() if v<0),default=None)
        if ent is None:
            y=[1-rc.get(n+i,0) for i in range(len(rows))]
            assert sum(y)*h>0 and all(sum(a for a,r in zip(y,rows) if j in r)<=0 for j in range(n))
            return False
        _,_,i=min((Q(rhs[k])/r[ent],base[k],k) for k,r in enumerate(tab) if r.get(ent,0)>0)
        f=Q(1)/tab[i][ent]; tab[i]={j:v*f for j,v in tab[i].items()}; rhs[i]*=f
        for k,r in enumerate(tab):
            if k!=i and (v:=r.get(ent,0)):
                add(r,tab[i],-v); rhs[k]-=v*rhs[i]
        base[i]=ent
assert rational([(0,1),(1,2),(0,2)],3) and not rational([(0,),(1,),(0,1)],2)

def cp(model):
    clock(); solver=cp_model.CpSolver(); solver.parameters.num_search_workers=1
    solver.parameters.max_time_in_seconds=max(0.01,min(float(params.get('solver_seconds',3)),end-time.monotonic()-0.2))
    status=solver.StatusName(solver.Solve(model)); assert status!='MODEL_INVALID'
    return solver,status

def cells(f,G):
    model=cp_model.CpModel(); bins={}; variables=[]
    def key(a,v):
        k=next(i for i,c in enumerate(v) if c)
        return tuple((a[i]-a[k]*v[i])%p for i in range(3) if i!=k)
    def put(a,z):
        for vi in V: bins.setdefault((vi,key(a,P[vi])),[]).append(z)
    put((0,0,0),1)
    for u in list(f)+list(bits(G)):
        for k in range(1,h+1):
            z=1 if u in f else model.NewBoolVar(''); variables.append((u,k,z))
            for sign in (-1,1): put(tuple(sign*k*a%p for a in P[u]),z)
    for vi in V:
        for q in product(range(p),repeat=2): model.Add(sum(bins.get((vi,q),()))==1)
    solver,status=cp(model)
    if status not in ('OPTIMAL','FEASIBLE'): return status,None
    witness=[(u,k) for u,k,z in variables if isinstance(z,int) or solver.Value(z)]
    S={(0,0,0)}|{tuple(sign*k*a%p for a in P[u]) for u,k in witness for sign in (-1,1)}
    assert len(S)==p*p and all(len({key(a,P[v]) for a in S})==p*p for v in V)
    assert all(all(tuple(k*a%p for a in P[u]) in S for k in range(p)) for u in f)
    return status,witness

def classify(f,G,size):
    if size<15: return 'capacity',None
    if size<=17 and not clique(G,15): return 'clique',None
    F=mask(f); residual={z&G for z in bad if not z&F}
    if 0 in residual: return 'empty_pencil',None
    xs=list(bits(G)); ids_local={x:i for i,x in enumerate(xs)}
    eq=[tuple(ids_local[x] for x in bits(s)) for s in sorted(residual)]
    lo=[0]*size; hi=[h]*size
    while True:
        change=False
        for r in eq:
            a=sum(lo[j] for j in r); b=sum(hi[j] for j in r)
            if a>h or b<h: return 'propagation',None
            for j in r:
                l=max(lo[j],h-b+hi[j]); u=min(hi[j],h-a+lo[j])
                if l>u: return 'propagation',None
                if (l,u)!=(lo[j],hi[j]): lo[j]=l; hi[j]=u; change=True
        if not change: break
    if not rational(eq,size): return 'rational_LP',None
    model=cp_model.CpModel(); z=[model.NewIntVar(l,u,'') for l,u in zip(lo,hi)]
    for r in eq: model.Add(sum(z[j] for j in r)==h)
    solver,st=cp(model)
    if st=='INFEASIBLE': return 'IP_INFEASIBLE',None
    detail={'IP_status':st}
    if st in ('FEASIBLE','OPTIMAL'):
        val=[solver.Value(a) for a in z]; assert all(sum(val[j] for j in r)==h for r in eq)
        detail['weights']=[[x,a] for x,a in zip(xs,val) if a]
    st,wit=cells(f,G); detail['cell_status']=st
    if st=='INFEASIBLE': return 'cell_INFEASIBLE',None
    if wit is not None:
        detail['witness_ray_and_scalar']=wit; return 'counterexample',detail
    return 'open',detail

# A shard owns the orbit minima with its first point. by_point counts all their distinct images.
def shard(ri):
    root=roots[ri]; raw=labelled(1,K[root],allow[root])-col_by_root[root]
    rules=Counter(); orbit_rules=Counter(); hist=Counter(); by_point=Counter(); opens=[]; cols=0
    def visit(f,available,tie,firsts,M):
        nonlocal cols
        tick(); k=len(f)
        if k<9:
            for x in bits(D[k]&available): visit(f+(x,),available&K[x],tie,firsts,M if M is not None and ((inc[M]>>x)&1) else None)
            return
        stab=1
        for pull,g in tie:
            im=tuple(g[f[j]] for j in pull)
            if im<f: return
            if im==f: stab+=1
        assert 24%stab==0; weight=24//stab
        if M is not None: cols+=weight; return
        size=available.bit_count(); rule,detail=classify(f,available,size)
        rules[rule]+=weight; orbit_rules[rule]+=1; hist[size]+=weight
        for x,c in firsts:
            assert c%stab==0; by_point[x]+=c//stab
        if detail is not None: opens.append(dict(detail,representative=f,weight=weight,G_size=size,rule=rule))
    for y in bits(D[1]&K[root]):
        m=join(root,y); allowed=K[root]&K[y]
        for z in bits(D[2]&allowed):
            f=(root,y,z); tie=[]; firsts=Counter()
            for pull,g in group:
                im=tuple(g[f[j]] for j in pull[:3]); firsts[im[0]]+=1
                if im<f: break
                if im==f and not (pull==tuple(range(9)) and all(g[v]==v for v in V)): tie.append((pull,g))
            else: visit(f,allowed&K[z],tie,tuple(firsts.items()),m if (inc[m]>>z)&1 else None)
    weight=sum(rules.values()); assert weight==sum(hist.values())==sum(by_point.values())
    return {'root_index':ri,'first_point':root,'labelled':raw,'orbit_weighted':weight,'rules_labelled':dict(rules),'rules_orbits':dict(orbit_rules),'G_histogram':dict(hist),'images_by_first_point':dict(by_point),'collinear_control_weight':cols,'unexcluded':opens}

start=int(params.get('root_start',0)); stop=int(params.get('root_stop',20)); assert 0<=start<stop<=20
out={'summary':'Partial noncollinear enumeration','complete':False,'shards':[],'point_ids':'zero-based (1,i,j) in lexicographic order, then (0,1,j), then (0,0,1)','root_order':roots}
def save():
    with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))
try:
    for ri in range(start,stop):
        clock(); row=shard(ri); out['shards'].append(row); save()
        print(json.dumps({k:row[k] for k in ('root_index','labelled','orbit_weighted','rules_labelled','rules_orbits','unexcluded')},separators=(',',':')),flush=True)
except Deadline: out['unfinished_root_index']=ri
complete=start==0 and len(out['shards'])==20
hist=Counter(); rules=Counter(); orbit_rules=Counter(); by_point=Counter(); raw={}; col=0
for row in out['shards']:
    hist.update(row['G_histogram']); rules.update(row['rules_labelled']); orbit_rules.update(row['rules_orbits']); by_point.update(row['images_by_first_point']); raw[row['first_point']]=row['labelled']; col+=row['collinear_control_weight']
weighted=sum(hist.values()); labelled_total=sum(raw.values()); assert weighted==sum(rules.values())==sum(by_point.values())
if complete:
    assert col==288 and weighted==labelled_total and all(by_point[x]==raw[x] for x in roots)
    summary='All noncollinear orbit minima reconciled against independent labelled counts at every first point.'
    if rules['counterexample']: summary+=' A checked nonplanar placement exists.'
    elif rules['open']: summary+=' Cell decisions remain open for the listed representatives.'
    else: summary+=' Every noncollinear orbit is excluded.'
else: summary='Only completed first-point shards are credited.'
out.update(summary=summary,complete=complete,N_noncollinear=labelled_total if complete else None,N_including_collinear=labelled_total+288 if complete else None,completed_labelled=labelled_total,completed_orbit_weight=weighted,G_histogram=dict(hist),rules_labelled=dict(rules),rules_orbits=dict(orbit_rules),collinear_control_weight=col)
save(); print(json.dumps({k:out[k] for k in ('summary','complete','N_noncollinear','completed_labelled','completed_orbit_weight','G_histogram','rules_labelled','rules_orbits')},separators=(',',':')))