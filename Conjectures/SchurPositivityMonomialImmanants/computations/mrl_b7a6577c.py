# MathResearchLab experiment b7a6577c-433c-4e80-99d6-ce51d2ddda00
# Generic polynomial coefficients for C1 and C2, and the Kazhdan–Lusztig character test
# sha256(code) = 4ae9d21b378b883211f8288817f2abab90d702c085465c02e527758dbf608588
# parameters: {"n_max": 6, "seconds": 105}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, itertools, math
from collections import Counter
from functools import cache
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(108, params.get('seconds', 105))
def guard():
    if time.monotonic() >= deadline:
        raise TimeoutError

@cache
def compositions(n):
    if n == 0:
        return ((),)
    return tuple((j,) + tail for j in range(1, n+1) for tail in compositions(n-j))
def partition(xs):
    return tuple(sorted(xs, reverse=True))
def mul(a,b):
    c = Counter()
    for i,x in a.items():
        for j,y in b.items():
            c[partition(i+j)] += x*y
    return {k:v for k,v in c.items() if v}
@cache
def power(r):
    a = Counter({(r,):r})
    for i in range(1,r):
        a.subtract(mul(power(i), {(r-i,):1}))
    return dict(a)
@cache
def character(rho):
    a = {():1}
    for r in rho:
        a = mul(a,power(r))
    return a
def cycles(w):
    seen = set()
    lengths = []
    for x in range(len(w)):
        if x in seen:
            continue
        j, r = x, 0
        while j not in seen:
            seen.add(j)
            j, r = w[j], r+1
        lengths.append(r)
    return partition(lengths)
def sign(w):
    return (-1)**(len(w)-len(cycles(w)))
def intervals(g):
    b = 0
    for r in g:
        yield tuple(range(b,b+r))
        b += r

def arc_rhs(n, perms):
    out = Counter()
    for g in compositions(n):
        lam = partition(g)
        blocks = tuple(intervals(g))
        for order in perms:
            paths = [tuple(order[i] for i in block) for block in blocks]
            heads = [p[0] for p in paths]
            if heads != sorted(heads):
                continue
            base = [-1]*n
            for path in paths:
                for a,b in zip(path,path[1:]):
                    base[a] = b
            for v in itertools.permutations(range(len(g))):
                w = base.copy()
                for i,p in enumerate(paths):
                    w[p[-1]] = heads[v[i]]
                out[tuple(w),lam] += sign(v)
    return out

def hess_rhs(n):
    out = Counter()
    for g in compositions(n):
        fine = list(intervals(g))
        m = len(g)
        for mask in range(1 << (m-1)):
            cuts = [k+1 for k in range(m-1) if mask >> k & 1]
            fac = g[0]*math.prod(g[k]-1 for k in cuts)
            if not fac:
                continue
            ends = [0]+cuts+[m]
            factors = [itertools.permutations(range(a,b)) for a,b in zip(ends,ends[1:])]
            for selections in itertools.product(*factors):
                v = sum(selections,())
                w = list(range(n))
                for k,p in enumerate(fine):
                    w[p[0]] = fine[v[k]][-1]
                    for i in p[1:]:
                        w[i] = i-1
                if all(j >= i-1 for i,j in enumerate(w)):
                    out[tuple(w),partition(g)] += fac*sign(v)
    return out

def compare(name, n, rhs, perms, lams, out):
    total = 0
    mismatch = 0
    for w in perms:
        ch = character(cycles(w))
        for lam in lams:
            total += 1
            left, right = ch.get(lam,0), rhs[w,lam]
            if left != right:
                mismatch += 1
                if len(out['first_discrepancies']) < 20:
                    out['first_discrepancies'].append([name,n,[i+1 for i in w],lam,left,right])
    out['identity_counts'].append([name,n,total,mismatch])

def bruhat(x,w):
    return all(all(a<=b for a,b in zip(sorted(x[:k]),sorted(w[:k]))) for k in range(1,len(x)))
def swap(w,i):
    return w[:i]+(w[i+1],w[i])+w[i+2:]
def length(w):
    return sum(a>b for i,a in enumerate(w) for b in w[i+1:])

def kl(n, perms, lams, out):
    # H_y H_s = H_ys for an ascent, H_ys+(v^-1-v)H_y for a descent.
    identity = tuple(range(n))
    basis = {identity:{identity:[1]}}
    wc = tuple(range(n-1,max(-1,n-3),-1)) + tuple(range(max(0,n-2)))
    count = 0
    negatives = []
    chars = {w:character(cycles(w)) for w in perms}
    for w in sorted(perms,key=length):
        guard()
        d = length(w)
        if d:
            s = next(i for i in range(n-1) if w[i]>w[i+1])
            u = swap(w,s)
            row = {}
            def add(y, p, shift, scalar):
                q = row.get(y)
                if q is None:
                    q = row[y] = [0]*(d+1)
                for i,a in enumerate(p):
                    if a:
                        assert 0 <= i+shift <= d
                        q[i+shift] += scalar*a
            for y,p in basis[u].items():
                ys = swap(y,s)
                descent = y[s]>y[s+1]
                add(ys,p,0,1)
                add(y,p,-1 if descent else 1,1)
                # Subtract the lower canonical-basis coefficient of v.
                if descent and len(p)>1 and p[1]:
                    for x,q in basis[y].items():
                        add(x,q,0,-p[1])
            basis[w] = {y:p for y,p in row.items() if any(p)}
            assert row[w][0] == 1 and sum(abs(a) for a in row[w][1:]) == 0
            assert all(p[0]==0 and bruhat(y,w) for y,p in basis[w].items() if y!=w)
        values = Counter()
        for y,p in basis[w].items():
            value = sum(p)
            for lam,c in chars[y].items():
                values[lam] += value*c
        below = bruhat(w,wc)
        assert below == all(j>=i-2 for i,j in enumerate(w))
        for lam in lams:
            if values[lam]<0:
                negatives.append({'w':[i+1 for i in w], 'lambda':lam, 'value':values[lam], 'below_wc':below})
            count += 1
    longest = tuple(reversed(identity))
    assert len(basis[longest]) == math.factorial(n)
    assert all(sum(p)==1 for p in basis[longest].values())
    out['kl'].append({'n':n, 'wc':[i+1 for i in wc], 'evaluations':count, 'negative':negatives})

out = {'complete':False,'identity_counts':[], 'count_columns':['identity','n','coefficients','discrepancies'], 'first_discrepancies':[], 'kl':[]}
try:
    assert character((2,)) == {(2,):2,(1,1):-1}
    end = params.get('n_max',6)
    assert 1 <= end <= 6
    for n in range(1,end+1):
        guard()
        perms = list(itertools.permutations(range(n)))
        lams = sorted({partition(g) for g in compositions(n)})
        assert all(character(cycles(w)).get((1,)*n,0)==sign(w) for w in perms)
        if n<=5:
            compare('C1',n,arc_rhs(n,perms),perms,lams,out)
        allowed = [w for w in perms if all(j>=i-1 for i,j in enumerate(w))]
        assert len(allowed)==2**(n-1)
        compare('C2',n,hess_rhs(n),allowed,lams,out)
        kl(n,perms,lams,out)
    out['complete'] = True
except TimeoutError:
    pass
out['summary'] = ('Finished the requested ranges.' if out['complete'] else 'Partial run. Tables cover only the displayed completed ranges.') + ' Identity discrepancies are counted exactly. KL negative lists use one-based permutations.'
out['elapsed_seconds'] = time.monotonic()-start
with open('result.json','w') as f:
    json.dump(out,f,separators=(',',':'))