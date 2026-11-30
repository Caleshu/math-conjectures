# MathResearchLab experiment 94c286da-b9b9-4945-806d-cf5d8df79d97
# Independent unrestricted prefix counts and checked fixed-root SAT certificates
# sha256(code) = 96b5b668978a74745c7713069e00996cda37c3db8099e00188680490f5f4d846
# parameters: {"seconds": 106, "raw_seconds": 20, "raw_start": 0, "raw_take": 9440, "root_start": 0, "root_take": 1180, "solver_seconds_per_root": 6}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, shutil, subprocess, time
from itertools import combinations, product
from functools import lru_cache
params = json.load(open(os.environ['MRL_PARAMS']))
n = 12
clock = time.monotonic
end = clock()+min(107,float(params.get('seconds',107)))
out = {'summary':'Independent raw prefix counts and per-root certification. Only checked UNSAT records exclude a root.', 'certificates':[]}
def save():
    with open('result.json','w') as f: json.dump(out,f)
class Timeout(Exception): pass
def guard(t):
    if clock() >= t: raise Timeout

def enumerate_rows(n, prev=None):
    full = (1<<n)-1
    masks = [full]*n
    if prev is not None:
        for y in range(n):
            for z in prev[max(0,y-1):min(n,y+2)]:
                b = 1<<z
                masks[y] &= ~(b | b<<1 | b>>1)
    p = [0]*n
    def rec(y,used,pos,neg,diag,anti):
        if y < 0:
            if diag and anti: yield tuple(p)
            return
        free = masks[y] & ~(used | pos | neg)
        while free:
            b = free & -free
            free ^= b
            z = b.bit_length()-1
            p[y] = z
            yield from rec(y-1,used|b,(pos|b)>>1,(neg|b)<<1,diag or y==z,anti or y+z==n-1)
    yield from rec(n-1,0,0,0,False,False)

def representative(p):
    pts = tuple(enumerate(p))
    variants = []
    for swap,fy,fz in product(range(2),repeat=3):
        q = [0]*n
        for a,b in pts:
            y,z = (b,a) if swap else (a,b)
            q[n-1-y if fy else y] = n-1-z if fz else z
        variants.append(tuple(q))
    return min(variants)

def verify(points,n):
    return len(points)==len(set(points))==n*n and all(all(0<=a<n for a in u) for u in points) and all(len({abs(a-b) for a,b in zip(u,v)}-{0})>=2 for u,v in combinations(points,2))

def fits(p,q,s):
    for y,z in enumerate(p):
        for j in (y,y-s,y+s):
            if 0<=j<n and abs(z-q[j]) in (0,s): return False
    return True

save()
rows = sorted(enumerate_rows(n))
reps = [p for p in rows if representative(p)==p]
assert len(rows)==9440 and len(reps)==1180
out['raw_rows'],out['canonical_roots'] = len(rows),len(reps)
@lru_cache(maxsize=1024)
def successors(p): return tuple(enumerate_rows(n,p))
start = params.get('raw_start',0)
stop = min(len(rows),start+params.get('raw_take',len(rows)))
raw = [0]*n
raw_limit = min(end,clock()+params.get('raw_seconds',20))
next_raw = start
for i in range(start,stop):
    if clock()>=raw_limit: break
    local = [0]*n
    def dfs(path):
        k = len(path)
        local[k-1] += 1
        guard(raw_limit)
        if k==n: return
        for q in successors(path[-1]):
            if all(fits(path[-s],q,s) for s in range(2,k+1)): dfs(path+(q,))
    try: dfs((rows[i],))
    except Timeout: break
    raw = [a+b for a,b in zip(raw,local)]
    next_raw = i+1
out.update(raw_A=raw,raw_completed_half_open=[start,next_raw],raw_complete=start==0 and next_raw==len(rows))
successors.cache_clear()
save()

def var(x,y,z): return 1+(x*n+y)*n+z
clauses = []
for d in product((-1,0,1),repeat=3):
    if next((a for a in d if a),0)!=1: continue
    support = sum(a!=0 for a in d)
    for u in product(range(n),repeat=3):
        if all(0<=a-b<n for a,b in zip(u,d)): continue
        line = []
        v = u
        while all(0<=a<n for a in v):
            line.append(var(*v))
            v = tuple(a+b for a,b in zip(v,d))
        if support==1 or (support==2 and len(line)==n): clauses.append(tuple(line))
        clauses.extend((-a,-b) for a,b in combinations(line,2))
base_count = len(clauses)
# Sanity check the same line construction against a directly checked affine
# placement on an embedded 11-cube. AMOs apply throughout the embedding.
small = [(x,y,(2*x+4*y)%11) for x in range(11) for y in range(11)]
assert verify(small,11)
occ = {var(*v) for v in small}
assert all(not(-c[0] in occ and -c[1] in occ) for c in clauses if c[0]<0)
assert sum(c[0]>0 for c in clauses)==3*n*n+6*n
vmax = n**3
selectors = []
for a in range(1,n**3//2+1):
    b = n**3+1-a
    vmax += 1
    clauses.extend([(-vmax,a,b),(-vmax,-a,-b)])
    selectors.append(vmax)
clauses.append(tuple(selectors))
base = ''.join(' '.join(map(str,c))+' 0\n' for c in clauses)

def rup_check(formula,proof,t):
    db = dict(enumerate(formula,1))
    largest = len(db)
    with open(proof,'rt',encoding='ascii') as f:
        for line in f:
            guard(t)
            w = line.split()
            if not w or w[0]=='c': continue
            if len(w)<3: return 'malformed'
            if w[1]=='d':
                if w[-1]!='0': return 'malformed deletion'
                for a in w[2:-1]: db.pop(int(a),None)
                continue
            idx = int(w[0]); a = list(map(int,w[1:]))
            if idx<=largest or a[-1]!=0: return 'malformed addition'
            cut = a.index(0)
            c,hints = tuple(a[:cut]),a[cut+1:-1]
            if cut==len(a)-1 or any(j<=0 for j in hints): return 'unsupported hints'
            true = {-l for l in c}
            conflict = any(-l in true for l in true)
            for j in hints:
                if conflict: break
                reason = db.get(j)
                if reason is None or any(l in true for l in reason): return 'invalid hint'
                left = {l for l in reason if -l not in true}
                if not left: conflict = True
                elif len(left)==1: true.update(left)
                else: return 'nonunit hint'
            if not conflict: return 'no contradiction'
            if not c: return 'VERIFIED'
            db[idx] = c
            largest = idx
    return 'missing empty clause'

solver = shutil.which('cadical')
checker = shutil.which('lrat-check')
out.update(solver=solver,checker=checker or 'internal positive-hint LRAT',base_geometric_clauses=base_count)
first = params.get('root_start',0)
last = min(len(reps),first+params.get('root_take',len(reps)))
out['requested_root_range'] = [first,last]
# Unique local directory prevents stale proofs or collisions across shards.
import tempfile
with tempfile.TemporaryDirectory(dir='.') as tmp:
    cnf,proof = [os.path.join(tmp,s) for s in ('root.cnf','root.lrat')]
    with open(proof,'w') as f: f.write('3 0 1 2 0\n')
    assert rup_check([(1,),(-1,)],proof,end)=='VERIFIED'
    with open(proof,'w') as f: f.write('3 0 1 1 0\n')
    assert rup_check([(1,),(-1,)],proof,end)!='VERIFIED'
    if not solver: out['solver_availability'] = 'CaDiCaL unavailable; no SAT subcase attempted'
    for i in range(first,last) if solver else ():
        if end-clock()<1: break
        t0 = clock()
        p = reps[i]
        units = [(var(0,y,z),) for y,z in enumerate(p)]
        with open(cnf,'w') as f:
            f.write(f'p cnf {vmax} {len(clauses)+n}\n'); f.write(base)
            for (a,) in units: f.write(f'{a} 0\n')
        if os.path.exists(proof): os.remove(proof)
        r = {'id':i,'row':p,'checked':False}
        out['certificates'].append(r)
        try:
            res = subprocess.run([solver,'--plain','--lrat','--no-binary',cnf,proof],capture_output=True,text=True,timeout=max(.05,min(params.get('solver_seconds_per_root',8),end-clock())))
            lines = res.stdout.splitlines()
            status = [l[2:].strip() for l in lines if l.startswith('s ')]
            r.update(returncode=res.returncode,solver_status=status[-1] if status else None)
            if res.returncode==10 and r['solver_status']=='SATISFIABLE':
                lits = {int(k) for l in lines if l.startswith('v ') for k in l[2:].split()}
                pts = [v for v in product(range(n),repeat=3) if var(*v) in lits]
                S = set(pts)
                assert verify(pts,n) and all((0,y,z) in S for y,z in enumerate(p))
                assert any(tuple(n-1-a for a in v) not in S for v in pts)
                r.update(checked=True,witness=pts)
            elif res.returncode==20 and r['solver_status']=='UNSATISFIABLE' and os.path.isfile(proof):
                if checker:
                    chk = subprocess.run([checker,cnf,proof],capture_output=True,text=True,timeout=max(.05,end-clock()))
                    verdict = any(l.strip() in ('s VERIFIED','VERIFIED','c VERIFIED') for l in (chk.stdout+'\n'+chk.stderr).splitlines())
                    r.update(checker_returncode=chk.returncode,checked=verdict and chk.returncode==0,checker_tail=(chk.stdout+'\n'+chk.stderr)[-400:])
                if not r['checked']:
                    outcome = rup_check(clauses+units,proof,end)
                    r.update(internal_checker_status=outcome,checked=outcome=='VERIFIED')
            else: r['diagnostic'] = (res.stderr+'\n'+res.stdout)[-500:]
        except (Timeout,subprocess.TimeoutExpired): r['interruption']='time limit'
        except (OSError,ValueError,UnicodeError) as e: r['diagnostic']=str(e)
        r['seconds'] = clock()-t0
        save()
        if r.get('witness') or (r.get('solver_status') is None and 'diagnostic' in r): break
verified = [r['id'] for r in out['certificates'] if r['checked'] and r.get('solver_status')=='UNSATISFIABLE']
out['checked_unsat_roots'] = verified
out['decision'] = 'SATISFIABLE' if any(r.get('witness') for r in out['certificates']) else ('UNSATISFIABLE' if len(verified)==len(reps) else 'UNDECIDED')
save()
