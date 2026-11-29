# MathResearchLab experiment 8a54891a-1cae-40dd-9a1f-172ec862dbd2
# Exact counts and normalized ratios for two, three, and four slopes
# sha256(code) = ef85baebce414aef238ad02536147c3f313efe028f25d3950b6a8ef61da21829
# parameters: {"seconds": 96}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ['MRL_PARAMS']))
from fractions import Fraction
from itertools import permutations
from math import comb, factorial
from time import monotonic
import numpy as np

slopes = {2:(0,1),3:(-1,0,1),4:(-1,0,1,2)}
prime_list = [2,3,5,7,11,13,17,19,23,29,31,37]
# Literature inputs only. They are never used in the recursive search.
semi_fixed = {2:0,3:1,5:3,7:19,11:3441,13:79259,17:94471089,19:4613520889,23:19686730313955,29:18674231142723249003,31:2427915096775283929115}
torus = {2:0,3:0,5:10,7:28,11:88,13:4524,17:140692,19:820496,23:128850048,29:605917055356,31:13404947681712}
byte_pop = np.array([i.bit_count() for i in range(256)],dtype=np.uint8)

def ratio(n,p,r):
    value = Fraction(n*p**((r-1)*p),p**comb(r,2)*factorial(p)**r)
    return {'numerator':str(value.numerator),'denominator':str(value.denominator),'decimal':float(value)}

def direct(p,M):
    return sum(all(len({(v+m*y) % p for y,v in enumerate(h)}) == p for m in M) for h in permutations(range(p)))

def det(u,v):
    return u[0]*v[1]-u[1]*v[0]

def slope_orbits(p,M):
    forbidden = {(-m) % p for m in M}
    D = [(1,0)] + [(s,1) for s in sorted(forbidden)]
    # All our direction sets contain infinity, 0, and either 1 or -1.
    anchor = next(s for s in sorted(forbidden) if s)
    def act(Mt,s):
        a,b,c,d = Mt
        v = (c*s+d) % p
        return (a*s+b)*pow(v,-1,p) % p if v else None
    group = []
    for u,v,w in permutations(D,3):
        h,k = det(w,v), anchor*det(u,w)
        Mt = (h*u[0],k*v[0],h*u[1],k*v[1])
        a,b,c,d = Mt
        image = {act(Mt,s) for s in forbidden}
        image.add(a*pow(c,-1,p) % p if c % p else None)
        if image == forbidden | {None}:
            group.append(Mt)
    todo = set(range(p))-forbidden
    orbits = []
    while todo:
        s = min(todo)
        orbit = {act(Mt,s) for Mt in group}
        assert s in orbit and orbit <= todo
        orbits.append(sorted(orbit))
        todo -= orbit
    return orbits

def enumerate_case(p,r,deadline):
    M = slopes[r]
    if p <= 3:
        return {'complete':True,'N':direct(p,M)}
    full = (1 << p)-1
    bits = np.array([1 << i for i in range(p)],dtype=np.uint64)
    fullword = np.uint64(full)
    def rotate(v,k):
        k %= p
        if not k:
            return v
        return ((v << k) & fullword) | (v >> (p-k))
    orbits = slope_orbits(p,M)
    nodes = 0
    counted = 0
    finished = []
    def visit(y,states,weight):
        nonlocal nodes,counted
        for start in range(0,states.shape[1],2048):
            if monotonic() >= deadline:
                raise TimeoutError
            masks = states[:,start:start+2048]
            nodes += masks.shape[1]
            available = fullword ^ np.bitwise_or.reduce(masks,axis=0)
            if y == p-2:
                counted += weight*int(byte_pop[available.view(np.uint8)].sum())
                continue
            parent,choice = np.nonzero((available[:,None] & bits[None,:]) != 0)
            if not parent.size:
                continue
            selected = bits[choice]
            children = np.stack([rotate(masks[i,parent] | selected,-m) for i,m in enumerate(M)])
            visit(y+1,children,weight)
    try:
        for orbit in orbits:
            s = orbit[0]
            # At row 2 the origin attacks -2m and the row-1 queen attacks s-m.
            initial = np.array([[(1 << ((-2*m) % p)) | (1 << ((s-m) % p))] for m in M],dtype=np.uint64)
            before = counted
            visit(2,initial,p*len(orbit))
            finished.append({'orbit':orbit,'pinned_count':(counted-before)//(p*len(orbit))})
    except TimeoutError:
        return {'complete':False,'N_lower_bound':counted,'finished_orbits':finished,'batch_states':nodes}
    return {'complete':True,'N':counted,'finished_orbits':finished,'batch_states':nodes}

for p in (5,7):
    for r,M in slopes.items():
        check = enumerate_case(p,r,monotonic()+3)
        assert check['complete'] and check['N'] == direct(p,M)

jobs = [(p,r) for p in prime_list for r in (2,3,4) if (r <= 3 and p <= 31) or (r == 4 and 17 <= p <= 37)]
# Spend the largest slices on the first new four-slope cases and the toroidal spot checks.
priority = {(17,4):13,(19,4):14,(23,4):9,(17,3):9,(19,3):10,(23,3):10}
weights = [priority.get((p,r),3 if p >= 13 else 1) for p,r in jobs]
end = monotonic() + min(98,float(params['seconds']))
rows = []
for i,(p,r) in enumerate(jobs):
    weight = weights[i]
    budget = max(0.001,(end-monotonic())*weight/sum(weights[i:]))
    row = enumerate_case(p,r,monotonic()+budget)
    row.update(p=p,r=r,enumeration_status='EXHAUSTED' if row['complete'] else 'TIME_LIMIT')
    reference = p*semi_fixed[p] if r == 2 else torus[p] if r == 3 else None
    if reference is not None:
        row['literature_N'] = reference
        row['ratio_from_literature_N'] = ratio(reference,p,r)
        row['independent_comparison'] = 'unresolved'
    if row['complete']:
        row['ratio_from_enumeration'] = ratio(row['N'],p,r)
        if reference is not None:
            row['independent_comparison'] = 'agrees' if row['N'] == reference else 'DISAGREES'
    rows.append(row)
with open('result.json','w') as f:
    json.dump({'summary':'Counts include output translations. Exact ratios identify their input source. TIME_LIMIT rows contain only the independently enumerated lower bound and any separate literature benchmark.','direct_sanity_primes':[5,7],'rows':rows},f)
