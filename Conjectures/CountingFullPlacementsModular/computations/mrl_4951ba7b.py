# MathResearchLab experiment 4951ba7b-d989-4bd2-ba90-ab357d424431
# Exact orbit cover with quadratic blockers and a replayable branch certificate
# sha256(code) = 8550758fb25e18eb1d3b7d0fd121f27dad1fa960f118a7baabd4358d6693b0a3
# parameters: {"seconds": 90}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64, itertools, json, os, struct, time, zlib

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(98.0, float(params.get('seconds', 90)))
p = 29
H = {i*i % p for i in range(1,p)}
assert len(H) == 14 and 2 not in H
base = [(a, a*t % p) for t in range(p) for a in (1,2)] + [(0,1),(0,2)]
orb = {((h*x)%p,(h*y)%p): i for i,(x,y) in enumerate(base) for h in H}
assert len(orb) == 840
vertical = (0,0,1)
dirs = [u for u in itertools.product((-1,0,1), repeat=3) if any(u) and next(v for v in u if v) == 1 and u != vertical]

def project(v,u):
    i = next(i for i in range(3) if u[i])
    return tuple((v[j]-v[i]*u[j]) % p for j in range(3) if j != i)

def indices(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b

cols = [0]*780
hit, points, mon, slot, number = [], [], [], [], {}
for i,(x,y) in enumerate(base):
    for z in range(p):
        v = (x,y,z)
        images = [project(v,u) for u in dirs]
        if (0,0) in images:
            continue
        js = [i] + [60*(j+1)+orb[a] for j,a in enumerate(images)]
        n = len(points)
        number[i,z] = n
        points.append(v)
        slot.append(i)
        mon.append(tuple(t % p for t in (x*x,x*y,y*y,x*z,y*z,z*z)))
        hit.append(sum(1 << j for j in js))
        for j in js:
            cols[j] |= 1 << n
assert len(dirs) == 12 and len(points) == 1716 and all(cols)
ALL = (1 << len(points))-1
OPEN = (1 << len(cols))-1
conflict = []
for h in hit:
    m = 0
    for j in indices(h):
        m |= cols[j]
    conflict.append(m)

def heights(chosen):
    out = [None]*60
    for i in indices(chosen):
        assert out[slot[i]] is None
        out[slot[i]] = points[i][2]
    assert None not in out
    return out

def raw_check(zs):
    board = {(0,0,0)}
    for (x,y),z in zip(base,zs,strict=True):
        board.update((h*x%p,h*y%p,h*z%p) for h in H)
    assert len(board) == 841
    for u in dirs+[vertical]:
        assert len({project(v,u) for v in board}) == 841

def kernel(chosen):
    rows = [list(mon[i]) for i in indices(chosen)]
    piv = []
    for j in range(6):
        r = len(piv)
        k = next((k for k in range(r,len(rows)) if rows[k][j]),None)
        if k is None:
            continue
        rows[r],rows[k] = rows[k],rows[r]
        inv = pow(rows[r][j],-1,p)
        rows[r] = [a*inv % p for a in rows[r]]
        for k,row in enumerate(rows):
            if k != r and row[j]:
                rows[k] = [(a-row[j]*b)%p for a,b in zip(row,rows[r])]
        piv.append(j)
    if len(piv) == 6:
        return None
    f = next(j for j in range(6) if j not in piv)
    q = [0]*6
    q[f] = 1
    for i,j in enumerate(piv):
        q[j] = -rows[i][f] % p
    return tuple(q)

def normal(q):
    a = next(v % p for v in q if v % p)
    return tuple(v*pow(a,-1,p)%p for v in q)

def conjugates(q):
    a,b,c,d,e,f = q
    return (normal((a,b,c,-d,-e,f)),normal((f,e,c,d,b,a)))

forms, outside, seen = [], [], set()
def add_form(q):
    q = normal(q)
    if q in seen:
        return
    seen.add(q)
    forms.append(q)
    outside.append(sum(1 << i for i,m in enumerate(mon) if sum(a*b for a,b in zip(q,m))%p))

def learn(q,chosen):
    assert all(sum(a*b for a,b in zip(q,mon[i]))%p == 0 for i in indices(chosen))
    todo = [normal(q)]
    while todo:
        g = todo.pop()
        if g not in seen:
            add_form(g)
            todo.extend(conjugates(g))

# An exact nonlinear seed tests the projection, rank, and blocker paths before search.
def chi(x):
    return 0 if x%p == 0 else (1 if x%p in H else -1)
seed_z = [(2*y+11*x*chi(x))%p for x,y in base]
raw_check(seed_z)
seed = sum(1 << number[i,z] for i,z in enumerate(seed_z))
assert all((c & seed).bit_count() == 1 for c in cols)
seed_q = kernel(seed)
assert seed_q is not None
learn(seed_q,seed)
assert any(not (o & seed) for o in outside)

def canonical(r,s):
    pairs = [(r,s),(pow(r,-1,p),pow(s,-1,p))]
    return min((sign*a%p,sign*b%p) for v in pairs for a,b in (v,v[::-1]) for sign in (-1,1))

roots = sorted({canonical(r,s) for r in range(2,p-1) for s in range(2,p-1) if all(chi(r-k)==chi(s-k) for k in (0,1,-1))})

def initial(pair):
    r,s = pair
    a,b = number[0,r], number[1,2*s%p]
    assert not (hit[a] & hit[b])
    return ALL & ~(conflict[a]|conflict[b]), OPEN & ~(hit[a]|hit[b]), (1<<a)|(1<<b)

# Binary column elimination with representations in the original variable bits.
# Return None when the enumeration cap is exceeded. [] certifies inconsistency.
FREE_CAP = 4
def parity_space(live,rem):
    piv = {}
    dep = []
    for i in indices(live):
        v,rep = hit[i],1<<i
        while v:
            j = v.bit_length()-1
            if j not in piv:
                piv[j] = (v,rep)
                break
            w,m = piv[j]
            v ^= w
            rep ^= m
        if not v:
            dep.append(rep)
            if len(dep) > FREE_CAP:
                return None
    rep = 0
    while rem:
        j = rem.bit_length()-1
        if j not in piv:
            return []
        w,m = piv[j]
        rem ^= w
        rep ^= m
    sol = [rep]
    for d in dep:
        sol += [v^d for v in sol]
    return sol

assert parity_space(seed,OPEN) == [seed]
assert parity_space(seed & (seed-1),OPEN) == []

class Found(Exception):
    pass
class Budget(Exception):
    pass

stats = {'nodes':0,'parity_leaves':0,'deficient_models_learned_during_search':0}
def inspect_model(chosen):
    if any(not (chosen & o) for o in outside):
        return
    q = kernel(chosen)
    if q is None:
        zs = heights(chosen)
        raw_check(zs)
        raise Found(zs)
    learn(q,chosen)
    stats['deficient_models_learned_during_search'] += 1

# Proof tokens in preorder: j >= 0 branches on uncovered column j, including
# its zero-child conflict case. -1 is a small parity-space leaf. -2-k states
# that no selected or still available variable satisfies blocker k.
def search(live,rem,chosen,tape):
    if time.monotonic() >= deadline or len(tape) >= 4000000:
        raise Budget
    stats['nodes'] += 1
    nlive = live.bit_count()
    if nlive < 150:
        for k,o in enumerate(outside):
            if not ((chosen|live) & o):
                tape.extend(struct.pack('<i',-2-k))
                return
    best,deg,options = -1,10**6,0
    for j in indices(rem):
        opts = live & cols[j]
        n = opts.bit_count()
        if n < deg:
            best,deg,options = j,n,opts
            if n == 0:
                break
    if not rem or (deg >= 2 and nlive <= 720):
        sols = parity_space(live,rem)
        if sols is not None:
            for v in sols:
                m = chosen|v
                if m.bit_count() == 60:
                    inspect_model(m)
            stats['parity_leaves'] += 1
            tape.extend(struct.pack('<i',-1))
            return
    assert best >= 0
    tape.extend(struct.pack('<i',best))
    for i in indices(options):
        search(live & ~conflict[i],rem & ~hit[i],chosen | (1<<i),tape)

def replay(record):
    live,rem,chosen = initial(tuple(record['root']))
    data = zlib.decompress(base64.b64decode(record['proof']))
    tokens = (x[0] for x in struct.iter_unpack('<i',data))
    def visit(live,rem,chosen):
        j = next(tokens)
        if j >= 0:
            assert j < 780 and (rem >> j)&1
            for i in indices(live & cols[j]):
                visit(live & ~conflict[i],rem & ~hit[i],chosen | (1<<i))
        elif j == -1:
            sols = parity_space(live,rem)
            assert sols is not None
            for v in sols:
                m = chosen|v
                assert m.bit_count() != 60 or any(not (m&o) for o in outside)
        else:
            assert not ((chosen|live)&outside[-2-j])
    visit(live,rem,chosen)
    assert next(tokens,None) is None

def main():
    # Passing a previous result as params['certificate'] independently replays
    # its closed roots without using the branching heuristic or kernel learner.
    if 'certificate' in params:
        cert = params['certificate']
        if cert['status'] == 'FEASIBLE':
            zs = cert['heights']
            raw_check(zs)
            assert kernel(sum(1 << number[i,z] for i,z in enumerate(zs))) is None
            return {'summary':'Witness verified.', 'status':'FEASIBLE','heights':zs}
        forms.clear()
        outside.clear()
        seen.clear()
        for q in cert['quadratic_forms']:
            assert len(q) == 6 and tuple(q) == normal(q) and tuple(q) not in seen
            add_form(q)
        assert all(g in seen for q in forms for g in conjugates(q))
        done = set()
        for record in cert['closed_roots']:
            pair = tuple(record['root'])
            assert pair in roots and pair not in done
            replay(record)
            done.add(pair)
        status = 'INFEASIBLE' if len(done) == len(roots) else 'UNKNOWN'
        assert cert['status'] == status
        return {'summary':'Closed-root proofs replayed.', 'status':status, 'verified_roots':sorted(done), 'remaining_roots':sorted(set(roots)-done)}
    closed = []
    result = {'quadratic_forms':forms,'monomial_order':['x^2','xy','y^2','xz','yz','z^2'],'closed_roots':closed,'canonical_root_count':len(roots),'stats':stats,'seed_heights':seed_z,'variables':len(points),'exact_one_columns':len(cols)}
    try:
        for pair in roots:
            tape = bytearray()
            search(*initial(pair),tape)
            closed.append({'root':pair,'proof':base64.b64encode(zlib.compress(tape,4)).decode('ascii')})
    except Found as e:
        result.update(status='FEASIBLE',summary='A full board passed direct line coverage and has quadratic rank 6.',heights=e.args[0],author_support='proved_here',justification='Expand the reported heights by the 14 squares, adjoin zero, and run raw_check and kernel as in certificate replay.')
    except Budget:
        result.update(status='UNKNOWN',summary='The resource limit left canonical slope pairs unresolved.',remaining_roots=roots[len(closed):])
    else:
        result.update(status='INFEASIBLE',summary='Every canonical root has a refutation with the reported quadratic blockers.',author_support='proved_here',justification='Replay the preorder certificates with the supplied forms. Canonical slope pairs cover the system under the rank-preserving symmetries described in the experiment.')
    return result

result = main()
with open('result.json','w') as f:
    json.dump(result,f,separators=(',',':'))