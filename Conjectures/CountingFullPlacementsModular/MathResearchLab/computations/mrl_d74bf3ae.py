# MathResearchLab experiment d74bf3ae-5426-496b-b09e-31b1183bb52e
# Check all directions on lifted boards and enumerate the two three-dimensional bases
# sha256(code) = d2003783ef825ad884514c2e880b2ec6006fb75434370ffe0eb32ef2d6068bb8
# parameters: {"seed": 310143, "samples": 1000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, random
from functools import lru_cache
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
rng = np.random.default_rng(int(params['seed']))
requested = int(params['samples'])

@lru_cache(None)
def affine(p):
    x, y = np.indices((p, p), dtype=np.int16)
    tables = []
    for u in range(p):
        for v in range(p):
            if all((u*i+v*j-c) % p for i,j in ((1,0),(0,1),(1,1),(1,-1)) for c in (-1,0,1)):
                for c in range(p):
                    tables.append((u*x+v*y+c) % p)
    return np.array(tables, dtype=np.int16).reshape(-1, p*p)

@lru_cache(None)
def affine_keys(p):
    return {tuple(row.tolist()) for row in affine(p)}

@lru_cache(None)
def geometry(n):
    x, y = np.indices((n, n), dtype=np.int32).reshape(2, -1)
    # Each pair is (line in the input plane, parameter along that line).
    return [(y*n, x), (x*n, y), (((y-x)%n)*n, x), (((y+x)%n)*n, x)]

def valid(board, n):
    # One value at every input is exactly the vertical-line test.
    f = np.asarray(board).reshape(-1)
    if f.size != n*n or np.any(f < 0) or np.any(f >= n):
        return False
    for line, t in geometry(n):
        for c in (0, 1, -1):
            residue = f if c == 0 else (f-c*t) % n
            label = line + residue
            if np.bincount(label, minlength=n*n).min() == 0:
                return False
    return True

def membership(board, m, h):
    # Axis order after the reshape is (high x, low x, high y, low y).
    blocks = board.reshape(h,m,h,m).transpose(1,3,0,2)
    low = blocks[:,:,0,0] % m
    descends = bool(np.all(blocks % m == low[:,:,None,None]))
    if not descends or tuple(low.ravel().tolist()) not in affine_keys(m):
        return descends, False
    fibers = ((blocks-low[:,:,None,None])//m).reshape(m*m,h*h)
    return True, all(tuple(row.tolist()) in affine_keys(h) for row in fibers)

sizes = {str(p): len(affine(p)) for p in (11,13)}
assert sizes == {'11':264, '13':624}
for p in (11,13):
    assert valid(affine(p)[0], p) and not valid(np.zeros((p,p), dtype=np.int16), p)

def sample_case(m, h, cutoff):
    n = m*h
    x, y = np.indices((n,n), dtype=np.int32)
    lo = (x%m)*m + y%m
    hi = (x//m)*h + y//m
    base, fiber = affine(m), affine(h)
    passed = rejected = inspected = opposite_descent = opposite_affine = crt_ok = 0
    for i in range(requested):
        if time.monotonic() >= cutoff:
            break
        g = base[rng.integers(len(base))]
        choices = rng.integers(len(fiber), size=m*m)
        board = g[lo] + m*fiber[choices[lo], hi]
        assert valid(board, n)
        passed += 1
        if i < 8:
            assert membership(board, m, h) == (True, True)
            a = int(rng.integers(m*m))
            while True:
                replacement = rng.integers(h, size=h*h, dtype=np.int16)
                if not valid(replacement, h):
                    break
            corrupted = board.copy()
            selected = lo == a
            corrupted[selected] = g[a] + m*replacement[hi[selected]]
            assert not valid(corrupted, n)
            rejected += 1
            if m != h:
                descends, member = membership(board, h, m)
                inspected += 1
                opposite_descent += int(descends)
                opposite_affine += int(member)
                other = fiber[rng.integers(len(fiber))][(x%h)*h+y%h]
                crt = g[lo] + m*(((other-g[lo])*pow(m,-1,h)) % h)
                assert valid(crt, n)
                assert membership(crt,m,h)[1] and membership(crt,h,m)[1]
                crt_ok += 1
    return {'factor_order':[m,h], 'requested':requested, 'boards_passing_all_13_directions':passed, 'completed':passed == requested, 'invalid_replacements_rejected':rejected, 'opposite_order_inspected':inspected, 'opposite_order_descends':opposite_descent, 'opposite_affine_class_members':opposite_affine, 'crt_controls_passing_both':crt_ok}

orders = [(11,11),(13,11),(11,13)]
samples = []
for i, (m,h) in enumerate(orders):
    now = time.monotonic()
    samples.append(sample_case(m,h,now+max(0.0,start+70-now)/(3-i)))

class Deadline(Exception):
    pass

def exact_base(p, cutoff):
    # Rows are indexed by y. Within a row the position is x and the value is z.
    rows = []
    mask = (1 << p)-1
    def generate(prefix, used, up, down):
        if len(prefix) == p:
            rows.append(tuple(prefix))
            return
        free = mask & ~(used|up|down)
        while free:
            bit = free & -free
            free ^= bit
            a, b = up|bit, down|bit
            prefix.append(bit.bit_length()-1)
            generate(prefix, used|bit, ((a<<1)&mask)|(a>>(p-1)), (b>>1)|((b&1)<<(p-1)))
            prefix.pop()
    generate([],0,0,0)
    total_rows = len(rows)
    universe = (1 << total_rows)-1
    at = [[0]*p for _ in range(p)]
    for idx, row in enumerate(rows):
        bit = 1 << idx
        for x,z in enumerate(row):
            at[x][z] |= bit
    # For a row separation t != 0, two queens attack exactly if their x and z
    # differences both belong to {0,t,-t}. Store forbidden destination rows.
    bad = {}
    for t in range(1,p):
        table = []
        for x in range(p):
            entry = []
            for z in range(p):
                blocked = 0
                for dx in (0,t,-t):
                    for dz in (0,t,-t):
                        blocked |= at[(x+dx)%p][(z+dz)%p]
                entry.append(blocked)
            table.append(entry)
        bad[t] = table
    @lru_cache(maxsize=32768)
    def compatible(idx, t):
        forbidden = 0
        table = bad[t]
        for x,z in enumerate(rows[idx]):
            forbidden |= table[x][z]
        return universe ^ forbidden
    # Check the row masks against a direct pair test and a known valid board.
    audit = random.Random(400+p)
    for _ in range(128):
        i,j = audit.randrange(total_rows),audit.randrange(total_rows)
        t = audit.randrange(1,p)
        steps = {0,t,p-t}
        direct = all((rows[j][xx]-z)%p not in steps for x,z in enumerate(rows[i]) for xx in range(p) if (xx-x)%p in steps)
        assert bool(compatible(i,t) & (1<<j)) == direct
    ids = {row:i for i,row in enumerate(rows)}
    example = affine(p)[0].reshape(p,p)
    r = [ids[tuple(example[:,y].tolist())] for y in range(p)]
    assert all(compatible(r[a],b-a) & (1<<r[b]) for b in range(p) for a in range(b))
    leaves = visits = finished = 0
    def visit(domains):
        nonlocal leaves, visits
        visits += 1
        if visits % 256 == 0 and time.monotonic() >= cutoff:
            raise Deadline
        if not domains:
            leaves += 1
            return
        y = min(domains, key=lambda j: domains[j].bit_count())
        choices = domains[y]
        if len(domains) == 1:
            leaves += choices.bit_count()
            return
        while choices:
            bit = choices & -choices
            choices ^= bit
            idx = bit.bit_length()-1
            next_domains = {}
            for j, allowed in domains.items():
                if j == y:
                    continue
                remain = allowed & compatible(idx,(j-y)%p)
                if not remain:
                    break
                next_domains[j] = remain
            else:
                visit(next_domains)
    roots = [i for i,row in enumerate(rows) if row[0] == 0]
    complete = False
    try:
        for idx in roots:
            if time.monotonic() >= cutoff:
                raise Deadline
            domains = {j:compatible(idx,j) for j in range(1,p)}
            if all(domains.values()):
                visit(domains)
            finished += 1
        complete = True
    except Deadline:
        pass
    # Every normalized leaf has p distinct output translates.
    full = p*leaves
    if complete:
        assert full >= len(affine(p))
    compatible.cache_clear()
    return {'p':p, 'toroidal_rows':total_rows, 'normalized_root_rows':len(roots), 'completed_root_rows':finished, 'visited_states':visits, 'normalized_completions_seen':leaves, 'complete':complete, 'F3_exact':full if complete else None, 'F3_lower_bound':max(full,len(affine(p))), 'equals_affine_count':(full == len(affine(p))) if complete else None}

bases = []
for i,p in enumerate((11,13)):
    now = time.monotonic()
    bases.append(exact_base(p,now+max(0.0,start+108-now)/(2-i)))
result = {'summary':'Each accepted sample was checked on every line direction. Exact base totals are populated only for exhausted searches.', 'seed':params['seed'], 'affine_counts':sizes, 'sample_checks':samples, 'base_searches':bases}
with open('result.json','w') as out:
    json.dump(result,out)
