# MathResearchLab experiment 37b0d7b3-f78f-491b-8dc1-df0c03356cda
# Cell SAT with independently checkable negative certificates
# sha256(code) = 8024ac8daf5f70132a7dc635b8992065c6138a42cfeed10c9bb4146540826610
# parameters: {"total_seconds": 100, "proof_byte_cap": 8000000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64
import gzip
import hashlib
import itertools
import json
import os
import time

params = json.load(open(os.environ['MRL_PARAMS']))
end = time.monotonic() + min(104,params.get('total_seconds',100))

class Limit(Exception):
    pass

class Formula:
    def __init__(self,n):
        self.n = n
        self.vars = n**3
        self.coordinates = []
        self.lines = []
        self.attacks = [0]*self.vars
        self.covered = [0]*self.vars
        self.binary_count = 0
        self.diagonal_lines = 0
        cells = list(itertools.product(range(n),repeat=3))
        directions = [v for v in itertools.product((-1,0,1),repeat=3) if next((a for a in v if a),0)==1]
        assert len(directions)==13
        for dx,dy,dz in directions:
            axis = abs(dx)+abs(dy)+abs(dz)==1
            for x,y,z in cells:
                if 0<=x-dx<n and 0<=y-dy<n and 0<=z-dz<n:
                    continue
                line = []
                a,b,c = x,y,z
                while 0<=a<n and 0<=b<n and 0<=c<n:
                    line.append((a*n+b)*n+c)
                    a,b,c = a+dx,b+dy,c+dz
                if not axis and len(line)<2:
                    continue
                self.lines.append((axis,line))
                mask = sum(1<<i for i in line)
                self.binary_count += len(line)*(len(line)-1)//2
                if axis:
                    label = 1<<len(self.coordinates)
                    self.coordinates.append(mask)
                    for i in line:
                        self.covered[i] |= label
                else:
                    self.diagonal_lines += 1
                for i in line:
                    self.attacks[i] |= mask ^ (1<<i)
        assert len(self.coordinates)==3*n*n and all(v.bit_count()==3 for v in self.covered)

    def dimacs(self):
        # Stream these bytes to reconstruct exactly the CNF used for the proof.
        yield f'p cnf {self.vars} {len(self.coordinates)+self.binary_count}\n'.encode()
        for axis,line in self.lines:
            if axis:
                yield (' '.join(str(i+1) for i in line)+' 0\n').encode()
            for i,j in itertools.combinations(line,2):
                yield f'-{i+1} -{j+1} 0\n'.encode()

def witness_ok(n, cells):
    points = [(i//(n*n),(i//n)%n,i%n) for i in cells]
    if len(set(points))!=n*n or any(not 0<=a<n for p in points for a in p):
        return False
    for p,q in itertools.combinations(points,2):
        steps = {abs(a-b) for a,b in zip(p,q) if a!=b}
        if len(steps)<=1:
            return False
    return True

def solve(f,deadline,proof_cap):
    # DPLL on the cell CNF. Available cells have no binary conflict with the
    # positive trail. Each pending coordinate line is an unsatisfied ALO clause.
    # Return a model on success. For a failed branch with decisions D, emit
    # the clause OR(-q for q in D). It is RUP: with all D true, singleton
    # choices propagate again. At a leaf an ALO is empty. At an internal node
    # the previously emitted child clauses forbid all choices on its split line.
    proof = bytearray()
    nodes = 0
    def emit(decisions):
        line = (' '.join(str(-1-i) for i in decisions)+' 0\n').lstrip().encode()
        if len(proof)+len(line)>proof_cap:
            raise Limit('proof byte limit')
        proof.extend(line)
    def visit(available,pending,selected,decisions):
        nonlocal nodes
        nodes += 1
        if nodes%32==1 and time.monotonic()>=deadline:
            raise Limit('time limit')
        while pending:
            scan = pending
            size = f.n+1
            while scan:
                bit = scan & -scan
                scan ^= bit
                domain = available & f.coordinates[bit.bit_length()-1]
                k = domain.bit_count()
                if k<size:
                    size,choices = k,domain
                    if k<=1:
                        break
            if not size:
                emit(decisions)
                return None
            if size>1:
                break
            i = choices.bit_length()-1
            selected |= choices
            available &= ~(choices | f.attacks[i])
            pending &= ~f.covered[i]
        if not pending:
            return [i for i in range(f.vars) if selected & (1<<i)]
        while choices:
            bit = choices & -choices
            choices ^= bit
            i = bit.bit_length()-1
            model = visit(available & ~(bit|f.attacks[i]),pending & ~f.covered[i],selected|bit,decisions+(i,))
            if model is not None:
                return model
        emit(decisions)
        return None
    try:
        model = visit((1<<f.vars)-1,(1<<len(f.coordinates))-1,0,())
    except Limit as exc:
        return {'solver_status':'UNKNOWN','reason':str(exc),'nodes':nodes}
    if model is not None:
        assert witness_ok(f.n,model)
        return {'solver_status':'FEASIBLE','sat_status':'SAT','nodes':nodes,'true_dimacs_variables':[i+1 for i in model]}
    assert proof.splitlines()[-1]==b'0'
    compressed = gzip.compress(bytes(proof),compresslevel=3,mtime=0)
    return {'solver_status':'INFEASIBLE','sat_status':'UNSAT','nodes':nodes,'proof_format':'ASCII DRAT (RUP additions only), gzip then base64',
            'proof_bytes':len(proof),'proof_sha256':hashlib.sha256(proof).hexdigest(),
            'drat_gzip_base64':base64.b64encode(compressed).decode('ascii')}

def check_small(f):
    # Compare the binary clauses to literal coordinate differences for every pair.
    n = f.n
    cells = list(itertools.product(range(n),repeat=3))
    for i,p in enumerate(cells):
        for j,q in enumerate(cells):
            attack = i!=j and len({abs(a-b) for a,b in zip(p,q) if a!=b})==1
            assert bool(f.attacks[i] & (1<<j))==attack

def check_small_proof(f,encoded):
    # Generic RUP replay, independent of the solver's geometric propagation.
    cnf = [tuple(map(int,line.split()[:-1])) for line in list(f.dimacs())[1:]]
    additions = gzip.decompress(base64.b64decode(encoded)).splitlines()
    for line in additions:
        clause = tuple(map(int,line.split()[:-1]))
        trail = {-lit for lit in clause}
        conflict = False
        while not conflict:
            before = len(trail)
            for old in cnf:
                if any(lit in trail for lit in old):
                    continue
                free = [lit for lit in old if -lit not in trail]
                if not free:
                    conflict = True
                    break
                if len(free)==1:
                    trail.add(free[0])
            assert conflict or len(trail)>before
        cnf.append(clause)
    assert cnf[-1]==()

one,two = Formula(1),Formula(2)
check_small(Formula(4))
assert solve(one,end,10000)['solver_status']=='FEASIBLE'
r2 = solve(two,end,100000)
assert r2['solver_status']=='INFEASIBLE'
check_small_proof(two,r2['drat_gzip_base64'])
# A positive multilayer control tests the same CNF clause emitter at side 11.
f11 = Formula(11)
known = {(11*x+y)*11+(2*x+4*y)%11 for x in range(11) for y in range(11)}
assert witness_ok(11,known)
for axis,line in f11.lines:
    hits = sum(i in known for i in line)
    assert hits<=1 and (not axis or hits==1)

out = {'solver':'cell-CNF DPLL with RUP proof logging','sanity':'side 1 SAT, side 2 UNSAT with independent RUP replay, side 4 attack pairs checked, side 11 witness checked',
       'variable_numbering':'1+(x*n+y)*n+z for zero-based x,y,z','instances':{}}
orders = [7,12,14,15,16]
for index,n in enumerate(orders):
    start = time.monotonic()
    # Reserve time for every remaining order, even if the previous order is hard.
    share = max(0,(end-start)/(len(orders)-index))
    deadline = min(end,start+share)
    f = Formula(n)
    h = hashlib.sha256()
    for line in f.dimacs():
        h.update(line)
    row = solve(f,deadline,params.get('proof_byte_cap',8000000))
    row.update({'variables':f.vars,'coordinate_alo':len(f.coordinates),'pairwise_amo_clauses':f.binary_count,
                'nontrivial_diagonal_lines':f.diagonal_lines,'dimacs_sha256':h.hexdigest(),'elapsed_seconds':round(time.monotonic()-start,3)})
    out['instances'][n] = row
out['summary'] = ', '.join(f"n={n} {row.get('sat_status','UNKNOWN')}" for n,row in out['instances'].items())
with open('result.json','w') as stream:
    json.dump(out,stream)
