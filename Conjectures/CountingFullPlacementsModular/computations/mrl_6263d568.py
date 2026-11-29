# MathResearchLab experiment 6263d568-9803-4f56-bc84-16302e61deb7
# X-ray lattice, projective stabilizers, and minimum signed support
# sha256(code) = a80c99ecee61241f3547077c3abb1a53b6b171e6d165403db105e9e619fb60c7
# parameters: {"matrix_primes": [11, 13, 17], "prime_limit": 10000, "seconds_per_solve": 12, "patterns": {}}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ['MRL_PARAMS']))
from itertools import permutations
from math import comb, gcd, isqrt, prod
from time import monotonic
import numpy as np
from ortools.sat.python import cp_model

end = monotonic() + 96

def det(u, v):
    return u[0]*v[1] - u[1]*v[0]

def stabilizers(limit):
    D = [(1, 0)] + [(s, 1) for s in range(-3, 4)]
    candidates = []
    for u, v, w in permutations(D, 3):
        # Images of infinity, zero, one. The two matrix columns sum to a multiple of w.
        h, k = det(w, v), det(u, w)
        a, c = h*u[0], h*u[1]
        b, d = k*v[0], k*v[1]
        divisor = 0
        for x, y in D:
            image = (a*x+b*y, c*x+d*y)
            divisor = gcd(divisor, prod(det(image, t) for t in D))
        candidates.append(([a, b, c, d], divisor))
    rational = [M for M, g in candidates if g == 0]
    primes = [p for p in range(11, limit+1) if all(p % t for t in range(2, isqrt(p)+1))]
    exceptional = []
    for p in primes:
        group = []
        for M, g in candidates:
            if g % p:
                continue
            a, b, c, d = M
            assert (a*d-b*c) % p
            scale = pow(next(x % p for x in M if x % p), -1, p)
            group.append(tuple(x*scale % p for x in M))
        assert len(group) == len(set(group)) and (1,0,0,1) in group and (1,0,0,p-1) in group
        if len(group) > 2:
            exceptional.append({'p':p, 'order':len(group), 'matrices':group})
    # Independent projective-line sanity check over Q: the triple maps include both signs.
    assert any(b == c == 0 and a == d for a,b,c,d in rational)
    assert any(b == c == 0 and a == -d for a,b,c,d in rational)
    return {'Q_matrices_up_to_scale':rational, 'primes_checked':len(primes), 'inclusive_limit':limit, 'exceptional':exceptional}

def incidence(p):
    A = np.zeros((8*p,p*p), dtype=np.int64)
    for y in range(p):
        for z in range(p):
            labels = [y] + [(z+m*y) % p for m in range(-3,4)]
            for i, c in enumerate(labels):
                A[i*p+c,y*p+z] = 1
    return A

def rank_mod(A, q):
    B = A.copy() % q
    r = 0
    for j in range(B.shape[1]):
        choices = np.flatnonzero(B[r:,j])
        if not choices.size:
            continue
        t = r + int(choices[0])
        B[[r,t]] = B[[t,r]]
        pivot = (B[r] * pow(int(B[r,j]), -1, q)) % q
        B[r+1:] = (B[r+1:] - B[r+1:,j:j+1]*pivot) % q
        r += 1
        if r == len(B):
            break
    return r

def lattice(A, p):
    gram = A @ A.T
    for i in range(8):
        for j in range(8):
            block = gram[i*p:(i+1)*p,j*p:(j+1)*p]
            expected = p*np.eye(p,dtype=int) if i == j else np.ones((p,p),dtype=int)
            assert np.array_equal(block,expected)
    r = rank_mod(A, 2)
    # Seven independent block-total relations give this rational upper bound.
    assert r == 8*p-7
    s = rank_mod(A, p)
    return {'p':p, 'shape':list(A.shape), 'rank_Q':r, 'rank_Fp':s, 'smith_diagonal_multiplicities':{'1':s, str(p):r-s, '0':8*p-r}, 'matches_prediction':s == 8*p-28}

def optimize(A, p, target, seconds):
    homogeneous = not any(target)
    rhs = np.zeros(8*p,dtype=np.int64)
    rhs[-p:] = target
    model = cp_model.CpModel()
    plus = [model.NewBoolVar('a'+str(i)) for i in range(p*p)]
    minus = [model.NewBoolVar('b'+str(i)) for i in range(p*p)]
    for a,b in zip(plus,minus):
        model.Add(a+b <= 1)
    for row,t in zip(A,rhs):
        indices = np.flatnonzero(row).tolist()
        model.Add(sum(plus[i]-minus[i] for i in indices) == int(t))
    support = sum(plus)+sum(minus)
    lower = 16 if homogeneous else sum(abs(v) for v in target)
    model.Add(support >= lower)
    known = None
    if homogeneous:
        model.Add(plus[0] == 1)
        model.Add(minus[1] == 1)
        known = np.array([int(z == 4*y % p)-int(z == (5*y+1) % p) for y in range(p) for z in range(p)],dtype=np.int64)
        assert known[0] == 1 and known[1] == -1 and np.array_equal(A @ known,rhs)
        model.Add(support <= int(np.count_nonzero(known)))
        for i,v in enumerate(known):
            model.AddHint(plus[i],int(v == 1))
            model.AddHint(minus[i],int(v == -1))
    model.Minimize(support)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = max(0.01,min(seconds,end-monotonic()))
    solver.parameters.num_search_workers = 4
    solver.parameters.random_seed = 1
    status = solver.Solve(model)
    report = {'p':p,'kind':'ghost' if homogeneous else 'prescribed','last_class_target':target,'status':solver.StatusName(status),'elementary_lower':lower,'minimum':None}
    if status in (cp_model.FEASIBLE,cp_model.OPTIMAL,cp_model.UNKNOWN):
        report['solver_lower_bound'] = solver.BestObjectiveBound()
    if status in (cp_model.FEASIBLE,cp_model.OPTIMAL):
        known = np.array([solver.Value(a)-solver.Value(b) for a,b in zip(plus,minus)],dtype=np.int64)
        assert np.array_equal(A @ known,rhs) and set(known.tolist()) <= {-1,0,1}
        assert int(np.count_nonzero(known)) == int(solver.ObjectiveValue())
        if status == cp_model.OPTIMAL:
            report['minimum'] = int(np.count_nonzero(known))
    if status == cp_model.INFEASIBLE:
        assert not homogeneous
    if known is not None:
        report['upper_bound'] = int(np.count_nonzero(known))
        report['witness_y_z_sign'] = [[i//p,i%p,int(v)] for i,v in enumerate(known) if v]
    return report

result = {'summary':'Exact lattice and projective computations. Each signed optimization reports its own CP-SAT status and any verified witness.', 'stabilizers':stabilizers(int(params['prime_limit'])), 'lattice':[], 'optimization':[]}
for p in params['matrix_primes']:
    assert p in (11,13,17)
    A = incidence(p)
    result['lattice'].append(lattice(A,p))
    default = [(((-1)**i*comb(7,i)+p//2) % p)-p//2 for i in range(8)] + [0]*(p-8)
    target = params.get('patterns',{}).get(str(p),default)
    assert len(target) == p and all(type(x) is int for x in target)
    assert sum(target) == 0 and sum(x != 0 for x in target) == 8
    assert all(sum(v*pow(i,k,p) for i,v in enumerate(target)) % p == 0 for k in range(7))
    for t in ([0]*p,target):
        result['optimization'].append(optimize(A,p,t,float(params['seconds_per_solve'])))
with open('result.json','w') as f:
    json.dump(result,f)
