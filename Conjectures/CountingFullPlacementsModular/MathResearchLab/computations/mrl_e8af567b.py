# MathResearchLab experiment e8af567b-03b2-4666-8169-e520d5812681
# Exact multiplicity search with parity constraints and direct witness verification
# sha256(code) = bab16e0d7556e8d80a2966fcfadc43f606342012e2578a16437461127152a310
# parameters: {"seconds": 80, "node_cap": 150000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64
import itertools
import json
import os
import struct
import time
import zlib
from collections import Counter, deque

params = json.load(open(os.environ['MRL_PARAMS']))
started = time.monotonic()
deadline = started + min(95, max(1, float(params.get('seconds', 80))))
p = 29
zero = (0, 0, 0)
squares = sorted({i*i % p for i in range(1, p)})
square_set = set(squares)
eta = next(i for i in range(1, p) if i not in square_set)
cosets = [squares, sorted(i for i in range(1, p) if i not in square_set)]

def norm(x):
    a = next(i for i in x if i % p)
    inv = pow(a, -1, p)
    return tuple(i*inv % p for i in x)

def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % p

def cross(x, y):
    a,b,c = x
    d,e,f = y
    return ((b*f-c*e) % p, (c*d-a*f) % p, (a*e-b*d) % p)

def add(x, a):
    return ((x[0]+a[0]) % p, (x[1]+a[1]) % p, (x[2]+a[2]) % p)

def project(x, u):
    k = next(i for i in range(3) if u[i])
    return tuple((x[i]-x[k]*u[i]) % p for i in range(3) if i != k)

def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit

pg = [(1,a,b) for a in range(p) for b in range(p)] + [(0,1,b) for b in range(p)] + [(0,0,1)]
dirs = sorted({norm(v) for v in itertools.product((-1,0,1), repeat=3) if v != zero})
rays = sorted(set(pg)-set(dirs))
index = {v:i for i,v in enumerate(rays)}
assert len(dirs) == 13 and len(rays) == 858
half = [[tuple(tuple(k*a % p for a in v) for k in ks) for ks in cosets] for v in rays]

def expand(selected):
    return {zero}.union(*(half[r][b] for r,b in selected))

def encode_cell(x):
    return (p*x[0]+x[1])*p+x[2]

def shape(selected):
    multiplicities = Counter(r for r,b in selected)
    doubles = [r for r,m in multiplicities.items() if m == 2]
    if len(doubles) == 30:
        normal = cross(rays[doubles[0]], rays[doubles[1]])
        if all(dot(normal, rays[r]) == 0 for r in doubles):
            return 'doubled_line'
    if len(doubles) == 1:
        t = doubles[0]
        counts = Counter(norm(cross(rays[t], rays[r])) for r in multiplicities if r != t)
        if sorted(counts.values()) == [29,29]:
            return 'two_lines_with_doubled_intersection'
    return 'outside_both_shapes'

def verify(selected):
    assert len(selected) == len(set(selected)) == 60
    assert all(0 <= r < len(rays) and b in (0,1) for r,b in selected)
    board = expand(selected)
    assert len(board) == 841
    projections = [len({project(x,u) for x in board}) for u in dirs]
    assert projections == [841]*13
    cells = sorted(board)
    changed = []
    periods = []
    for a in cells[1:]:
        x = next((x for x in cells if add(x,a) not in board), None)
        if x is None:
            periods.append(a)
        else:
            changed.append(encode_cell(x))
    return {'cardinality':len(board), 'attack_directions':dirs, 'projection_sizes':projections,
            'nonzero_periods':periods, 'translations_certified_by_origin':p**3-len(board),
            'occupied_translations_tested':len(cells)-1, 'profile_shape':shape(selected),
            'changed_cell_codes':changed,
            'code_key':'For each lexicographically ordered nonzero occupied a that is not a period, the code is 841*x[0]+29*x[1]+x[2], with x occupied and x+a empty.'}

def signed_list(selected):
    return [[*rays[r], '+' if b == 0 else '-'] for r,b in sorted(selected)]

# One domain per projective line containing at least one attack point.
# An option (r,s,e) with r != s imposes sign[r] XOR sign[s] = e.
normals = sorted(n for n in pg if any(dot(n,u) == 0 for u in dirs))
root = normals.index((1,0,0))
options = []
line_tables = []
incidence = [[] for _ in rays]
full_domains = []
for j,n in enumerate(normals):
    nuclei = [u for u in dirs if dot(n,u) == 0]
    members = [i for i,r in enumerate(rays) if dot(n,r) == 0]
    tags = {}
    for r in members:
        tag = 0
        for k,u in enumerate(nuclei):
            coefficient = next(a for a in project(rays[r],u) if a)
            tag |= int(coefficient not in square_set) << k
        tags[r] = tag
    opts = [(r,r,0) for r in members]
    for r,s in itertools.combinations(members,2):
        diff = tags[r] ^ tags[s]
        if diff in (0, (1 << len(nuclei))-1):
            opts.append((r,s,1 ^ (diff & 1)))
    options.append(opts)
    all_opts = (1 << len(opts))-1
    full_domains.append(all_opts)
    singles = {r:0 for r in members}
    doubles = {r:0 for r in members}
    for k,(r,s,e) in enumerate(opts):
        bit = 1 << k
        if r == s:
            doubles[r] |= bit
        else:
            singles[r] |= bit
            singles[s] |= bit
    tables = []
    for r in members:
        one,two = singles[r],doubles[r]
        none = all_opts ^ (one | two)
        # Index is a three-bit set of allowed multiplicities 0, 1, 2.
        tab = (0,none,one,none|one,two,none|two,one|two,all_opts)
        tables.append((r,tab))
        incidence[r].append((j,tab))
    line_tables.append(tables)

# Root orbit reduction only uses coordinate maps preserving x=0.
# Both operations preserve attack directions and commute with square scaling.
def images(r):
    _,y,z = rays[r]
    return [index[norm(v)] for v in ((0,y,z),(0,y,-z),(0,z,y),(0,z,-y))]

root_reps = []
for k,(r,s,e) in enumerate(options[root]):
    orbit = [tuple(sorted(pair)) for pair in zip(images(r), images(s))]
    if (r,s) == min(orbit):
        root_reps.append(k)

# Independent sanity checks exercise both doubles and the parity filter.
plane = [(i,b) for i,r in enumerate(rays) if dot(r,(1,2,4)) == 0 for b in (0,1)]
plane_board = expand(plane)
assert len(plane) == 60 and len(plane_board) == 841
assert all(len({project(x,u) for x in plane_board}) == 841 for u in dirs)
assert all(add(x,(2,28,0)) in plane_board for x in plane_board)
plane_ids = {r for r,b in plane}
assert all(any(r == s and r in plane_ids for r,s,e in opts) for opts in options)
root_nuclei = [u for u in dirs if u[0] == 0]
root_rays = [r for r in range(len(rays)) if rays[r][0] == 0]
actual = set()
for r,s in itertools.combinations(root_rays,2):
    for e in (0,1):
        points = (zero,) + half[r][0] + half[s][e]
        if all(len({project(x,u) for x in points}) == 29 for u in root_nuclei):
            actual.add((r,s,e))
assert actual and actual == {o for o in options[root] if o[0] != o[1]}

# Intersect line and ray domains to a fixed point. Every deletion loses
# support for a specific multiplicity on an incident projective line.
def propagate(ld, rd, seeds):
    queue = deque(seeds)
    queued = set(queue)
    while queue:
        j = queue.popleft()
        queued.remove(j)
        domain = ld[j]
        for r,tab in line_tables[j]:
            old = rd[r]
            if old in (1,2,4):
                continue
            new = old
            for flag in (1,2,4):
                if old & flag and not domain & tab[flag]:
                    new ^= flag
            if old == new:
                continue
            if new == 0:
                return False
            rd[r] = new
            for h,other in incidence[r]:
                if h == j:
                    continue
                reduced = ld[h] & other[new]
                if not reduced:
                    return False
                if reduced != ld[h]:
                    ld[h] = reduced
                    if h not in queued:
                        queue.append(h)
                        queued.add(h)
    return True

def signs(ld):
    graph = {}
    for j,domain in enumerate(ld):
        if domain & (domain-1):
            continue
        r,s,e = options[j][domain.bit_length()-1]
        if r != s:
            graph.setdefault(r,[]).append((s,e))
            graph.setdefault(s,[]).append((r,e))
    labels = {}
    components = 0
    for start in graph:
        if start in labels:
            continue
        labels[start] = (components,0)
        stack = [start]
        while stack:
            r = stack.pop()
            parity = labels[r][1]
            for s,e in graph[r]:
                expected = (components,parity ^ e)
                if s in labels:
                    if labels[s] != expected:
                        return None
                else:
                    labels[s] = expected
                    stack.append(s)
        components += 1
    return labels,components

class Budget(Exception):
    pass

class Found(Exception):
    pass

stats = Counter()
closed_roots = []
solution = {}
proof = bytearray()
replay = params.get('certificate')
expected_stream = zlib.decompress(base64.b64decode(replay)) if replay is not None else None
node_cap = int(params.get('node_cap',150000))

def tick():
    if time.monotonic() >= deadline:
        raise Budget

def record(word):
    token = struct.pack('<H',word)
    if expected_stream is not None:
        assert expected_stream[len(proof):len(proof)+2] == token, 'Invalid proof record'
    proof.extend(token)

def visit(ld,rd,seeds,depth):
    tick()
    if stats['nodes'] >= node_cap:
        raise Budget
    stats['nodes'] += 1
    if not propagate(ld,rd,seeds):
        stats['empty_domain'] += 1
        record(65535)
        return
    parity = signs(ld)
    if parity is None:
        stats['inconsistent_cycle'] += 1
        record(65534)
        return
    undecided = [j for j,m in enumerate(ld) if m & (m-1)]
    if undecided:
        j = root if depth == 0 else min(undecided,key=lambda h:(ld[h].bit_count(),h))
        record(j)
        choices = (k for k in root_reps if ld[j] & (1 << k)) if depth == 0 else bits(ld[j])
        for k in choices:
            child = ld.copy()
            child[j] = 1 << k
            visit(child,rd.copy(),[j],depth+1)
            if depth == 0:
                closed_roots.append(k)
        return
    assert all(m in (1,2,4) for m in rd)
    labels,ncomp = parity
    assert set(labels) == {r for r,m in enumerate(rd) if m == 2}
    doubles = [r for r,m in enumerate(rd) if m == 4]
    base = [(r,b) for r in doubles for b in (0,1)]
    stats['consistent_profiles'] += 1
    # A common sign flip is multiplication by eta. It preserves periodicity.
    for orientation in range(1 << max(0,ncomp-1)):
        tick()
        flip = orientation << 1
        chosen = base + [(r,b ^ ((flip >> c) & 1)) for r,(c,b) in labels.items()]
        board = expand(chosen)
        assert len(chosen) == 60 and len(board) == 841
        # Every period generates a wholly occupied vector line through zero.
        t = next((r for r in doubles if all(add(x,rays[r]) in board for x in board)), None)
        if t is None:
            verification = verify(chosen)
            assert not verification['nonzero_periods']
            solution.update(half_rays=signed_list(chosen), verification=verification)
            raise Found
        assert shape(chosen) != 'outside_both_shapes'
        stats['periodic_orientations_mod_global_flip'] += 1
    record(65533)

result = {'scope':'Centered H-invariant placements in F_29^3, H the nonzero squares',
          'sign_key':'+ denotes square multiples and - denotes nonsquare multiples of the listed representative',
          'sanity':{'known_plane_verified':True,'root_signed_pairs_checked_by_expansion':len(actual)},
          'ray_pairs':len(rays), 'projective_line_domains':len(normals),
          'root_profile_options':len(options[root]), 'root_symmetry_representatives':len(root_reps)}
if 'half_rays' in params:
    supplied = params['half_rays']
    selected = [(index[tuple(v[:3])], {'+':0,'-':1}[v[3]]) for v in supplied]
    checked = verify(selected)
    result.update(summary='Direct verification of the supplied list completed.', verification=checked,
                  target_witness=not bool(checked['nonzero_periods']))
else:
    try:
        visit(full_domains.copy(),[7]*len(rays),range(len(normals)),0)
    except Budget:
        result.update(status='UNKNOWN', summary='Search budget reached. Only the listed root branches are certified closed by this run.')
    except Found:
        assert expected_stream is None, 'Claimed exhaustion contradicted by a witness'
        result.update(status='FEASIBLE', summary='A square-invariant full placement passed direct attack-line and translation checks.', **solution)
    else:
        if expected_stream is not None:
            assert proof == expected_stream, 'Unused proof records'
        result.update(status='INFEASIBLE', summary='All root representatives and all admissible sign lifts were exhausted. Every full placement encountered had a nonzero period.',
                      certificate=base64.b64encode(zlib.compress(proof,9)).decode('ascii'),
                      certificate_format='Preorder uint16 little-endian, compressed with zlib then base64. Internal records give the branching projective line. Leaf records 65535, 65534, 65533 require an empty domain, parity contradiction, or exhaustive periodic sign lifts, respectively. Supply certificate as a parameter to replay every deduction and every branch.')
    result['exhaustion_statistics'] = dict(stats)
    result['closed_root_options'] = [{'option':k,'ray_pair':[rays[r] for r in options[root][k][:2]]} for k in closed_roots]
result['elapsed_seconds'] = round(time.monotonic()-started,3)
with open('result.json','w') as f:
    json.dump(result,f,separators=(',',':'))