# MathResearchLab experiment 21649063-4425-401e-9d95-8efdbac59ad6
# Exhaustive Hessenberg traces and exact multiplicities of monotone interval products
# sha256(code) = a01d0cd45a27ea9d561c3b3e6f2cbda703d787ad20efba1fbf1e64a91e2e1259
# parameters: {"n_max": 8, "seconds": 100}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ['MRL_PARAMS']))
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial
from time import monotonic

N = int(params['n_max'])
assert 1 <= N <= 8
stop = monotonic() + min(104.0, float(params['seconds']))

@lru_cache(None)
def parts(n, top):
    if n == 0: return ((),)
    return tuple((a,)+rest for a in range(min(n,top),0,-1) for rest in parts(n-a,a))

def sorted_parts(values): return tuple(sorted(values, reverse=True))

@lru_cache(None)
def power(r):
    # Newton's identity p_r = r*h_r - sum_{i<r} p_i*h_{r-i}.
    out = Counter({(r,):r})
    for i in range(1,r):
        for t,c in power(i).items(): out[sorted_parts(t+(r-i,))] -= c
    return out

@lru_cache(None)
def power_product(rho):
    if not rho: return {():1}
    out = Counter()
    for s,a in power(rho[0]).items():
        for t,b in power_product(rho[1:]).items(): out[sorted_parts(s+t)] += a*b
    return out

def cycle_type(p):
    seen = set()
    sizes = []
    for i in range(len(p)):
        if i in seen: continue
        j, k = i, 0
        while j not in seen:
            seen.add(j)
            k += 1
            j = p[j]
        sizes.append(k)
    return sorted_parts(sizes)

def flags(n, prefix=()):
    i = len(prefix)
    if i == n:
        yield prefix
        return
    for x in range(max(i,prefix[-1] if i else 0), n):
        yield from flags(n,prefix+(x,))

def check_time():
    if monotonic()>=stop: raise TimeoutError

def check_traces(n, stats, negatives):
    F = list(flags(n))
    P = parts(n,n)
    idx = {t:i for i,t in enumerate(P)}
    assert len(F) == comb(2*n,n)//(n+1)
    counts = {f:[0]*len(P) for f in F}
    for p in permutations(range(n)):
        maximum = -1
        flag = []
        for x in p:
            maximum = max(maximum,x)
            flag.append(maximum)
        counts[tuple(flag)][idx[cycle_type(p)]] += 1
    for i in reversed(range(n)):
        check_time()
        for f in F:
            if f[i] <= max(i,f[i-1] if i else 0): continue
            prev = f[:i]+(f[i]-1,)+f[i+1:]
            counts[f] = [a+b for a,b in zip(counts[f],counts[prev])]
    char = [tuple(power_product(r).get(lam,0) for r in P) for lam in P]
    identity = tuple(range(n))
    full = (n-1,)*n
    minima = [None]*len(P)
    for f in F:
        check_time()
        v = counts[f]
        size = 1
        for i,x in enumerate(f): size *= x+1-i
        assert sum(v)==size
        tr = [sum(a*b for a,b in zip(line,v)) for line in char]
        assert sum(tr)==size
        if f==identity: assert tr==[int(lam==(1,)*n) for lam in P]
        if f==full: assert tr==[factorial(n)*int(lam==(n,)) for lam in P]
        for j,x in enumerate(tr):
            if minima[j] is None or x<minima[j]: minima[j]=x
            if x<0: negatives.append({'flag':[i+1 for i in f],'lambda':P[j],'trace':x})
        stats['boards_checked'] += 1
    stats['minima_by_partition'] = [[p,v] for p,v in zip(P,minima)]

def check_products(n, stats, failures):
    universe = tuple(range(n))
    initial = (universe,None)
    queue = deque([initial])
    seen = {initial}
    intervals = [(l,l+k-1) for l in universe for k in (2,3) if l+k<=n]
    while queue:
        check_time()
        f, last = queue.popleft()
        for l,r in intervals:
            if last is not None and (l<last[0] or r<last[1]): continue
            overlap = 0 if last is None else max(0, min(last[1],r)-max(last[0],l)+1)
            scalar = factorial(overlap)
            new = f[:l]+(r,)*(r-l+1)+f[r+1:]
            outside = f[:l]+f[r+1:]
            for values in combinations(universe,r-l+1):
                complement = [v for v in universe if v not in values]
                if any(v>bound for v,bound in zip(complement,outside)): continue
                actual = sum(all(v<=f[l+i] for i,v in enumerate(order)) for order in permutations(values))
                predicted = scalar if values[-1]<=r else 0
                if actual!=predicted:
                    failures.append({'flag':[v+1 for v in f], 'previous':None if last is None else [v+1 for v in last], 'next':[l+1,r+1], 'values':[v+1 for v in values], 'actual':actual, 'predicted':predicted})
                    return
            stats['product_transitions_checked'] += 1
            state = (new,(l,r))
            if state not in seen:
                seen.add(state)
                queue.append(state)
    stats['reachable_states'] = len(seen)

assert power(2)=={(2,):2,(1,1):-1}
assert power(3)=={(3,):3,(2,1):-3,(1,1,1):1}
rows, negatives, failures = [], [], []
status = 'COMPLETE'
try:
    for n in range(1,N+1):
        row = {'n':n,'boards_checked':0,'product_transitions_checked':0,'degree_complete':False}
        rows.append(row)
        check_traces(n,row,negatives)
        check_products(n,row,failures)
        if failures:
            status = 'PRODUCT_COUNTEREXAMPLE'
            break
        row['degree_complete'] = True
except TimeoutError:
    status = 'TIME_LIMIT'
passed = status=='COMPLETE' and not negatives and not failures
out = {'summary':f'{sum(r["boards_checked"] for r in rows)} boards and {sum(r["product_transitions_checked"] for r in rows)} interval transitions checked, with {len(negatives)} negative traces and {len(failures)} product failures.', 'status':status, 'all_passed':passed, 'degrees':rows, 'negative_traces':negatives,'product_failures':failures}
with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))