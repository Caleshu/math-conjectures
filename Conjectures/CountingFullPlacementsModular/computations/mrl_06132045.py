# MathResearchLab experiment 06132045-85e5-4a41-ba3b-5322167e6249
# Direct pair test at 29, character-pair census, and exhaustive projected-cylinder checks
# sha256(code) = 1cf6eb88438e071fc1a7cdbc1d49661c49f183cf6a4d0d86d92bf87ec5636da4
# parameters: {"seconds": 95}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import product, combinations
from functools import lru_cache
from math import isqrt

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(100, params.get('seconds', 95))
V = [v for v in product((-1, 0, 1), repeat=3) if any(v)]
N = [v for v in V if next(t for t in v if t) == 1]
assert len(N) == 13

# Use the literal attack relation, independently of the character argument.
def pair_test(points, p):
    attack = {tuple(j*t % p for t in v) for j in range(1, p) for v in V}
    assert (0, 0, 0) not in attack and len(attack) == 13*(p-1)
    count = 0
    for a, b in combinations(points, 2):
        d = tuple((s-t) % p for s, t in zip(a, b))
        count += 1
        if d in attack:
            return {'tested': count, 'attacking_pair': [a, b]}
    return {'tested': count, 'attacking_pair': None}

assert pair_test([(0,0,0), (2,27,2)], 29)['attacking_pair'] is not None
points = [(x,y,(2*x + 11*pow(y,15,29)) % 29) for x,y in product(range(29), repeat=2)]
direct = pair_test(points, 29)
direct['distinct_points'] = len(set(points))
assert direct['distinct_points'] == 841

pairs = {}
least = None
for p in range(17, 138):
    if any(p % q == 0 for q in range(2, isqrt(p)+1)):
        continue
    square = {i*i % p for i in range(1,p)}
    by_alpha = {}
    for alpha in range(2, p-1):
        shifts = sorted({(c+e*alpha) % p for c,e in product((-1,0,1), repeat=2)})
        groups = {}
        for a in range(p):
            values = [(a+m) % p for m in shifts]
            if 0 not in values:
                sig = tuple(v in square for v in values)
                groups.setdefault(sig, []).append(a)
        hits = sorted(pair for group in groups.values() for pair in combinations(group,2))
        by_alpha[alpha] = hits
        if hits and least is None:
            least = p
    pairs[p] = by_alpha
assert (11,18) in pairs[29][2]

# Normalize projective vectors by setting their first nonzero coordinate to 1.
# In the quotient by k, eliminate its pivot coordinate and keep the other two
# in their original order. An integer slope p denotes the vertical direction.
def quotient_slopes(p, k):
    i = next(i for i in range(3) if k[i])
    j,l = [t for t in range(3) if t != i]
    slopes = set()
    for v in N:
        x,y = (v[j]-v[i]*k[j]) % p, (v[l]-v[i]*k[l]) % p
        if x == y == 0:
            return None
        slopes.add(y*pow(x,-1,p) % p if x else p)
    assert {0,1,p} <= slopes
    return tuple(sorted(slopes))

# The returned matrix sends the raw quotient slopes to the chosen representative.
# Try all choices of three forbidden directions for infinity, zero, and one.
@lru_cache(None)
def chart(p, slopes):
    vectors = [(0,1) if s == p else (1,s) for s in slopes]
    best = None
    for u,v in vectors:
        for w,z in vectors:
            if (u,v) == (w,z):
                continue
            ratios = []
            for x,y in vectors:
                X,Y = (u*y-v*x) % p, (w*y-z*x) % p
                ratios.append(Y*pow(X,-1,p) % p if X else p)
            for t in ratios:
                if t in (0,p):
                    continue
                scale = pow(t,-1,p)
                key = tuple(sorted(p if r == p else r*scale % p for r in ratios))
                if best is None or key < best[0]:
                    best = key, [(-v) % p, u, (-scale*z) % p, scale*w % p]
    return best

statistics = {}
classes = {}
for p in (13,17,19,23,29,31):
    kernels = [(1,a,b) for a,b in product(range(p), repeat=2)] + [(0,1,b) for b in range(p)] + [(0,0,1)]
    exceptional = []
    hist = {}
    for k in kernels:
        D = quotient_slopes(p,k)
        if D is None:
            continue
        r = len(D)
        hist[r] = hist.get(r,0)+1
        if 2*r <= p-1:
            entry = {'k': k, 'r': r}
            if p in (17,19,23):
                key, mat = chart(p,D)
                cid = str(p) + '/' + ','.join(map(str,key))
                classes[cid] = (p,key)
                entry.update(class_id=cid, raw_to_class_matrix=mat)
            exceptional.append(entry)
    assert sum(hist.values()) == p*p+p+1-13
    statistics[p] = {'minimum': min(hist), 'histogram': hist, 'exceptional': exceptional}

# Vertical is forbidden, so a p-set has one value per x. Normalize h(0)=0.
# Each chosen point removes exactly the forbidden slopes from every future domain.
def enumerate_graphs(p, D, stop):
    allowed = sorted(set(range(p))-set(D))
    masks = [[sum(1 << ((z+dx*s) % p) for s in allowed) for z in range(p)] for dx in range(p)] if allowed else [[0]*p for _ in range(p)]
    vals = [0]*p
    nonlinear = []
    linear = nodes = 0
    reason = None
    def visit(dom):
        nonlocal nodes, linear, reason
        nodes += 1
        if nodes % 512 == 1 and time.monotonic() >= stop:
            reason = 'time budget'
            return
        if not dom:
            if all(vals[x] == x*vals[1] % p for x in range(p)):
                linear += 1
            else:
                nonlinear.append(vals.copy())
                if len(nonlinear) >= 10000:
                    reason = 'output budget'
            return
        x = min(dom, key=lambda j: dom[j].bit_count())
        choices = dom[x]
        rest = [(j,m) for j,m in dom.items() if j != x]
        while choices and reason is None:
            bit = choices & -choices
            choices ^= bit
            z = bit.bit_length()-1
            nxt = {}
            for j,m in rest:
                surviving = m & masks[(j-x) % p][z]
                if not surviving:
                    break
                nxt[j] = surviving
            else:
                vals[x] = z
                visit(nxt)
    visit({j:masks[j][0] for j in range(1,p)})
    if reason is None:
        assert linear == len(allowed)
    return {'complete': reason is None, 'stop_reason': reason, 'nodes': nodes, 'linear_normalized_seen': linear, 'nonlinear_normalized_seen': nonlinear}

# With just horizontal and vertical forbidden, the normalized graphs at 5
# are the 4! permutations fixing 0. Exactly four are lines.
sanity = enumerate_graphs(5,(0,5),float('inf'))
assert sanity['linear_normalized_seen'] == 4 and len(sanity['nonlinear_normalized_seen']) == 20
searches = {}
for cid,(p,D) in sorted(classes.items(), key=lambda item: (item[1][0], -len(item[1][1]), item[0])):
    if time.monotonic() >= deadline:
        searches[cid] = {'complete': False, 'stop_reason': 'not started before deadline'}
    else:
        searches[cid] = enumerate_graphs(p,D,deadline)
complete = all(row['complete'] for row in searches.values())
result = {'summary': f"Direct test inspected {direct['tested']} pairs. Least prime with a character pair in range: {least}. Projected searches complete: {complete}.", 'direct': direct, 'least_prime_in_range': least, 'character_pairs_a_lt_b': pairs, 'pair_convention': 'Each listed pair also gives its reversal for ordered output.', 'kernel_statistics': statistics, 'projected_searches': searches, 'decoding': 'For each kernel, each listed graph in class coordinates gives all its vertical translates by t=0,...,p-1. Apply the inverse of the indicated row-major 2 by 2 matrix to their points to recover all raw quotient sets. The quotient coordinates eliminate the first nonzero pivot of k and retain the other coordinates in index order. Only completed classes certify exhaustion.', 'sanity_normalized_permutations_at_5': 24}
with open('result.json','w') as f:
    json.dump(result,f,separators=(',',':'))