# MathResearchLab experiment 112b0a0e-7348-4435-8e30-fb93c1f656f0
# Collinear orbits, exact homogeneous feasibility, and the prime diagnostic
# sha256(code) = 9aadfc8e6a931d31709a5f1f2cc0444a2673af734e16bc2dae46de101642b012
# parameters: {"orbit_start": 0, "orbit_stop": 12, "diagnostic": true, "seconds": 105, "solver_seconds": 6}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import gcd, lcm
from ortools.linear_solver import pywraplp
from ortools.sat.python import cp_model

params = json.load(open(os.environ['MRL_PARAMS']))
end = time.monotonic() + min(108, float(params.get('seconds', 105)))
class Deadline(Exception): pass
def clock():
    if time.monotonic() >= end: raise Deadline()
def bits(s):
    while s:
        b = s & -s
        yield b.bit_length()-1
        s ^= b
def mask(xs): return sum(1 << x for x in set(xs))
def save(obj):
    with open('result.json', 'w') as f: json.dump(obj, f, separators=(',', ':'))

def geometry(p):
    P = [(1,i,j) for i in range(p) for j in range(p)] + [(0,1,j) for j in range(p)] + [(0,0,1)]
    ids = {a:i for i,a in enumerate(P)}
    inv = [0]+[pow(i,-1,p) for i in range(1,p)]
    def idx(a):
        a = tuple(t%p for t in a)
        k = inv[next(t for t in a if t)]
        return ids[tuple(t*k%p for t in a)]
    def join(i,j):
        a,b,c=P[i]; x,y,z=P[j]
        return idx((b*z-c*y,c*x-a*z,a*y-b*x))
    def points(a,b,c):
        if c:
            for t in range(p): yield ids[1,t,(-(a+b*t)*inv[c])%p]
            yield ids[0,1,(-b*inv[c])%p]
        elif b:
            for t in range(p): yield ids[1,(-a*inv[b])%p,t]
            yield ids[0,0,1]
        else:
            for t in range(p): yield ids[0,1,t]
            yield ids[0,0,1]
    inc = [mask(points(*a)) for a in P]
    V = sorted({idx(a) for a in product((-1,0,1),repeat=3) if any(a)})
    vm = mask(V); allpts = (1<<len(P))-1
    L = [i for i,a in enumerate(P) if sum(bool(x) for x in a)<=2 and all(x in (0,1,p-1) for x in a)]
    free = {i for i,s in enumerate(inc) if not s&vm}
    assert len(V)==13 and len(L)==9 and all(s.bit_count()==p+1 for s in inc)
    assert all(join(i,j) in V for n,i in enumerate(L) for j in L[:n])
    group=[]
    for perm in permutations(range(3)):
        for s,t in product((1,-1),repeat=2):
            g=tuple(idx((a[perm[0]],s*a[perm[1]],t*a[perm[2]])) for a in P)
            assert {g[i] for i in V}==set(V) and {g[i] for i in L}==set(L)
            group.append(g)
    assert len(set(group))==24
    pending=set(free); orbits=[]
    while pending:
        m=min(pending); orb=sorted({g[m] for g in group})
        assert set(orb)<=pending and len(orb)*sum(g[m]==m for g in group)==24
        pending.difference_update(orb); orbits.append((m,orb))
    @lru_cache(None)
    def forbidden(u):
        z=0
        for v in V: z |= inc[join(u,v)]
        return z
    def domain(m):
        F=[join(m,i) for i in L]; used=inc[m]|vm
        assert len(set(F))==9 and not mask(F)&vm
        for u in F: used |= forbidden(u)
        return F, allpts & ~used
    def affine(m,F,off):
        normal=P[m]; pivot=next(i for i,c in enumerate(normal) if c)
        i,j=[k for k in range(3) if k!=pivot]
        def chart(x):
            a=P[x]; s=sum(c*d for c,d in zip(normal,a))%p
            assert s
            return a[i]*inv[s]%p,a[j]*inv[s]%p
        W=[chart(v) for v in V]
        lam={(k*P[u][i]%p,k*P[u][j]%p) for u in F for k in range(p)}
        removed={((a+c)%p,(b+d)%p) for a,b in W for c,d in lam}
        assert set(product(range(p),repeat=2))-removed=={chart(x) for x in bits(off)}
    return P,inc,V,join,free,orbits,domain,affine

# Phase I with artificial identity columns and Bland's pivot rules. All RHS are nonnegative.
def phase(rows,b,n):
    tab=[dict(r) for r in rows]; rhs=list(b); base=list(range(n,n+len(b)))
    for i,j in enumerate(base): tab[i][j]=1
    def add(r,s,k):
        for j,v in s.items():
            a=r.get(j,0)+k*v
            if a: r[j]=a
            else: r.pop(j,None)
    while True:
        clock(); rc={n+i:1 for i in range(len(b))}; z=0
        for i,j in enumerate(base):
            if j>=n: add(rc,tab[i],-1); z+=rhs[i]
        if z==0:
            x=[Q(0)]*n
            for i,j in enumerate(base):
                if j<n: x[j]=rhs[i]
            assert min(x,default=0)>=0 and all(sum(v*x[j] for j,v in r.items())==a for r,a in zip(rows,b))
            return True,x
        ent=min((j for j,v in rc.items() if v<0),default=None)
        if ent is None:
            y=[1-rc.get(n+i,0) for i in range(len(b))]
            assert sum(a*c for a,c in zip(y,b))>0
            assert all(sum(a*r.get(j,0) for a,r in zip(y,rows))<=0 for j in range(n))
            return False,y
        _,_,i=min((Q(rhs[k])/r[ent],base[k],k) for k,r in enumerate(tab) if r.get(ent,0)>0)
        f=Q(1)/tab[i][ent]; tab[i]={j:v*f for j,v in tab[i].items()}; rhs[i]*=f
        for k,r in enumerate(tab):
            if k!=i and (v:=r.get(ent,0)):
                add(r,tab[i],-v); rhs[k]-=v*rhs[i]
        base[i]=ent

def solve_cp(model):
    clock(); s=cp_model.CpSolver(); s.parameters.num_search_workers=1
    s.parameters.max_time_in_seconds=max(0.01,min(float(params.get('solver_seconds',6)),end-time.monotonic()-0.2))
    status=s.StatusName(s.Solve(model)); assert status!='MODEL_INVALID'
    return s,status

def cell_test(P,V,F,mline,off):
    p=23; model=cp_model.CpModel(); lines={}; optional=[]; cells=[]
    def key(a,v):
        i=next(i for i,c in enumerate(v) if c)
        return tuple((a[j]-a[i]*v[j])%p for j in range(3) if j!=i)
    def put(a,var):
        for vi in V: lines.setdefault((vi,key(a,P[vi])),[]).append(var)
    put((0,0,0),1)
    for u in bits(mline|off):
        for k in range(1,12):
            z=model.NewBoolVar(''); cells.append((u,k,z))
            if u in F: model.Add(z==1)
            if (off>>u)&1: optional.append(z)
            for sign in (1,-1): put(tuple(sign*k*a%p for a in P[u]),z)
    for vi in V:
        for q in product(range(p),repeat=2): model.Add(sum(lines.get((vi,q),()))==1)
    model.Add(sum(optional)>=1); solver,status=solve_cp(model)
    if status not in ('OPTIMAL','FEASIBLE'): return status,None
    witness=[(u,k) for u,k,z in cells if solver.Value(z)]
    S={(0,0,0)}|{tuple(s*k*a%p for a in P[u]) for u,k in witness for s in (-1,1)}
    assert len(S)==p*p and all(len({key(a,P[v]) for a in S})==p*p for v in V)
    assert any((off>>u)&1 for u,k in witness)
    return status,witness

def classify(m,geo):
    P,inc,V,join,free,orbits,domain,affine=geo
    F,off=domain(m); R=list(bits(inc[m]&~mask(F))); assert len(R)==15
    pencil={w:[join(w,v) for v in V] for w in R}
    directions={x:[join(m,join(x,v)) for v in V] for x in bits(off)}
    assert all(w in pencil for ds in directions.values() for w in ds)
    def ten(s):
        return s.bit_count()<=9 and all(any(len(set(pencil[w]))>=10 for w in directions[x]) for x in bits(s))
    remaining=off; log=[]
    while remaining:
        deletion=next(((x,w,l) for x in bits(remaining) for w in directions[x] for l in pencil[w] if not inc[l]&remaining),None)
        if deletion is None: break
        x,w,l=deletion; log.append(deletion); remaining ^= 1<<x
    replay=off
    for x,w,l in log:
        assert (replay>>x)&1 and w in directions[x] and l in pencil[w] and not inc[l]&replay
        replay ^= 1<<x
    assert replay==remaining
    rec={'normal':P[m],'G_prime':off.bit_count(),'after_star':remaining.bit_count()}
    def close(rule): return dict(rec,rule=rule,lp='INFEASIBLE',verdict='plane_only')
    if ten(off): return close('support10')
    if ten(remaining): return close('star')
    xs=list(bits(remaining)); q=len(V)
    # beta is stored as integer numerators with common denominator max(abs(numerator)).
    def verify(beta):
        assert all(sum(beta.get((w,i),0) for i in range(q))==0 for w in R)
        margin=min(sum(beta.get((w,i),0) for i,w in enumerate(directions[x])) for x in xs)
        if margin<=0: return None
        den=max(abs(v) for v in beta.values()); assert den>0
        out=close('gordan'); out['margin']=str(Q(margin,den))
        nz=[[w,V[i],v] for (w,i),v in sorted(beta.items()) if v]
        if len(nz)<=40: out.update(beta_numerators=nz,beta_denominator=den)
        return out
    solver=pywraplp.Solver.CreateSolver('GLOP'); assert solver is not None
    beta={(w,i):solver.NumVar(-1,1,'') for w in R for i in range(q)}
    t=solver.NumVar(0,q,'')
    for w in R: solver.Add(sum(beta[w,i] for i in range(q))==0)
    for x in xs: solver.Add(sum(beta[w,i] for i,w in enumerate(directions[x]))>=t)
    solver.Maximize(t); status=solver.Solve()
    if status==pywraplp.Solver.OPTIMAL and t.solution_value()>0:
        for scale in (1000,10**6,10**9):
            a={(w,i):round(scale*beta[w,i].solution_value()) for w in R for i in range(1,q)}
            for w in R: a[w,0]=-sum(a[w,i] for i in range(1,q))
            checked=verify(a)
            if checked: return checked
    # Exact alternative, including when the floating optimum is zero.
    rows=[dict.fromkeys(range(len(xs)),1)]; meta=[]
    for w in R:
        for i in range(1,q):
            row={j:c for j,x in enumerate(xs) if (c:=int(directions[x][i]==w)-int(directions[x][0]==w))}
            if row: rows.append(row); meta.append((w,i))
    feasible,cert=phase(rows,[1]+[0]*len(meta),len(xs))
    if not feasible:
        den=lcm(*(Q(a).denominator for a in cert)); a={k:-int(y*den) for k,y in zip(meta,cert[1:])}
        for w in R: a[w,0]=-sum(a.get((w,i),0) for i in range(1,q))
        checked=verify(a); assert checked; return checked
    rec.update(lp='FEASIBLE',primal=[[x,str(y)] for x,y in zip(xs,cert) if y])
    model=cp_model.CpModel(); var=[model.NewIntVar(0,11,'') for x in xs]
    model.Add(sum(var)>=1)
    for w in R:
        sums=[sum(var[j] for j,x in enumerate(xs) if directions[x][i]==w) for i in range(q)]
        model.Add(sums[0]<=11)
        for a in sums[1:]: model.Add(a==sums[0])
    s,st=solve_cp(model); rec['IP_status']=st
    if st=='INFEASIBLE': return dict(rec,rule='IP',verdict='plane_only')
    if st in ('OPTIMAL','FEASIBLE'):
        values=[s.Value(z) for z in var]; assert sum(values)>=1
        for w in R:
            loads={sum(values[j] for j,x in enumerate(xs) if directions[x][i]==w) for i in range(q)}
            assert len(loads)==1 and max(loads)<=11
    st,wit=cell_test(P,V,set(F),inc[m],remaining); rec['cell_status']=st
    if wit is not None: rec['cell_witness_ray_and_scalar']=wit
    return dict(rec,rule='cells',verdict='counterexample' if wit is not None else ('plane_only' if st=='INFEASIBLE' else 'open'))

out={'summary':'Partial collinear computation','collinear':[],'diagnostic':{},'collinear_complete':False}
try:
    assert phase([{0:1,1:1},{0:1,1:-1}],[1,0],2)[0]
    assert not phase([{0:1},{0:1}],[1,0],1)[0]
    geo=geometry(23); P,inc,V,join,free,orbits,domain,affine=geo
    assert len(free)==288 and len(orbits)==12 and all(len(o)==24 for m,o in orbits)
    # Positive geometric control: a second free line projects bijectively onto the first from every v.
    m,n=sorted(free)[:2]; u=join(m,n); control=inc[n]&~(1<<u)
    for w in bits(inc[m]&~(1<<u)):
        assert all((inc[join(w,v)]&control).bit_count()==1 for v in V)
    start=int(params.get('orbit_start',0)); stop=int(params.get('orbit_stop',12)); assert 0<=start<stop<=12
    for m,orb in orbits[start:stop]:
        clock(); f,s=domain(m)
        for n in orb:
            fn,sn=domain(n); assert sn.bit_count()==s.bit_count(); affine(n,fn,sn)
        rec=classify(m,geo); rec['weight']=len(orb); out['collinear'].append(rec)
        print(json.dumps(rec,separators=(',',':')),flush=True)
    total=sum(r['weight'] for r in out['collinear']); full=start==0 and stop==12
    assert not full or total==288
    tally=dict(Counter(r['verdict'] for r in out['collinear'])); lp_tally=dict(Counter(r['lp'] for r in out['collinear']))
    out.update(collinear_complete=full,orbit_weight_total=total,verdict_counts_orbits=tally,LP_counts_orbits=lp_tally,orbit_interval=[start,stop])
    print(json.dumps({'orbit_weight_total':total,'complete':full,'verdict_counts_orbits':tally,'LP_counts_orbits':lp_tally}),flush=True)
    out['summary']='All 288 collinear tuples covered' if full else 'Selected collinear orbit interval covered'; save(out)
    if params.get('diagnostic',True):
        primes=[11,13,17,19,23,29,31,37,41,43,47,53,59,61]
        for p in primes:
            clock(); g=geo if p==23 else geometry(p); hist=Counter(); weighted=Counter()
            for m,orb in g[5]:
                clock(); size=g[6](m)[1].bit_count(); hist[size]+=1; weighted[size]+=len(orb)
            assert sum(weighted.values())==len(g[4])
            out['diagnostic'][str(p)]={'max':max(hist),'orbit_histogram':dict(hist),'line_histogram':dict(weighted)}
        out['diagnostic_complete']=True
        out['all_at_most_nine']=[p for p in primes if out['diagnostic'][str(p)]['max']<=9]
except Deadline:
    out['deadline']=True; out['summary']+='; deadline reached, only finished records credited'
save(out)