# MathResearchLab experiment 052c01e5-14f4-45f6-ad21-b2dc5a1e0237
# Independent direct-difference census and pinned pair exact cover
# sha256(code) = 01927f8a58a95191ae724a7a0986c7ec705c6fa9bb5da9a18e2b23ef5c81a52b
# parameters: {"seconds": 108, "random_seed": 41023}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ['MRL_PARAMS']))
import bisect
import itertools as it
import operator
import random
import signal
from fractions import Fraction
from functools import reduce
import numpy as np

out = {'status':'OPEN', 'phase':'initialization', 'shards':[], 'completion_orbits':[], 'controls':{}}

def timeout(*args):
    raise TimeoutError('internal wall-clock limit')

def require(condition, message):
    if not condition:
        raise ValueError(message)

def union(values):
    return reduce(operator.or_, values, 0)

def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit

def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b)) % p

def neg(a,p):
    return tuple((-x)%p for x in a)

def half(a,p):
    return min(a,neg(a,p))

def norm(a,p):
    inv = pow(next(x%p for x in a if x%p),-1,p)
    return tuple(x*inv%p for x in a)

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def expand(s,p):
    return (0,)+s+tuple((-x)%p for x in reversed(s))

def legal(s,p):
    f = expand(s,p)
    return all(len({(y+k*x)%p for x,y in enumerate(f)})==p for k in (-1,0,1))

def seeds_and_orbits(p):
    h=(p-1)//2
    pairbit=[1<<min(x,p-x) for x in range(p)]
    opts=[[(y,pairbit[y],pairbit[(y+t)%p],pairbit[(y-t)%p]) for y in range(1,p)] for t in range(1,h+1)]
    seeds=[]
    def visit(prefix,u,v,w):
        if len(prefix)==h:
            seeds.append(tuple(prefix)); return
        for y,a,b,c in opts[len(prefix)]:
            if not (a&u or b&v or c&w):
                prefix.append(y); visit(prefix,u|a,v|b,w|c); prefix.pop()
    visit([],1,1,1)
    require(seeds==sorted(set(seeds)) and all(legal(s,p) for s in seeds),'invalid odd seed census')
    remaining=set(seeds); orbits=[]
    for s in seeds:
        if s not in remaining: continue
        f=expand(s,p); inv=tuple(f.index(x) for x in range(p)); images=set()
        for g,sign,k in it.product((f,inv),(-1,1),range(1,p)):
            ki=pow(k,-1,p)
            images.add(tuple(sign*k*g[t*ki%p]%p for t in range(1,h+1)))
        require(images<=remaining and min(images)==s,'orbit partition')
        remaining-=images; orbits.append((s,len(images)))
    require(not remaining and sum(w for _,w in orbits)==len(seeds),'orbit weight mismatch')
    return seeds,orbits

class Board:
    def __init__(self,p):
        self.p=p; self.h=h=(p-1)//2
        e=((1,0,0),(0,1,0),(0,0,1))
        self.bases=[(e[0],e[1]),(e[1],e[2]),(e[0],e[2])]
        for i,j in ((0,1),(0,2),(1,2)):
            for sign in (1,-1):
                a=tuple(x+sign*y for x,y in zip(e[i],e[j]))
                self.bases.append((a,e[3-i-j]))
        self.normal=[norm(cross(a,b),p) for a,b in self.bases]
        self.V=sorted({norm(v,p) for v in it.product((-1,0,1),repeat=3) if any(v)})
        for i,(a,b) in enumerate(self.bases):
            directions={norm(v,p) for v in (a,b,tuple(x+y for x,y in zip(a,b)),tuple(x-y for x,y in zip(a,b)))}
            require({v for v in self.V if not dot(v,self.normal[i],p)}==directions,'basis directions')
            for j in range(i):
                require(norm(cross(self.normal[i],self.normal[j]),p) in self.V,'plane intersection')
        self.rays=[(1,x,y) for x in range(p) for y in range(p)]+[(0,1,y) for y in range(p)]+[(0,0,1)]
        self.lines=[n for n in self.rays if any(not dot(n,v,p) for v in self.V)]
        self.inc={r:tuple(i for i,n in enumerate(self.lines) if not dot(r,n,p)) for r in self.rays}
        self.unit={r:sum(1<<(8*i) for i in ids) for r,ids in self.inc.items()}
        ones=sum(1<<(8*i) for i in range(len(self.lines)))
        self.bias=(127-h)*ones; self.high=128*ones
        self.attack=np.zeros((p,p,p),dtype=np.bool_)
        for v in self.V:
            for k in range(1,p): self.attack[tuple(k*x%p for x in v)]=True
        self.grid=[np.array([self.cell(i,t,y) for t,y in it.product(range(p),repeat=2) if t or y],dtype=np.int16) for i in range(9)]
    def cell(self,i,t,y):
        a,b=self.bases[i]; return tuple((t*x+y*z)%self.p for x,z in zip(a,b))
    def pairs(self,i,s):
        return [self.cell(i,t,y) for t,y in enumerate(s,1)]
    def load(self,qs):
        return sum(self.unit[norm(q,self.p)] for q in qs)
    def over(self,x):
        return bool((x+self.bias)&self.high)
    def conflicts(self,A,B):
        # The lookup table is exactly the union of the 13 punctured attack rays.
        # Zero difference has a false entry. Coordinates of A and B are signed integers.
        A=np.asarray(A,dtype=np.int16); B=np.asarray(B,dtype=np.int16)
        def hit(sign):
            idx=tuple((A[:,k,None]+sign*B[None,:,k])%self.p for k in range(3))
            return self.attack[idx]
        return hit(-1)|hit(1)
    def check_tuple(self,sections):
        qs=[self.pairs(i,s) for i,s in enumerate(sections)]
        require(all(legal(s,self.p) for s in sections),'illegal section')
        for i in range(9):
            for j in range(i):
                f=self.conflicts(qs[i],qs[j]); g=self.conflicts(qs[j],qs[i])
                require(np.array_equal(f,g.T) and not f.any(),'direct tuple conflict')
        require(not self.over(sum(self.load(row) for row in qs)),'line capacity')
    def line_key(self,q,v):
        pivot=next(i for i,x in enumerate(v) if x)
        return tuple((q[k]-q[pivot]*v[k])%self.p for k in range(3) if k!=pivot)
    def check_placement(self,S):
        p=self.p
        require((0,0,0) in S and len(S)==p*p and all(neg(q,p) in S for q in S),'size or symmetry')
        counts=[len({self.line_key(q,v) for q in S}) for v in self.V]
        require(counts==[p*p]*13,'attack-line coverage'); return counts

class Cover:
    def __init__(self,B):
        self.B=B; p=B.p; self.points=[]; self.row_id={}; self.rows=[]; self.cols=[]; ids={}; self.off=0
        for q in it.product(range(p),repeat=3):
            if not any(q) or q!=half(q,p) or norm(q,p) in B.V: continue
            r=len(self.rows); self.row_id[q]=r; self.points.append(q); items=[]
            for j,v in enumerate(B.V):
                key=(j,half(B.line_key(q,v),p)); c=ids.setdefault(key,len(ids))
                if c==len(self.cols): self.cols.append(0)
                self.cols[c]|=1<<r; items.append(c)
            self.rows.append(tuple(items))
            if all(dot(n,q,p) for n in B.normal): self.off|=1<<r
        require(len(self.cols)==13*(p*p-1)//2 and len(self.rows)==(p**3-1-13*(p-1))//2,'pair-cover dimensions')
    def solve(self,sections,witness=None):
        B=self.B; p=B.p
        pins=[self.row_id[half(q,p)] for j,s in enumerate(sections) for q in B.pairs(j,s)]
        occupied=[c for r in pins for c in self.rows[r]]
        require(len(set(pins))==9*B.h and len(set(occupied))==len(occupied),'pinned row conflict')
        active=set(range(len(self.cols)))-set(occupied)
        live=self.off & ~union(self.cols[c] for c in occupied)
        picked=pins.copy(); count=0; found=False; nodes=0
        def dfs(live):
            nonlocal count,found,nodes
            nodes+=1
            if not active:
                S={(0,0,0)}
                for r in picked:
                    q=self.points[r]; S.update((q,neg(q,p)))
                B.check_placement(S); count+=1
                if witness is not None and S==witness: found=True
                return
            size=p+1; choices=0
            for c in active:
                m=self.cols[c]&live; n=m.bit_count()
                if not n: return
                if n<size: choices=m; size=n
            for r in bits(choices):
                row=self.rows[r]; active.difference_update(row); picked.append(r)
                dfs(live & ~union(self.cols[c] for c in row))
                picked.pop(); active.update(row)
                if found: return
        dfs(live)
        return {'leaves':count,'nodes':nodes,'witness_seen':found,'exhausted':not found}

def witness_control():
    B=Board(29); p=B.p; squares={x*x%p for x in range(1,p)}; bank={}; slopes=None
    for a,b in it.product(range(p),repeat=2):
        vals=[(z-a*x-b*y)%p for x,y,z in B.V]
        if 0 in vals: continue
        sig=tuple(v in squares for v in vals)
        if sig in bank:
            slopes=(a,b,*bank[sig]); break
        bank[sig]=(a,b)
    require(slopes is not None,'QR pair missing'); a,b,c,d=slopes; S=set()
    for x,y in it.product(range(p),repeat=2):
        m=(a*x+b*y)%p; n=(c*x+d*y)%p; S.add((x,y,m if (m-n)%p in squares else n))
    lines=B.check_placement(S); graph={(x,y):z for x,y,z in S}
    require(any((x*graph[1,0]+y*graph[0,1]-z)%p for x,y,z in S),'planar witness')
    ss=[]
    for j in range(9):
        s=[]
        for t in range(1,B.h+1):
            ys=[y for y in range(p) if B.cell(j,t,y) in S]; require(len(ys)==1,'witness section'); s.append(ys[0])
        ss.append(tuple(s))
    B.check_tuple(ss); res=Cover(B).solve(ss,S); require(res['witness_seen'],'positive completion control')
    return {'p':p,'slopes':slopes,'lines_per_direction':lines,'nonplanar':True,'centrally_symmetric':True,'direct_tuple_and_capacity':True,'cover':res}

def tables(B,seeds):
    p=B.p; h=B.h; allmask=(1<<len(seeds))-1
    positions=[tuple(t*p+y for t,y in enumerate(s)) for s in seeds]
    occ=[0]*(h*p)
    for k,row in enumerate(positions):
        for u in row: occ[u]|=1<<k
    allowed={}; loads=[]; halfgrid=slice(p-1,(h+1)*p-1)
    for i in range(9):
        units=[B.unit[norm(tuple(map(int,q)),p)] for q in B.grid[i][halfgrid]]
        loads.append([sum(units[u] for u in row) for row in positions])
    def install(i,j,f):
        bad=[union(occ[int(u)] for u in np.flatnonzero(row)) for row in f[halfgrid,halfgrid]]
        allowed[i,j]=[allmask ^ union(bad[u] for u in s) for s in positions]
    for i in range(9):
        for j in range(i):
            f=B.conflicts(B.grid[i],B.grid[j]); g=B.conflicts(B.grid[j],B.grid[i])
            require(f.shape==(p*p-1,p*p-1) and np.array_equal(f,g.T),'full direct relation symmetry')
            install(i,j,f); install(j,i,g)
    return allowed,loads

def census(B,root,allowed,loads,linear):
    selected=[-1]*9; selected[0]=root; all_linear=0; mixed=[]
    def dfs(dom,total,is_linear):
        nonlocal all_linear
        j,mask=min(dom,key=lambda pair:pair[1].bit_count()); rest=[(k,m) for k,m in dom if k!=j]
        if not rest and is_linear:
            all_linear+=(mask&linear).bit_count(); mask &= ~linear
        for s in bits(mask):
            nxt=total+loads[j][s]
            if B.over(nxt): continue
            selected[j]=s
            if not rest:
                mixed.append(tuple(selected)); continue
            reduced=[(k,m&allowed[j,k][s]) for k,m in rest]
            if all(m for _,m in reduced): dfs(reduced,nxt,is_linear and bool((linear>>s)&1))
    dfs([(j,allowed[0,j][root]) for j in range(1,9)],loads[0][root],bool((linear>>root)&1))
    return all_linear,mixed

def plane_controls(B,seeds,cover):
    p=B.p; index={s:i for i,s in enumerate(seeds)}; planes={}; by_slope={}; records=[]
    for n in B.rays:
        if any(not dot(n,v,p) for v in B.V): continue
        slopes=[-dot(n,a,p)*pow(dot(n,b,p),-1,p)%p for a,b in B.bases]
        ss=[tuple(k*t%p for t in range(1,B.h+1)) for k in slopes]; key=tuple(index[s] for s in ss)
        require(key not in planes,'plane section collision'); planes[key]=n; k=slopes[0]; by_slope[k]=by_slope.get(k,0)+1
        if k==2:
            B.check_tuple(ss); result=cover.solve(ss)
            # The plane itself is a valid completion by the checked nonzero dot products.
            require(result['exhausted'] and result['leaves']==1,'plane uniqueness control'); records.append([n,result['leaves']])
    require(len(planes)==288 and len(records)==16 and sorted(by_slope.values())==[14]*16+[16]*4,'288-plane control')
    out['controls']['planes']={'total':len(planes),'by_seed_slope':by_slope,'slope_two_completions':records}; return planes

def negative_controls(B,seeds,linear,allowed,planes,cover):
    rng=random.Random(int(params.get('random_seed',41023))); checks={}
    while len(checks)<50:
        chosen=[]
        for j in range(9):
            mask=linear
            for i,s in enumerate(chosen): mask &= allowed[i,j][s]
            if not mask: break
            chosen.append(rng.choice(list(bits(mask))))
        key=tuple(chosen)
        if len(key)!=9 or key in planes or key in checks: continue
        ss=[seeds[s] for s in key]; B.check_tuple(ss); result=cover.solve(ss)
        require(result['exhausted'] and result['leaves']==0,'noncollinear negative control'); checks[key]=result['leaves']
    out['controls']['noncollinear']=[{'slopes':[seeds[s][0] for s in key],'completions':v} for key,v in checks.items()]

def symmetry_classes(B,seeds,tuples):
    p=B.p
    def cells(key):
        return frozenset(half(q,p) for j,s in enumerate(key) for q in B.pairs(j,seeds[s]))
    lookup={cells(key):key for key in tuples}; require(len(lookup)==len(tuples),'tuple encoding collision')
    remaining=set(lookup); classes=[]
    for key in sorted(tuples):
        T=cells(key)
        if T not in remaining: continue
        orbit={frozenset(half((k*x%p,k*y%p,sign*k*z%p),p) for x,y,z in T) for k in range(1,p) for sign in (-1,1)}
        require(orbit<=remaining,'tuple symmetry closure'); remaining-=orbit; classes.append((key,len(orbit)))
    require(not remaining,'tuple symmetry partition'); return classes

def ray_lp(B,ss):
    # Eliminate fixed rays and zero residual line sums. On the remaining rational
    # system Ax=b, x>=0, test basic feasible solutions exactly. This audit does
    # not remove tuples from either the census or the completion queue.
    p=B.p; fixed={r:0 for r in B.rays if r in B.V or any(not dot(n,r,p) for n in B.normal)}
    for i,s in enumerate(ss):
        for q in B.pairs(i,s): fixed[norm(q,p)]+=1
    rhs=[B.h]*len(B.lines)
    for r,value in fixed.items():
        for j in B.inc[r]: rhs[j]-=value
    if min(rhs)<0: return {'status':'INFEASIBLE','reason':'fixed load exceeds line sum'}
    free=[r for r in B.rays if r not in fixed and all(rhs[j]>0 for j in B.inc[r])]; n=len(free)
    supports=[0]*len(rhs)
    for i,r in enumerate(free):
        for j in B.inc[r]: supports[j]|=1<<i
    equations={0:0}
    for j,(mask,b) in enumerate(zip(supports,rhs)):
        if mask in equations and equations[mask]!=b: return {'status':'INFEASIBLE','reason':'identical residual supports with unequal sums','normal':B.lines[j],'free_rays':n}
        equations[mask]=b
    basis={}
    for mask,b in equations.items():
        a=[Fraction((mask>>i)&1) for i in range(n)]+[Fraction(b)]
        for k,row in sorted(basis.items()):
            if a[k]:
                t=a[k]; a=[x-t*y for x,y in zip(a,row)]
        k=next((i for i in range(n) if a[i]),None)
        if k is None:
            if a[-1]: return {'status':'INFEASIBLE','reason':'inconsistent rational equations','free_rays':n}
        else:
            t=a[k]; basis[k]=[x/t for x in a]
    rows=list(basis.values()); rank=len(rows); tested=0
    for cols in it.combinations(range(n),rank):
        tested+=1; mat=[[row[i] for i in cols]+[row[-1]] for row in rows]
        for k in range(rank):
            j=next((i for i in range(k,rank) if mat[i][k]),None)
            if j is None: break
            mat[k],mat[j]=mat[j],mat[k]; t=mat[k][k]; mat[k]=[x/t for x in mat[k]]
            for i in range(rank):
                if i!=k and mat[i][k]:
                    t=mat[i][k]; mat[i]=[x-t*y for x,y in zip(mat[i],mat[k])]
        else:
            if all(row[-1]>=0 for row in mat):
                x=[Fraction(0)]*n
                for i,row in zip(cols,mat): x[i]=row[-1]
                require(all(sum(x[i] for i in bits(mask))==b for mask,b in equations.items()),'LP replay')
                return {'status':'FEASIBLE','free_rays':n,'positive_free_weights':[[r,str(v)] for r,v in zip(free,x) if v]}
    # A feasible nonnegative solution of minimum support has independent support
    # columns: a dependence can be signed and subtracted up to the first zero.
    # Extend those independent columns to a basis of the column space.
    return {'status':'INFEASIBLE','reason':'all column bases tested','bases_tested':tested,'free_rays':n}

def main():
    out['phase']='p=29 witness recovery'; out['controls']['positive']=witness_control()
    out['phase']='p=23 seed partition'; B=Board(23); p=B.p; seeds,orbits=seeds_and_orbits(p); index={s:i for i,s in enumerate(seeds)}
    linear=union(1<<i for i,s in enumerate(seeds) if all(y==s[0]*t%p for t,y in enumerate(s,1)))
    out['P']=len(seeds); out['orbit_count']=len(orbits); out['linear_seeds']=linear.bit_count(); out['weight_sum']=sum(w for _,w in orbits)
    out['partition']=[{'seed_half':s,'weight':w} for s,w in orbits]
    require(linear.bit_count()==20 and len(seeds)%11==9,'seed controls')
    out['phase']='direct differences on all ordered plane-cell pairs'; allowed,loads=tables(B,seeds)
    out['phase']='p=23 completion controls'; cover=Cover(B); planes=plane_controls(B,seeds,cover); negative_controls(B,seeds,linear,allowed,planes,cover)
    out['controls_passed']=True; out['phase']='nine-tuple census'; labelled_linear=0; labelled_mixed=0; queue=[]; special=None; other=0
    for s,w in orbits:
        al,mix=census(B,index[s],allowed,loads,linear); labelled_linear+=w*al; labelled_mixed+=w*len(mix)
        out['shards'].append({'seed_half':s,'weight':w,'all_linear':al,'nonlinear':len(mix)})
        if s==tuple(2*t%p for t in range(1,B.h+1)):
            require(w==4,'slope-two seed orbit size'); classes=symmetry_classes(B,seeds,mix)
            sizes=[v for _,v in classes]; special=(w*al,w*len(mix)); coordinate_linear=sum(all((linear>>i)&1 for i in key[:3]) for key in mix)
            out['slope_two']={'per_seed':[al,len(mix)],'weighted':special,'coordinate_linear':coordinate_linear,'all_coordinate_linear':coordinate_linear==len(mix),'tuple_orbit_sizes':sizes,'a_size22':sizes.count(22),'b_size11':sizes.count(11),'two_a_plus_b':2*sizes.count(22)+sizes.count(11)}
        else:
            other+=w*len(mix); classes=[(key,1) for key in mix]
        for key,size in classes: queue.append((s,w,key,size))
    out.update(all_linear=labelled_linear,nonlinear=labelled_mixed,other_nonlinear=other)
    require(special is not None and sum(w*u for s,w,key,u in queue)==labelled_mixed,'labelled tuple reconciliation')
    out['matches_census_predictions']=(len(orbits)==31 and labelled_linear==2329632 and special==(747120,528) and other==0 and out['slope_two']['all_coordinate_linear'] and out['slope_two']['two_a_plus_b']==12)
    out['phase']='nonlinear tuple completions'; count=0
    for s,w,key,size in queue:
        ss=[seeds[i] for i in key]; B.check_tuple(ss); res=cover.solve(ss); require(res['exhausted'],'unfinished enumeration')
        count+=w*size*res['leaves']; out['completion_orbits'].append({'seed_half':s,'seed_weight':w,'sections_half':ss,'tuple_weight_within_seed':size,'n_tau':res['leaves'],'nodes':res['nodes']})
    out['c0']=count; out['c0_dependency']='C-3fd6d3 for the already exhausted nine-linear branch'; out['decision_complete']=True
    out['phase']='separate rational ray-weight audit'; out['ray_LPs']=[]
    for rec in out['completion_orbits']: out['ray_LPs'].append(ray_lp(B,rec['sections_half']))
    out['phase']='finished'; out['status']='COMPLETE'

signal.signal(signal.SIGALRM,timeout); signal.setitimer(signal.ITIMER_REAL,min(110.0,max(1.0,float(params.get('seconds',108)))))
try:
    main()
except TimeoutError as exc:
    out['stop_reason']=str(exc)
except Exception as exc:
    out['status']='CHECK_FAILED'; out['stop_reason']=type(exc).__name__+': '+str(exc)
finally:
    signal.setitimer(signal.ITIMER_REAL,0)
    ctl='PASS' if out.get('controls_passed') else ('FAIL' if out['status']=='CHECK_FAILED' else 'INCOMPLETE')
    sp=out.get('slope_two',{}); weight=sp.get('weighted'); orbit0='('+','.join(map(str,weight))+')' if weight else 'OPEN'
    out['summary']='SUMMARY p=23 c0={} controls={} |P|={} orbits={} allLin={} orbit0={} otherNonlin={} nonlinOrbits={} status={}'.format(out.get('c0','OPEN'),ctl,out.get('P','OPEN'),out.get('orbit_count','OPEN'),out.get('all_linear','OPEN'),orbit0,out.get('other_nonlinear','OPEN'),len(sp['tuple_orbit_sizes']) if sp else 'OPEN',out['status'])
    with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))
    print(out['summary'],flush=True)