# MathResearchLab experiment 58a080a9-53c3-43c0-bdac-63ef7b263fed
# Exhaustive quotient exact cover with a marked secant
# sha256(code) = 556d25fc1e1a1d95b8a50919130ef150d9f85c8e77060ca6220a6330ed74db32
# parameters: {"seconds": 108}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import permutations, product, combinations
from collections import defaultdict
from fractions import Fraction
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(float(params['seconds']),110.0)
class Cutoff(Exception):
    pass

def check_time():
    if time.monotonic() >= deadline:
        raise Cutoff

def norm(v,p):
    inv = pow(next(x for x in v if x%p),-1,p)
    return tuple(x*inv%p for x in v)

def setup(p):
    points = {(0,0,1)} | {(0,1,j) for j in range(p)} | {(1,i,j) for i in range(p) for j in range(p)}
    attacks = {norm(v,p) for v in product((-1,0,1),repeat=3) if any(v)}
    normals = sum(all(sum(a*b for a,b in zip(w,v))%p for v in attacks) for w in points)
    left = points-attacks
    orbits = []
    while left:
        u = min(left)
        orbit = {norm(tuple(a*b for a,b in zip(w,sg)),p) for w in permutations(u) for sg in product((-1,1),repeat=3)}
        assert orbit <= left
        left -= orbit
        k = next(i for i,a in enumerate(u) if a)
        i,j = [h for h in range(3) if h != k]
        slopes = set()
        for v in attacks:
            x,y = (v[i]-v[k]*u[i])%p,(v[j]-v[k]*u[j])%p
            assert x or y
            slopes.add(y*pow(x,-1,p)%p if x else p)
        assert p in slopes
        orbits.append((u,orbit,sorted(slopes-{p})))
    return normals,orbits

# Exactly one point in each vertical column, and at most one for each (s,intercept).
# There are p points and p intercepts per slope, so all such columns are covered.
TAG = np.uint32(1<<31)
if hasattr(np,'bitwise_count'):
    popcount = np.bitwise_count
else:
    lut = np.array([i.bit_count() for i in range(65536)],dtype=np.uint8)
    def popcount(a):
        return lut[a & 65535]+lut[a >> 16]

def marked_covers(p, forbidden, t, stats):
    check_time()
    bits = np.array([1<<i for i in range(p)],dtype=np.uint32)
    full = (1<<p)-1
    # allowed[d,y] gives the possible heights at distance d from (x,y).
    allowed = np.empty((p,p),dtype=np.uint32)
    for d in range(p):
        offsets = {s*d%p for s in forbidden}
        for y in range(p):
            mask = full ^ sum(1<<((y+h)%p) for h in offsets)
            allowed[d,y] = (mask if d else 1<<y) | (1<<31)
    ids = np.arange(p)
    compat = allowed[(ids[None,:]-ids[:,None])[:,None,:]%p,ids[None,:,None]]
    dom = (compat[0,0] & compat[1,t] & np.uint32(full)).reshape(1,p)
    dom[0,0] |= TAG
    dom[0,1] |= TAG
    leaves = set()
    batch = 384
    def dfs(rows,depth):
        check_time()
        stats['partial_assignments'] += len(rows)
        if depth == p:
            for row in rows:
                f = tuple((int(v)&full).bit_length()-1 for v in row)
                assert f[0]==0 and f[1]==t and all(len({(y-s*x)%p for x,y in enumerate(f)})==p for s in forbidden)
                assert f not in leaves
                leaves.add(f)
            return
        cost = popcount(rows) + ((rows >> 31).astype(np.uint8) << 5)
        x = cost.argmin(axis=1)
        choices = rows[np.arange(len(rows)),x]
        parent,y = np.nonzero(choices[:,None] & bits)
        for first in range(0,len(parent),batch):
            src = parent[first:first+batch]
            val = y[first:first+batch]
            col = x[src]
            child = rows[src] & compat[col,val]
            child[np.arange(len(src)),col] |= TAG
            good = ((child & np.uint32(full)) != 0).all(axis=1)
            if good.any():
                dfs(child[good],depth+1)
    if np.all(dom & np.uint32(full)):
        dfs(dom,2)
    return leaves

def classify(p, slopes, t, leaves):
    squares = {i*i%p for i in range(1,p)}
    inverse = [0]+[pow(i,-1,p) for i in range(1,p)]
    totals = {'affine':0,'redei':0,'exotic':0}
    records = []
    while leaves:
        check_time()
        f = min(leaves)
        if all(y==t*x%p for x,y in enumerate(f)):
            leaves.remove(f)
            totals['affine'] += 1
            continue
        marks = []
        directions = set()
        for a in range(p):
            for d in range(1,p):
                slope = (f[(a+d)%p]-f[a])*inverse[d]%p
                directions.add(slope)
                if slope == t:
                    marks.append((a,d))
        assert min(directions) == t and directions.isdisjoint(slopes)
        copies = {tuple((f[(a+d*z)%p]-f[a])*inverse[d]%p for z in range(p)) for a,d in marks}
        assert copies <= leaves
        leaves -= copies
        c,remainder = divmod(len(copies)*p*(p-1),len(marks))
        assert remainder == 0
        # An affine image of the standard Redei graph has a center in Q and two
        # rays there, each a single orbit under multiplication by squares.
        # Conversely independent ray vectors can be mapped to the standard two.
        redei = False
        for a in range(p):
            rays = [{(f[(a+d)%p]-f[a])*inverse[d]%p for d in ds} for ds in (squares,set(range(1,p))-squares)]
            if len(rays[0])==len(rays[1])==1 and rays[0]!=rays[1]:
                redei = True
                break
        key = 'redei' if redei else 'exotic'
        totals[key] += c
        if not redei:
            records.append({'heights':f,'centered_count_in_translation_and_common_dilation_orbit':c, 'determined_direction_count':len(directions),'N_size_undetermined_including_vertical':p+1-len(directions),'affinely_equivalent_to_standard_Redei_graph':False})
    return totals,records

def count_pencil(p,slopes):
    squares = {i*i%p for i in range(1,p)}
    candidates = sorted(set(range(p))-set(slopes))
    signatures = defaultdict(int)
    for a in candidates:
        signatures[tuple((a-s)%p in squares for s in slopes)] += 1
    R = sum(n*(n-1)//2 for n in signatures.values())
    stats = {'partial_assignments':0}
    result = {'EXHAUSTED':False,'R':R,'closed_least_secant_slopes':0,'c_u':None,'T_u':None,'kappa_u':None,'exotic_orbits':[],'stats':stats}
    counts = {'affine':0,'redei':0,'exotic':0}
    forbidden = set(slopes)
    try:
        for t in candidates:
            covers = marked_covers(p,forbidden,t,stats)
            part,records = classify(p,set(slopes),t,covers)
            for key in counts:
                counts[key] += part[key]
            result['exotic_orbits'].extend(records)
            result['closed_least_secant_slopes'] += 1
            forbidden.add(t)
    except Cutoff:
        result['centered_counts_from_closed_branches'] = counts
        return result
    assert counts['affine']==len(candidates) and counts['redei']==2*p*R
    c = sum(counts.values())
    k,rem = divmod(c-len(candidates)-2*p*R,p)
    assert rem==0 and p*k==counts['exotic']
    result.update(EXHAUSTED=True,c_u=c,T_u=p*c,kappa_u=k,centered_breakdown=counts)
    return result

# Compare the entire accelerated counter with direct permutation enumeration.
small = count_pencil(7,[0,1])
brute = sum(len({(v-i)%7 for i,v in enumerate((0,)+tail)})==7 for tail in permutations(range(1,7)))
assert small['EXHAUSTED'] and small['c_u']==brute
p = 29
normals, orbits = setup(p)
assert sum(len(o) for _,o,_ in orbits)==858 and normals==528
rows = {}
all_lines = {}
for u,orbit,slopes in sorted(orbits,key=lambda z:(-len(z[2]),z[0])):
    result = count_pencil(p,slopes)
    rows[u] = {'u':u,'size':len(orbit),'S_size':len(slopes)+1,**result}
    for v in orbit:
        all_lines[v] = (result['T_u'],result['EXHAUSTED'])
complete = all(flag for _,flag in all_lines.values())
line_sum = sum(t for t,_ in all_lines.values()) if complete else None
correction = p*p*normals
periodic = line_sum-correction if complete else None
sum_R = sum(row['size']*row['R'] for row in rows.values())
K = sum(row['size']*row['kappa_u'] for row in rows.values()) if complete else None
if complete:
    assert periodic == p*normals + 2*p*p*sum_R + p*p*K
out = {'summary':('All quotient pencils exhausted.' if complete else 'Partial search. A null T_u denotes an unfinished pencil.'),'periodic_labeled_total':periodic, 'all_EXHAUSTED':complete,'sum_over_lines_T_u':line_sum,'planar_normals':normals,'overcount_subtracted':correction,'sum_R':sum_R,'weighted_K':K,'orbit_count':len(rows),'orbits_with_at_most_11_directions':sum(row['S_size']<=11 for row in rows.values()),'orbit_count_exhausted':sum(row['EXHAUSTED'] for row in rows.values()),'sanity_p7_centered_brute_and_search':[brute,small['c_u']],'orbit_table':[rows[u] for u in sorted(rows)], 'per_line_index':'Both arrays use lexicographic order on non-attack triples with first nonzero coordinate 1. Flag 1 means EXHAUSTED.', 'per_line_T_u':[all_lines[u][0] for u in sorted(all_lines)],'per_line_EXHAUSTED_bits':''.join('1' if all_lines[u][1] else '0' for u in sorted(all_lines)), 'elapsed_seconds':round(time.monotonic()-start,3)}
with open('result.json','w') as stream:
    json.dump(out,stream,separators=(',',':'))