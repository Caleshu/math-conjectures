# MathResearchLab experiment 4b0e2b58-5067-4fec-a19d-dda9444d3987
# Coset census through 3000, with an exact index-three shortcut
# sha256(code) = 3ef634c3570fd7a4ebd93ac4b1acde8d08baefd56deb670ee847d7395183801a
# parameters: {"p_max": 3000, "seconds": 100, "slice_seconds": 0.22}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, math
from itertools import product
from collections import Counter
import numpy as np
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
end = start+params['seconds']
M = tuple(range(-3,4))

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,math.isqrt(p)+1))]

def logs(p):
    factors = [d for d in primes(math.isqrt(p-1)+1) if (p-1)%d==0]
    rem = p-1
    for d in factors:
        while rem%d==0:
            rem //= d
    if rem>1:
        factors.append(rem)
    g = next(a for a in range(2,p) if all(pow(a,(p-1)//q,p)!=1 for q in factors))
    table = [-1]*p
    x = 1
    for i in range(p-1):
        table[x] = i
        x = x*g%p
    assert x==1 and min(table[1:])==0
    return table

def buckets(p,s,log):
    groups = {}
    for a in range(p):
        residues = [(a+m)%p for m in M]
        if 0 not in residues:
            key = tuple(log[r]%s for r in residues)
            groups.setdefault(key,[]).append(a)
    return groups

# Column order in every signature is m=-3,...,3. At index i, the
# targets along one coordinate are either a+i or a-i, hence the
# signature entries are either all a or (a,a+1,a+2) modulo three.
base = 3**np.arange(7,dtype=np.int64)
digits = np.array(list(product(range(3),repeat=7)),dtype=np.int64)
idx = digits@base
switch = np.array(list(product(range(2),repeat=7)),dtype=np.int64)
second = np.stack([((digits+v)%3)@base for v in switch]).astype(np.int32)
third = np.stack([((digits+2*v)%3)@base for v in switch]).astype(np.int32)

def count3(groups):
    w = np.zeros(3**7,dtype=np.int64)
    for a,vals in groups.items():
        w[sum(x*3**j for j,x in enumerate(a))] = len(vals)
    # The whole nonnegative sum is bounded by (p-7)^3.
    return int(np.sum(w[idx]*w[second]*w[third]))

def verify_witness(p,log,groups):
    key,vals = next((k,v) for k,v in groups.items() if len(v)>=2)
    slopes = [vals[0],vals[0],vals[1]]
    h = [0]+[y*slopes[log[y]%3]%p for y in range(1,p)]
    assert all(len({(z+m*y)%p for y,z in enumerate(h)})==p for m in M)
    stabilizers = []
    for c in range(p):
        stabilizers.append(sum(all((h[(c+u*y)%p]-h[c]-u*(h[(c+y)%p]-h[c]))%p==0 for y in range(1,p)) for u in range(1,p)))
    assert (p-1)//max(stabilizers)==3
    # Project the actual p^2 board points along each 3D attack direction.
    # The first nonzero component is +1, so no inverse is required.
    checked = 0
    for v in product((-1,0,1),repeat=3):
        j = next((i for i,t in enumerate(v) if t),None)
        if j is None or v[j]<0:
            continue
        i,k = [a for a in range(3) if a!=j]
        occupied = bytearray(p*p)
        for x in range(p):
            for y in range(p):
                pt = (x,y,(2*x+h[y])%p)
                line = p*((pt[i]-v[i]*pt[j])%p)+(pt[k]-v[k]*pt[j])%p
                assert not occupied[line]
                occupied[line] = 1
        checked += 1
    assert checked==13
    return {'p':p,'primitive_root':log.index(1),'signature':key,'slopes':slopes,'h':h,'stabilizer_orders_by_center':stabilizers,'board_points':p*p,'direction_classes_verified':checked}

class Budget(Exception):
    pass

def general(groups,s,deadline):
    # Each bit represents one signature. Multiplicities count distinct
    # slopes and can be reused independently in different tuple positions.
    keys = list(groups)
    w = [len(groups[k]) for k in keys]
    full = (1<<len(keys))-1
    by_coord = [[0]*s for _ in M]
    planes = [0 for _ in range(max(w,default=0).bit_length())]
    for j,k in enumerate(keys):
        bit = 1<<j
        for m,t in enumerate(k):
            by_coord[m][t] |= bit
        for b in range(w[j].bit_length()):
            if w[j]>>b & 1:
                planes[b] |= bit
    cache = {}
    def compatible(j,gap):
        pair = (j,gap)
        if pair not in cache:
            bad = 0
            for m,t in enumerate(keys[j]):
                bad |= by_coord[m][(t-gap)%s]
            cache[pair] = full ^ bad
        return cache[pair]
    total = nodes = 0
    def dfs(options,factor):
        nonlocal total,nodes
        nodes += 1
        if nodes%128==1 and time.monotonic()>=deadline:
            raise Budget
        if len(options)==1:
            total += factor*sum((options[0]&mask).bit_count()<<b for b,mask in enumerate(planes))
            return
        todo = options[0]
        while todo:
            bit = todo & -todo
            todo ^= bit
            j = bit.bit_length()-1
            nxt = [v & compatible(j,gap) for gap,v in enumerate(options[1:],1)]
            if all(nxt):
                dfs(nxt,factor*w[j])
            elif todo.bit_count()%64==0 and time.monotonic()>=deadline:
                raise Budget
    try:
        dfs([full]*s,1)
        return total,True
    except Budget:
        return total,False

def brute(p,s,groups):
    choices = [k for k,v in groups.items() for _ in v]
    return sum(all(len({(i+k[j])%s for i,k in enumerate(ks)})==s for j in range(7)) for ks in product(choices,repeat=s))

for p,s in [(13,3),(11,5)]:
    groups = buckets(p,s,logs(p))
    v,done = general(groups,s,end)
    assert done and v==brute(p,s,groups)
    if s==3:
        assert count3(groups)==v

rows = []
jobs = []
witness = None
for p in primes(params['p_max']):
    wanted = [s for s in (3,4,5,6) if (p-1)%s==0]
    if not wanted:
        continue
    log = logs(p)
    # Proper periods needed by the requested levels are only 1,2,3.
    exact_period = {1:max(0,p-7)}
    if (p-1)%2==0:
        b2 = buckets(p,2,log)
        exact_period[2] = sum(len(v)**2 for v in b2.values())-exact_period[1]
    for s in wanted:
        groups = buckets(p,s,log)
        const = sum(len(v)**s for v in groups.values())
        lower_period = sum(v for t,v in exact_period.items() if t<s and s%t==0)
        # Primitive words within each single bucket, by period subtraction.
        def primitive_words(b,t):
            return b**t-sum(primitive_words(b,d) for d in range(1,t) if t%d==0)
        const_primitive = sum(primitive_words(len(v),s) for v in groups.values())
        done = s==3 or not groups
        value = count3(groups) if s==3 else const
        if s==3:
            exact_period[3] = value-lower_period
            if witness is None and any(len(v)>1 for v in groups.values()):
                witness = verify_witness(p,log,groups)
        benchmark = math.factorial(s)**7*((p-7)/s**7)**s if p>7 else None
        rec = {'p':p,'s':s,'constant_shift':const,'constant_shift_exact_period':const_primitive,'max_bucket':max(map(len,groups.values()),default=0),'proper_period_count':lower_period,'status':'EXHAUSTED' if done else 'BASELINE_ONLY','L_exact_or_lower':value,'level_exact_or_lower':max(value-lower_period,const_primitive),'benchmark':benchmark}
        rows.append(rec)
        if not done:
            jobs.append(rec)

for rec in jobs:
    if time.monotonic()+0.15>=end:
        break
    p,s = rec['p'],rec['s']
    groups = buckets(p,s,logs(p))
    value,done = general(groups,s,min(end,time.monotonic()+params['slice_seconds']))
    value = max(value,rec['constant_shift'])
    rec.update(status='EXHAUSTED' if done else 'PARTIAL',L_exact_or_lower=value,level_exact_or_lower=max(rec['constant_shift_exact_period'],value-rec['proper_period_count']))

first = {}
for s in (3,4,5,6):
    subset = [r for r in rows if r['s']==s]
    hit = next((r['p'] for r in subset if r['level_exact_or_lower']>0),None)
    unresolved = [r['p'] for r in subset if (hit is None or r['p']<hit) and r['status']!='EXHAUSTED']
    first[s] = {'least_witnessed_prime':hit,'smaller_unresolved_in_range':unresolved,'least_certified':hit is not None and not unresolved}
for r in rows:
    if r['benchmark']:
        r['ratio_exact_or_lower'] = r['L_exact_or_lower']/r['benchmark']
with open('result.json','w') as f:
    json.dump({'summary':'L counts ordered, origin-centered coset tuples. EXHAUSTED denotes exact values. Other entries give rigorous lower bounds. Ratios use the proposed asymptotic benchmark.','rows':rows,'first_occurrences':first,'first_cube_bucket_collision':witness,'sanity':'weighted search matched direct tuple enumeration; index-three shortcut cross-checked','seconds':time.monotonic()-start},f)