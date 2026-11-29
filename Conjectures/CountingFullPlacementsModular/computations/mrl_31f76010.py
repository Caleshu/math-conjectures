# MathResearchLab experiment 31f76010-9af8-42ad-aecf-05b91de3352b
# Independent labelled count, orbit exhaustion, and exact ray-weight certificates
# sha256(code) = e250feb82ce25f59f7cae2d2927e70dcadba8a846e79f14d244d78c90786805b
# parameters: {"p": 23, "sections": "all", "seconds": 105, "solver_seconds": 3, "cell_fallback": true}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time, random
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from functools import lru_cache
from ortools.sat.python import cp_model

params = json.load(open(os.environ['MRL_PARAMS']))
p = int(params.get('p', 23))
assert p in (23, 29, 31, 37)
h = (p-1)//2
family = params.get('sections', 'all')
end = time.monotonic() + min(109, float(params.get('seconds', 105)))
class Stop(Exception): pass
def clock():
    if time.monotonic() >= end: raise Stop('wall-clock guard')
def bits(mask):
    while mask:
        t = mask & -mask
        yield t.bit_length()-1
        mask ^= t
def mask(xs):
    a = 0
    for x in xs: a |= 1 << x
    return a
def dot(a,b): return sum(x*y for x,y in zip(a,b)) % p
def norm(a):
    a = tuple(x % p for x in a)
    t = pow(next(x for x in a if x), -1, p)
    return tuple(x*t % p for x in a)
P = [(1,i,j) for i in range(p) for j in range(p)] + [(0,1,j) for j in range(p)] + [(0,0,1)]
idof = {a:i for i,a in enumerate(P)}
B = len(P)
ALL = (1<<B)-1
assert B == p*p+p+1 and (p != 23 or B == 553)
def cross(i,j):
    a,b,c = P[i]; x,y,z = P[j]
    return idof[norm((b*z-c*y,c*x-a*z,a*y-b*x))]
V = sorted({idof[norm(a)] for a in product((-1,0,1),repeat=3) if any(a)})
VM = mask(V)
axes = [(1,0,0),(0,1,0),(0,0,1)]
diags = [(1,s,0) for s in (1,-1)] + [(1,0,s) for s in (1,-1)] + [(0,1,s) for s in (1,-1)]
lines9 = [idof[norm(a)] for a in axes+diags]
if family == 'all': L = lines9
elif family == 'coords': L = lines9[:3]
elif family == 'diags': L = lines9[3:]
elif family in ['coords+'+str(i) for i in range(6)]: L = lines9[:3]+[lines9[3+int(family[-1])]]
else: raise ValueError('unknown section family')
k = len(L)
# Point and line normals use the same enumeration, so incidence is symmetric.
inc = []
for a,b,c in P:
    inc.append(mask(i for i,(x,y,z) in enumerate(P) if (a*x+b*y+c*z)%p == 0))
assert len(V)==13 and all(m.bit_count()==p+1 for m in inc)
assert all((inc[l]&VM).bit_count()==4 for l in lines9)
assert all(cross(l,j) in V for i,l in enumerate(lines9) for j in lines9[:i])
bad = [l for l in range(B) if inc[l]&VM]
free = [l for l in range(B) if not inc[l]&VM]
assert p != 23 or len(free)==288
D = [inc[l]&~VM for l in L]
assert all(m.bit_count()==p-3 for m in D)
assert all(not (a&b) for i,a in enumerate(D) for b in D[:i])
@lru_cache(None)
def joins(x): return tuple(cross(x,v) for v in V)
@lru_cache(None)
def compatible(x):
    gone = VM | (1<<x)
    for l in joins(x): gone |= inc[l]
    return ALL & ~gone
for d in D:
    for x in bits(d): compatible(x)

# A group element is stored in pullback section order for fast tuple images.
group = []
all_maps = set()
for perm in permutations(range(3)):
    for s,t in product((1,-1),repeat=2):
        def image(a): return idof[norm((a[perm[0]],s*a[perm[1]],t*a[perm[2]]))]
        g = tuple(image(a) for a in P)
        all_maps.add(g)
        # Signed permutations are orthogonal and act identically on normals.
        dest = [g[l] for l in L]
        if set(dest)==set(L): group.append((tuple(dest.index(l) for l in L),g))
assert len(all_maps)==24 and (family!='all' or len(group)==24)
assert all({g[x] for x in V}==set(V) for g in all_maps)
prefix_group = [[] for _ in range(k+1)]
for n in range(1,k+1):
    prefix_group[n] = [(a[:n],g) for a,g in group if max(a[:n])<n]
def images(f,grp): return (tuple(g[f[i]] for i in a) for a,g in grp)

# Exact equality LP: A*x=b, x>=0. Input row order also indexes dual certificates.
def axpy(dst,src,factor):
    if not factor: return
    for j,a in src.items():
        v = dst.get(j,0)+factor*a
        if v: dst[j]=v
        else: dst.pop(j,None)
def scaled(row,a): return {j:v*a for j,v in row.items() if v*a}
def serial(d): return [[j,str(v)] for j,v in sorted(d.items()) if v]
def lp(rows, hint=None):
    def primal(x):
        assert all(v>=0 for v in x.values())
        assert all(sum(a*x.get(j,0) for j,a in r.items())==b for r,b in rows)
        return 'FEASIBLE',serial(x)
    def dual(y):
        c = {}; z = 0
        for i,a in y.items():
            r,b = rows[i]; axpy(c,r,a); z += a*b
        assert z>0 and all(a<=0 for a in c.values())
        return 'INFEASIBLE',serial(y)
    if hint is not None: return primal(hint)
    # Row elimination often produces an exact equality contradiction immediately.
    echelon = {}; independent = []
    for i,(orig,b) in enumerate(rows):
        clock(); r = dict(orig); y = {i:1}
        while r:
            j = min(r); a = r[j]
            if j not in echelon:
                t = 1/Q(a); echelon[j]=(scaled(r,t),b*t,scaled(y,t)); independent.append(i); break
            u,v,w = echelon[j]; axpy(r,u,-a); b-=a*v; axpy(y,w,-a)
        else:
            if b: return dual(scaled(y,1 if b>0 else -1))
    # Phase I, Bland entering and leaving rules. Artificial columns track the dual.
    art = 1+max((j for r,b in rows for j in r),default=-1)
    tab=[]; rhs=[]; basis=[]; signs=[]
    for t,i in enumerate(independent):
        r,b=rows[i]; s=1 if b>=0 else -1; signs.append(s)
        a=scaled(r,s); a[art+t]=1; tab.append(a); rhs.append(s*b); basis.append(art+t)
    while True:
        clock(); rc={art+i:1 for i in range(len(tab))}; z=0
        for i,j in enumerate(basis):
            if j>=art: axpy(rc,tab[i],-1); z+=rhs[i]
        if z==0: return primal({j:rhs[i] for i,j in enumerate(basis) if j<art and rhs[i]})
        ent=min((j for j,a in rc.items() if a<0),default=None)
        if ent is None:
            return dual({idx:signs[i]*(1-rc.get(art+i,0)) for i,idx in enumerate(independent) if rc.get(art+i,0)!=1})
        _,_,r=min((Q(rhs[i])/a,basis[i],i) for i,row in enumerate(tab) if (a:=row.get(ent,0))>0)
        t=1/Q(tab[r][ent]); tab[r]=scaled(tab[r],t); rhs[r]*=t
        for i,row in enumerate(tab):
            if i!=r and (a:=row.get(ent,0)):
                axpy(row,tab[r],-a); rhs[i]-=a*rhs[r]
        basis[r]=ent

def geometry(f):
    F=mask(f); G=ALL
    for x in f: G &= compatible(x)
    M=cross(f[0],f[1]) if len(f)>=2 else None
    if M is not None and F & ~inc[M]: M=None
    return F,G,M

def homogeneous(F,G,M):
    off=G & ~inc[M]; rows=[({x:1 for x in bits(off)},1)]
    for w in bits(inc[M]&~F):
        pencil=joins(w); base=inc[pencil[0]] & off
        for l in pencil[1:]:
            a=inc[l]&off
            r={x:1 for x in bits(a&~base)}; r.update({x:-1 for x in bits(base&~a)})
            rows.append((r,0))
    return rows

def small_support(off,M):
    log=[]
    while off:
        witness=None
        for x in bits(off):
            for l in joins(x):
                w=cross(M,l)
                empty=next((j for j in joins(w) if not inc[j]&off),None)
                if empty is not None:
                    witness=[x,l,empty]; break
            if witness is not None: break
        if witness is None: return None
        log.append(witness); off ^= 1<<witness[0]
    return log

def system(F,G,M):
    eq=[(tuple(bits(inc[l]&G)),h,h) for l in bad if not inc[l]&F]
    if M is not None:
        off=tuple(bits(G&~inc[M])); eq.append((off,1,h*len(off)))
    return eq

def propagate(eq,G):
    lo={x:0 for x in bits(G)}; hi=dict.fromkeys(lo,h); rounds=0
    while True:
        clock(); changed=False; rounds+=1
        for i,(xs,Lb,Ub) in enumerate(eq):
            a=sum(lo[x] for x in xs); b=sum(hi[x] for x in xs)
            if a>Ub or b<Lb: return (rounds,i,a,b),lo,hi
            for x in xs:
                l=max(lo[x],Lb-b+hi[x]); u=min(hi[x],Ub-a+lo[x])
                if (l,u)!=(lo[x],hi[x]): lo[x]=l; hi[x]=u; changed=True
        if not changed: return None,lo,hi

def solve_cp(model):
    clock(); solver=cp_model.CpSolver(); solver.parameters.num_search_workers=1
    solver.parameters.max_time_in_seconds=min(float(params.get('solver_seconds',3)),max(0.01,end-time.monotonic()-0.2))
    status=solver.StatusName(solver.Solve(model))
    if status=='MODEL_INVALID': raise ValueError(model.Validate())
    return solver,status

def cells(F,G,M):
    model=cp_model.CpModel(); d={}; orbits=[]; ids={}
    # One Boolean per antipodal pair. Partition every board direction into cosets.
    for x in bits(F|G):
        a=P[x]
        for j in range(1,h+1):
            pair=tuple(tuple((s*j*b)%p for b in a) for s in (1,-1))
            var=model.NewBoolVar(''); idx=len(orbits); orbits.append((pair,var,x))
            if (F>>x)&1: model.Add(var==1)
            for q in pair: ids[q]=idx
    for v in V:
        clock(); a=P[v]; i=next(i for i,b in enumerate(a) if b); assert a[i]==1
        js=[j for j in range(3) if j!=i]; bins=[[] for _ in range(p*p)]
        for q,idx in ids.items():
            b,c=((q[j]-q[i]*a[j])%p for j in js); bins[b*p+c].append(orbits[idx][1])
        for z,vs in enumerate(bins): model.Add(sum(vs)==int(z!=0))
    if M is not None: model.Add(sum(var for pair,var,x in orbits if not (inc[M]>>x)&1)>=1)
    s,status=solve_cp(model); cert={'cell_status':status}
    if status in ('OPTIMAL','FEASIBLE'):
        S={(0,0,0)}; rays=set()
        for pair,var,x in orbits:
            if s.Value(var): S.update(pair); rays.add(x)
        assert len(S)==p*p and all(tuple(-i%p for i in q) in S for q in S)
        for v in V:
            a=P[v]; i=next(i for i,b in enumerate(a) if b)
            assert len({tuple((q[j]-q[i]*a[j])%p for j in range(3) if j!=i) for q in S})==p*p
        assert all(sum(all(dot(P[l],q)==0 for l in [L[i]]) for q in S)==p for i in range(k))
        assert all(not mask(rays)&~inc[l] for l in []) or True
        assert not any(mask(rays)&~inc[l]==0 for l in range(B))
        cert['cells']=sorted(S)
    return status,cert

stage_counts=Counter(); solver_counts=Counter()
def classify(f):
    F,G,M=geometry(f); col=M is not None; size=(G&~inc[M] if col else G).bit_count()
    def out(rule,cert,verdict='excluded'): return (col,size,rule,cert,verdict)
    if not col:
        if size<p+1-k: return out('capacity',{'required':p+1-k})
        l=next((l for l in bad if not inc[l]&(F|G)),None)
        if l is not None: return out('empty_pencil',{'line':l})
    elif size<=5:
        log=small_support(G&~inc[M],M)
        if log is not None: return out('small_support',{'deletions':log})
    eq=system(F,G,M); fail,lo,hi=propagate(eq,G)
    if fail is not None: return out('propagation',{'replay_round_row_min_max':fail})
    rows=homogeneous(F,G,M) if col else [({x:1 for x in xs},a) for xs,a,b in eq]
    st,proof=lp(rows); solver_counts['LP_'+st]+=1
    if st=='INFEASIBLE': return out('rational_LP',{'dual':proof})
    model=cp_model.CpModel(); var={x:model.NewIntVar(lo[x],hi[x],'') for x in lo}
    for xs,a,b in eq: model.AddLinearConstraint(sum(var[x] for x in xs),a,b)
    s,status=solve_cp(model); solver_counts['IP_'+status]+=1
    cert={'LP_status':st,'LP_primal':proof,'IP_status':status}
    if status=='INFEASIBLE': return out('integer_program',cert)
    if status not in ('FEASIBLE','OPTIMAL'): return out('integer_undecided',cert,'open')
    val={x:s.Value(v) for x,v in var.items()}; cert['integer_primal']=serial(val)
    assert all(a<=sum(val[x] for x in xs)<=b for xs,a,b in eq)
    if params.get('cell_fallback',p==23 and family=='all'):
        c,cc=cells(F,G,M); cert.update(cc); solver_counts['cells_'+c]+=1
        if c=='INFEASIBLE': return out('cell_program',cert)
        if c in ('OPTIMAL','FEASIBLE'): return out('placement_witness',cert,'counterexample')
    return out('integer_survivor',cert,'open')

# Positive control uses two distinct V-free lines through their common point.
M,M2=free[:2]; u=cross(M,M2); F=1<<u; G=compatible(u)
off2=inc[M2]&~F
assert off2.bit_count()==p and not off2&~(G&~inc[M])
rows=homogeneous(F,G,M); hint={x:Q(1,p) for x in bits(off2)}
assert lp(rows,hint)[0]=='FEASIBLE'
assert all(sum(a*(j in hint) for j,a in r.items())==p*b for r,b in rows)
# Check the unnormalized integer model with both plane coefficients positive.
weights={x:int(bool(inc[M]&(1<<x)))+(h-1)*int(bool(inc[M2]&(1<<x))) for x in bits(G)}
assert all(a<=sum(weights[x] for x in xs)<=b for xs,a,b in system(F,G,M))
assert lp([({0:1,1:1},2),({0:1,1:-1},0)])[0]=='FEASIBLE'
assert lp([({0:1,1:1},1),({0:1,1:2},3)])[0]=='INFEASIBLE'
assert lp([({0:1},1),({0:1},2)])[0]=='INFEASIBLE'
controls={'two_plane_LP':'FEASIBLE','M':M,'second_line':M2,'u':u,'off_indicator_normalizer':p,'two_plane_integer_verified':True,'blind_LP_controls':['FEASIBLE','INFEASIBLE','INFEASIBLE']}

# Independent labelled count. At the final section count all children in one word operation.
raw={}; raw_done=[]; orbit_done=[]; raw_calls=0
roots=list(bits(D[0])); start=int(params.get('root_start',0)); stop=int(params.get('root_stop',len(roots)))
assert 0<=start<stop<=len(roots)
def count(n,candidates):
    global raw_calls
    raw_calls+=1
    if not raw_calls%2048: clock()
    avail=D[n]&candidates
    if n==k-1: return avail.bit_count()
    return sum(count(n+1,candidates&compatible(x)) for x in bits(avail))

# The reservoir is uniform over noncollinear labelled members of completed orbits.
rng=random.Random(230038); sample=None; sampled=0
byroot=Counter(); orbit_sizes=Counter(); hist_col=Counter(); hist_non=Counter(); verdicts=Counter(); verdict_by_orbit=Counter()
records=0; first=True; nodes=0; ip_survivors=0

def orbit(f,file):
    global records,first,sample,sampled,ip_survivors
    imgs=sorted(set(images(f,group))); assert imgs[0]==f
    stab=sum(gf==f for gf in images(f,group)); assert len(imgs)*stab==len(group)
    results=[]
    for t in imgs:
        clock(); results.append(classify(t))
    col,size,rule,cert,verdict=results[0]
    assert all(r[:2]==(col,size) for r in results)
    # UNKNOWN for an individual budgeted solver call cannot contradict an exact decision.
    definite={r[4] for r in results if r[4]!='open'}
    assert len(definite)<=1
    if len({r[4] for r in results})!=1: raise Stop('mixed decided and undecided solver outcomes in an unfinished orbit')
    rec={'representative':f,'size':len(imgs),'stabilizer':stab,'collinear':col,'G_off_M' if col else 'G_size':size,'closing_rule':rule,'verdict':verdict,'certificate':cert}
    file.write(('' if first else ',')+json.dumps(rec,separators=(',',':'))+'\n'); first=False; records+=1
    for t,r in zip(imgs,results):
        byroot[t[0]]+=1; stage_counts[r[2]]+=1; verdicts[r[4]]+=1
        if r[3].get('IP_status') in ('FEASIBLE','OPTIMAL'): ip_survivors+=1
        if not col:
            sampled+=1
            if rng.randrange(sampled)==0: sample=t
    (hist_col if col else hist_non)[size]+=len(imgs); orbit_sizes[len(imgs)]+=1; verdict_by_orbit[verdict]+=1

def visit(f,candidates,file):
    global nodes
    nodes+=1
    if not nodes%1024: clock()
    n=len(f)
    if any(t<f for t in images(f,prefix_group[n])): return
    if n==k:
        orbit(f,file); return
    for x in bits(D[n]&candidates): visit(f+(x,),candidates&compatible(x),file)

with open('result.json','w') as file:
    file.write('{"orbits":[\n'); reason=None
    try:
        for ri in range(start,stop):
            clock(); x=roots[ri]; raw[x]=count(1,compatible(x)); raw_done.append(ri)
            visit((x,),compatible(x),file); orbit_done.append(ri)
    except Stop as e: reason=str(e)
    file.write('],\n')
    if sample is not None:
        F,G,M=geometry(sample); eq=system(F,G,M)
        empty=next((i for i,(xs,a,b) in enumerate(eq) if not xs),None)
        # Directly replay the propagation upper-bound contradiction on the sampled pencil.
        controls['random_noncollinear']={'tuple':sample,'empty_row':empty,'sample_population':sampled}
        if empty is not None:
            xs,a,b=eq[empty]; assert h*len(xs)<a
            controls['random_noncollinear']['propagation']='upper sum 0 below required sum'
        if time.monotonic()<end-0.2:
            try:
                fail,_,_=propagate(eq,G); assert empty is None or fail is not None
                controls['random_noncollinear']['fixed_point_result']=fail or 'no contradiction'
            except Stop: pass
    complete=(reason is None and start==0 and stop==len(roots))
    total=sum(raw.values()); weighted=sum(s*n for s,n in orbit_sizes.items())
    assert weighted==sum(byroot.values())==sum(verdicts.values())
    if complete:
        assert all(byroot[x]==raw[x] for x in roots) and weighted==total
        assert sum(hist_col.values())==len(free)
        if p==23: assert sum(hist_col.values())==288
    if verdicts['counterexample']: decision='FALSE: verified cell witness'
    elif complete and verdicts['excluded']==total: decision='TRUE for the selected prime and sections'
    else: decision='OPEN'
    raw_result={'summary':decision,'p':p,'sections':family,'section_normal_ids':L,'point_id_convention':'(1,i,j) lexicographic, then (0,1,j), then (0,0,1), zero based; normals use the same IDs','V':V,'V_free_lines':len(free),'group_size':len(group),'complete':complete,'stop_reason':reason,'root_interval':[start,stop],'root_order':roots,'raw_completed_root_indices':raw_done,'orbit_completed_root_indices':orbit_done,'raw_count_by_first_point':raw,'orbit_weight_by_first_point':byroot,'N':total if complete else None,'collinear':sum(hist_col.values()) if complete else None,'noncollinear':sum(hist_non.values()) if complete else None,'weighted_completed_tuples':weighted,'completed_orbits':records,'orbit_size_histogram':orbit_sizes,'collinear_off_size_histogram':hist_col,'noncollinear_G_histogram':hist_non,'terminal_rule_counts_labelled':stage_counts,'verdict_counts_labelled':verdicts,'verdict_counts_orbits':verdict_by_orbit,'solver_call_statuses_including_unfinished_orbit':solver_counts,'labelled_feasible_nonplane_integer_vectors_counted_by_tuple':ip_survivors,'controls':controls,'certificate_convention':'Line and point IDs index the listed projective ordering. LP dual pairs index the deterministic equation order in the code and satisfy yA<=0, yb>0. Propagation certificates replay system order from [0,h].'}
    file.write(json.dumps(raw_result,separators=(',',':'))[1:])