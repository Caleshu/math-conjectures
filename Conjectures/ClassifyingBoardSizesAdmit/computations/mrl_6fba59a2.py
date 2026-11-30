# MathResearchLab experiment 6fba59a2-67f4-47cd-b3ff-a9b5641d6b3b
# Nonlinear lifts on four plane types and three families of parallel-layer lines
# sha256(code) = 879c9c12ff746c9af91e99a60f34959bac901cf34f88b45f8cda2c3fa8c0b38b
# parameters: {"cases": ["p120", "p112", "p113", "p123", "l001", "l111", "l110"], "seconds": 85, "workers": 4}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools, json, os, time
from ortools.sat.python import cp_model
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
end = start + min(98, float(params.get('seconds', 85)))
P = 7
W = [pow(i, 7, 49) for i in range(7)]
D = [v for v in itertools.product((-1,0,1), repeat=3) if next((a for a in v if a),0)==1]
planes = {'p120':(1,2,0), 'p112':(1,1,2), 'p113':(1,1,3), 'p123':(1,2,3)}
lines = {'l001':(2,3,4,5), 'l111':(2,4), 'l110':(3,4)}
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def projective(w):
    inv = pow(next(x for x in w if x%7), -1, 7)
    return tuple(x*inv%7 for x in w)
def normal_check():
    universe = {projective(w) for w in itertools.product(range(7), repeat=3) if any(w)}
    wanted = universe - {projective(v) for v in D}
    seen = set()
    sizes = {}
    for name,w in planes.items():
        orbit = {projective(tuple(a*b for a,b in zip(t,s))) for t in itertools.permutations(w) for s in itertools.product((-1,1),repeat=3)}
        assert not (orbit & seen)
        seen.update(orbit)
        sizes[name] = len(orbit)
    assert seen == wanted and len(seen)*7 == 308
    return sizes
def linepoint(name,k,s,m,q):
    if name=='l110': return (s,(k-s)%7,(m*s+q)%7)
    b = (m*s+q)%7
    return (s,b,k if name=='l001' else (k-s-b)%7)
def check(points,dirs):
    return len(points)==49 and all({dot(v,x)%49 for x in points}==set(range(49)) for v in dirs)
def solve(name,dirs,limit,sanity=False):
    tick=time.monotonic()
    model=cp_model.CpModel()
    def var(a,b): return model.NewIntVar(a,b,'')
    def residue(expr,p,shift):
        z=var(0,p-1)
        model.AddModuloEquality(z,expr+shift,p)
        return z
    is_plane=name in planes or sanity
    omega_rows=[]
    if is_plane:
        w=(1,1,-1) if sanity else planes[name]
        low=[y for y in itertools.product(range(7),repeat=3) if dot(w,y)%7==0]
        omega_rows=[[W[a] for a in y] for y in low]
        anchor=low.index((0,0,0))
        y1=next(i for i,y in enumerate(low) if any(y))
        j=next(j for j,a in enumerate(low[y1]) if a)
    else:
        # One selector per layer controls all seven of its low points.
        for k in range(7):
            choices=list(itertools.product(lines[name],range(7) if k else (0,)))
            choice=var(0,len(choices)-1)
            for s in range(7):
                values=[linepoint(name,k,s,m,q) for m,q in choices]
                row=[]
                for j0 in range(3):
                    column=[W[y[j0]] for y in values]
                    if len(set(column))==1: row.append(column[0])
                    else:
                        z=var(0,48)
                        model.AddElement(choice,column,z)
                        row.append(z)
                omega_rows.append(row)
        anchor,y1,j=0,1,0
    h=[[var(0,6) for j0 in range(3)] for i in range(49)]
    for z in h[anchor]: model.Add(z==0)
    model.Add(h[y1][j]==0)
    if sanity:
        # On (a,b,a+b), the three high digits (b,a,a) separate their respective coordinate fibers.
        scale=-((low[y1][1],low[y1][0],low[y1][0])[j])*pow(low[y1][j],-1,7)
        for i,(a,b,c) in enumerate(low):
            for j0,val in enumerate((b,a,a)): model.Add(h[i][j0]==(val+scale*low[i][j0])%7)
    for v in dirs:
        fibers={}
        for i,wr in enumerate(omega_rows):
            if is_plane:
                sig=dot(v,low[i])%7
                numerator=dot(v,wr)-W[sig]
                assert numerator%7==0
                value=residue(dot(v,h[i])+numerator//7,7,70)
            else:
                sig=None
                value=residue(dot(v,wr)+7*dot(v,h[i]),49,294)
            fibers.setdefault(sig,[]).append(value)
        for f in fibers.values(): model.AddAllDifferent(f)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=max(0.01,min(limit,end-time.monotonic()))
    solver.parameters.num_search_workers=int(params.get('workers',4))
    solver.parameters.random_seed=19
    status=solver.Solve(model)
    rec={'status':solver.StatusName(status),'seconds':round(time.monotonic()-tick,3),'branches':solver.NumBranches(),'conflicts':solver.NumConflicts()}
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        def read(z): return z if isinstance(z,int) else solver.Value(z)
        pts=[tuple((read(a)+7*solver.Value(b))%49 for a,b in zip(wr,hr)) for wr,hr in zip(omega_rows,h)]
        assert check(pts,dirs) and (0,0,0) in pts
        if is_plane: assert all(dot(w,x)%7==0 for x in pts)
        else:
            for k in range(7):
                observed={tuple(t%7 for t in x) for x in pts[7*k:7*k+7]}
                assert any(observed=={linepoint(name,k,s,m,q) for s in range(7)} for m in lines[name] for q in (range(7) if k else (0,)))
        rec.update(verified_projection_count=len(dirs),points=pts)
    elif status==cp_model.INFEASIBLE: rec['certificate']='Pending independent proof in Program 2'
    return rec
out={'plane_orbit_sizes':normal_check(),'cases':{}}
sanity=solve('sanity',[(1,0,0),(0,1,0),(0,0,1)],3,True)
assert sanity['status'] in ('OPTIMAL','FEASIBLE')
out['sanity']={k:v for k,v in sanity.items() if k!='points'}
cases=params.get('cases',list(planes)+list(lines))
for i,name in enumerate(cases):
    left=end-time.monotonic()
    if left<1: out['cases'][name]={'run':False}; continue
    out['cases'][name]=solve(name,D,min(float(params.get('per_case',90)),left/(len(cases)-i)))
out['summary']='Each reported witness passed direct modular projection checks. CP-SAT infeasibility alone is recorded without certificate.'
with open('result.json','w') as f: json.dump(out,f)
