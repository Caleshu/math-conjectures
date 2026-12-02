# MathResearchLab experiment 35561368-3652-49f0-a734-250446917b7a
# Independent integer enclosures for the Weil–Estermann check
# sha256(code) = db348d61b714d6b2b543761d14474eebf42a665c61ce8946c9b8cadc25f670c2
# parameters: {"k_max": 5000, "n_max": 200}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from math import gcd
from time import monotonic
import numpy as np
from mpmath import iv

params = json.load(open(os.environ['MRL_PARAMS']))
K,N = params['k_max'],params['n_max']
assert 2 <= K <= 5000 and 1 <= N <= 200
start = monotonic()
iv.dps = 60
Q = 1 << 84
scale = 1 << 44
assert K*(scale+2) < (1 << 63)

def floor_dyadic(t):
    s,m,e,_ = t
    m = -m if s else m
    return m << e if e >= 0 else m >> (-e)

def primitive_coordinate(v):
    lo,hi = (v*Q)._mpi_
    a = floor_dyadic(lo)
    b = -floor_dyadic((1-hi[0],hi[1],hi[2],hi[3]))
    assert b-a <= 2
    return (a+b)//2

def cosine_table(k):
    theta = 2*iv.pi/k
    u,v = primitive_coordinate(iv.cos(theta)),primitive_coordinate(iv.sin(theta))
    a,b = Q,0
    table = np.empty(k,dtype=np.int64)
    # Use symmetry and compute only half a period. At j the complex error
    # is <= 6*j/Q: unit multiplication preserves the previous error,
    # the rounded multiplier contributes <= 2*sqrt(2)/Q for norm <= 2,
    # and truncating the two product coordinates costs <= sqrt(2)/Q.
    assert 6*k*scale < Q
    for j in range(k//2+1):
        value = (a*scale)//Q
        table[j] = value
        if j:
            table[k-j] = value
        a,b = (a*u-b*v)//Q,(a*v+b*u)//Q
    # Including the final truncation, error < 2 units of 'scale'.
    assert table[0] == scale
    if k%2 == 0:
        assert abs(int(table[k//2])+scale) <= 2
    return table

tau = [0]*(K+1)
for d in range(1,K+1):
    for k in range(d,K+1,d):
        tau[k] += 1
assert tau[1:3] == [1,2]
violations, unresolved = [], []
last = 1
# Pair h with -h. Their complex phases are conjugate. For k>2 there
# are no self-pairs, so exactly twice the half-system cosine sum is A.
for k in range(2,K+1):
    if monotonic()-start > 103:
        break
    table = cosine_table(k)
    half = [h for h in range(1,k//2+1) if gcd(h,k)==1]
    mult = 1 if k == 2 else 2
    h = np.array(half,dtype=np.intp)
    neg_inv = np.array([(-pow(a,-1,k))%k for a in half],dtype=np.intp)
    radius = 2*mult*len(half)
    target = k*(tau[k]*scale)**2
    # Evaluate blocks in machine integers; squares for proof use Python int.
    for first in range(1,N+1,32):
        ns = np.arange(first,min(N+1,first+32),dtype=np.intp)
        indices = (ns[:,None]*h+neg_inv)%k
        sums = mult*table[indices].sum(axis=1,dtype=np.int64)
        for n,s in zip(ns,sums):
            s = int(s)
            if k == 2:
                assert abs(s-int((-1)**(int(n)-1))*scale) <= radius
            if (abs(s)+radius)**2 <= target:
                continue
            record = [k,int(n),s,radius,tau[k]]
            if max(0,abs(s)-radius)**2 > target:
                violations.append(record)
            else:
                unresolved.append(record)
    last = k
certified = not violations and not unresolved
out = {'summary':f'Completed all n=1 through {N} for k=1 through {last}. Exact maximum on this rectangle is 1.' if certified else f'Completed k through {last}; inspect exceptions before asserting a maximum.', 'requested_k_max':K, 'completed_k_max':last, 'n_range':[1,N], 'complete':last==K, 'pairs_checked':last*N, 'maximum_on_completed_rectangle':'1' if certified else None, 'exact_witness':{'k':1,'n':1,'A':1,'tau':1}, 'scale':scale,'exception_fields':['k','n','scaled_center','scaled_radius','tau'],'violations':violations,'unresolved':unresolved}
with open('result.json','w') as f:
    json.dump(out,f)
