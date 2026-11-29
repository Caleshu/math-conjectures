# MathResearchLab experiment eda1214c-73f2-46ad-b023-75a0357f9a8f
# Periodic placements at 19 and 23 by exhaustive quotient counting
# sha256(code) = f7721c12a659dc3b44274a5f5cb675a611dc209bf23ee57a7c4d4749a0049842
# parameters: {"primes": [19, 23], "seconds": 108}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import collections, itertools, json, os, signal
params = json.load(open(os.environ['MRL_PARAMS']))
out = {'scope': 'labeled periodic placements, d=3', 'primes': {}}
class Deadline(Exception): pass
def expire(*args): raise Deadline()
signal.signal(signal.SIGALRM, expire)
signal.setitimer(signal.ITIMER_REAL, min(110, max(1, float(params.get('seconds', 108)))))

def run(p):
    assert p in (19, 23)
    def norm(v):
        h = pow(next(x % p for x in v if x % p), -1, p)
        return tuple(h*x % p for x in v)
    attack = {norm(v) for v in itertools.product((-1, 0, 1), repeat=3) if any(v)}
    points = {(1,a,b) for a in range(p) for b in range(p)} | {(0,1,b) for b in range(p)} | {(0,0,1)}
    points -= attack
    assert len(attack) == 13 and len(points) == p*p+p-12
    def orbit(u):
        return {norm(tuple(x*s for x,s in zip(v, signs))) for v in itertools.permutations(u) for signs in itertools.product((-1,1), repeat=3)}
    def slopes(u):
        i = next(j for j in range(3) if u[j]); j,k = [h for h in range(3) if h != i]
        S = set()
        for v in attack:
            x = (v[j]-v[i]*u[j]) % p; z = (v[k]-v[i]*u[k]) % p
            assert x or z
            S.add(z*pow(x,-1,p) % p if x else p)
        assert p in S
        return tuple(sorted(S-{p}))
    half = (p-1)//2
    squares = {x*x % p for x in range(1,p)}
    def pairs(D):
        bins = collections.defaultdict(list)
        for a in range(p):
            if a not in D: bins[tuple((a-s) % p in squares for s in D)].append(a)
        return [pair for group in bins.values() for pair in itertools.combinations(group,2)]
    hist = collections.Counter(); Rsum = 0; pool = set(points); jobs = []
    critical = set().union(*(orbit(u) for u in ((0,1,2),(1,1,2),(1,1,3))))
    actual = set()
    while pool:
        u = min(pool); members = orbit(u); assert members <= pool
        D = slopes(u); P = pairs(D); size = len(D)+1
        for v in members:
            Dv = slopes(v)
            assert len(Dv)+1 == size and len(pairs(Dv)) == len(P)
        if size == 8: actual.update(members)
        hist[size] += len(members); Rsum += len(members)*len(P)
        jobs.append((u, len(members), D, P)); pool -= members
    normals = [(a,b) for a in range(p) for b in range(p) if all((z-a*x-b*y) % p for x,y,z in attack)]
    A = len(normals); assert A == (p-5)*(p-7)
    rec = {'status':'PARTIAL','nonattack_points':len(points),'size_histogram':dict(sorted(hist.items())), 'critical_orbits_exact':actual == critical and len(actual) == 36,'critical_points':sorted(actual),'no_size_nine':hist[9] == 0,'sum_R':Rsum,'centered_planes':A,'orbits':[]}
    out['primes'][str(p)] = rec
    jobs.sort(key=lambda job:(not (len(job[2]) == 7 or job[3]),job[0]))
    full = (1<<p)-1; total = K = 0
    for u,w,D,P in jobs:
        # Construct all predicted centered two-slope graphs explicitly, independently of DFS.
        models = set()
        for pair in P:
            for a,b in (pair,pair[::-1]):
                g = [(a*x if x in squares else b*x) % p for x in range(p)]
                for h in range(p): models.add(bytes((g[(x+h)%p]-g[h]) % p for x in range(p)))
        assert len(models) == 2*p*len(P)
        bad = [[sum(1 << ((z+d*s)%p) for s in D) if d else 1<<z for z in range(p)] for d in range(p)]
        row = bytearray(p); counts = [0,0,0]; seen_lines = set(); seen_models = set(); nodes = 0; witness = []
        def visit(todo, dom):
            nonlocal nodes
            nodes += 1
            if not todo:
                g = bytes(row)
                assert all(len({(g[x]-s*x)%p for x in range(p)}) == p for s in D)
                if all(z == x*g[1]%p for x,z in enumerate(g)):
                    counts[0] += 1; seen_lines.add(g[1])
                elif g in models:
                    counts[1] += 1; seen_models.add(g)
                else:
                    counts[2] += 1
                    if not witness: witness.extend(g)
                return
            x = min(todo,key=lambda j:dom[j].bit_count()); rest = tuple(j for j in todo if j != x); opts = dom[x]
            while opts:
                bit = opts & -opts; opts ^= bit; z = bit.bit_length()-1; row[x] = z; new = dom.copy()
                for j in rest:
                    new[j] &= ~bad[(j-x)%p][z]
                    if not new[j]: break
                else: visit(rest,new)
        visit(tuple(range(1,p)),[full & ~bad[x][0] for x in range(p)])
        assert seen_lines == set(range(p))-set(D) and counts[0] == len(seen_lines)
        assert seen_models == models and counts[1] == len(models) and counts[2] % p == 0
        kap = counts[2]//p; T = p*sum(counts)
        assert T == p*(p-len(D))+p*p*(2*len(P)+kap)
        rec['orbits'].append({'u':u,'weight':w,'S_size':len(D)+1,'finite_slopes':D,'R':len(P),'pairs':P,'T_u':T,'only_lines':not any(counts[1:]),'kappa':kap,'residual_witness_centered':witness or None,'nodes':nodes})
        total += w*T; K += w*kap
    per = total-p*p*A
    assert per == p*A+p*p*(2*Rsum+K)
    rec.update(status='COMPLETE',K=K,sum_T=total,correction=p*p*A,Per3=per,planar=p*A)
try:
    for prime in params.get('primes',[19,23]): run(int(prime))
except Deadline:
    out['cutoff'] = True
finally:
    signal.setitimer(signal.ITIMER_REAL,0)
    out['summary'] = ' '.join('At p=%s, Per3=%s (%s).' % (p,r.get('Per3','pending'),r['status']) for p,r in out['primes'].items()) or 'Preprocessing incomplete.'
    with open('result.json','w') as f: json.dump(out,f,separators=(',',':'))