# MathResearchLab experiment c6764218-7a48-42b7-91b3-582bfc4dacbd
# Direct witness search and centrally symmetric CP-SAT shards
# sha256(code) = e578c95f90381318405e31a4c2259188fdbd8b04b61ba42541f91bb913093af0
# parameters: {"seed": 351, "seconds": 93, "local_seconds": 42, "sweeps": 2, "shard_seconds": 1.0, "workers": 1}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, random, math
from collections import Counter, deque
from itertools import combinations, permutations
import numpy as np
from ortools.sat.python import cp_model
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
p = 23
D = [(1,0),(0,1),(1,1),(1,-1)]
roots = [(b,t) for b in (3,4) for t in range(p) if t not in {0,2,p-2,b-1,b,b+1,2*b} and (b,t) not in {(4,7),(4,1)}]
assert len(roots) == 31
rng = random.Random(params.get('seed',351))
end = start + min(100,params.get('seconds',90))
local_end = min(end,start+params.get('local_seconds',42))

def affine(row):
    a = (row[1]-row[0])%p
    return all((z-row[0]-a*x)%p == 0 for x,z in enumerate(row))

def audit(f):
    assert len(f)==p and all(len(r)==p and all(type(z) is int and 0<=z<p for z in r) for r in f)
    bad_lines = 0
    for dx,dy in D:
        for k in range(p):
            X,Y = (0,k) if dx else (k,0)
            for c in (-1,0,1):
                bad_lines += len({(f[(Y+i*dy)%p][(X+i*dx)%p]-c*i)%p for i in range(p)}) != p
    cells = [(x,y,z) for y,row in enumerate(f) for x,z in enumerate(row)]
    bad_pairs = 0
    for (x,y,z),(u,v,w) in combinations(cells,2):
        ds = [(u-x)%p,(v-y)%p,(w-z)%p]
        step = next(i for i in ds if i)
        bad_pairs += all(i in (0,step,p-step) for i in ds)
    periods = []
    for dy in range(p):
        for dx in range(p):
            dz = (f[dy][dx]-f[0][0])%p
            if all((f[(y+dy)%p][(x+dx)%p]-z)%p==dz for x,y,z in cells):
                periods.append([dx,dy,dz])
    gradients = [len({(f[(y+dy)%p][(x+dx)%p]-z)%p for x,y,z in cells}) for dx,dy in D[:2]]
    return dict(line_checks=276,bad_lines=bad_lines,pair_checks=len(cells)*(len(cells)-1)//2,bad_pairs=bad_pairs,gradient_range_sizes=gradients,nonplanar=max(gradients)>1,nonaffine_slices=sum(not affine(r) for r in f),stabilizer=periods)

def normalize(f):
    cells=[(x,y,z) for y,r in enumerate(f) for x,z in enumerate(r)]
    for i,j,k in permutations(range(3)):
        g=[[None]*p for _ in range(p)]
        for q in cells: g[q[j]][q[i]]=q[k]
        for y,r in enumerate(g):
            for x,z in enumerate(r):
                for h in range(1,p):
                    for sign in (1,-1):
                        m=sign*pow(h,-1,p)
                        b=m*(r[(x+h)%p]-z)%p
                        t=m*(r[(x+2*h)%p]-z)%p
                        if (b,t) in roots:
                            return [[m*(g[(y+h*Y)%p][(x+h*X)%p]-z)%p for X in range(p)] for Y in range(p)]
    return None

def certificate(f):
    a=audit(f)
    assert a['bad_pairs']==a['bad_lines']==0
    if a['stabilizer']!=[[0,0,0]] or not a['nonplanar']: return {'array_yx':f,'audit':a}
    g=f if f[0][0]==0 and tuple(f[0][1:3]) in roots else normalize(f)
    result={'array_yx':f,'audit':a}
    if g is not None:
        ga=a if g is f else audit(g)
        assert ga['bad_lines']==ga['bad_pairs']==0 and ga['nonplanar'] and ga['stabilizer']==[[0,0,0]]
        result.update(rooted_array_yx=g,root=g[0][:3],rooted_audit=ga)
    return result

planes=[(a,b) for a in range(p) for b in range(p) if all((a*u+b*v-c)%p for u,v in D for c in (-1,0,1))]
assert len(planes)==288
plane=lambda a,b:[[int((a*x+b*y)%p) for x in range(p)] for y in range(p)]
control=plane(*planes[0]); ac=audit(control)
assert ac['bad_pairs']==ac['bad_lines']==0 and len(ac['stabilizer'])==529 and not ac['nonplanar']
broken=[r[:] for r in control]; broken[0][0]=(broken[0][0]+1)%p
bc=audit(broken); assert bc['bad_pairs'] and bc['bad_lines']
# Each cell touches twelve bins, one for each (direction, height slope).
groups=[]; shifts=[]
for y in range(p):
    for x in range(p):
        G=[]; T=[]
        for d,(dx,dy) in enumerate(D):
            k=(y-dy*x)%p if dx else x
            t=x if dx else y
            for j,c in enumerate((-1,0,1)):
                G.append((3*d+j)*p+k); T.append(c*t)
        groups.append(G); shifts.append(T)
G=np.array(groups); T=np.array(shifts); Z=np.arange(p)
def init_bins(f):
    h=np.array(f).ravel(); n=np.zeros((276,p),dtype=np.int16)
    np.add.at(n,(G,(h[:,None]-T)%p),1)
    return n,int((n*(n-1)//2).sum())
assert init_bins(control)[1]==0 and init_bins(broken)[1]==bc['bad_pairs']

def anneal(root,deadline,mode):
    b,t=root
    if mode%3==2:
        f=[rng.sample(range(p),p) for _ in range(p)]
    else:
        a,d=rng.choice([ab for ab in planes if ab[0]==b]); f=plane(a,d)
        for y in rng.sample(range(1,p),9 if mode%3==0 else 15):
            x=rng.randrange(p); f[y][x]=(f[y][x]+rng.randrange(1,p))%p
    f[0][:3]=[0,b,t]
    non=[not affine(r) for r in f]; nnon=sum(non); assert nnon>=10
    n,energy=init_bins(f); best=energy; steps=0
    while time.monotonic()<deadline:
        if energy==0: return best,steps,certificate(f)
        steps+=1
        for probe in range(18):
            i=rng.randrange(3,p*p); y,x=divmod(i,p); old=f[y][x]; oldbin=(old-T[i])%p
            if np.any(n[G[i],oldbin]>1): break
        scores=n[G[i,:,None],(Z[None,:]-T[i,:,None])%p].sum(axis=0); scores[old]-=12
        before=int(scores[old]); scores[old]=10000
        if non[y] and nnon==10:
            # Only the affine interpolation through two unchanged points could repair this row.
            u=(x+1)%p; v=(x+2)%p; slope=(f[y][v]-f[y][u])%p
            intercept=(f[y][u]-slope*u)%p
            if all(k==x or (z-intercept-slope*k)%p==0 for k,z in enumerate(f[y])):
                scores[(intercept+slope*x)%p]=10000
        low=int(scores.min()); choices=np.flatnonzero(scores==low)
        new=int(rng.choice(choices)) if rng.random()<0.87 else rng.randrange(p)
        delta=int(scores[new])-before
        temp=0.55+1.9*(1-(steps%600)/600)
        if scores[new]>=10000 or (delta>0 and rng.random()>=math.exp(-delta/temp)): continue
        n[G[i],oldbin]-=1; n[G[i],(new-T[i])%p]+=1; f[y][x]=new
        prev=non[y]; non[y]=not affine(f[y]); nnon+=int(non[y])-int(prev)
        assert nnon>=10
        energy+=delta; best=min(best,energy)
    if energy==0: return best,steps,certificate(f)
    return best,steps,None

local={}; witness=None; run=0; order=roots[:]; rng.shuffle(order)
remaining=max(0,local_end-time.monotonic()); quantum=remaining/(max(1,params.get('sweeps',2))*31)
while time.monotonic()<local_end and quantum>0 and witness is None:
    root=order[run%31]; best,steps,hit=anneal(root,min(local_end,time.monotonic()+quantum),run//31)
    rec=local.setdefault(str(root),{'best_attacking_pairs':best,'proposals':0,'starts':0})
    rec['best_attacking_pairs']=min(rec['best_attacking_pairs'],best); rec['proposals']+=steps; rec['starts']+=1
    if hit and hit['audit']['stabilizer']==[[0,0,0]]: witness=hit
    run+=1

# The odd extension fixes five entries of row zero from each root. Discard only direct attacks among those five.
def local_ok(b,t):
    pts=[(0,0),(1,b),(2,t),(-1,-b),(-2,-t)]
    return all(all((z-w-c*(x-u))%p for c in (-1,0,1)) for (x,z),(u,w) in combinations(pts,2))
allroots=sorted(((b,t) for b in range(p) for t in range(p) if local_ok(b,t)),key=lambda bt:(bt not in roots,bt))
reps=[i for i in range(1,p*p) if i<((-((i//p)))%p)*p+(-(i%p))%p]
assert len(reps)==264 and set(roots)<=set(allroots)
state=params.get('central_resume'); queue=deque(state['queue'] if state is not None else [[b,t,[]] for b,t in allroots]); closed=Counter(state['closed_nodes'] if state else {}); blocked=state['blocked'] if state else []
statuses=[]; periodic_hits=[]
def signed(z): return (z+11)%p-11
if queue and time.monotonic()<end-2 and witness is None:
    model=cp_model.CpModel(); h=[None]*(p*p); h[0]=0; free=[]
    for i in reps:
        y,x=divmod(i,p); var=model.NewIntVar(-11,11,'h'+str(i)); free.append(var); h[i]=var; h[(-y)%p*p+(-x)%p]=-var
    cache={}
    for dx,dy in D:
        for k in range(p):
            line=[((k+dy*t)%p*p+t if dx else t*p+k) for t in range(p)]
            for c in (-1,0,1):
                values=[]
                for t,i in enumerate(line):
                    shift=(-c*t)%p
                    if not c: values.append(h[i]); continue
                    if (i,shift) not in cache:
                        v=model.NewIntVar(0,p-1,''); model.AddModuloEquality(v,h[i]+shift+p,p); cache[i,shift]=v
                    values.append(cache[i,shift])
                model.AddAllDifferent(values)
    table=[[signed(a*(i%p)+b*(i//p)) for i in reps] for a,b in planes]
    model.AddForbiddenAssignments(free,table+blocked)
    # Sanity-check the CP signs, line indices and modulus encodings on a fixed plane before blocking planes.
    check=model.Clone(); check.Proto().constraints[-1].ClearField('table') if False else None
    # Replace the forbidden table by a trivially true enforcement condition on the control clone.
    # Clearing the entire last constraint makes it an empty, satisfied constraint.
    proto=check.Proto(); last=proto.constraints[-1]
    if hasattr(last,'Clear'): last.Clear()
    else: last.clear_table()
    for v,z in zip(free,table[0]): check.Add(v==z)
    cs=cp_model.CpSolver(); cs.parameters.max_time_in_seconds=1.5; cs.parameters.num_search_workers=1
    control_status=cs.StatusName(cs.Solve(check)); assert control_status not in ('INFEASIBLE','MODEL_INVALID'),control_status
    split_indices=[j for j,i in enumerate(reps) if i not in (1,2)]
    while queue and witness is None and time.monotonic()<end-1:
        b,t,path=queue.popleft(); m=model.Clone(); m.Add(h[1]==signed(b)); m.Add(h[2]==signed(t))
        # Binary splits of the 262 non-root domains. Replay a path without solver-internal checkpoints.
        bounds={}; depth=0
        def next_split():
            nonlocal_dummy=None
            for k in range(len(split_indices)):
                j=split_indices[(depth+k)%len(split_indices)]; lo,hi=bounds.get(j,(-11,11))
                if lo<hi: return j,lo,hi
            return None
        for bit in path:
            j,lo,hi=next_split(); mid=(lo+hi)//2; bounds[j]=(mid+1,hi) if bit else (lo,mid); depth+=1
        for j,(lo,hi) in bounds.items(): m.Add(free[j]>=lo); m.Add(free[j]<=hi)
        s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=min(params.get('shard_seconds',1.0),max(0.05,end-time.monotonic()-0.5)); s.parameters.num_search_workers=params.get('workers',1)
        code=s.Solve(m); status=s.StatusName(code); statuses.append([b,t,path,status]); key=f'{b},{t}'
        if status=='INFEASIBLE': closed[key]+=1
        elif status=='UNKNOWN':
            if next_split() is None: queue.append([b,t,path])
            else: queue.extend([[b,t,path+[bit]] for bit in (0,1)])
        elif status in ('OPTIMAL','FEASIBLE'):
            f=[[int(s.Value(h[y*p+x]))%p for x in range(p)] for y in range(p)]; hit=certificate(f)
            assert hit['audit']['nonplanar']
            if hit['audit']['stabilizer']==[[0,0,0]]: witness=hit
            else:
                periodic_hits.append(hit); row=[int(s.Value(v)) for v in free]; blocked.append(row); model.AddForbiddenAssignments(free,[row]); queue.appendleft([b,t,path])
        else: raise RuntimeError(status)
else: control_status='NOT_RUN'
openroots={(b,t) for b,t,path in queue}
result=dict(summary='Verified aperiodic placement' if witness else 'No verified aperiodic witness in this run',witness=witness,local_by_root=local,central_total_root_shards=len(allroots),central_open_root_shards=len(openroots),central_completed_roots=[list(bt) for bt in allroots if bt not in openroots and not (witness and statuses and statuses[-1][:2]==list(bt))],central_solver_calls=statuses,central_control_status=control_status,periodic_candidates=periodic_hits,central_resume={'queue':list(queue),'closed_nodes':dict(closed),'blocked':blocked},control={'plane_count':len(planes),'altered_plane_attacks':bc['bad_pairs']})
with open('result.json','w') as out: json.dump(result,out)
