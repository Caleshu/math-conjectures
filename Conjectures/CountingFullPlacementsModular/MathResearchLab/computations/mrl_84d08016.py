# MathResearchLab experiment 84d08016-0318-4c53-8aca-7b0df19ebfa7
# Exact ray-multiplicity test, with a separate test for deviations from a plane
# sha256(code) = 11223beb76893b2cc67e4933d0943f0f6f2ea0cda33d9a4b71473989915edef3
# parameters: {"seconds": 101, "ip_seconds": 1.0, "row_cap": 20000, "cases": [[23, "nine", 35], [23, "coordinates", 13], [23, "diagonals", 14], [29, "nine", 10], [31, "nine", 9], [37, "nine", 9], [41, "nine", 10]]}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import permutations, product
from ortools.sat.python import cp_model

params = json.load(open(os.environ['MRL_PARAMS']))
clock = time.monotonic
end = clock() + min(103, params.get('seconds', 100))


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


class Board:
    def __init__(self, p):
        self.p = p
        self.pts = [(1,a,b) for a in range(p) for b in range(p)] + [(0,1,b) for b in range(p)] + [(0,0,1)]
        self.ids = {x:i for i,x in enumerate(self.pts)}
        self.inv = [0] + [pow(i,-1,p) for i in range(1,p)]
        self.all = (1 << len(self.pts)) - 1
        normals = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
        self.sections = [self.idx(x) for x in normals]
        self.V = sorted({self.idx(v) for v in product((-1,0,1), repeat=3) if any(v)})
        self.vm = sum(1 << v for v in self.V)
        self.lines = []
        for normal in self.pts:
            j = next(i for i in range(3) if normal[i])
            a,b = [i for i in range(3) if i != j]
            mask = 0
            for x,y in [(1,t) for t in range(p)] + [(0,1)]:
                q = [0,0,0]
                q[a],q[b] = x,y
                q[j] = (-normal[a]*x-normal[b]*y) % p
                mask |= 1 << self.idx(q)
            assert mask.bit_count() == p+1
            self.lines.append(mask)
        self.free = [i for i,L in enumerate(self.lines) if not L & self.vm]
        self.pencil = [i for i,L in enumerate(self.lines) if L & self.vm]
        self.badlines = []
        self.compat = []
        for x in range(len(self.pts)):
            if x in self.V:
                self.badlines.append(())
                self.compat.append(0)
                continue
            incident = tuple(sorted({self.join(x,v) for v in self.V}))
            self.badlines.append(incident)
            forbidden = self.vm
            for k in incident:
                forbidden |= self.lines[k]
            self.compat.append(self.all ^ forbidden)
        assert len(self.V) == 13
        assert all((self.lines[k] & self.vm).bit_count() == 4 for k in self.sections)
        assert self.free and (p != 23 or len(self.free) == 288)
        M = self.lines[self.free[0]]
        assert all((M & self.lines[k]).bit_count() == 1 for k in self.pencil)

    def idx(self, q):
        a,b,c = [t % self.p for t in q]
        t = self.inv[a or b or c]
        return self.ids[(a*t % self.p,b*t % self.p,c*t % self.p)]

    def join(self, i, j):
        a,b,c = self.pts[i]
        x,y,z = self.pts[j]
        return self.idx((b*z-c*y,c*x-a*z,a*y-b*x))


def solve_weights(B, F, G, outside, deadline):
    h = (B.p-1)//2
    model = cp_model.CpModel()
    variables = {x:model.NewIntVar(0,h,'m'+str(x)) for x in bits(G)}
    for k in B.pencil:
        L = B.lines[k]
        if L & F:
            assert (L & F).bit_count() == 1 and not (L & G)
        else:
            model.Add(sum(variables[x] for x in bits(G & L)) == h)
    if outside is not None:
        model.Add(sum(variables[x] for x in bits(outside)) >= 1)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.max_time_in_seconds = max(0.001,min(params.get('ip_seconds',1.0),deadline-clock()))
    status = solver.StatusName(solver.Solve(model))
    witness = None
    if status in ('OPTIMAL','FEASIBLE'):
        m = {x:h for x in bits(F)}
        m.update({x:solver.Value(var) for x,var in variables.items() if solver.Value(var)})
        for k in B.pencil:
            assert sum(m.get(x,0) for x in bits(B.lines[k])) == h
        assert outside is None or any(x in m for x in bits(outside))
        witness = sorted(m.items())
    else:
        assert status in ('INFEASIBLE','UNKNOWN'), status
    return status,witness


class Stop(Exception):
    pass


def investigate(B, section_ids, deadline, first_only):
    T = [B.sections[i] for i in section_ids]
    n = len(T)
    domains = [B.lines[k] & ~B.vm for k in T]
    total_domain = 0
    for D in domains:
        assert not D & total_domain
        total_domain |= D
    transforms = []
    for perm in permutations(range(3)):
        for signs in product((1,-1),repeat=2):
            s = (1,) + signs
            def move(i):
                q = B.pts[i]
                return B.idx([s[j]*q[perm[j]] for j in range(3)])
            new_sections = [move(k) for k in T]
            if set(new_sections) == set(T):
                transforms.append(([new_sections.index(k) for k in T],{x:move(x) for x in bits(total_domain)}))
    prefix_actions = [[(order[:k],mp) for order,mp in transforms if all(i < k for i in order[:k])] for k in range(n+1)]
    rows = []
    hist = {}
    counts = {'collinear':0,'noncollinear':0}
    undecided = 0
    passing = None
    reason = 'exhausted'
    nodes = 0

    def visit(q, F, G):
        nonlocal nodes, undecided, passing
        nodes += 1
        if clock() >= deadline:
            raise Stop('time budget')
        k = len(q)
        equal = 0
        for order,mp in prefix_actions[k]:
            image = tuple(mp[q[j]] for j in order)
            if image < q:
                return
            equal += image == q
        if k < n:
            for x in bits(domains[k] & G):
                visit(q+(x,),F | (1 << x),G & B.compat[x])
            return
        orbit = len(transforms)//equal
        assert equal * orbit == len(transforms)
        mid = B.join(q[0],q[1])
        M = B.lines[mid]
        col = not (F & ~M)
        counts['collinear' if col else 'noncollinear'] += orbit
        if first_only and col:
            return
        off = (G & ~M) if col else None
        row = {'F':q,'orbit':orbit,'G':G.bit_count(),'M':mid if col else None,'G_outside_M':off.bit_count() if col else None}
        want_ip = False
        if col:
            assert mid in B.free
            row['base_feasibility'] = 'plane witness'
            possible = [w for w in bits(M & ~F) if all(B.lines[j] & off for j in B.badlines[w])]
            row['possible_deficits'] = possible
            if possible:
                want_ip = True
            else:
                row['decision'] = 'closed by deficit test'
        else:
            empty = next((j for j in B.pencil if not B.lines[j] & (F|G)),None)
            if empty is None:
                want_ip = True
            else:
                row.update(decision='infeasible by empty line',empty_line=empty)
        if want_ip:
            status,witness = solve_weights(B,F,G,off,deadline)
            row['solver_status'] = status
            if status == 'INFEASIBLE':
                row['decision'] = 'closed by off-plane IP' if col else 'infeasible by IP'
            elif status == 'UNKNOWN':
                row['decision'] = 'open IP'
                undecided += orbit
            else:
                row['decision'] = 'passing off-plane IP' if col else 'passing noncollinear IP'
                row['positive_weights'] = witness
                if not col and passing is None:
                    passing = row
        label = row['decision']
        hist[label] = hist.get(label,0)+orbit
        if not first_only:
            rows.append(row)
            if len(rows) >= params.get('row_cap',20000):
                raise Stop('record cap')
        if first_only and passing is not None:
            raise Stop('verified feasible noncollinear tuple')

    try:
        visit((),0,B.all ^ B.vm)
    except Stop as exc:
        reason = str(exc)
    if reason == 'exhausted':
        assert counts['collinear'] == len(B.free)
    tested_absence = reason == 'exhausted' and undecided == 0 and passing is None
    return {'p':B.p,'sections':section_ids,'stop':reason,'nodes':nodes,'counts_visited_orbit_weighted':counts,'decisions_orbit_weighted':hist,'plane_control':len(B.free),'orbit_records':rows,'first_noncollinear_witness':passing,'noncollinear_IP_existence':'YES' if passing else ('NO' if tested_absence else 'OPEN')}


names = {'nine':list(range(9)),'coordinates':[0,1,2],'diagonals':list(range(3,9))}
boards = {}
results = []
for p,name,seconds in params['cases']:
    deadline = min(end,clock()+seconds)
    if clock() >= deadline:
        results.append({'p':p,'sections':names[name],'stop':'not started','noncollinear_IP_existence':'OPEN'})
        continue
    if p not in boards:
        boards[p] = Board(p)
    results.append(investigate(boards[p],names[name],deadline,p != 23))
ordered = sorted((r['p'],r['noncollinear_IP_existence']) for r in results if r['p'] in (29,31,37,41) and r['sections'] == names['nine'])
yes = [p for p,s in ordered if s == 'YES']
smallest = min(yes) if yes else None
certified = smallest is not None and all((p,'NO') in ordered for p in (29,31,37,41) if p < smallest)
output = {'summary':'Exact projective compatibility and integer line-sum tests. Counts from interrupted traversals cover only visited orbits. A passing IP gives ray weights.', 'point_and_normal_ids':'Zero-based order (1,a,b) with a then b increasing, followed by (0,1,b), then (0,0,1). Orbit records expand by all signed coordinate permutations preserving the indicated section set. G_outside_M is null when there is no common M.', 'section_order':['x','y','z','x+y','x-y','x+z','x-z','y+z','y-z'],'cases':results,'smallest_observed_p_in_requested_larger_range':smallest,'proved_smallest_in_that_range':certified}
with open('result.json','w') as out:
    json.dump(output,out,separators=(',',':'))