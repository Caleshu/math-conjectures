# MathResearchLab experiment 66019fb2-0d26-4b1f-a38d-2cbc44293a5d
# Fiber-sum certificates, plane lifts, and a complete exact-cover model
# sha256(code) = fc91d9fcab6ed8d560f3c071589ca166a6c23ebdbdc1b9940f029a306880b1e5
# parameters: {"seconds": 100, "restricted_phase_end": 48, "other_count": 2, "node_limit": 25000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, itertools
params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
end = start + min(102.0,float(params.get('seconds',100)))
import numpy as np
from ortools.sat.python import cp_model
prod = itertools.product
V = [v for v in prod((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]
def dot(v,x): return v[0]*x[0]+v[1]*x[1]+v[2]*x[2]
def canon(x):
    a = next(a%7 for a in x if a%7)
    return tuple(b*pow(a,-1,7)%7 for b in x)
F = list(prod(range(7),repeat=3))
zero = (0,0,0)
blocked = {canon(v) for v in V}
plane_normals = {canon(p) for p in F if p!=zero} - blocked
assert len(plane_normals)==44 and len(V)==13
classes = []
while plane_normals:
    p = min(plane_normals)
    orbit = sorted({canon(tuple(s[i]*p[g[i]] for i in range(3))) for g in itertools.permutations(range(3)) for s in prod((-1,1),repeat=3)})
    assert set(orbit)<=plane_normals
    plane_normals.difference_update(orbit)
    classes.append((p,orbit))
def linear(T):
    A = np.zeros((91,3*49),dtype=np.int16)
    b = np.zeros(91,dtype=np.int16)
    counts = [0]*91
    for j,v in enumerate(V):
        for i,t in enumerate(T):
            s = dot(v,t)
            row = 7*j+s%7
            counts[row] += 1
            A[row,3*i:3*i+3] = v
            b[row] -= s//7
    assert set(counts)=={7}
    M = np.column_stack((A,b,np.eye(91,dtype=np.int16)))%7
    rank = 0
    for c in range(A.shape[1]):
        choices = np.flatnonzero(M[rank:,c])
        if not choices.size: continue
        pivot = rank+int(choices[0])
        M[[rank,pivot]] = M[[pivot,rank]]
        M[rank] = M[rank]*pow(int(M[rank,c]),-1,7)%7
        factors = M[:,c].copy()
        factors[rank] = 0
        M[:] = (M-factors[:,None]*M[rank])%7
        rank += 1
        if rank==91: break
    for row in M[rank:]:
        if row[147]:
            w = row[148:].astype(np.int64)
            assert np.all(w@A%7==0) and w@b%7!=0
            return {'rank':rank,'status':'INFEASIBLE','left_null_witness':w.tolist(),'w_dot_rhs_mod7':int(w@b%7)}
    return {'rank':rank,'status':'FEASIBLE','nullity':147-rank}
class Cut(Exception): pass
def anchor_ok(x):
    if x[0]!=1: return True
    candidates = []
    for i,a in enumerate(x):
        if a%7==0: continue
        inv = pow(a,-1,49)
        vals = [(x[j]*inv)%49 for j in range(3) if j!=i]
        candidates.append(tuple(sorted(min(k,49-k) for k in vals)))
    return x[1:]==min(candidates)
def lifts(T):
    for t in T:
        for h in F: yield tuple(a+7*b for a,b in zip(t,h))
def make_model(n,source,maxrows,residues,symmetry,deadline):
    # Row variable i+1 names cells[i]. Projection columns omit value 0 since the origin is fixed.
    nr = len(V)*(n-1)
    res = {p:nr+i for i,p in enumerate(residues)}
    buf = [bytearray((maxrows+7)//8) for _ in range(nr+len(res))]
    cells = []
    def columns(x):
        ids = [j*(n-1)+dot(v,x)%n-1 for j,v in enumerate(V)]
        if res: ids.append(res[tuple(a%7 for a in x)])
        return ids
    for j,x in enumerate(source):
        if j%512==0 and time.monotonic()>=deadline: raise Cut
        if res and not any(a%7 for a in x): continue
        if symmetry and not anchor_ok(x): continue
        if any(dot(v,x)%n==0 for v in V): continue
        i = len(cells)
        cells.append(x)
        byte,shift = divmod(i,8)
        bit = 1<<shift
        for c in columns(x): buf[c][byte] |= bit
    groups = [int.from_bytes(u,'little') for u in buf]
    return cells,groups,nr,columns

def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()
        mask ^= bit

def base_cnf(model,primary):
    # Deterministic generator of the base CNF for an independent DRAT checker.
    cells,groups,_,_ = model
    aux = len(cells)
    for col,g in enumerate(groups):
        vs = list(members(g))
        if col in primary: yield vs
        prev = 0
        for j,var in enumerate(vs):
            if prev: yield [-var,-prev]
            if j+1<len(vs):
                aux += 1
                yield [-var,aux]
                if prev: yield [-prev,aux]
                prev = aux

def search(n,model,primary,deadline,node_limit):
    cells,groups,_,columns = model
    nodes = 0
    proof, path = [], []
    def visit(live,todo):
        nonlocal nodes
        nodes += 1
        if nodes>node_limit or time.monotonic()>=deadline: raise Cut
        if not todo: return list(path)
        best = len(cells)+1
        options = 0
        for c in todo:
            m = live & groups[c]
            k = m.bit_count()
            if k<best:
                best,options = k,m
                if k==0: break
        for var in members(options):
            used = set(columns(cells[var-1]))
            remaining = live
            for c in used: remaining &= ~groups[c]
            path.append(var)
            ans = visit(remaining,tuple(c for c in todo if c not in used))
            path.pop()
            if ans is not None: return ans
        proof.append([-v for v in path])
        return None
    try: ans = visit((1<<len(cells))-1,tuple(sorted(primary)))
    except Cut: return {'status':'UNKNOWN','nodes':nodes,'row_count':len(cells)}
    if ans is None:
        assert proof[-1]==[]
        return {'status':'INFEASIBLE','nodes':nodes,'row_count':len(cells),'drat_additions':proof}
    S = [zero]+[cells[v-1] for v in ans]
    proj = [[dot(v,x)%n for x in S] for v in V]
    assert len(set(S))==n and all(sorted(c)==list(range(n)) for c in proj)
    return {'status':'FEASIBLE','nodes':nodes,'cells':S,'projections':proj}

def board(T,deadline):
    if time.monotonic()>=deadline: return {'status':'UNKNOWN','stage':'not started'}
    if T is None:
        source,cap,res = prod(range(49),repeat=3),49**3,F[1:]
    else:
        assert zero in T and len(set(T))==49
        source,cap,res = lifts(T),49*343,[p for p in T if p!=zero]
    try: model = make_model(49,source,cap,res,T is None,deadline)
    except Cut: return {'status':'UNKNOWN','stage':'model construction'}
    primary = set(range(model[2] if T is None else len(model[1])))
    return search(49,model,primary,deadline,int(params.get('node_limit',25000)))
# Validate the actual matrix builder, exact search, and projection decoder at a known feasible size.
line = [(i,2*i%11,4*i%11) for i in range(11)]
for source,expected in [(line,'FEASIBLE'),(line[:-1],'INFEASIBLE')]:
    model = make_model(11,source,11,[],False,end)
    primary = set(range(model[2]))
    check = search(11,model,primary,end,200)
    assert check['status']==expected
    if expected=='INFEASIBLE':
        assert [] in list(base_cnf(model,primary)) and check['drat_additions']==[[]]

def get_other(count,deadline):
    if count<=0: return [],[]
    m = cp_model.CpModel()
    b = [m.NewBoolVar('t'+str(i)) for i in range(343)]
    m.Add(b[0]==1)
    for v in V:
        for a in range(7): m.Add(sum(b[i] for i,x in enumerate(F) if dot(v,x)%7==a)==7)
    for _,orbit in classes:
        for p in orbit: m.Add(sum(b[i] for i,x in enumerate(F) if dot(p,x)%7==0)<=48)
    supports,statuses = [],[]
    for _ in range(count):
        available = deadline-time.monotonic()
        if available<=0: break
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = min(available,3.0)
        solver.parameters.num_search_workers = 1
        status = solver.Solve(m)
        statuses.append(solver.StatusName(status))
        if status not in (cp_model.FEASIBLE,cp_model.OPTIMAL): break
        ids = [i for i,v in enumerate(b) if solver.Value(v)]
        assert len(ids)==49
        supports.append([F[i] for i in ids])
        m.Add(sum(b[i] for i in ids)<=48)
    return supports,statuses

records,waiting = [],[]
for p,orbit in classes:
    T = [t for t in F if dot(p,t)%7==0]
    record = {'normal':p,'orbit_normals':orbit,'offsets_represented':list(range(7)),'linear':linear(T)}
    records.append(record)
    if record['linear']['status']=='FEASIBLE': waiting.append((T,record))
others,cp_status = get_other(int(params.get('other_count',2)),min(end,start+12))
other_records = []
for T in others:
    record = {'T':T,'linear':linear(T)}
    other_records.append(record)
    if record['linear']['status']=='FEASIBLE': waiting.append((T,record))
phase_end = min(end,start+float(params.get('restricted_phase_end',48)))
witness = None
for j,(T,record) in enumerate(waiting):
    now = time.monotonic()
    deadline = now+max(0,phase_end-now)/(len(waiting)-j)
    record['lift'] = board(T,deadline)
    if record['lift']['status']=='FEASIBLE':
        witness = record['lift']
        break
full = witness if witness is not None else board(None,end)
out = {'summary':'Full status concerns existence on the board. Plane and additional-support statuses concern only their specified supports. Linear FEASIBLE means the fiber equations are consistent.', 'full':full,'normals':V,'plane_classes':records,'represented_plane_count':sum(7*len(g) for _,g in classes),'nonplane_support_generation_statuses':cp_status,'additional_supports':other_records,'sanity':{'n11_line':'FEASIBLE','n11_line_with_one_point_removed':'INFEASIBLE'},'certificate_format':'Each drat_additions entry is a clause, with its terminating DIMACS zero omitted. Use make_model and base_cnf with the source, ordering and primary columns in board. A plane uses the sorted residue points orthogonal to the representative normal. A left_null_witness uses rows in normals order, then residue 0 through 6.','elapsed_seconds':time.monotonic()-start}
with open('result.json','w') as f: json.dump(out,f)
