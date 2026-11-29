# MathResearchLab experiment 0217c9d8-08bd-4640-9f69-a2813662c079
# Minimum distance from each linear base, with a projective cone search
# sha256(code) = bf0503570f06362c7152dc0665fbe345c2ce13745c90db2ce4108dceb916ed75
# parameters: {"p_max": 67, "seconds": 102, "per_distance_seconds": 2}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from math import gcd, isqrt, lcm, ceil
from ortools.sat.python import cp_model

params = json.load(open(os.environ['MRL_PARAMS']))
begin = time.monotonic()
end = begin + min(106, params.get('seconds', 102))
M = range(-3, 4)

def isprime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))

def valid(h, p):
    return all(len({(z+m*y) % p for y, z in enumerate(h)}) == p for m in M)

def order_table(p):
    orders = {}
    for a in range(1, p):
        k, z = 1, a
        while z != 1:
            z, k = z*a % p, k+1
        orders[a] = k
    return orders

def seed(p, beta, orders):
    C = [pow((beta+m) % p, -1, p) for m in M]
    best = None
    for a in range(1, p):
        ratios = [(1+a*c) % p for c in C]
        if 0 in ratios:
            continue
        size = lcm(*(orders[r] for r in ratios))
        if best is None or size < best[0]:
            best = size, a
    size, a = best
    b = -pow(a, -1, p) % p
    T = {b*(1-r) % p for r in orders if size % orders[r] == 0}
    h = [(beta*y + (1+a*y if y in T else 0)) % p for y in range(p)]
    assert valid(h, p) and h[0] == 1 and len(T) == size
    return size, h

def block(p, beta, h, orders):
    e = [(z-beta*y) % p for y, z in enumerate(h)]
    support = {y for y in range(p) if e[y]}
    # Singleton cosets would make every support a block. Allow any center outside the support.
    first = None
    for q in range(2, p):
        if not isprime(q) or (p-1) % q or len(support) % q:
            continue
        u = next(a for a in orders if orders[a] == q)
        for b in range(p):
            if b in support:
                continue
            if all((b+u*(y-b)) % p in support for y in support):
                equiv = all(e[(b+u*(y-b)) % p] == u*e[y] % p for y in support)
                witness = {'center':b, 'generator':u, 'order':q, 'equivariant_error':equiv}
                if equiv:
                    return witness
                if first is None:
                    first = witness
    return first

def solve(model, seconds):
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = max(0.001, seconds)
    solver.parameters.num_search_workers = 1
    solver.parameters.random_seed = 1
    status = solver.solve(model)
    name = solver.status_name(status)
    if name == 'MODEL_INVALID':
        raise AssertionError(solver.response_stats())
    return solver, name

def distance_model(p, beta, lower, upper, hint, block_only=False):
    model = cp_model.CpModel()
    x = [[model.new_bool_var(f'x{y}_{z}') for z in range(p)] for y in range(p)]
    for row in x:
        model.add_exactly_one(row)
    for m in M:
        for label in range(p):
            model.add_exactly_one([x[y][(label-m*y) % p] for y in range(p)])
    unchanged = [x[y][beta*y % p] for y in range(p)]
    distance = p-sum(unchanged)
    model.add(distance >= lower)
    model.add(distance <= upper)
    if block_only:
        # Translate the center to zero. Prime-order subgroups suffice to detect any nontrivial subgroup.
        model.add(unchanged[0] == 1)
        flags = []
        for q in range(2, p):
            if not isprime(q) or (p-1) % q or upper % q:
                continue
            u = next(a for a in order_cache[p] if order_cache[p][a] == q)
            flag = model.new_bool_var(f'order{q}')
            flags.append(flag)
            for y in range(1, p):
                model.add(unchanged[y] == unchanged[u*y % p]).only_enforce_if(flag)
        model.add_bool_or(flags)
    else:
        model.add(x[0][1] == 1)
        for m in M:
            model.add(unchanged[pow((beta+m) % p, -1, p)] == 0)
        model.minimize(distance)
        for y, row in enumerate(x):
            for z, var in enumerate(row):
                model.add_hint(var, int(z == hint[y]))
    return model, x

def extract(solver, x):
    return [next(z for z, var in enumerate(row) if solver.value(var)) for row in x]

def cones(p, deadline, affine_sanity=False):
    reps = [(1,s) for s in range(p)] + [(0,1)]
    model = cp_model.CpModel()
    h = [model.new_int_var(0, p-1, f'h{i}') for i in range(p+1)]
    for dx, dy in [(1,0),(1,1),(1,p-1),(0,1)]:
        for w in (-1,0,1):
            model.add(h[reps.index((dx,dy))] != w % p)
            labels = []
            for i, (rx, ry) in enumerate(reps):
                det = (dx*ry-dy*rx) % p
                if det == 0:
                    continue
                inv = pow(det, -1, p)
                shift = (-w*(rx if dx else ry)*inv) % p
                v = model.new_int_var(0, p-1, '')
                model.add_modulo_equality(v, inv*h[i]+shift, p)
                labels.append(v)
            model.add_all_different(labels)
    if affine_sanity:
        for v, (x,y) in zip(h, reps):
            model.add(v == (2*x+4*y) % p)
    else:
        mismatch = []
        for s in range(1, p):
            pred = model.new_int_var(0, p-1, '')
            model.add_modulo_equality(pred, h[0]+s*h[p], p)
            diff = model.new_bool_var('')
            model.add(pred != h[s]).only_enforce_if(diff)
            mismatch.append(diff)
        model.add_bool_or(mismatch)
    solver, status = solve(model, deadline-time.monotonic())
    out = {'p':p, 'solver_status':status}
    if status in ('OPTIMAL','FEASIBLE'):
        z = [solver.value(v) for v in h]
        assert affine_sanity or any(z[s] != (z[0]+s*z[p]) % p for s in range(1,p))
        def height(x,y):
            return (x*z[y*pow(x,-1,p) % p] if x else y*z[p]) % p
        # Independent verification on every parallel base line, including the origin line.
        for dx,dy in [(1,0),(1,1),(1,-1),(0,1)]:
            for w in (-1,0,1):
                seen = set()
                for x in range(p):
                    for y in range(p):
                        seen.add(((dx*y-dy*x) % p, (height(x,y)-w*(x if dx else y)) % p))
                assert len(seen) == p*p
        out['heights_in_order_1s_then_01'] = z
    return out

sanity = cones(11, time.monotonic()+3, True)
assert sanity['solver_status'] in ('FEASIBLE','OPTIMAL')
# Check both feasibility and the objective in the distance encoding on a fixed known trade.
_, known = seed(11, 4, order_table(11))
model, x = distance_model(11, 4, 8, 10, known)
for y in range(11):
    model.add(x[y][known[y]] == 1)
s, sanity_distance = solve(model, 2)
assert sanity_distance == 'OPTIMAL' and extract(s, x) == known and round(s.objective_value) == 10

primes = [p for p in range(17, min(67, params.get('p_max',67))+1) if isprime(p)]
order_cache = {p:order_table(p) for p in primes}
records = {}
work = []
# Round-robin by slope so safe primes receive solver time even under a short budget.
for beta in range(4, 35):
    for p in primes:
        if beta > p//2:
            continue
        upper, h = seed(p, beta, order_cache[p])
        lower = min(14, upper)
        records[p,beta] = {'p':p, 'beta':beta, 'lower':lower, 'upper':upper, 'h':h, 'distance_solver_status':None, 'block_solver_status':None}
        if lower < upper:
            work.append((p,beta))
cut = end-min(15, 0.18*(end-begin))
for i, key in enumerate(work):
    if time.monotonic() >= cut-0.08:
        break
    p, beta = key
    r = records[key]
    model, x = distance_model(p,beta,r['lower'],r['upper'],r['h'])
    cap = min(params.get('per_distance_seconds',2), max(0.002, (cut-time.monotonic())/(len(work)-i)))
    solver, status = solve(model, cap)
    r['distance_solver_status'] = status
    assert status != 'INFEASIBLE', 'The independently verified hint is feasible.'
    if status in ('FEASIBLE','OPTIMAL'):
        h = extract(solver,x)
        size = sum(z != beta*y % p for y,z in enumerate(h))
        assert valid(h,p) and r['lower'] <= size <= r['upper']
        if size < r['upper']:
            r.update(h=h, upper=size)
        if status == 'OPTIMAL':
            r['lower'] = size
    if status in ('FEASIBLE','OPTIMAL','UNKNOWN'):
        r['lower'] = max(r['lower'], ceil(solver.best_objective_bound-1e-7))
    assert r['lower'] <= r['upper']

out = []
for (p,beta), r in records.items():
    h = r['h']
    witness = block(p,beta,h,order_cache[p])
    exact = r['lower'] == r['upper']
    answer = 'unknown'
    if exact and witness is not None:
        answer = 'yes'
    elif exact and gcd(r['upper'],p-1) == 1:
        answer = 'no'
    elif exact and time.monotonic() < end-12:
        model, x = distance_model(p,beta,r['upper'],r['upper'],None,True)
        solver, status = solve(model, min(0.45, max(0.001,end-12-time.monotonic())))
        r['block_solver_status'] = status
        if status == 'INFEASIBLE':
            answer = 'no'
        elif status in ('FEASIBLE','OPTIMAL'):
            h = extract(solver,x)
            assert valid(h,p) and sum(z != beta*y % p for y,z in enumerate(h)) == r['upper']
            witness = block(p,beta,h,order_cache[p])
            assert witness is not None
            answer = 'yes'
    r.update(h=h, minimum_proved=exact, block_witness_for_upper=witness, some_minimizer_has_coset_support=answer)
    out.append(r)
    reflected = dict(r, beta=p-beta, h=[h[-y % p] for y in range(p)], obtained_by_reflection_from=beta)
    if witness is not None:
        reflected['block_witness_for_upper'] = dict(witness, center=(-witness['center']) % p)
    assert valid(reflected['h'],p)
    out.append(reflected)
cone_results = []
cone_primes = [p for p in range(11,60) if isprime(p)]
for i,p in enumerate(cone_primes):
    left = end-time.monotonic()
    if left < 0.12:
        cone_results.append({'p':p, 'solver_status':None})
        continue
    cone_results.append(cones(p, time.monotonic()+left/(len(cone_primes)-i)))
proved = sum(r['minimum_proved'] for r in out)
with open('result.json','w') as f:
    json.dump({'summary':f'Certified minima for {proved} of {len(out)} slopes. Remaining distances have certified lower and upper bounds. Cone feasibility denotes an explicit non-affine witness.', 'distances':sorted(out,key=lambda r:(r['p'],r['beta'])), 'cones':cone_results, 'sanity_statuses':{'fixed_affine_cone':sanity['solver_status'],'fixed_distance_10':sanity_distance}, 'status_note':'A null solver status means no solver call was made. UNKNOWN gives no infeasibility conclusion. Block support permits a change of center and requires subgroup order greater than one.'},f)
