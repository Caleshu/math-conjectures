# MathResearchLab experiment 38f029f8-a652-48a6-97e9-fea34966463f
# Projective support enumeration and exact orbit-lift search
# sha256(code) = 77fda7354333437b5211392ebdbd66ae175744b3c6aa9a4230a35715f03f4958
# parameters: {"seconds": 98, "enumeration_seconds": 31, "seconds_per_rep": 0.35}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, itertools
from functools import lru_cache
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
end = start + min(100.0, float(params.get('seconds', 95)))
prod = itertools.product
V = [v for v in prod((-1,0,1), repeat=3) if next((a for a in v if a), 0) == 1]
def dot(v, x):
    return sum(a*b for a,b in zip(v,x))
def norm(x):
    j = next(a % 7 for a in x if a % 7)
    return tuple(a*pow(j,-1,7) % 7 for a in x)
pts = sorted({norm(x) for x in prod(range(7), repeat=3) if any(x)})
idx = {p:i for i,p in enumerate(pts)}
hits = [sum(1 << j for j,v in enumerate(V) if dot(v,p)%7 == 0) for p in pts]
assert len(V) == 13 and len(pts) == 57 and all(hits)
# Differences suffice for the pair sanity check, by translation.
attacked = sum(any(dot(v,x)%7 == 0 for v in V) for x in prod(range(7),repeat=3) if any(x))
assert attacked == 342
mu = sorted({pow(a,7,49) for a in range(1,7)})
def q(a):
    assert a % 7
    return (pow(a,6,49)-1)//7
units = [i for i in range(49) if i%7]
assert len({t%7 for t in mu}) == 6 and all(pow(t,6,49)==1 for t in mu)
for a in units:
    assert {t*a%49 for t in mu} == {b for b in units if q(a)==q(b)}
qcheck = [q(i) for i in range(2,7)]
assert qcheck == [2,6,4,6,1]
coeff = params.get('P_coefficients_low_first')
pcheck = {'status':'formula missing'}
if coeff is not None:
    values = [sum(c*pow(b,k,7) for k,c in enumerate(coeff))%7 for b in range(7)]
    pcheck = {'values':values, 'matches_requested':values == [0,0,4,0,5,0,4]}
perms = set()
for order in itertools.permutations(range(3)):
    for signs in prod((-1,1),repeat=3):
        perms.add(tuple(idx[norm(tuple(signs[i]*p[order[i]] for i in range(3)))] for p in pts))
assert len(perms) == 24
byline = [[i for i,h in enumerate(hits) if h >> j & 1] for j in range(13)]
assert all(len(col)==8 for col in byline)
all_lines = (1<<13)-1
seen, reps, sizes = set(), [], []
enum_end = min(end, start + float(params.get('enumeration_seconds', 31)))
class Cut(Exception): pass
enum_nodes = 0
def enumerate_P(left, picked):
    global enum_nodes
    enum_nodes += 1
    if enum_nodes % 1024 == 0 and time.monotonic() >= enum_end: raise Cut
    slots = 8-len(picked)
    if left == 0:
        if slots: return
        key = tuple(sorted(picked))
        if key in seen: return
        orbit = {tuple(sorted(g[i] for i in key)) for g in perms}
        reps.append(min(orbit))
        sizes.append(len(orbit))
        seen.update(orbit)
        return
    if slots==0 or left.bit_count()<slots: return
    j = (left & -left).bit_length()-1
    for i in byline[j]:
        h = hits[i]
        if h & left == h: enumerate_P(left^h, picked+(i,))
try:
    enumerate_P(all_lines, ())
    enum_complete = True
except Cut:
    enum_complete = False
# Each candidate stores one quotient label for each unit projection.
Z = list(prod(range(7),repeat=3))
X, signatures, buckets, domains, fixed = {}, {}, {}, {}, {}
def prepare(i):
    if i in domains: return
    p = pts[i]
    y = tuple(pow(a,7,49) for a in p)
    pivot = next(j for j,a in enumerate(p) if a)
    xs, sig, bins = {}, {}, [[0]*7 for _ in V]
    dom = anchor = 0
    for k,z in enumerate(Z):
        x = tuple((a+7*b)%49 for a,b in zip(y,z))
        vals = [dot(v,x)%49 for v in V]
        if 0 in vals: continue
        labs = tuple((j,q(a)) for j,a in enumerate(vals) if a%7)
        xs[k], sig[k] = x, labs
        bit = 1 << k
        dom |= bit
        if z[pivot]==0: anchor |= bit
        for j,b in labs: bins[j][b] |= bit
    X[i], signatures[i], buckets[i], domains[i], fixed[i] = xs,sig,bins,dom,anchor
@lru_cache(maxsize=60000)
def allowed(i,k,h):
    forbidden = 0
    for j,b in signatures[i][k]: forbidden |= buckets[h][j][b]
    return domains[h] & ~forbidden
nodes = 0
per_rep = float(params.get('seconds_per_rep', 0.35))
def lift(P):
    global nodes
    stop = min(end, time.monotonic()+per_rep)
    for i in P: prepare(i)
    anchor = min(P,key=lambda i: fixed[i].bit_count())
    def dfs(ds, selected):
        global nodes
        nodes += 1
        if time.monotonic() >= stop: raise Cut
        if not ds: return selected
        i,opts = min(ds.items(),key=lambda kv:kv[1].bit_count())
        while opts:
            bit = opts & -opts
            opts ^= bit
            k = bit.bit_length()-1
            rest = {}
            for h,d in ds.items():
                if h==i: continue
                rem = d & allowed(i,k,h)
                if not rem: break
                rest[h] = rem
            else:
                ans = dfs(rest,selected+[(i,k)])
                if ans is not None: return ans
        return None
    return dfs({i:fixed[i] if i==anchor else domains[i] for i in P},[])
# Start with supports having many restrictions on individual orbit lifts.
order = sorted(range(len(reps)),key=lambda k:tuple(-a for a in sorted((hits[i].bit_count() for i in reps[k]), reverse=True)))
negative, interrupted, solution = [], [], None
for r in order:
    if time.monotonic() >= end: break
    try: ans = lift(reps[r])
    except Cut:
        interrupted.append(r)
        continue
    if ans is None:
        negative.append(r)
        continue
    S = [(0,0,0)] + [tuple(t*a%49 for a in X[i][k]) for i,k in ans for t in mu]
    projections = [[dot(v,x)%49 for x in S] for v in V]
    assert len(set(S))==49 and all(sorted(col)==list(range(49)) for col in projections)
    solution = {'representative_index':r,'point_indices_and_z':[(i,Z[k]) for i,k in ans], 'cells':S,'projections':projections}
    break
status = 'FEASIBLE' if solution else ('INFEASIBLE' if enum_complete and len(negative)==len(reps) else 'UNKNOWN')
out = {'summary':'Projective supports and bounded exact lift searches. Indices are zero-based.', 'family_status':status,'enumeration_complete':enum_complete,'distinct_supports_in_catalogued_orbits':sum(sizes),'projective_points':pts,'support_representatives':reps,'orbit_sizes':sizes,'infeasible_representative_indices':negative,'interrupted_representative_indices':interrupted,'dfs_nodes':nodes,'normals':V,'solution':solution,'sanity':{'attacked_nonzero_differences_mod7':attacked,'q_2_through_6':qcheck,'P':pcheck},'elapsed_seconds':time.monotonic()-start}
with open('result.json','w') as f: json.dump(out,f)
