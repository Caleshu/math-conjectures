# MathResearchLab experiment 1b8ac042-cf42-4c2d-a96c-f5efd1fdf3e1
# E1–E2. Enumerate toroidal rows and count unrestricted completions of every centered root
# sha256(code) = 70b63ed0a7ec9b44ca7e3661580f94a0b18304b0ce5fc2de45ec70dae994f80a
# parameters: {"seconds": 108}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
p = 13
end = time.monotonic() + min(110.0, float(params.get('seconds', 108)))
out = {'summary': 'Enumeration in progress', 'scope': [3, p], 'roots': [], 'node_convention': 'One node per recursive call after fixing row zero, including a dead domain or a solution.'}

def clock():
    if time.monotonic() >= end:
        raise TimeoutError

def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b

def affine(g):
    a = (g[1] - g[0]) % p
    return all((a*x + g[0] - g[x]) % p == 0 for x in range(p))

def orbit(g):
    images = set()
    for scale in range(1, p):
        for sign in (1, -1):
            pairs = [(scale*x % p, sign*scale*z % p) for x, z in enumerate(g)]
            for swap in (False, True):
                h = [None]*p
                for x, z in pairs:
                    if swap:
                        h[z] = x
                    else:
                        h[x] = z
                images.add(tuple(h))
    return images

def run():
    centered = []
    g = [0]*p
    def rows(x, used, plus, minus):
        clock()
        if x == p:
            centered.append(tuple(g))
            return
        for z in bits(((1 << p)-1) ^ used):
            s = 1 << ((z+x) % p)
            d = 1 << ((z-x) % p)
            if not (plus & s or minus & d):
                g[x] = z
                rows(x+1, used | (1 << z), plus | s, minus | d)
    rows(1, 1, 1, 1)
    L = [tuple((z+b) % p for z in h) for h in centered for b in range(p)]
    index = {h: i for i, h in enumerate(L)}
    assert len(index) == len(L)
    for h in L:
        assert all(len({(z+k*x) % p for x, z in enumerate(h)}) == p for k in (-1, 0, 1))
    # Independent control: exactly the slopes outside {0,1,-1} work for affine rows.
    assert {h for h in L if affine(h)} == {tuple((a*x+b) % p for x in range(p)) for a in range(2, p-1) for b in range(p)}
    todo = set(centered)
    orbits = []
    while todo:
        rep = min(todo)
        members = orbit(rep)
        assert rep in members and members <= todo
        todo -= members
        if not affine(rep):
            orbits.append({'g': rep, 'size': len(members)})
    out['E1'] = {'status': 'OPTIMAL', 'total': len(L), 'affine': sum(map(affine, L)), 'centered': len(centered), 'centered_nonaffine': sum(not affine(h) for h in centered), 'nonaffine_orbits': orbits}
    allrows = (1 << len(L)) - 1
    value = [[0]*p for _ in range(p)]
    for i, h in enumerate(L):
        bit = 1 << i
        for x, z in enumerate(h):
            value[x][z] |= bit
    comp = [None]*p
    for delta in range(1, p):
        clock()
        bad = [[0]*p for _ in range(p)]
        for x, z in product(range(p), repeat=2):
            mask = 0
            for e, k in product((-1, 0, 1), repeat=2):
                mask |= value[(x+e*delta) % p][(z+k*delta) % p]
            bad[x][z] = mask
        table = []
        for h in L:
            forbidden = 0
            for x, z in enumerate(h):
                forbidden |= bad[x][z]
            table.append(allrows ^ forbidden)
        comp[delta] = table
        # Both a known compatible row and a known incompatible one at every separation.
        i = index[tuple(2*x % p for x in range(p))]
        j = index[tuple((2*x+4*delta) % p for x in range(p))]
        assert table[i] & (1 << j) and not (table[i] & (1 << i))
    dirs = [v for v in product((-1, 0, 1), repeat=3) if next((w for w in v if w), 0) == 1]
    assert len(dirs) == 13
    expected_planes = {(a,b) for a,b in product(range(p), repeat=2) if all((a*i+b*j-k) % p for i,j,k in dirs)}
    seen_planes = set()
    placement = [None]*p
    def verify(rec):
        f = [L[i] for i in placement]
        assert f[0][0] == 0
        pts = [(x,y,f[y][x]) for x,y in product(range(p), repeat=2)]
        for v in dirs:
            k = next(i for i,w in enumerate(v) if w)
            i,j = [i for i in range(3) if i != k]
            keys = {((q[i]-q[k]*v[i]) % p, (q[j]-q[k]*v[j]) % p) for q in pts}
            assert len(keys) == p*p
        a,b = f[0][1],f[1][0]
        if all((a*x+b*y-z) % p == 0 for x,y,z in pts):
            assert (a,b) not in seen_planes
            seen_planes.add((a,b))
            rec['affine'] += 1
            return
        period = None
        for dx,dy in product(range(p), repeat=2):
            dz = f[dy][dx]
            if (dx or dy) and all((f[(y+dy) % p][(x+dx) % p]-z-dz) % p == 0 for x,y,z in pts):
                period = [dx,dy,dz]
                break
        rec['nonaffine'] += 1
        rec['aperiodic'] += int(period is None)
        rec.setdefault('first_nonaffine', {'rows': f, 'period': period})
        if period is None:
            rec.setdefault('first_aperiodic', f)
    for h in centered:
        root = index[h]
        placement[0] = root
        rec = {'g': h, 'nodes': 0, 'count': 0, 'affine': 0, 'nonaffine': 0, 'aperiodic': 0, 'status': 'UNKNOWN'}
        out['roots'].append(rec)
        def visit(domains):
            clock()
            rec['nodes'] += 1
            if not domains:
                verify(rec)
                rec['count'] += 1
                rec['status'] = 'FEASIBLE'
                return
            y = min(domains, key=lambda k: (domains[k].bit_count(), k))
            for i in bits(domains[y]):
                placement[y] = i
                visit({j: m & comp[(j-y) % p][i] for j,m in domains.items() if j != y})
        visit({y: comp[y][root] for y in range(1,p)})
        rec['status'] = 'OPTIMAL' if rec['count'] else 'INFEASIBLE'
    assert seen_planes == expected_planes
    out['C0'] = sum(r['count'] for r in out['roots'])
    out['F3'] = p*out['C0']
    out['aperiodic_centered'] = sum(r['aperiodic'] for r in out['roots'])
    out['status'] = 'OPTIMAL'
    out['summary'] = 'All centered roots exhausted. Every solution passed all 2197 line checks.'

try:
    run()
except TimeoutError:
    out['status'] = 'FEASIBLE' if any(r['count'] for r in out['roots']) else 'UNKNOWN'
    out['summary'] = 'Time limit. Only roots marked OPTIMAL or INFEASIBLE have exact counts.'
with open('result.json', 'w') as stream:
    json.dump(out, stream)
