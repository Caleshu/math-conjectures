# MathResearchLab experiment 50c06dee-b843-4132-996a-216dce75ad38
# Exact order-12 decision with witness and proof checking
# sha256(code) = 5ee9f48aee03b557c631c61c7b9dabdfcc3331cd4951f6f97aac28d8c93e7c2a
# parameters: {"seconds": 108, "proof_node_cap": 65000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
end = start + min(110, float(params.get('seconds', 108)))
result = {'summary': 'Exact checks in progress.', 'enumeration': {}, 'modular': {}, 'runs': {}}

def save():
    Path('result.json').write_text(json.dumps(result))

def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b

def attack(p, q):
    return len({abs(a-b) for a, b in zip(p, q) if a != b}) == 1

def verify_square(n, pts):
    pts = sorted(pts)
    assert len(pts) == len(set(pts)) == n*n
    assert all(len(p) == 3 and all(0 <= a < n for a in p) for p in pts)
    assert all(not attack(p, q) for p, q in itertools.combinations(pts, 2))
    h = [[None]*n for _ in range(n)]
    for x, y, z in pts:
        h[x][y] = z
    assert all(None not in row for row in h)
    return h

def enumerate_queens(n):
    full = (1 << n) - 1
    counts = [0]*4
    support = [0]*(n*n)
    path = []
    def visit(x, used, left, right, flags):
        if used == full:
            counts[flags] += 1
            if flags == 3:
                occupied = sum(1 << i for i in path)
                for i in path:
                    support[i] |= occupied
            return
        free = full & ~(used | left | right)
        while free:
            b = free & -free
            free ^= b
            y = b.bit_length()-1
            path.append(x*n+y)
            f = flags | int(x == y) | (2*int(x+y == n-1))
            visit(x+1, used|b, (left|b)<<1, (right|b)>>1, f)
            path.pop()
    visit(0, 0, 0, 0, 0)
    if n <= 7:
        independent = [0]*4
        for p in itertools.permutations(range(n)):
            if len({x-y for x,y in enumerate(p)}) == n and len({x+y for x,y in enumerate(p)}) == n:
                f = int(any(x == y for x,y in enumerate(p))) + 2*int(any(x+y == n-1 for x,y in enumerate(p)))
                independent[f] += 1
        assert independent == counts
    return {'total': sum(counts), 'one_on_each': counts[3], 'neither_main_only_anti_only_both': counts}, support

supports = {}
for n in (1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13):
    result['enumeration'][str(n)], supports[n] = enumerate_queens(n)
assert result['enumeration']['12']['total'] == 14200

directions = [v for v in itertools.product((-1,0,1), repeat=3) if next((a for a in v if a), 0) == 1]
assert len(directions) == 13

def modular_check(m, height):
    points = [(x,y,height(x,y)) for x in range(m) for y in range(m)]
    assert all(0 <= p[2] < m for p in points)
    for v in directions:
        pivot = v.index(1)
        j,k = [a for a in range(3) if a != pivot]
        seen = {}
        for p in points:
            t = p[pivot]
            key = ((p[j]-v[j]*t)%m, (p[k]-v[k]*t)%m)
            if key in seen:
                q = seen[key]
                step = (t-q[pivot])%m
                assert step and all((p[a]-q[a]-step*v[a])%m == 0 for a in range(3))
                return {'toroidal': False, 'points': len(points), 'attack': [q,p], 'direction': v, 'step': step}
            seen[key] = p
    return {'toroidal': True, 'points': len(points), 'directions_checked': len(directions)}

for m in (7,11,13,17,19,23):
    report = modular_check(m, lambda x,y: (2*x+4*y)%m)
    if m in (7,11):
        points = [(x,y,(2*x+4*y)%m) for x in range(m) for y in range(m)]
        def modular_attack(p,q):
            d = [(a-b)%m for a,b in zip(p,q)]
            return len({min(t,m-t) for t in d if t}) == 1
        assert report['toroidal'] == (not any(modular_attack(p,q) for p,q in itertools.combinations(points,2)))
    result['modular'][str(m)] = report

def product_height(x,y):
    X,a = divmod(x,11)
    Y,b = divmod(y,11)
    return (2*a+4*b)%11 + 11*((2*X+4*Y)%11)

result['modular']['11_by_11_base11_digits'] = modular_check(121, product_height)
save()

class Budget(Exception):
    pass

def check_time(deadline):
    if time.monotonic() >= deadline:
        raise Budget()

def make_model(n, branch):
    points = list(itertools.product(range(n), repeat=3))
    support = supports[n]
    owner = {}
    options = []
    for p in points:
        if p in owner:
            continue
        q = tuple(n-1-a for a in p)
        orbit = tuple(sorted({p,q})) if branch == 'central' else (p,)
        if branch == 'central' and len(orbit) == 2 and attack(*orbit):
            continue
        if branch == 'lex' and n%2 == 0 and p[:2] == (0,0) and p[2] >= n//2:
            continue
        if any(not support[a*n+b] for r in orbit for a,b in itertools.combinations(r,2)):
            continue
        for r in orbit:
            owner[r] = len(options)
        options.append(orbit)
    size = len(options)
    conflict = [0]*size
    required = []
    for v in directions:
        pivot = v.index(1)
        j,k = [a for a in range(3) if a != pivot]
        lines = {}
        for p in points:
            t = p[pivot]
            key = (p[j]-t*v[j], p[k]-t*v[k])
            lines.setdefault(key, []).append(p)
        dimension = sum(a != 0 for a in v)
        for line in lines.values():
            ids = [owner[p] for p in line if p in owner]
            assert len(ids) == len(set(ids))
            mask = sum(1 << i for i in ids)
            for i in ids:
                conflict[i] |= mask ^ (1 << i)
            if dimension <= 2 and len(line) == n:
                required.append(mask)
    # Every coordinate slice must extend each of its pairs to an enumerated permutation.
    for axis in range(3):
        j,k = [a for a in range(3) if a != axis]
        for t in range(n):
            layer = [(p[j]*n+p[k],i) for p,i in owner.items() if p[axis] == t]
            for a,i in layer:
                allowed = support[a]
                for b,h in layer:
                    if not (allowed >> b) & 1:
                        assert i != h
                        conflict[i] |= 1 << h
    required = list(dict.fromkeys(required))
    covers = [0]*size
    for r,mask in enumerate(required):
        for i in bits(mask):
            covers[i] |= 1 << r
    return options, required, conflict, covers

def write_cnf(stem, required, conflict, units):
    high = [m & ~((1 << (i+1))-1) for i,m in enumerate(conflict)]
    base = []
    count = len(required)
    for m in high:
        base.append(count)
        count += m.bit_count()
    with open(stem+'.cnf','w') as f:
        f.write(f'p cnf {len(high)} {count+len(units)}\n')
        for m in required:
            f.write(' '.join(str(i+1) for i in bits(m))+' 0\n')
        for i,m in enumerate(high):
            f.writelines(f'-{i+1} -{j+1} 0\n' for j in bits(m))
        for i in units:
            f.write(f'{i+1} 0\n')
    return high, base, count+len(units)

def check_lrat(cnf, proof, deadline):
    # Independent textual checker for the positive-hint RUP fragment emitted below.
    clauses = [None]
    with open(cnf) as f:
        header = f.readline().split()
        for line in f:
            c = list(map(int,line.split()))
            assert c.pop() == 0
            clauses.append(c)
    assert len(clauses)-1 == int(header[3])
    last = None
    with open(proof) as f:
        for line in f:
            check_time(deadline)
            s = list(map(int,line.split()))
            index = s.index(0,1)
            c, hints = s[1:index], s[index+1:-1]
            assert s[0] == len(clauses) and s[-1] == 0 and hints
            known = {-a for a in c}
            for j,h in enumerate(hints):
                assert 0 < h < len(clauses)
                reason = clauses[h]
                assert all(a not in known for a in reason)
                free = [a for a in reason if -a not in known]
                if j+1 == len(hints):
                    assert not free
                else:
                    assert len(free) == 1
                    known.add(free[0])
            clauses.append(c)
            last = c
    assert last == []

def portable_search(stem, required, conflict, covers, high, base, count, preferred, deadline):
    # Each internal node branches on every available option of one unsatisfied clause.
    full = (1 << len(conflict))-1
    path = []
    learned = 0
    nodes = 0
    answer = None
    def dfs(available, pending, out):
        nonlocal answer, learned, nodes
        nodes += 1
        if nodes % 64 == 1:
            check_time(deadline)
        if not pending:
            answer = tuple(path)
            return 0
        best = len(conflict)+1
        for r in bits(pending):
            choices = required[r] & available
            k = choices.bit_count()
            if k < best:
                best, line, domain = k,r,choices
                if k == 0:
                    break
        children = {}
        for part in (domain & preferred, domain & ~preferred):
            for i in bits(part):
                path.append(i)
                child = dfs(available & ~((1 << i)|conflict[i]), pending & ~covers[i], out)
                path.pop()
                if answer is not None:
                    return 0
                children[i] = child
        hints = []
        for i in bits(required[line]):
            if i in children:
                hints.append(children[i])
            else:
                j = next(j for j in path if (conflict[i] >> j) & 1)
                a,b = sorted((i,j))
                hints.append(base[a] + (high[a] & ((1 << b)-1)).bit_count() + 1)
        hints.append(line+1)
        learned += 1
        if learned > int(params.get('proof_node_cap', 65000)):
            raise Budget()
        cid = count+learned
        out.write(' '.join(map(str,[cid,*[-(i+1) for i in path],0,*hints,0]))+'\n')
        return cid
    try:
        with open(stem+'.lrat','w') as out:
            dfs(full, (1 << len(required))-1, out)
        return ('FEASIBLE' if answer is not None else 'INFEASIBLE'), answer, nodes
    except Budget:
        return 'UNKNOWN', None, nodes

def binary(name):
    local = Path(name)
    return str(local.resolve()) if local.is_file() and os.access(local,os.X_OK) else shutil.which(name)

native = binary('cadical') or binary('kissat')
drat_checker = binary('drat-trim')

def decision(n, branch, seconds, use_native=True):
    deadline = min(end, time.monotonic()+seconds)
    stem = f'q{n}_{branch}'
    out = {'n': n, 'branch': branch, 'status': 'UNKNOWN', 'cnf': stem+'.cnf'}
    opts, required, conflict, covers = make_model(n, branch)
    calibration = n in (11,13)
    preferred_ids = [i for i,(p,*_) in enumerate(opts) if calibration and p[2] == (2*p[0]+4*p[1])%n]
    if calibration:
        verify_square(n,[opts[i][0] for i in preferred_ids])
    # Positive units are used only in the two SAT calibrations. A SAT witness still
    # solves the unrestricted cube. No conclusion of unrestricted UNSAT is allowed there.
    high, base, count = write_cnf(stem, required, conflict, preferred_ids)
    out.update(variables=len(opts), clauses=count, calibration_units=len(preferred_ids))
    def accept(ids):
        pts = [p for i in ids for p in opts[i]]
        h = verify_square(n,pts)
        if branch == 'central':
            assert set(pts) == {tuple(n-1-a for a in p) for p in pts}
        if branch == 'lex':
            assert h[0][0] < n//2
        out.update(status='FEASIBLE', square_zero_based=h)
    if native and use_native:
        left = deadline-time.monotonic()
        if left > 0.3:
            out['native_solver'] = Path(native).name
            try:
                proc = subprocess.run([native,'--no-binary',stem+'.cnf',stem+'.drat'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=max(0.1,left*0.72))
                out['native_exit'] = proc.returncode
                out['native_status_lines'] = [s for s in proc.stdout.splitlines() if s.startswith('s ')]
                if proc.returncode == 10:
                    ids = [int(v)-1 for s in proc.stdout.splitlines() if s.startswith('v ') for v in s.split()[1:] if int(v)>0]
                    accept(ids)
                    return out
                if proc.returncode == 20:
                    assert not calibration, 'A directly verified calibration witness contradicts native UNSAT'
                    out['native_proof'] = stem+'.drat'
                    if drat_checker:
                        cp = subprocess.run([drat_checker,stem+'.cnf',stem+'.drat'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=max(0.1,deadline-time.monotonic()-0.1))
                        verified = any(s.strip() == 's VERIFIED' for s in cp.stdout.splitlines())
                        out['drat_verified'] = cp.returncode == 0 and verified
                        if out['drat_verified']:
                            out.update(status='INFEASIBLE', checked_proof=stem+'.drat')
                            return out
                if proc.returncode not in (10,20):
                    out['native_diagnostic'] = proc.stdout[-500:]
            except subprocess.TimeoutExpired:
                out['native_timeout'] = True
    if deadline-time.monotonic() < 0.1:
        return out
    cutoff = deadline-min(3.5,0.20*(deadline-time.monotonic()))
    preferred = sum(1 << i for i in preferred_ids)
    status, answer, nodes = portable_search(stem,required,conflict,covers,high,base,count,preferred,cutoff)
    out.update(portable_status=status, portable_nodes=nodes)
    if status == 'FEASIBLE':
        accept(answer)
    elif status == 'INFEASIBLE':
        assert not calibration
        out['portable_proof'] = stem+'.lrat'
        try:
            check_lrat(stem+'.cnf',stem+'.lrat',deadline)
            out.update(status='INFEASIBLE',checked_proof=stem+'.lrat')
        except Budget:
            out['proof_check_timeout'] = True
    if status != 'INFEASIBLE':
        Path(stem+'.lrat').unlink(missing_ok=True)
    return out

for n,branch,budget in [(1,'sanity',2),(2,'sanity',2),(11,'calibration',4),(13,'calibration',5),(7,'calibration',2),(8,'calibration',3),(9,'calibration',4),(10,'calibration',5),(12,'central',22),(12,'lex',110)]:
    key = f'{n}_{branch}'
    if time.monotonic()+0.3 >= end:
        result['runs'][key] = {'status': 'UNKNOWN', 'reason': 'global time budget'}
        continue
    record = decision(n,branch,budget,use_native=(branch != 'sanity'))
    if branch == 'sanity':
        assert record['status'] == ('FEASIBLE' if n == 1 else 'INFEASIBLE')
    result['runs'][key] = record
    save()
full = result['runs']['12_lex']['status']
central = result['runs']['12_central']['status']
assert not (central == 'FEASIBLE' and full == 'INFEASIBLE')
result['status_12'] = 'FEASIBLE' if 'FEASIBLE' in (full,central) else full
result['summary'] = 'Ordinary order-12 cube: '+result['status_12']+'. INFEASIBLE requires a checked full-branch proof. Coordinates and heights are zero-based.'
result['author_support'] = 'proved_here' if result['status_12'] != 'UNKNOWN' else 'speculative'
result['justification'] = 'A feasible square passes direct pairwise integer attack tests. An accepted impossibility has a checked DRAT or LRAT certificate for the accompanying CNF. UNKNOWN leaves this finite case undecided.'
result['elapsed_seconds'] = time.monotonic()-start
save()