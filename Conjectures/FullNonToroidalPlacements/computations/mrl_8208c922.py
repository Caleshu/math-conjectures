# MathResearchLab experiment 8208c922-0d5b-49bd-b803-7edfd8102cf6
# Independent compatibility graph, forward checking, and probability calibration
# sha256(code) = 0ac274eee33c1c536e064a5ded6abd59e5907b33cac32c790de5b33f85a4d534
# parameters: {"orders": [5, 7, 8, 9, 10, 11, 14, 12, 13], "samples": 50000, "seed": 314159, "seconds": 110}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import exp
from random import Random
from time import monotonic

params = json.load(open(os.environ['MRL_PARAMS']))
start = monotonic()
end = start + min(112, params.get('seconds',110))
out = {'summary':'Implementation II. Raw graph counts and forward-checked completion counts are exact on completion. Sampled rho entries are Monte Carlo.', 'orders':{}}

def guard():
    if monotonic()>=end:
        raise TimeoutError

def run(n,rec,calibration_only):
    t0 = monotonic()
    full = (1<<n)-1
    R = []
    placement = bytearray(n)
    # Work by column. Before the last row choices, enforce the required
    # diagonal hits if their last still-open square is being considered.
    def visit(col,free_rows,rising,falling,need_a,need_b):
        if col==3:
            guard()
        if col==n:
            if not (need_a or need_b):
                R.append(bytes(placement))
            return
        avail = free_rows & ~(rising|falling)
        if need_a and free_rows>>col==0:
            return
        if need_b and not (free_rows & ((1<<(n-col))-1)):
            return
        while avail:
            one = avail & -avail
            avail -= one
            row = one.bit_length()-1
            placement[row] = col
            visit(col+1,free_rows^one,((rising|one)<<1)&full,(falling|one)>>1,need_a and row!=col,need_b and row+col!=n-1)
    visit(0,full,0,0,True,True)
    N = len(R)
    rec['R'] = N
    rec['generation_seconds'] = round(monotonic()-t0,3)
    index = {p:i for i,p in enumerate(R)}
    assert len(index)==N
    stride = 2*n+1
    boards = [sum(1<<(y*stride+z) for y,z in enumerate(p)) for p in R]
    plane = sum(full<<(y*stride) for y in range(n))
    @lru_cache(maxsize=16384)
    def dilate(i,s):
        b = boards[i]
        horizontal = b | (b<<s) | (b>>s)
        return (horizontal | (horizontal<<(s*stride)) | (horizontal>>(s*stride))) & plane
    def scalar(p,q,s):
        return all(abs(z-w) not in (0,s) for y,z in enumerate(p) for u,w in enumerate(q) if abs(y-u) in (0,s))
    rng = Random(params['seed']+n)
    for _ in range(min(200,N*N)):
        i,j = rng.randrange(N), rng.randrange(N)
        s = rng.randrange(1,n)
        assert scalar(R[i],R[j],s) == (not (dilate(i,s)&boards[j]))
    if n in (11,13):
        known = [bytes((2*x+4*y)%n for y in range(n)) for x in range(n)]
        known_ids = [index[p] for p in known]
        assert all(not (dilate(known_ids[x],u-x)&boards[known_ids[u]]) for x,u in combinations(range(n),2))
    if 9<=n<=14:
        estimates = {}
        samples = params['samples']
        for s in (2,3):
            hits = 0
            for j in range(samples):
                if j%2048==0:
                    guard()
                a,b = rng.randrange(N),rng.randrange(N)
                hits += not (dilate(a,s)&boards[b])
            estimates[str(s)] = {'kind':'iid_with_replacement','hits':hits,'trials':samples,'rho':hits/samples,'poisson':exp(-(3-2*s/n)**2)}
        rec['rho'] = estimates
    tg = monotonic()
    # Inverted index: for each point, find every slice that meets its
    # surrounding 3-by-3 square. Intersect complements over an entire slice.
    occupied = [[bytearray((N+7)//8) for z in range(n)] for y in range(n)]
    for i,p in enumerate(R):
        for y,z in enumerate(p):
            occupied[y][z][i>>3] |= 1<<(i&7)
    cells = [[int.from_bytes(a,'little') for a in row] for row in occupied]
    del occupied
    all_ids = (1<<N)-1
    safe = []
    for y in range(n):
        masks = []
        for z in range(n):
            near = 0
            for u in range(max(0,y-1),min(n,y+2)):
                for v in range(max(0,z-1),min(n,z+2)):
                    near |= cells[u][v]
            masks.append(all_ids ^ near)
        safe.append(masks)
    del cells
    def images(p):
        trans = bytearray(n)
        for y,z in enumerate(p):
            trans[z] = y
        result = []
        for a in (p,bytes(trans)):
            b = a.translate(flip)
            result.extend((a,b,a[::-1],b[::-1]))
        return result
    flip = bytes([n-1-v if v<n else v for v in range(256)])
    graph = [None]*N
    roots = []
    for i,p in enumerate(R):
        if i%512==0:
            guard()
        if graph[i] is not None:
            continue
        candidates = all_ids
        for y,z in enumerate(p):
            candidates &= safe[y][z]
            if not candidates:
                break
        neighbors = []
        while candidates:
            b = candidates & -candidates
            candidates -= b
            neighbors.append(b.bit_length()-1)
        orbit = [index[a] for a in images(p)]
        roots.append((i,len(set(orbit))))
        transformed = [images(R[j]) for j in neighbors]
        for g,v in enumerate(orbit):
            if graph[v] is None:
                graph[v] = tuple(index[q[g]] for q in transformed)
    del safe, all_ids, index
    hist = Counter(map(len,graph))
    degree_sum = sum(d*c for d,c in hist.items())
    wedges = sum(d*(d-1)*c for d,c in hist.items())
    assert sum(hist.values())==N and degree_sum%2==0
    # This audit is exhaustive over edges, including those filled by symmetry.
    for i,neighbors in enumerate(graph):
        if i%1024==0:
            guard()
        assert len(neighbors)==len(set(neighbors)) and i not in neighbors
        assert all(i in graph[j] and not (boards[j]&dilate(i,1)) for j in neighbors)
    rec.update(degree_histogram=dict(sorted(hist.items())), edges=degree_sum//2, graph_seconds=round(monotonic()-tg,3))
    if 'rho' in rec:
        rec['rho']['1'] = {'kind':'exact','hits':degree_sum,'trials':N*N,'rho':degree_sum/(N*N),'poisson':exp(-(3-2/n)**2)}
    if calibration_only:
        triples = 0
        for i,adj in enumerate(graph):
            if i%256==0:
                guard()
            triples += sum(not (dilate(a,2)&boards[b]) for a,b in combinations(adj,2))*2
        rec.update(conditional={'hits':triples,'oriented_simple_paths':wedges,'probability':triples/wedges if wedges else None},status='complete calibration')
        dilate.cache_clear()
        return
    A = [0]*(n+1)
    affine = 0
    full_checked = 0
    calls = 0
    dirs = [v for v in product((-1,0,1),repeat=3) if next((w for w in v if w),0)==1]
    assert len(dirs)==13
    direction_set = set(dirs)
    def check_witness(path):
        pts = [(x,y,z) for x,i in enumerate(path) for y,z in enumerate(R[i])]
        checked = 0
        for a,b in combinations(pts,2):
            dx,dy,dz = b[0]-a[0],b[1]-a[1],b[2]-a[2]
            step = dx or dy or dz
            assert step>0
            if dx%step==dy%step==dz%step==0:
                assert (dx//step,dy//step,dz//step) not in direction_set
            checked += 1
        assert checked == n*n*(n*n-1)//2
        return checked
    def raw(path):
        nonlocal affine,calls,full_checked
        calls += 1
        if calls%1024==0:
            guard()
        k = len(path)
        A[k] += 1
        if k==n:
            P = [R[i] for i in path]
            c = P[0][0]
            a,b = P[1][0]-c,P[0][1]-c
            linear = all((a*x+b*y+c)%n==z for x,p in enumerate(P) for y,z in enumerate(p))
            affine += int(linear)
            pairs = check_witness(path)
            full_checked += 1
            if 'witness' not in rec or (not linear and 'non_affine_witness' not in rec):
                key = 'witness' if 'witness' not in rec else 'non_affine_witness'
                rec[key] = {'slices':[list(p) for p in P],'pairs_checked':pairs,'affine':linear}
            return
        for j in graph[path[-1]]:
            if all(not (boards[j]&dilate(path[k-s],s)) for s in range(2,k+1)):
                path.append(j)
                raw(path)
                path.pop()
    for i in range(N):
        raw([i])
    assert A[1]==N and A[2]==degree_sum and full_checked==A[n]
    if n%2==0:
        assert all(a%8==0 for a in A)
    if n in (11,13):
        assert affine>=n
    rec.update(status='complete raw DFS',A=A[1:],F=A[n],affine=affine,witnesses_checked=full_checked,conditional={'hits':A[3],'oriented_simple_paths':wedges,'probability':A[3]/wedges if wedges else None})
    if n==14:
        fc_calls = 0
        prunes = 0
        def forward(path,occupied,d1,d2):
            nonlocal fc_calls,prunes
            fc_calls += 1
            if fc_calls%128==0:
                guard()
            k = len(path)
            if k==n:
                return 1
            if not graph[path[-1]]:
                return 0
            cover,first,second = occupied,d1,d2
            for x in range(k,n):
                available = plane
                for u,i in enumerate(path):
                    available &= ~dilate(i,x-u)
                cover |= available
                first |= (available>>(stride*x)) & full
                second |= (available>>(stride*(n-1-x))) & full
            if cover!=plane or first!=full or second!=full:
                prunes += 1
                return 0
            total = 0
            for j in graph[path[-1]]:
                if all(not (boards[j]&dilate(i,k-u)) for u,i in enumerate(path[:-1])):
                    total += forward(path+[j],occupied|boards[j],d1|(1<<R[j][k]),d2|(1<<R[j][n-1-k]))
            return total
        total = sum(w*forward([i],boards[i],1<<R[i][0],1<<R[i][n-1]) for i,w in roots)
        assert total==A[n]
        rec['forward_check'] = {'F':total,'representative_nodes':fc_calls,'unreachable_line_or_value_prunes':prunes}
    rec['status'] = 'complete'
    dilate.cache_clear()

try:
    for n in params['orders']:
        rec = {'status':'incomplete'}
        out['orders'][str(n)] = rec
        t = monotonic()
        try:
            run(n,rec,n==12)
        finally:
            rec['seconds'] = round(monotonic()-t,3)
except TimeoutError:
    out['stopped'] = 'wall-clock guard; only completed stages certify results'
with open('result.json','w') as f:
    json.dump(out,f)
