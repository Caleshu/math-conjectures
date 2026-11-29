# MathResearchLab experiment 5ca0aee3-5523-4db3-99bf-7187d752bac1
# Proof-producing CDCL for the sixteen remaining roots
# sha256(code) = fcd4c9fbfc0f8e9e87d2b585cc66ad7092a55af03b962f467d403c07bda096a4
# parameters: {"seconds": 90, "proof_byte_limit": 10000000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import base64
import json
import os
import time
import zlib
from collections import defaultdict
from itertools import combinations

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
deadline = start + min(95.0, float(params.get('seconds', 90)))
roots = [(3,3),(3,12),(3,19),(4,4),(4,22),(5,5),(5,6),(5,23),(5,24),(8,8),(8,21),(9,9),(9,13),(9,16),(9,20),(12,12)]
p = 29
H = sorted({i*i % p for i in range(1,p)})
slots = [b for t in range(p) for b in ((1,t),(2,2*t%p))] + [(0,1),(0,2)]
dirs = [(a,b,k) for a,b in ((1,0),(0,1),(1,1),(1,-1)) for k in (0,1,-1)]

def chi(x):
    x %= p
    return 0 if x == 0 else (1 if x in H else -1)

def proj(x,y,z,u):
    a,b,k = u
    if a:
        return ((y-b*x)%p, (z-k*x)%p)
    return (x%p, (z-k*y)%p)

rep = {(x,y): min((h*x%p,h*y%p) for h in H) for x in range(p) for y in range(p)}
assert len(H) == 14 and chi(2) == -1 and len({rep[b] for b in slots}) == 60
cells = [None]
lookup = {}
slot_rows = [[] for b in slots]
quot = defaultdict(list)
for t,(x,y) in enumerate(slots):
    for z in range(p):
        images = [rep[proj(x,y,z,u)] for u in dirs]
        if (0,0) in images:
            continue
        v = len(cells)
        cells.append((x,y,z))
        lookup[t,z] = v
        slot_rows[t].append(v)
        for j,c in enumerate(images):
            quot[j,c].append(v)
N = len(cells)-1
groups = slot_rows + [quot[key] for key in sorted(quot)]
assert N == 1716 and len(groups) == 780
bits = [1 << i for i in range(N+1)]
all_vars = (1 << (N+1))-2

def mask(row):
    return sum(bits[v] for v in row)

gm = [mask(row) for row in groups]
# A virtual binary clause is (-i,-j), i<j, with ID -(i*(N+1)+j).
adj = [0]*(N+1)
for row,m in zip(groups,gm):
    for v in row:
        adj[v] |= m ^ bits[v]
base = [()] + [tuple(row) for row in groups]
root_ids = {(lookup[0,r],lookup[1,2*s%p]) for r,s in roots}
live0 = all_vars
for j in (0,1):
    allowed = {pair[j] for pair in root_ids}
    for v in slot_rows[j]:
        if v not in allowed:
            base.append((-v,))
            live0 ^= bits[v]
for i in slot_rows[0]:
    for j in slot_rows[1]:
        if (i,j) not in root_ids:
            adj[i] |= bits[j]
            adj[j] |= bits[i]

def binary(i,j):
    if i > j:
        i,j = j,i
    return -(i*(N+1)+j)

def getrow(db,ref):
    if ref > 0:
        assert ref < len(db)
        return db[ref]
    i,j = divmod(-ref,N+1)
    assert 1 <= i < j <= N and adj[i] & bits[j]
    return (-i,-j)

# Each admissible plane gets a square blocker. Each unordered pair with
# identical character signatures gets its product blocker, without sampling.
planes = defaultdict(list)
for a in range(p):
    for b in range(p):
        sig = tuple(chi(a*x+b*y-k) for x,y,k in dirs)
        if 0 not in sig:
            planes[sig].append((a,b))

def heights(A):
    return [(A[0]*x+A[1]*y)%p for x,y in slots]

block_masks = {}
interpolants = []
pair_count = 0
for sig in sorted(planes):
    family = planes[sig]
    for A,B in [(A,A) for A in family] + list(combinations(family,2)):
        ha,hb = heights(A),heights(B)
        # The two zero heights agree at an intersection. All others give
        # literals of the nonvanishing clause for this quadratic.
        zeros = {lookup[t,z] for t in range(60) for z in (ha[t],hb[t])}
        ref = len(base)
        row = tuple(v for v in range(1,N+1) if v not in zeros)
        base.append(row)
        block_masks[ref] = all_vars ^ mask(zeros)
        if A == B:
            assignments = [ha]
        else:
            pair_count += 1
            assignments = [[u if chi(u-v) == side else v for u,v in zip(ha,hb)] for side in (-1,1)]
        for h in assignments:
            ids = [lookup[t,z] for t,z in enumerate(h)]
            if tuple(ids[:2]) in root_ids:
                interpolants.append((ref,ids))

def direct(h, periods=False):
    S = {(0,0,0)} | {(e*x%p,e*y%p,e*z%p) for (x,y),z in zip(slots,h) for e in H}
    sizes = [len({(x,y) for x,y,z in S})] + [len({proj(x,y,z,u) for x,y,z in S}) for u in dirs]
    basis = {}
    chosen = []
    original = []
    for t,((x,y),z) in enumerate(zip(slots,h)):
        row = [a%p for a in (x*x,x*y,y*y,x*z,y*z,z*z)]
        raw = row[:]
        for j in sorted(basis):
            c = row[j]
            row = [(a-c*b)%p for a,b in zip(row,basis[j])]
        if any(row):
            j = next(i for i,v in enumerate(row) if v)
            inv = pow(row[j],-1,p)
            basis[j] = [a*inv%p for a in row]
            chosen.append(t)
            original.append(raw)
    out = {'size':len(S),'quotient_sizes_vertical_then_dirs':sizes,'rank':len(chosen),'minor_slots_zero_based':chosen}
    if len(chosen) == 6:
        mat = [row[:] for row in original]
        det = 1
        for j in range(6):
            i = next(i for i in range(j,6) if mat[i][j])
            if i != j:
                mat[i],mat[j] = mat[j],mat[i]
                det = -det
            det = det*mat[j][j]%p
            for i in range(j+1,6):
                c = mat[i][j]*pow(mat[j][j],-1,p)%p
                mat[i] = [(a-c*b)%p for a,b in zip(mat[i],mat[j])]
        assert det%p
        out.update(minor_rows=original,det_mod_29=det%p)
    if periods:
        # A period must take the occupied origin to another occupied cell.
        out['nonzero_periods'] = [list(v) for v in sorted(S-{(0,0,0)}) if all(((x+v[0])%p,(y+v[1])%p,(z+v[2])%p) in S for x,y,z in S)]
    return out

sanity_h = heights((4,2))
sanity_ids = {lookup[t,z] for t,z in enumerate(sanity_h)}
sanity = direct(sanity_h)
assert sanity['size'] == p*p and sanity['quotient_sizes_vertical_then_dirs'] == [p*p]*13 and sanity['rank'] == 3
assert all(len(sanity_ids.intersection(row)) == 1 for row in groups)
assert (lookup[0,4],lookup[1,8]) in root_ids and any(not (mask(sanity_ids)&m) for m in block_masks.values())

# Positive seed assumptions, slot/quotient ALOs, virtual binary AMOs,
# root units, and one original blocker suffice for each interpolant RUP.
def closure(live,used,block):
    while True:
        before = used
        if not live & block:
            return live,used,True
        for m in gm:
            left = m & live
            if not left:
                return live,used,True
            if left & (left-1) == 0 and not used & left:
                used |= left
                live &= ~adj[left.bit_length()-1]
                if used & ~live:
                    return live,used,True
        if before == used:
            return live,used,not (live & block)

def interp_seeds(ref,ids,shorten):
    if not shorten:
        return ids
    live,used = live0,0
    seeds = []
    while True:
        live,used,done = closure(live,used,block_masks[ref])
        if done:
            return seeds
        v = max((v for v in ids if not used & bits[v]),key=lambda v:(adj[v]&live).bit_count())
        assert bits[v] & live
        seeds.append(v)
        used |= bits[v]
        live &= ~adj[v]

class Checker:
    def __init__(self):
        self.db = list(base)

    def step(self,record):
        tag = record[0]
        if tag == 'I':
            _,ref,seeds = record
            assert ref in block_masks and all(1 <= v <= N for v in seeds)
            used = mask(set(seeds))
            live = live0
            for v in seeds:
                live &= ~adj[v]
            assert used & ~live or closure(live,used,block_masks[ref])[2]
            row = {-v for v in seeds}
        else:
            assert tag == 'R' and len(record)%2 == 0
            row = set(getrow(self.db,record[1]))
            for i in range(2,len(record),2):
                pivot,ref = record[i:i+2]
                reason = getrow(self.db,ref)
                assert -pivot in row and pivot in reason
                row.remove(-pivot)
                row.update(x for x in reason if x != pivot)
        assert all(-x not in row for x in row)
        clause = tuple(sorted(row))
        self.db.append(clause)
        return clause

# The search keeps the AMO implications in bitsets and uses two watched
# literals for other clauses. Learned clauses use first-UIP resolution.
class Solver:
    def __init__(self):
        self.db = [None]
        self.w = [[] for _ in range(2*N+1)]
        self.val = [0]*(N+1)
        self.why = [0]*(N+1)
        self.lev = [0]*(N+1)
        self.activity = [0.0]*(N+1)
        self.inc = 1.0
        self.trail = []
        self.level = self.head = self.neg = self.pos = 0
        self.initial_conflict = 0
        for row in base[1:]:
            self.add(row)

    def add(self,row):
        ref = len(self.db)
        self.db.append(list(row))
        if len(row) >= 2:
            self.w[row[0]].append(ref)
            self.w[row[1]].append(ref)
        elif not row or not self.put(row[0],ref):
            self.initial_conflict = ref
        return ref

    def put(self,l,why):
        v = abs(l)
        s = 1 if l > 0 else -1
        if self.val[v]:
            return self.val[v] == s
        self.val[v],self.why[v],self.lev[v] = s,why,self.level
        self.trail.append(l)
        if l > 0:
            self.pos |= bits[v]
        else:
            self.neg |= bits[v]
        return True

    def propagate(self):
        if self.initial_conflict:
            return self.initial_conflict
        while self.head < len(self.trail):
            l = self.trail[self.head]
            self.head += 1
            if l > 0:
                bad = adj[l] & ~self.neg
                hit = bad & self.pos
                if hit:
                    return binary(l,(hit & -hit).bit_length()-1)
                while bad:
                    b = bad & -bad
                    bad ^= b
                    v = b.bit_length()-1
                    self.put(-v,binary(l,v))
            watch = self.w[-l]
            i = 0
            while i < len(watch):
                ref = watch[i]
                row = self.db[ref]
                if row[0] == -l:
                    row[0],row[1] = row[1],row[0]
                other = row[0]
                if self.val[abs(other)]*other > 0:
                    i += 1
                    continue
                for j in range(2,len(row)):
                    x = row[j]
                    if self.val[abs(x)]*x >= 0:
                        row[1],row[j] = x,-l
                        watch[i] = watch[-1]
                        watch.pop()
                        self.w[x].append(ref)
                        break
                else:
                    if not self.put(other,ref):
                        return ref
                    i += 1
        return 0

    def analyze(self,ref):
        record = ['R',ref]
        row = set(getrow(self.db,ref))
        i = len(self.trail)-1
        while True:
            current = [x for x in row if self.lev[abs(x)] == self.level]
            if not row or (self.level and len(current) == 1):
                break
            assert current
            while -self.trail[i] not in row or self.lev[abs(self.trail[i])] != self.level:
                i -= 1
                assert i >= 0
            l = self.trail[i]
            i -= 1
            why = self.why[abs(l)]
            assert why
            record.extend((l,why))
            row.remove(-l)
            row.update(x for x in getrow(self.db,why) if x != l)
        for x in row:
            self.activity[abs(x)] += self.inc
        self.inc *= 1.025
        if self.inc > 1e90:
            self.activity = [a*1e-90 for a in self.activity]
            self.inc *= 1e-90
        ordered = sorted(row,key=lambda x:(-self.lev[abs(x)],x))
        return ordered,record

    def back(self,level):
        while self.trail and self.lev[abs(self.trail[-1])] > level:
            l = self.trail.pop()
            v = abs(l)
            self.val[v] = self.why[v] = self.lev[v] = 0
            if l > 0:
                self.pos ^= bits[v]
            else:
                self.neg ^= bits[v]
        self.head = min(self.head,len(self.trail))
        self.level = level

    def branch(self):
        live = all_vars ^ self.neg
        best = 0
        size = N+1
        for m in gm:
            if m & self.pos:
                continue
            left = m & live
            n = left.bit_count()
            assert n >= 2
            if n < size:
                size,best = n,left
                if n == 2:
                    break
        if not best:
            return 0
        choice = 0
        score = (-1.0,-1)
        while best:
            b = best & -best
            best ^= b
            v = b.bit_length()-1
            s = (self.activity[v],(adj[v]&live).bit_count())
            if s > score:
                choice,score = v,s
        return choice

checker = Checker()
meta = {'roots':roots,'variables':N,'exact_one_groups':len(groups),'plane_blockers':sum(map(len,planes.values())),'two_plane_blockers':pair_count,'applicable_interpolants':len(interpolants),'sanity_plane':sanity}
if 'proof_zlib_b64' in params:
    data = zlib.decompress(base64.b64decode(params['proof_zlib_b64']))
    steps = 0
    for line in data.splitlines():
        checker.step(json.loads(line))
        steps += 1
    closed = len(checker.db[-1]) == 0
    result = dict(meta,status='INFEASIBLE' if closed else 'UNKNOWN',checked_records=steps,summary='The supplied proof replays to the empty clause.' if closed else 'The supplied proof prefix replays and ends before the empty clause.')
else:
    solver = Solver()
    tape = bytearray()
    conflicts = decisions = cuts = 0
    cap = min(16000000,int(params.get('proof_byte_limit',10000000)))
    def log(record):
        line = json.dumps(record,separators=(',',':')).encode()
        clause = checker.step(json.loads(line))
        tape.extend(line+b'\n')
        return clause
    for ref,ids in interpolants:
        seeds = interp_seeds(ref,ids,time.monotonic()-start < 6)
        clause = log(['I',ref,seeds])
        solver.add(clause)
        cuts += 1
    status = 'UNKNOWN'
    findings = {}
    while time.monotonic() < deadline and len(tape) < cap:
        ref = solver.propagate()
        if ref:
            conflicts += 1
            row,record = solver.analyze(ref)
            checked = log(record)
            assert set(checked) == set(row) and len(solver.db) == len(checker.db)-1
            if not row:
                status = 'INFEASIBLE'
                break
            target = solver.lev[abs(row[1])] if len(row) >= 2 else 0
            solver.back(target)
            why = solver.add(row)
            assert solver.put(row[0],why)
            continue
        v = solver.branch()
        if v:
            decisions += 1
            solver.level += 1
            assert solver.put(v,0)
            continue
        selected = [next(v for v in row if solver.val[v] == 1) for row in slot_rows]
        assert tuple(selected[:2]) in root_ids
        assert all(any(solver.val[abs(l)]*l > 0 for l in row) for row in base[1:])
        h = [cells[v][2] for v in selected]
        cert = direct(h,True)
        assert cert['size'] == p*p and cert['quotient_sizes_vertical_then_dirs'] == [p*p]*13
        assert cert['rank'] == 6 and cert['nonzero_periods'] == []
        findings = {'root':[h[0],h[1]*15%p],'heights':h,'direct_certificate':cert}
        status = 'FEASIBLE'
        break
    summaries = {'FEASIBLE':'A decoded model passed direct coverage, determinant, and translation checks.','INFEASIBLE':'The checker derived the empty clause for the disjunction of all sixteen roots.','UNKNOWN':'The run stopped at its resource limit with a checked proof prefix. The disjunction is unresolved.'}
    result = dict(meta,**findings,status=status,summary=summaries[status],decisions=decisions,conflicts=conflicts,interpolant_exclusions_checked=cuts,empty_clause_checked=(status=='INFEASIBLE'),elapsed_seconds=time.monotonic()-start)
    if status != 'FEASIBLE':
        result['proof_zlib_b64'] = base64.b64encode(zlib.compress(tape,3)).decode()
        result['replay_instruction'] = 'Pass proof_zlib_b64 as a parameter to this same program. Each JSON line appends one clause. I checks an interpolant RUP exclusion. R starts with a conflict clause ID and gives signed pivot and reason-ID pairs in resolution order.'
with open('result.json','w') as out:
    json.dump(result,out,separators=(',',':'))
