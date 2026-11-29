# MathResearchLab experiment d6a0db58-dde6-4e2b-913c-1b321344d656
# Exact normalized transversals and a separate random-start search at large primes
# sha256(code) = 165fa67bd28791dc5a8922cb9d0a3dd1769321ac8e7b0bc2a6207b9bdaf94f1d
# parameters: {"exact_jobs": [[29, 28], [31, 16], [37, 10], [41, 7], [43, 6], [47, 3], [53, 3]], "safe_primes": [1019, 1187, 2039], "seconds_per_local": 4, "seed": 74011}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, random, math
from collections import Counter
from itertools import permutations
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
M = tuple(range(-3, 4))

def valid(h, slopes):
    p = len(h)
    return all(len({(z+m*y) % p for y,z in enumerate(h)}) == p for m in slopes)

def level(h):
    p = len(h)
    # A cyclic group has just one subgroup of each order.
    g = next(a for a in range(2,p) if len({pow(a,i,p) for i in range(p-1)}) == p-1)
    for s in range(1,p):
        if (p-1) % s:
            continue
        u = pow(g,s,p)
        for c in range(p):
            if all((h[(c+u*y) % p] - h[c] - u*(h[(c+y) % p]-h[c])) % p == 0 for y in range(1,p)):
                return s,c
    raise AssertionError('identity subgroup missing')

class Budget(Exception):
    pass

def census(p, slopes, end):
    # Each row has one incidence per parallel class. Multiprecision integers
    # store vertical lists of active rows. Cover/uncover uses immutable masks.
    k = 1 + len(slopes)
    cols = [0]*(k*p)
    rowcols = []
    for y in range(p):
        for z in range(p):
            r = p*y+z
            ids = [y]+[j*p+(z+m*y)%p for j,m in enumerate(slopes,1)]
            rowcols.append(sum(1<<c for c in ids))
            for c in ids:
                cols[c] |= 1<<r
    banned = []
    for r in range(p*p):
        y,z = divmod(r,p)
        b = cols[y]
        for j,m in enumerate(slopes,1):
            b |= cols[j*p+(z+m*y)%p]
        banned.append(b)
    allowed = sorted(set(range(p)) - {(-m)%p for m in slopes})
    radial = {t:sum(1<<(p*y+(t*y)%p) for y in range(1,p)) for t in allowed}
    hist = Counter({1:len(allowed)})
    examples = {}
    complete_strata = []
    nodes = 0
    current = None
    h = [0]*p
    def visit(rows, uncovered, t):
        nonlocal nodes
        nodes += 1
        if nodes % 256 == 0 and time.monotonic() >= end:
            raise Budget
        if not uncovered:
            if all(h[y] == t*y%p for y in range(p)):
                return
            # Simultaneous dilation acts on normalized graphs. Keep exactly
            # the lexicographically first representative with h(1)=t.
            key = tuple(h)
            stab = 0
            for a in range(1,p):
                if h[a] != t*a%p:
                    continue
                inv = pow(a,-1,p)
                other = tuple(inv*h[a*y%p]%p for y in range(p))
                if other < key:
                    return
                stab += other == key
            assert stab and (p-1)%stab == 0 and valid(h,slopes)
            s,c = level(h)
            hist[s] += (p-1)//stab
            examples.setdefault(s, {'h':list(h),'center':c})
            return
        scan = uncovered
        best = p+1
        while scan:
            bit = scan & -scan
            scan ^= bit
            options = rows & cols[bit.bit_length()-1]
            size = options.bit_count()
            if size < best:
                best, choices = size, options
                if size <= 1:
                    break
        while choices:
            bit = choices & -choices
            choices ^= bit
            r = bit.bit_length()-1
            y,z = divmod(r,p)
            h[y] = z
            visit(rows & ~banned[r], uncovered & ~rowcols[r], t)
    pool = 0
    try:
        for t in reversed(allowed):
            current = t
            if time.monotonic() >= end:
                raise Budget
            # t is the smallest residue h(y)/y for y nonzero. Every such
            # orbit has a representative containing both (0,0) and (1,t).
            pool |= radial[t]
            r = p+t
            visit(pool & ~banned[0] & ~banned[r], ((1<<(k*p))-1) & ~rowcols[0] & ~rowcols[r], t)
            complete_strata.append(t)
        status = 'EXHAUSTED'
    except Budget:
        status = 'PARTIAL'
    return {'p':p,'status':status,'normalized_count_or_lower_bound':sum(hist.values()),'level_histogram_or_componentwise_lower_bounds':dict(hist),'completed_minimum_radial_slopes':complete_strata,'interrupted_slope':current if status=='PARTIAL' else None,'nodes':nodes,'nonlinear_examples':examples}

def prime(n):
    return n>=2 and all(n%d for d in range(2,math.isqrt(n)+1))

def control(p):
    for d in range(1,p):
        for q in (p-d,p+d):
            if q>=11 and prime(q) and not prime((q-1)//2):
                return q

def local(p, seed, end):
    rng = random.Random(seed)
    slopes = (-3,-2,-1,1,2,3)
    trials = restarts = 0
    best = None
    hits = []
    while time.monotonic()<end:
        h = list(range(p))
        rng.shuffle(h)
        mult = [[0]*p for _ in slopes]
        labels = [[(z+m*y)%p for y,z in enumerate(h)] for m in slopes]
        for counts,line in zip(mult,labels):
            for v in line:
                counts[v] += 1
        score = sum(v*(v-1)//2 for counts in mult for v in counts)
        restarts += 1
        best = score if best is None else min(best,score)
        last_best = score
        stale = 0
        while time.monotonic()<end:
            if score==0:
                h = [(z-h[0])%p for z in h]
                assert valid(h,M)
                s,c = level(h)
                hits.append({'h':h,'level':s,'center':c,'trivial_at_every_center':s==p-1})
                break
            if stale>2*p:
                break
            # Pick an endpoint of a conflict, falling back to a scan near zero.
            def conflicted(y):
                return any(counts[line[y]]>1 for counts,line in zip(mult,labels))
            i = rng.randrange(p)
            for _ in range(16):
                if conflicted(i):
                    break
                i = rng.randrange(p)
            else:
                i = next(y for y in range(p) if conflicted(y))
            moves = []
            for _ in range(12):
                j = rng.randrange(p-1)
                j += j>=i
                shift = h[j]-h[i]
                delta = 0
                for counts,line in zip(mult,labels):
                    a,b = line[i],line[j]
                    c,d = (a+shift)%p,(b-shift)%p
                    delta += 2-counts[a]-counts[b]+(a==b)
                    delta += counts[c]+counts[d]-(c==a)-(c==b)-(d==a)-(d==b)+(c==d)
                moves.append((delta,j))
            delta,j = min(moves) if rng.random()>.06 else rng.choice(moves)
            shift = h[j]-h[i]
            for counts,line in zip(mult,labels):
                a,b = line[i],line[j]
                c,d = (a+shift)%p,(b-shift)%p
                counts[a] -= 1
                counts[b] -= 1
                counts[c] += 1
                counts[d] += 1
                line[i],line[j] = c,d
            h[i],h[j] = h[j],h[i]
            score += delta
            trials += 1
            if trials%128==1:
                assert score == sum(v*(v-1)//2 for counts in mult for v in counts)
            best = min(best,score)
            if score<last_best:
                last_best,stale = score,0
            else:
                stale += 1
        if hits:
            break
    return {'p':p,'kind':'heuristic_search','seed':seed,'swaps':trials,'random_starts':restarts,'minimum_colliding_pairs':best,'status':'WITNESS' if hits else 'NO_WITNESS_IN_BUDGET','hits':hits}

# Compare the entire orbit-weighted histogram to independent enumeration,
# including a test with many nonlinear solutions and translated centers.
for q,slopes in [(5,(-1,0,1)),(7,(0,))]:
    ref = Counter()
    for tail in permutations(range(1,q)):
        h = (0,)+tail
        if valid(h,slopes):
            ref[level(h)[0]] += 1
    test = census(q,slopes,start+8)
    assert test['status']=='EXHAUSTED' and test['level_histogram_or_componentwise_lower_bounds']==ref
small = [census(p,M,time.monotonic()+seconds) for p,seconds in params['exact_jobs']]
large = []
for p in params['safe_primes']:
    assert prime(p) and prime((p-1)//2)
    for q in (p,control(p)):
        rec = local(q,params['seed']+q,time.monotonic()+params['seconds_per_local'])
        rec['paired_safe_prime'] = p
        large.append(rec)
with open('result.json','w') as f:
    json.dump({'summary':'Exact-cover totals are exact only under EXHAUSTED. Partial histograms count disjoint verified dilation orbits, including every affine solution. Large-prime runs are heuristic.','small':small,'large':large,'sanity':'independent permutation histograms matched','seconds':time.monotonic()-start},f)