# MathResearchLab experiment 049c41a3-0496-46a9-bcc9-3441fc870386
# Check all direction signs, enumerate projective incidences, and test a four-ridge character family
# sha256(code) = 4604e7a8e4ca71b8993d7d0c38116b9b7765ededb5edce5d51f81386f71a1c32
# parameters: {"seed": 920013, "trials": 10000, "sample_primes": [11, 13, 17, 19, 23]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, random, time
from itertools import product, permutations
from collections import Counter
import numpy as np
from ortools.sat.python import cp_model
params = json.load(open(os.environ['MRL_PARAMS']))
rng = random.Random(params['seed'])
start = time.monotonic()

def norm(v,p):
    a = next(x % p for x in v if x % p)
    k = pow(a,-1,p)
    return tuple(x*k % p for x in v)

def cross(a,b):
    x,y,z = a
    u,v,w = b
    return (y*w-z*v,z*u-x*w,x*v-y*u)

def directions(p):
    return sorted({norm(v,p) for v in product((-1,0,1),repeat=3) if any(v)})

def geometry(p):
    D = set(directions(p))
    pending = {(1,y,z) for y in range(p) for z in range(p)} | {(0,1,z) for z in range(p)} | {(0,0,1)}
    pending -= D
    hist = Counter()
    low = []
    while pending:
        t = min(pending)
        orb = {norm(tuple(v[i]*s[i] for i in range(3)),p) for v in permutations(t) for s in product((-1,1),repeat=3)}
        assert orb <= pending
        pending -= orb
        lines = {norm(cross(t,v),p) for v in D}
        size = len(lines)
        assert all(any(sum(a*b for a,b in zip(v,L)) % p == 0 for v in D) for L in lines)
        hist[size] += len(orb)
        if size <= 9:
            low.append({'representative':t,'incidences':size,'members':sorted(orb)})
    assert len(D)==13 and sum(hist.values())==p*p+p+1-13
    return {'minimum':min(hist),'histogram':dict(hist),'orbits_at_most_9':low}

def line_data(p):
    x,y = np.indices((p,p),dtype=np.int64).reshape(2,-1)
    data = []
    for a,b,c in directions(p):
        if a:
            data.append((((y-b*x)%p)*p,c*x))
        elif b:
            data.append((p*x,c*y))
        else:
            assert len(np.unique(x*p+y)) == p*p
    assert len(data)==12
    return x,y,data

def direct(z,p,data):
    for base,offset in data:
        labels = base+(z-offset)%p
        if np.bincount(labels,minlength=p*p).max()>1:
            return False
    return True

def character(p):
    return np.array([0]+[1 if pow(x,(p-1)//2,p)==1 else -1 for x in range(1,p)])

def sampling(p):
    x,y,data = line_data(p)
    u = np.arange(p)
    w = u*character(p)
    i,j = np.triu_indices(p,1)
    inv = np.array([pow(int(t),-1,p) for t in (j-i)])
    def slopes(f):
        return set(np.unique(((f[j]-f[i])*inv)%p).tolist())
    def affine():
        return (rng.randrange(p)*u+rng.randrange(p))%p
    def charfun():
        return (affine()+rng.randrange(1,p)*w)%p
    def uniform():
        return np.array([rng.randrange(p) for _ in range(p)])
    samplers = [(affine,affine),(affine,charfun),(charfun,affine),(charfun,charfun),(uniform,uniform),(uniform,affine),(charfun,uniform)]
    A = (0,1,p-1)
    assert direct((2*x+4*y)%p,p,data) and not direct(0*x,p,data)
    tally = Counter()
    first = None
    for _ in range(params['trials']):
        kind = rng.randrange(len(samplers))
        G,H = samplers[kind]
        g,h = G(),H()
        ng,nh = slopes(g),slopes(h)
        pred = all(c not in ng and c not in nh for c in A) and all((c-s*k)%p not in ng for k in nh for s in (1,-1) for c in A)
        obs = direct((g[x]+h[y])%p,p,data)
        tally[f'{kind},{int(pred)},{int(obs)}'] += 1
        if first is None and pred!=obs:
            first = {'g':g.tolist(),'h':h.tolist(),'criterion':pred,'direct':obs}
    return {'kind_order':['affine/affine','affine/character','character/affine','character/character','uniform/uniform','uniform/affine','character/uniform'],'counts_by_kind_criterion_direct':dict(tally),'first_mismatch':first}

def ridges(p):
    x,y,data = line_data(p)
    W = np.arange(p)*character(p)
    forms = [x,y,x+y,x-y]
    model = cp_model.CpModel()
    B = [model.NewIntVar(0,p-1,f'b{i}') for i in range(4)]
    active = [model.NewBoolVar(f'active{i}') for i in range(4)]
    for v,flag in zip(B,active):
        model.Add(v!=0).OnlyEnforceIf(flag)
        model.Add(v==0).OnlyEnforceIf(flag.Not())
    model.Add(sum(active)>=2)
    alpha = model.NewIntVar(0,p-1,'alpha')
    beta = model.NewIntVar(0,p-1,'beta')
    sizes = []
    for a,b in [(1,0),(0,1),(1,1),(1,-1)]:
        steps = (a,b,a+b,a-b)
        ids = [i for i,s in enumerate(steps) if s]
        diff = [W[(forms[i]+steps[i])%p]-W[forms[i]%p] for i in ids]
        allowed = [(0,0,0,m) for m in range(2,p-1)]
        for lead in range(3):
            for tail in product(range(p),repeat=2-lead):
                v = (0,)*lead+(1,)+tail
                vals = sum(c*d for c,d in zip(v,diff))%p
                used = np.bincount(vals,minlength=p)>0
                used |= used[(-np.arange(p))%p]
                missing = np.flatnonzero(~used).tolist()
                if len(missing)<3:
                    continue
                for k in range(1,p):
                    free = {(-k*u)%p for u in missing}
                    coeff = tuple(k*c%p for c in v)
                    allowed.extend(coeff+(m,) for m in free if (m+1)%p in free and (m-1)%p in free)
        tilt = model.NewIntVar(0,p-1,f'tilt{a}_{b}')
        model.AddModuloEquality(tilt,a*alpha+b*beta+p,p)
        assert (0,0,0,(2*a+4*b)%p) in allowed
        model.AddAllowedAssignments([B[i] for i in ids]+[tilt],allowed)
        sizes.append(len(allowed))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.max_time_in_seconds = min(8.0,max(0.01,105-(time.monotonic()-start)))
    status = solver.Solve(model)
    out = {'status':solver.StatusName(status),'table_sizes':sizes}
    if status in (cp_model.FEASIBLE,cp_model.OPTIMAL):
        coeff = [solver.Value(v) for v in B]
        a,b = solver.Value(alpha),solver.Value(beta)
        z = (a*x+b*y+sum(k*W[f%p] for k,f in zip(coeff,forms)))%p
        assert direct(z,p,data)
        grid = z.reshape(p,p)
        periods = []
        for i,j in product(range(p),repeat=2):
            if i or j:
                delta = (np.roll(grid,(-i,-j),axis=(0,1))-grid)%p
                if np.all(delta==delta[0,0]):
                    periods.append((i,j,int(delta[0,0])))
        out.update(coefficients=coeff,tilt=[a,b],translation_periods=periods)
    return out

primes = [p for p in range(11,102) if all(p%d for d in range(2,int(p**0.5)+1))]
out = {'summary':'Exact incidence orbits, sampled sign checks, and bounded CP-SAT decisions for four quadratic-character ridges.','geometry':{p:geometry(p) for p in primes},'sampling':{},'four_ridges':{}}
for p in params['sample_primes']:
    out['sampling'][p] = sampling(p)
for p in [23,29]:
    out['four_ridges'][p] = ridges(p)
with open('result.json','w') as f:
    json.dump(out,f)