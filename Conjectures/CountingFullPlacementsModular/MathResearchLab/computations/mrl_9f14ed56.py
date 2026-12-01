# MathResearchLab experiment 9f14ed56-a94e-4739-b706-ba0bd5a22b4c
# E3–E4. Independent cell exact cover with replayable proofs for excluded roots
# sha256(code) = 0d5d967fbaef302631309dc2f909295e32e3c5d28d53bcc0b69b7fb5be114db3
# parameters: {"seconds": 108}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import hashlib, json, os, subprocess, time
from itertools import combinations, product
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
p = 13
N = p**3
end = time.monotonic() + min(110.0, float(params.get('seconds', 108)))
out = {'summary': 'Cell exact-cover search in progress', 'scope': [3,p], 'orbits': [], 'certificates': [], 'search_status': 'UNKNOWN'}

def clock():
    if time.monotonic() >= end:
        raise TimeoutError

def cid(x,y,z):
    return 1 + (x*p+y)*p+z

def point(q):
    a,z = divmod(q-1,p)
    x,y = divmod(a,p)
    return x,y,z

def digest(path):
    with open(path,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def replay(cnf, proof):
    # Read the emitted files. Accept only ordered positive RUP hints, precisely the fragment emitted here.
    with open(cnf) as f:
        tag,fmt,nvars,nclauses = f.readline().split()
        assert (tag,fmt,int(nvars)) == ('p','cnf',N)
        db = [None]
        for line in f:
            lits = list(map(int,line.split()))
            assert lits[-1] == 0 and all(0 < abs(v) <= N for v in lits[:-1])
            db.append(lits[:-1])
        assert len(db)-1 == int(nclauses)
    steps = 0
    with open(proof) as f:
        for line in f:
            if steps % 128 == 0:
                clock()
            v = list(map(int,line.split()))
            sep = v.index(0)
            assert v[0] == len(db) and v[-1] == 0 and sep < len(v)-2
            cl,hints = v[1:sep],v[sep+1:-1]
            assert all(0 < abs(k) <= N for k in cl)
            true = {-k for k in cl}
            for i,h in enumerate(hints):
                assert 0 < h < len(db)
                old = db[h]
                assert all(k not in true for k in old)
                remaining = [k for k in old if -k not in true]
                if i+1 == len(hints):
                    assert not remaining
                else:
                    assert len(remaining) == 1
                    true.add(remaining[0])
            db.append(cl)
            steps += 1
    assert steps and db[-1] == []
    return {'status': 'VERIFIED', 'rup_additions': steps, 'final_empty_clause_id': len(db)-1}

def external(cert):
    for name,key in [('cake_lpr','lrat'),('drat-trim','drat')]:
        exe = Path.cwd()/name
        if not exe.is_file() or not os.access(exe, os.X_OK):
            continue
        clock()
        try:
            r = subprocess.run([str(exe),cert['cnf'],cert[key]], capture_output=True, timeout=min(12.0,max(0.05,end-time.monotonic())))
            stdout,stderr = r.stdout.decode(errors='replace'),r.stderr.decode(errors='replace')
            ok = r.returncode == 0 and any(line.strip().startswith('s VERIFIED') for line in (stdout+'\n'+stderr).splitlines())
            return {'name': name, 'status': 'VERIFIED' if ok else 'SEE_OUTPUT', 'exit_code': r.returncode, 'stdout': stdout, 'stderr': stderr}
        except subprocess.TimeoutExpired as e:
            return {'name': name, 'status': 'TIME_LIMIT', 'stdout': (e.stdout or b'').decode(errors='replace'), 'stderr': (e.stderr or b'').decode(errors='replace')}
        except OSError as e:
            return {'name': name, 'status': 'EXECUTION_ERROR', 'error': str(e)}
    return {'status': 'UNAVAILABLE', 'detail': 'Neither cake_lpr nor drat-trim is an executable in the working directory.'}

def run():
    # Generate each line geometrically from its unique point with pivot coordinate zero.
    lines = []
    local = [[] for _ in range(p)]
    inc = [[] for _ in range(N+1)]
    for v in product((-1,0,1), repeat=3):
        pivot = next((i for i,k in enumerate(v) if k), None)
        if pivot is None or v[pivot] < 0:
            continue
        for a in product(range(p), repeat=3):
            if a[pivot]:
                continue
            line = [cid(*[(a[i]+t*v[i]) % p for i in range(3)]) for t in range(p)]
            j = len(lines)
            lines.append(line)
            for q in line:
                inc[q].append(j)
            if v[1] == 0:
                local[a[1]].append(j)
    assert len(lines) == N and all(len(v) == 13 for v in inc[1:])
    assert all(len(layer) == 4*p for layer in local)
    control = {cid(x,y,(2*x+4*y) % p) for x,y in product(range(p), repeat=2)}
    assert all(sum(q in control for q in line) == 1 for line in lines)
    masks = [sum(1 << q for q in line) for line in lines]
    block = [0]*(N+1)
    for q in range(1,N+1):
        for j in inc[q]:
            block[q] |= masks[j]
    universe = (1 << (N+1))-2
    owner = [0]*N
    def mark(q, val):
        for j in inc[q]:
            owner[j] = val
    def choose(layer, available):
        best = None
        size = p+1
        for j in local[layer]:
            if owner[j]:
                continue
            m = masks[j] & available
            n = m.bit_count()
            if n < size:
                best,size = (j,m),n
                if not n:
                    break
        assert best is not None
        return best
    roots = set()
    origin = cid(0,0,0)
    row = [origin]
    def get_roots(available):
        clock()
        if len(row) == p:
            g = tuple(point(q)[2] for q in sorted(row))
            assert g not in roots and g[0] == 0
            roots.add(g)
            return
        _,m = choose(0,available)
        while m:
            b = m & -m
            m ^= b
            q = b.bit_length()-1
            row.append(q)
            mark(q,q)
            get_roots(available & ~block[q])
            mark(q,0)
            row.pop()
    mark(origin,origin)
    get_roots(universe & ~block[origin])
    mark(origin,0)
    out['centered_roots'] = len(roots)
    # Independent group construction by generators on centered permutations.
    groups = []
    while roots:
        rep = min(roots)
        orbit = {rep}
        queue = [rep]
        while queue:
            h = queue.pop()
            inv = tuple(h.index(i) for i in range(p))
            images = [inv,tuple(-z % p for z in h),tuple(h[-x % p] for x in range(p))]
            images += [tuple(s*h[(pow(s,-1,p)*x) % p] % p for x in range(p)) for s in range(1,p)]
            for image in images:
                if image not in orbit:
                    orbit.add(image)
                    queue.append(image)
        assert orbit <= roots
        roots -= orbit
        groups.append((rep,len(orbit)))
    # Number clauses in actual file order, recording binary conflict IDs for LRAT hints.
    base = bytearray()
    alo = []
    binary = {}
    stride = N+1
    nbase = 0
    for line in lines:
        nbase += 1
        alo.append(nbase)
        base.extend((' '.join(map(str,line))+' 0\n').encode())
        for a,b in combinations(sorted(line),2):
            nbase += 1
            key = a*stride+b
            assert key not in binary
            binary[key] = nbase
            base.extend(f'-{a} -{b} 0\n'.encode())
    total = nonlinear = aperiodic = 0
    for number,(g,weight) in enumerate(groups):
        clock()
        cells = [cid(x,0,z) for x,z in enumerate(g)]
        available = universe
        for q in cells:
            assert (available >> q) & 1
            mark(q,q)
            available &= ~block[q]
        certify = any(z != g[1]*x % p for x,z in enumerate(g))
        rec = {'g': g, 'weight': weight, 'nodes': 0, 'count': 0, 'nonaffine': 0, 'aperiodic': 0, 'status': 'UNKNOWN'}
        out['orbits'].append(rec)
        stem = 'root_'+str(number)
        cert = {k: stem+'.'+k for k in ('cnf','lrat','drat')}
        lp = dp = None
        root_ids = list(range(nbase+1,nbase+p+1))
        last_id = nbase+p
        decisions = []
        if certify:
            with open(cert['cnf'],'wb') as f:
                f.write(f'p cnf {N} {last_id}\n'.encode())
                f.write(base)
                for q in cells:
                    f.write(f'{q} 0\n'.encode())
            lp = open(cert['lrat'],'w')
            dp = open(cert['drat'],'w')
        def search(av):
            nonlocal last_id
            clock()
            rec['nodes'] += 1
            if len(decisions) == p*(p-1):
                assert all(owner)
                pts = [point(q) for q in cells+decisions]
                f = {(x,y): z for x,y,z in pts}
                a,b = f[1,0],f[0,1]
                if any((a*x+b*y-z) % p for x,y,z in pts):
                    rec['nonaffine'] += 1
                    has_period = any((i or j) and all((f[(x+i) % p,(y+j) % p]-z-f[i,j]) % p == 0 for x,y,z in pts) for i,j in product(range(p),repeat=2))
                    rec['aperiodic'] += int(not has_period)
                    rec.setdefault('first_nonaffine',pts)
                    if not has_period:
                        rec.setdefault('first_aperiodic',pts)
                rec['count'] += 1
                rec['status'] = 'FEASIBLE'
                return None
            j,m = choose(1+len(decisions)//p,av)
            reasons = []
            has_solution = False
            for q in lines[j]:
                if (m >> q) & 1:
                    decisions.append(q)
                    mark(q,q)
                    child = search(av & ~block[q])
                    mark(q,0)
                    decisions.pop()
                    if child is None:
                        has_solution = True
                    elif certify:
                        reasons.append(child)
                elif certify:
                    r = next(owner[i] for i in inc[q] if owner[i])
                    reasons.append(binary[min(q,r)*stride+max(q,r)])
            if has_solution:
                return None
            if not certify:
                return 0
            last_id += 1
            clause = [-q for q in decisions]+[0]
            hints = root_ids+reasons+[alo[j],0]
            lp.write(' '.join(map(str,[last_id]+clause+hints))+'\n')
            dp.write(' '.join(map(str,clause))+'\n')
            return last_id
        try:
            root_proof = search(available)
        finally:
            if lp is not None:
                lp.close()
                dp.close()
        for q in cells:
            mark(q,0)
        rec['status'] = 'OPTIMAL' if rec['count'] else 'INFEASIBLE'
        total += weight*rec['count']
        nonlinear += weight*rec['nonaffine']
        aperiodic += weight*rec['aperiodic']
        if certify and not rec['count']:
            assert root_proof == last_id
            cert.update({'g':g,'weight':weight,'internal_replay':{'status':'PENDING'},'named_checker':{'status':'PENDING'}})
            cert['sha256'] = {k:digest(cert[k]) for k in ('cnf','lrat','drat')}
            out['certificates'].append(cert)
    assert total > 0  # The explicit control plane contains the origin.
    out.update({'search_status':'OPTIMAL','C0':total,'F3':p*total,'nonaffine_centered':nonlinear,'aperiodic_centered':aperiodic})
    # Finish the independent count before spending time in any external checker.
    for cert in out['certificates']:
        clock()
        cert['internal_replay'] = replay(cert['cnf'],cert['lrat'])
    for cert in out['certificates']:
        cert['named_checker'] = external(cert)
    out['summary'] = 'Cell exact-cover count complete. Each certificate entry records its file hashes, LRAT replay and named-checker disposition.'

try:
    run()
except TimeoutError:
    if out['search_status'] == 'OPTIMAL':
        out['summary'] = 'Exact count complete. The time limit interrupted certificate checking. Pending entries are identified individually.'
    else:
        out['search_status'] = 'FEASIBLE' if any(r['count'] for r in out['orbits']) else 'UNKNOWN'
        out['summary'] = 'Partial cell search. Only orbits marked OPTIMAL or INFEASIBLE have exact counts.'
with open('result.json','w') as f:
    json.dump(out,f)
