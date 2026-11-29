# MathResearchLab experiment bdbff1e4-3a5b-4adc-bf79-55c5cf8011f0
# Unrestricted normalized graph search at 17 by row compatibility
# sha256(code) = d17161f791e990f8bad63038b5ad2d82168b16cce30e2dd6651a14e0addea395
# parameters: {"seconds": 98}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from functools import lru_cache

params = json.load(open(os.environ['MRL_PARAMS']))
p = 17
deadline = time.monotonic() + min(params.get('seconds',98), 100)
class Cutoff(Exception):
    pass

def check_time():
    if time.monotonic() >= deadline:
        raise Cutoff

# The three masks describe forbidden heights in the current column.
def normalized_rows(q):
    full = (1 << q)-1
    row = [0]*q
    out = []
    calls = 0
    def dfs(i, used, plus, minus):
        nonlocal calls
        calls += 1
        if calls % 8192 == 0:
            check_time()
        if i == q:
            out.append(bytes(row))
            return
        choices = full & ~(used | plus | minus)
        while choices:
            b = choices & -choices
            choices ^= b
            row[i] = b.bit_length()-1
            a,c = plus | b, minus | b
            dfs(i+1, used | b, ((a << 1) & full) | (a >> (q-1)), (c >> 1) | ((c & 1) << (q-1)))
    dfs(1,1,2,1 << (q-1))
    return out

assert set(normalized_rows(5)) == {bytes((a*y) % 5 for y in range(5)) for a in (2,3)}
result = {'complete': False, 'p': p, 'phase': 'row generation', 'finished_first_row_orbits': [], 'affine_in_finished_orbits': 0, 'nonaffine_in_finished_orbits': 0, 'first_nonaffine_normalized_graph': None}
try:
    base = normalized_rows(p)
    lookup = {r:i for i,r in enumerate(base)}
    result['normalized_row_count'] = len(base)
    result['phase'] = 'first-row orbit partition'
    # f(x,y) -> (f(s*x,s*y+t)-f(0,t))/s preserves every attack direction.
    # Thus all first rows in an orbit have equal completion counts.
    unseen = set(range(len(base)))
    orbits = []
    while unseen:
        check_time()
        i = min(unseen)
        r = base[i]
        orbit = set()
        for s in range(1,p):
            inv = pow(s,-1,p)
            for t in range(p):
                rr = bytes((r[(s*y+t) % p]-r[t])*inv % p for y in range(p))
                orbit.add(lookup[rr])
        assert orbit <= unseen
        unseen.difference_update(orbit)
        orbits.append((i,len(orbit)))
    # Search nonlinear first rows first, to prioritize witnesses.
    def is_linear(r):
        return all(r[y] == r[1]*y % p for y in range(p))
    orbits.sort(key=lambda item: (is_linear(base[item[0]]), -item[1], item[0]))
    result['first_row_orbits'] = len(orbits)
    result['phase'] = 'compatibility index'
    nrows = len(base)*p
    width = (nrows+7)//8
    buckets = [[bytearray(width) for z in range(p)] for y in range(p)]
    rows = []
    translations = [bytes((u+b) % p for u in range(256)) for b in range(p)]
    for i,r in enumerate(base):
        if i % 128 == 0:
            check_time()
        for b in range(p):
            rr = r.translate(translations[b])
            idx = len(rows)
            rows.append(rr)
            byte, bit = idx//8, 1 << (idx % 8)
            for y,z in enumerate(rr):
                buckets[y][z][byte] |= bit
    where = [[int.from_bytes(v,'little') for v in line] for line in buckets]
    del buckets
    all_rows = (1 << nrows)-1
    @lru_cache(maxsize=768)
    def near(y,z,h):
        a = where[y]
        return a[z] | a[(z-h) % p] | a[(z+h) % p]
    @lru_cache(maxsize=256)
    def compatible(idx,h):
        check_time()
        r = rows[idx]
        ok = all_rows
        for y in range(p):
            bad = near(y,r[y],h) | near(y,r[(y-h) % p],h) | near(y,r[(y+h) % p],h)
            ok &= ~bad
            if not ok:
                break
        return ok
    # Compare the indexed attack test with literal point-pair tests on samples,
    # including a compatible and an incompatible affine pair at displacement 1.
    line_id = lookup[bytes(2*y % p for y in range(p))]*p
    assert compatible(line_id,1) & (1 << (line_id+4))
    assert not (compatible(line_id,1) & (1 << (line_id+3)))
    for h in (1,2,8):
        for i,j in [(0,nrows-1),(nrows//2,nrows//3),(line_id,line_id+4)]:
            A,B = rows[i],rows[j]
            forbidden = {0,h,p-h}
            literal = not any((v-u) % p in forbidden and (B[v]-A[u]) % p in forbidden for u in range(p) for v in range(p))
            assert bool(compatible(i,h) & (1 << j)) == literal
    result['phase'] = 'graph search'
    chosen = [0]*p
    def search(dom, counts):
        check_time()
        if not dom:
            a,b = rows[chosen[1]][0], rows[chosen[0]][1]
            affine = all(rows[idx][y] == (a*x+b*y) % p for x,idx in enumerate(chosen) for y in range(p))
            counts[0 if affine else 1] += 1
            if not affine and result['first_nonaffine_normalized_graph'] is None:
                graph = [list(rows[idx]) for idx in chosen]
                # Verify the witness independently via permutation tests on all
                # horizontal, vertical and diagonal lines of the base plane.
                for u,v in ((1,0),(0,1),(1,1),(1,-1)):
                    for t in range(p):
                        X,Y = (0,t) if u else (t,0)
                        for c in (-1,0,1):
                            assert len({(graph[(X+j*u)%p][(Y+j*v)%p]+c*j)%p for j in range(p)}) == p
                result['first_nonaffine_normalized_graph'] = graph
            return
        x = min(dom, key=lambda j: dom[j].bit_count())
        available = dom[x]
        rest = [(j,m,min((j-x)%p,(x-j)%p)) for j,m in dom.items() if j != x]
        while available:
            bit = available & -available
            available ^= bit
            idx = bit.bit_length()-1
            nxt = {}
            for j,m,h in rest:
                allowed = m & compatible(idx,h)
                if not allowed:
                    break
                nxt[j] = allowed
            else:
                chosen[x] = idx
                search(nxt,counts)
    for i,weight in orbits:
        counts = [0,0]
        result['current_orbit'] = {'first_row': list(base[i]), 'size': weight, 'representative_leaf_counts_so_far': counts}
        idx = i*p
        chosen[0] = idx
        dom = {}
        for x in range(1,p):
            mask = compatible(idx,min(x,p-x))
            if not mask:
                break
            dom[x] = mask
        else:
            search(dom,counts)
        # Independent exact count of affine completions of this first row.
        b = base[i][1]
        expected = sum(all(s % p not in (0,1,p-1) for s in (a,b,a+b,a-b)) for a in range(p)) if is_linear(base[i]) else 0
        assert counts[0] == expected
        result['affine_in_finished_orbits'] += weight*counts[0]
        result['nonaffine_in_finished_orbits'] += weight*counts[1]
        result['finished_first_row_orbits'].append(result.pop('current_orbit'))
    result['complete'] = True
    result['phase'] = 'finished'
    result['unnormalized_total'] = p*(result['affine_in_finished_orbits']+result['nonaffine_in_finished_orbits'])
except Cutoff:
    result['stop_reason'] = 'wall-clock budget'
result['summary'] = f"Unrestricted normalized p=17 search. Complete: {result['complete']}. Exhausted {len(result['finished_first_row_orbits'])} first-row orbits. Verified non-affine witness present: {result['first_nonaffine_normalized_graph'] is not None}."
with open('result.json','w') as f:
    json.dump(result,f,separators=(',',':'))