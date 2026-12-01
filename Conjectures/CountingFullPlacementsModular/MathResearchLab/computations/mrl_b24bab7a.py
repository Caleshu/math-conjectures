# MathResearchLab experiment b24bab7a-65ea-4815-aa0f-4d190fc1cbb3
# Quadratic-residue half-line covers with direct verification of counterexamples
# sha256(code) = 3c6f7fdce5080db455f8ad054af3b0781734d5945fac4e74d4528689ebf5fac4
# parameters: {"seconds": 100, "cases": [[29, 36], [37, 32], [41, 32]], "solution_cap": 2000, "prefixes": {}}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
clock = time.monotonic
end = clock()+min(103,params.get('seconds',100))


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b


def run(p,deadline,prefix):
    assert p in (29,37,41)
    points = [(1,a,b) for a in range(p) for b in range(p)] + [(0,1,b) for b in range(p)] + [(0,0,1)]
    index = {q:i for i,q in enumerate(points)}
    inverse = [0]+[pow(i,-1,p) for i in range(1,p)]
    qr = {i*i % p for i in range(1,p)}
    def norm(q):
        q = tuple(x % p for x in q)
        scale = next(x for x in q if x)
        return tuple(x*inverse[scale] % p for x in q),scale
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b)) % p
    V = sorted({norm(x)[0] for x in product((-1,0,1),repeat=3) if any(x)})
    normals = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
    assert len(V) == 13 and p-1 in qr
    columns = {}
    row_columns = {}
    for i,q in enumerate(points):
        if q in V:
            continue
        keys = []
        for j,v in enumerate(V):
            pivot = next(k for k in range(3) if v[k])
            proj,scale = norm(tuple(q[k]-q[pivot]*v[k] for k in range(3)))
            keys.append((j,proj,int(scale not in qr)))
        for e in (0,1):
            rid = 2*i+e
            mask = 0
            for j,proj,sign in keys:
                key = (j,proj,sign^e)
                c = columns.setdefault(key,len(columns))
                mask |= 1 << c
            assert mask.bit_count() == 13
            row_columns[rid] = mask
    assert len(columns) == 26*(p+1)
    full = (1 << len(columns))-1
    col_rows = [0]*len(columns)
    for r,mask in row_columns.items():
        for c in bits(mask):
            col_rows[c] |= 1 << r
    conflicts = {}
    for r,mask in row_columns.items():
        bad = 0
        for c in bits(mask):
            bad |= col_rows[c]
        conflicts[r] = bad
    base = [(1,t) for t in range(p)]+[(0,1)]
    planes = {}
    signature_groups = {}
    for a,b in product(range(p),repeat=2):
        values = [(-a*x-b*y+z) % p for x,y,z in V]
        if 0 in values:
            continue
        ids = [index[(x,y,(a*x+b*y)%p)] for x,y in base]
        planes[a,b] = ids
        sig = tuple(t in qr for t in values)
        signature_groups.setdefault(sig,[]).append((a,b))
    def replay(rows):
        used = 0
        assert len(rows) == 2*(p+1)
        for r in rows:
            mask = row_columns[r]
            assert not mask & used
            used |= mask
        assert used == full
    for ids in planes.values():
        replay([2*i+e for i in ids for e in (0,1)])
    assert planes
    found = {}
    planar_seen = 0
    nodes = 0
    linear_counterexamples = []
    direct_checked = 0
    def direct(rows):
        cells = {(0,0,0)}
        for r in rows:
            q = points[r//2]
            cells.update(tuple(t*x % p for x in q) for t in range(1,p) if int(t not in qr) == r%2)
        assert len(cells) == p*p and all(tuple(-x % p for x in q) in cells for q in cells)
        for v in V:
            j = next(i for i,x in enumerate(v) if x)
            images = {tuple((q[i]-v[i]*q[j]) % p for i in range(3) if i != j) for q in cells}
            assert len(images) == p*p
    def record(rows,source):
        nonlocal direct_checked
        rows = tuple(sorted(rows))
        if rows in found:
            return
        replay(rows)
        section_ids = []
        for j,L in enumerate(normals):
            sec = [r//2 for r in rows if dot(L,points[r//2]) == 0]
            assert len(sec) == 2
            if sec[0] == sec[1]:
                section_ids.append(j)
        if direct_checked == 0 or len(section_ids) == 9:
            direct(rows)
            direct_checked += 1
        found[rows] = {'rows':rows,'linear_sections':section_ids,'source':source}
        if len(section_ids) == 9:
            linear_counterexamples.append(rows)
    def planar(rows):
        ids = sorted({r//2 for r in rows})
        if len(ids) != p+1:
            return False
        a,b,c = points[ids[0]]
        x,y,z = points[ids[1]]
        L = (b*z-c*y,c*x-a*z,a*y-b*x)
        return all(dot(L,points[i]) == 0 for i in ids)
    cap = params.get('solution_cap',2000)
    seeds_complete = True
    for group in signature_groups.values():
        for j,A in enumerate(group):
            for B in group[:j]:
                if clock() >= deadline or len(found) >= cap:
                    seeds_complete = False
                    break
                for orientation in (0,1):
                    rows = []
                    for k,(x,y) in enumerate(base):
                        val = ((A[0]-B[0])*x+(A[1]-B[1])*y) % p
                        for e in (0,1):
                            take_A = val == 0 or (int(val not in qr)^e) == orientation
                            rows.append(2*planes[A if take_A else B][k]+e)
                    assert not planar(rows)
                    record(rows,['two planes',A,B,orientation])
            if not seeds_complete:
                break
        if not seeds_complete:
            break
    seed_count = len(found)
    active = sum(1 << r for r in row_columns)
    missing = full
    for r in prefix:
        assert (active >> r) & 1
        active &= ~conflicts[r]
        missing &= ~row_columns[r]
    stack = [(tuple(prefix),active,missing)]
    stop = 'exhausted'
    while stack:
        if clock() >= deadline or len(found) >= cap:
            stop = 'time budget' if clock() >= deadline else 'record cap'
            break
        path,alive,need = stack.pop()
        nodes += 1
        if not need:
            replay(path)
            if planar(path):
                planar_seen += 1
            else:
                record(path,['exact cover'])
            continue
        best_count = len(points)+1
        choices = 0
        for c in bits(need):
            options = col_rows[c] & alive
            count = options.bit_count()
            if count < best_count:
                choices,best_count = options,count
                if count == 0:
                    break
        for r in reversed(list(bits(choices))):
            stack.append((path+(r,),alive & ~conflicts[r],need & ~row_columns[r]))
    if not stack and not prefix:
        assert planar_seen == len(planes)
    return {'p':p,'stop':stop,'search_prefix':prefix,'nodes':nodes,'open_disjoint_search_prefixes':[path for path,_,_ in stack],'plane_control':len(planes),'planar_search_leaves':planar_seen,'two_plane_catalogue_complete':seeds_complete,'two_plane_solutions':seed_count,'nonplanar_solutions':list(found.values()),'nine_linear_counterexamples':linear_counterexamples,'direct_board_replays':direct_checked}


results = []
for p,seconds in params['cases']:
    deadline = min(end,clock()+seconds)
    if deadline <= clock():
        results.append({'p':p,'stop':'not started'})
        continue
    prefix = params.get('prefixes',{}).get(str(p),[])
    results.append(run(p,deadline,prefix))
output = {'summary':'Quadratic-residue cone search. A verified nine-linear nonplanar cover refutes the odd-prime implication. Absence is exhaustive for a prime only when its empty-prefix search exhausts. Constructed seeds are global even in a prefixed run.', 'section_order':['x','y','z','x+y','x-y','x+z','x-z','y+z','y-z'],'row_encoding':'Row 2i+e uses projective point i, indexed from zero in order (1,a,b), then (0,1,b), then (0,0,1), with increasing coordinates. e=0 uses square multiples, e=1 nonsquare multiples. Add the origin.', 'cases':results}
with open('result.json','w') as out:
    json.dump(output,out,separators=(',',':'))