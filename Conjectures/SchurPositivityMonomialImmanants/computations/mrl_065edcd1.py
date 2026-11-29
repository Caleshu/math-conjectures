# MathResearchLab experiment 065edcd1-6a12-4c95-baa8-78c49ba0c38a
# Independent test of the rectangle-free expansion
# sha256(code) = 7f56b2e9e2e3e3d16351e5ee468ff7a7230847f8d411a95f7c65ff11c24f9e53
# parameters: {"seed": 431642, "draws_per_dimension": 100, "seconds": 88}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, itertools, random, math, time
from collections import Counter, defaultdict
from functools import cache

params = json.load(open(os.environ['MRL_PARAMS']))
rng = random.Random(params['seed'])
start = time.monotonic()
limit = min(params.get('seconds', 88), 100)

def clean(p):
    return {k:v for k,v in p.items() if v}

def times(a, b):
    d = defaultdict(int)
    for x,u in a.items():
        for y,v in b.items():
            d[x+y] += u*v
    return clean(d)

# Encode h monomials as base-eight multiplicities. Every term has at most six positive factors.
def h(r):
    return 0 if r == 0 else 1 << (3*(r-1))

@cache
def parts(n, cap=6):
    if not n:
        return ((),)
    return tuple((r,)+q for r in range(min(n,cap),0,-1) for q in parts(n-r,r))

@cache
def cycles(w):
    used = set()
    out = []
    for i in range(len(w)):
        if i in used:
            continue
        j,k = i,0
        while j not in used:
            used.add(j)
            j,k = w[j],k+1
        out.append(k)
    return tuple(sorted(out, reverse=True))

@cache
def perms(n):
    return tuple(itertools.permutations(range(n)))

@cache
def phi(lam):
    # Build m_lam by inclusion-exclusion on equal variable indices using
    # the partition-lattice Mobius function, independently of Newton's formula.
    powers = Counter()
    def add(i, blocks):
        if i == len(lam):
            rho = tuple(sorted((sum(b) for b in blocks), reverse=True))
            powers[rho] += math.prod((-1)**(len(b)-1)*math.factorial(len(b)-1) for b in blocks)
            return
        for j in range(len(blocks)):
            add(i+1, blocks[:j]+(blocks[j]+(lam[i],),)+blocks[j+1:])
        add(i+1, blocks+((lam[i],),))
    add(0, ())
    div = math.prod(math.factorial(c) for c in Counter(lam).values())
    out = {}
    for rho,v in powers.items():
        z = math.prod(r**c*math.factorial(c) for r,c in Counter(rho).items())
        assert (v*z) % div == 0
        out[rho] = v*z//div
    return out

def terms(A):
    out = defaultdict(Counter)
    for w in perms(len(A)):
        vals = [row[j] for row,j in zip(A,w)]
        if min(vals) >= 0:
            out[cycles(w)][sum(map(h,vals))] += 1
    return out

def direct(by_cycle, lam):
    out = Counter()
    for rho,chi in phi(lam).items():
        for k,v in by_cycle.get(rho, {}).items():
            out[k] += chi*v
    return clean(out)

@cache
def det(B):
    # Laplace expansion uses no interval-cycle rule.
    if not B:
        return {0:1}
    out = Counter()
    for j,r in enumerate(B[0]):
        if r < 0:
            continue
        minor = tuple(row[:j]+row[j+1:] for row in B[1:])
        for k,v in det(minor).items():
            out[k+h(r)] += (-1)**j*v
    return clean(out)

def formula(A, lam):
    out = Counter()
    for gamma in sorted(set(itertools.permutations(lam))):
        ends = tuple(x-1 for x in itertools.accumulate(gamma))
        first = (0,)+tuple(x+1 for x in ends[:-1])
        inside = [A[i][i-1] for a,b in zip(first,ends) for i in range(a+1,b+1)]
        if any(v < 0 for v in inside):
            continue
        base = sum(map(h,inside))
        B = tuple(tuple(A[i][j] for j in ends) for i in first)
        markable = [j for j,v in enumerate(gamma) if v > 1]
        for bits in itertools.product((False,True), repeat=len(markable)):
            T = [j for j,b in zip(markable,bits) if b]
            p = {base:math.prod(gamma[j]-1 for j in T)}
            cuts = [0]+[j for j in T if j]+[len(B)]
            for a,b in zip(cuts,cuts[1:]):
                p = times(p,det(tuple(row[a:b] for row in B[a:b])))
            out.update(p)
    return clean(out)

def rectangle_free(mu,nu):
    return all(mu[i+2]-nu[i] < 2 for i in range(len(mu)-2))

def human(poly):
    def decode(k):
        r, sizes = 1, []
        while k:
            sizes.extend([r]*(k%8))
            r,k = r+1,k//8
        return ','.join(map(str,reversed(sizes)))
    return {decode(k):v for k,v in poly.items()}

assert phi((1,1,1)) == {(3,):1,(2,1):-1,(1,1,1):1}
assert det(((1,2),(0,1))) == {2*h(1):1,h(2):-1}
counts = Counter()
mismatch = None
finished = True
for n in range(1,7):
    # Include empty rows, a fully connected column, and a staircase ribbon.
    staircase = tuple(range(n,0,-1))
    shapes = {((0,)*n,(0,)*n), ((1,)*n,(0,)*n), (staircase,tuple(max(0,v-2) for v in staircase))}
    for trial in range(params['draws_per_dimension']):
        a = sorted((rng.randrange(7) for _ in range(n)), reverse=True)
        b = sorted((rng.randrange(7) for _ in range(n)), reverse=True)
        mu = tuple(map(max,zip(a,b)))
        nu = tuple(map(min,zip(a,b)))
        if rectangle_free(mu,nu):
            shapes.add((mu,nu))
    for mu,nu in sorted(shapes):
        if time.monotonic()-start > limit:
            finished = False
            break
        assert rectangle_free(mu,nu)
        A = tuple(tuple(mu[i]-nu[j]-i+j for j in range(n)) for i in range(n))
        by_cycle = terms(A)
        for lam in parts(n):
            x,y = direct(by_cycle,lam), formula(A,lam)
            counts[n] += 1
            if x != y:
                mismatch = {'mu':mu,'nu':nu,'lambda':lam,'direct_h':human(x),'formula_h':human(y)}
                break
        det.cache_clear()
        if mismatch:
            break
    if mismatch or not finished:
        break

result = {'summary':'Exact disagreement on the displayed input.' if mismatch else 'Exact equality on every tested input. Shape selection was sampled.', 'completed_sample':finished and mismatch is None,'seed':params['seed'],'tested_shape_index_pairs_by_dimension':dict(counts),'first_disagreement':mismatch,'elapsed_seconds':time.monotonic()-start}
with open('result.json','w') as f:
    json.dump(result,f)
