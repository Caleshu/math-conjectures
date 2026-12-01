# MathResearchLab experiment eb3f6479-0b85-45de-a4e8-585676171c28
# Shared-line rational dual search for a specified joint witness moment
# sha256(code) = 03eead5f6a6f39636c20ee901b111148a686ed8610565fa5a45bf52925804846
# parameters: {"root": [3, 7], "s": 3, "lp_seconds": 25}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import math
import os
import time
from fractions import Fraction
import numpy as np
from ortools.linear_solver import pywraplp

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
p = 23
n = p**3
b,t = params.get('root',[3,7])
s = int(params.get('s',3))
assert b in (3,4) and t in range(p) and t not in {0,2,21,b-1,b,b+1,2*b} and (b,t) not in {(4,1),(4,7)}
assert s in range(p) and s not in {0,1,22,2,21,11,12}

def cell(x,y,z):
    return (x*p+y)*p+z

def xyz(q):
    return q//529,(q//23)%23,q%23

def attack(q,r):
    v = [(a-b)%p for a,b in zip(xyz(q),xyz(r))]
    h = next((a for a in v if a),0)
    return bool(h) and all(a in (0,h,(-h)%p) for a in v)

def legal(points):
    return not any(attack(q,r) for q,r in itertools.combinations(set(points),2))

root = [cell(0,0,0),cell(1,0,b),cell(2,0,t)]

def validate(T):
    assert len(T)==3 and all(isinstance(q,int) and 0<=q<n for q in T)
    A,B,C = map(xyz,T)
    assert A[1]==B[1]==C[1] and len(set(T))==3 and legal(root+T)
    assert (B[2]-A[2]-s*(B[0]-A[0]))%p==0
    assert (C[2]-A[2]-s*(C[0]-A[0]))%p!=0

def example(j,previous):
    for x,z in itertools.product(range(p),repeat=2):
        A = cell(x,j,z)
        for k in range(1,12):
            B = cell((x+k)%p,j,(z+s*k)%p)
            if not legal(previous+[A,B]):
                continue
            for cx,cz in itertools.product(range(p),repeat=2):
                C = cell(cx,j,cz)
                if (cz-z-s*(cx-x))%p and legal(previous+[A,B,C]):
                    return [A,B,C]
    raise ValueError('No diagnostic triple')

if 'pair' in params:
    I,H = params['pair']
else:
    I = example(0,root)
    H = example(1,root+I)
validate(I)
validate(H)
assert xyz(I[0])[1]!=xyz(H[0])[1]
coords = np.indices((p,p,p),dtype=np.int32).reshape(3,-1).T
D = [v for v in itertools.product((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]
blocks = []
for v in D:
    k = next(i for i in range(3) if v[i])
    a = (coords[coords[:,k]==0,None,:]+np.arange(p)[None,:,None]*np.array(v))%p
    blocks.append(((a[...,0]*p+a[...,1])*p+a[...,2]).astype(np.int16))
lines = np.concatenate(blocks)
plane = (coords[:,2]-2*coords[:,0]-4*coords[:,1])%p==0
assert lines.shape==(6877,23) and np.all(plane[lines].sum(axis=1)==1)

def solve_rows(rows, state, limit):
    # state = 1 for X=1, 0 for X=0, -1 for an independent shared cell column.
    solver = pywraplp.Solver.CreateSolver('GLOP')
    assert solver is not None
    inf = solver.infinity()
    cols = {int(q):solver.RowConstraint(0,0,'') for q in np.flatnonzero(state==-1)}
    norm = solver.RowConstraint(1,1,'')
    variables = []
    for row in rows:
        v = solver.NumVar(-inf,inf,'')
        variables.append(v)
        counts = state[row]
        off = int(np.count_nonzero(counts==1))-1
        if off:
            norm.SetCoefficient(v,off)
        for q in row[counts==-1]:
            cols[int(q)].SetCoefficient(v,1)
    solver.SetTimeLimit(max(1,int(1000*limit)))
    result = solver.Solve()
    names = ('OPTIMAL','FEASIBLE','INFEASIBLE','UNBOUNDED','ABNORMAL','MODEL_INVALID','NOT_SOLVED')
    raw = next((k for k in names if getattr(pywraplp.Solver,k,None)==result),str(result))
    output = {'floating_dual_lp_status':raw,'joint_event_status':'UNKNOWN'}
    if raw not in ('OPTIMAL','FEASIBLE'):
        return output
    vec = [v.solution_value() for v in variables]
    if not all(map(math.isfinite,vec)):
        return output
    for den in (1,16,256,65536,1000000):
        if time.monotonic()-start>100:
            break
        w = {k:Fraction(a).limit_denominator(den) for k,a in enumerate(vec) if abs(a)>1e-9}
        residual = {}
        off = Fraction(0)
        for k,c in w.items():
            if not c:
                continue
            off -= c
            for q in rows[k]:
                q = int(q)
                if state[q]==1:
                    off += c
                elif state[q]==-1:
                    residual[q] = residual.get(q,0)+c
        if off and not any(residual.values()):
            output.update(joint_event_status='INFEASIBLE',certificate={'identity':'sum c_L * (sum_{q in L} X_q - 1) * Y_i * Y_h = Y_i * Y_h after forced/zero substitutions','line_weights':[[k,str(c/off)] for k,c in w.items() if c], 'gram_factors':[]})
            break
    return output

# A two-equation control where neither equation separately forces w=0.
ctrl = solve_rows(np.array([[0,1],[0,2]],dtype=int),np.array([-1,0,1]),1)
assert ctrl['joint_event_status']=='INFEASIBLE'
if not legal(root+I+H):
    q,r = next((q,r) for q in I for r in H if attack(q,r))
    ans = {'joint_event_status':'INFEASIBLE','certificate':{'incompatible_endpoints':[q,r],'gram_factors':[]}}
else:
    forced = set(root+I+H)
    state = np.full(n,-1,dtype=np.int8)
    for q in range(n):
        if q in forced:
            state[q]=1
        elif any(attack(q,r) for r in forced):
            state[q]=0
    ans = solve_rows(lines,state,min(55.0,float(params.get('lp_seconds',25))))
ans.update(summary='Full shared-column conditional line test for one joint witness event. Only an exactly replayed identity excludes it.',root=[b,t],s=s,pair=[I,H],line_count=len(lines),control=ctrl['joint_event_status'])
with open('result.json','w') as f:
    json.dump(ans,f,separators=(',',':'))