# MathResearchLab experiment 9014130f-f5f0-4eee-acce-c7d78fc3c46d
# Count non-collinear period-line quotients at order 23
# sha256(code) = e5f3168530b0ea078dd0c4f0b5f761a11278672416aac7ad3c67811188617d02
# parameters: {"p": 23, "seconds": 100}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial

params = json.load(open(os.environ['MRL_PARAMS']))
p = int(params.get('p', 23))
assert p == 23
end = time.monotonic() + min(105.0, float(params.get('seconds', 100)))

class Deadline(Exception):
    pass

def tick():
    if time.monotonic() >= end:
        raise Deadline

def bit_indices(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b

def normal(v):
    t = next(x % p for x in v if x % p)
    inv = pow(t, -1, p)
    return tuple(x * inv % p for x in v)

def orbit(u):
    return {normal(tuple(s*x for s, x in zip(sign, v)))
            for v in permutations(u) for sign in product((-1, 1), repeat=3)}

def quotient(u, attacks):
    h = next(i for i in range(3) if u[i])
    assert u[h] == 1
    i, j = [k for k in range(3) if k != h]
    slopes = set()
    for v in attacks:
        x = (v[i] - v[h]*u[i]) % p
        y = (v[j] - v[h]*u[j]) % p
        assert x or y
        slopes.add(y*pow(x, -1, p) % p if x else p)
    assert {0, p} <= slopes
    return tuple(sorted(slopes))

def power_excludes(q, direction_count):
    cutoff = min(direction_count - 1, q - 2)
    return all((q-1)//d + (q-1)%d <= cutoff for d in range(2, q))

def anchored(q, forbidden, a):
    # Each digit represents one exact-cover line. Its q low bits are cells.
    # In a finite-slope line the cell slot is x, and in a vertical line it is y.
    width = q + 1
    cell_count = q*q
    line_count = len(forbidden)*q
    ones = sum(1 << (width*i) for i in range(line_count))
    guards = ones << q
    fields = guards - ones
    members = [[-1]*q for _ in range(line_count)]
    cell_lines = [[] for _ in range(cell_count)]
    encoding = [0]*cell_count
    covered = [0]*cell_count
    for x, y in product(range(q), repeat=2):
        c = x*q+y
        for b, s in enumerate(forbidden):
            intercept, slot = (x, y) if s == q else ((y-s*x) % q, x)
            line = b*q + intercept
            assert members[line][slot] == -1
            members[line][slot] = c
            cell_lines[c].append(line)
            encoding[c] |= 1 << (line*width + slot)
            covered[c] |= 1 << (line*width + q)
    assert all(-1 not in row for row in members)
    # Distinct cells have disjoint encodings, so addition here equals bitwise union.
    line_enc = [sum(encoding[c] for c in row) for row in members]
    kill = [0]*cell_count
    for c, lines in enumerate(cell_lines):
        for line in lines:
            kill[c] |= line_enc[line]
    chosen = [0, q+a]
    assert not (covered[chosen[0]] & covered[chosen[1]])
    hits = Counter()
    first = None
    nodes = 0
    cell_mask = (1 << q)-1

    def visit(live, pending):
        nonlocal nodes, first
        nodes += 1
        if nodes % 2048 == 0:
            tick()
        if not pending:
            assert len(chosen) == q
            pts = [divmod(c, q) for c in chosen]
            for s in forbidden:
                labels = {x if s == q else (y-s*x) % q for x, y in pts}
                assert len(labels) == q
            sizes = Counter((y-a*x) % q for x, y in pts)
            if len(sizes) > 1:
                k = sum(n*(n-1) for n in sizes.values())
                assert k >= 2
                hits[k] += 1
                if first is None:
                    first = sorted(pts)
            return
        # Remove one low bit per digit per pass. Guard bits prevent borrows
        # across digit boundaries. The first empty pending digit has minimum size.
        stripped = live
        while True:
            minus_one = (stripped | guards) - ones
            empty = pending & ~minus_one
            if empty:
                break
            stripped &= minus_one
        line = ((empty & -empty).bit_length()-1)//width
        choices = (live >> (line*width)) & cell_mask
        for slot in bit_indices(choices):
            c = members[line][slot]
            chosen.append(c)
            visit(live & ~kill[c], pending & ~covered[c])
            chosen.pop()

    visit(fields & ~(kill[0] | kill[q+a]), guards & ~(covered[0] | covered[q+a]))
    count = 0
    for k, h in hits.items():
        total, rem = divmod(q*q*(q-1)*h, k)
        assert rem == 0
        count += total
    return dict(least_slope=a, anchored_by_ordered_secants=dict(sorted(hits.items())),
                labelled_noncollinear=count, nodes=nodes, first_witness=first)

def search(q, slopes, records):
    forbidden = set(slopes)
    total = 0
    for a in range(q):
        if a in forbidden:
            continue
        if power_excludes(q, len(forbidden)):
            records.append(dict(all_remaining_zero_by_power_sums=True,
                                forbidden=sorted(forbidden)))
            break
        tick()
        rec = anchored(q, sorted(forbidden), a)
        records.append(rec)
        total += rec['labelled_noncollinear']
        forbidden.add(a)
    return total

def projectivities():
    # The columns are two different projective points with a nonzero relative scale.
    points = [(i, 1) for i in range(p)] + [(1, 0)]
    inv = [0] + [pow(i, -1, p) for i in range(1, p)]
    for (a, c), (b0, d0) in permutations(points, 2):
        for scale in range(1, p):
            b, d = scale*b0 % p, scale*d0 % p
            perm = []
            for x, y in points:
                num, den = (a*x+b*y) % p, (c*x+d*y) % p
                perm.append(num*inv[den] % p if den else p)
            yield (a, b, c, d), tuple(1 << z for z in perm)

def run(out):
    sanity_records = []
    sanity = search(5, (0, 5), sanity_records)
    # Graphs avoiding the horizontal and vertical directions are all permutations.
    assert sanity == factorial(5) - 5*4
    out['sanity'] = dict(p=5, labelled_noncollinear=sanity, branches=sanity_records)
    attacks = {normal(v) for v in product((-1, 0, 1), repeat=3) if any(v)}
    all_lines = {(1, y, z) for y, z in product(range(p), repeat=2)}
    all_lines |= {(0, 1, z) for z in range(p)} | {(0, 0, 1)}
    assert len(attacks) == 13 and attacks <= all_lines
    unseen = all_lines - attacks
    known_rep = min(orbit((4, 1, 7)))
    rows = []
    while unseen:
        u = min(unseen)
        group = orbit(u)
        assert group <= unseen
        unseen -= group
        s = quotient(u, attacks)
        rows.append(dict(rep=list(u), weight=len(group), forbidden=list(s),
                         collinear_per_line=p*(p+1-len(s)), status='OPEN'))
    rows.sort(key=lambda r: (len(r['forbidden']), r['rep']))
    out['line_orbits'] = rows
    assert sum(r['weight'] for r in rows) == p*p+p+1-13
    planes = p*sum(all((a*x+b*y-z) % p for x,y,z in attacks)
                   for a,b in product(range(p), repeat=2))
    assert planes == 6624
    assert sum(r['weight']*r['collinear_per_line'] for r in rows) == (p+1)*planes
    out['labelled_planes'] = planes
    for r in rows:
        if power_excludes(p, len(r['forbidden'])):
            r.update(status='COMPLETE', method='power_sums', noncollinear_per_line=0)
        if tuple(r['rep']) == known_rep:
            assert r['weight'] == 24 and r['collinear_per_line'] == 276
            assert r['status'] == 'COMPLETE'
            r['supplied_orbit'] = 'C-74f7af'
    maps = list(projectivities())
    assert len(maps) == p*(p*p-1)
    images = {}
    for r in rows:
        if r['status'] == 'COMPLETE':
            continue
        tick()
        s = r['forbidden']
        inherited = None
        for size, table in images.items():
            if size > len(s):
                continue
            for sub in combinations(s, size):
                entry = table.get(sum(1 << i for i in sub))
                if entry is not None and (size == len(s) or entry[1] == 0):
                    inherited = entry
                    break
            if inherited is not None:
                break
        if inherited is not None:
            src, count, matrix = inherited
            r.update(status='COMPLETE', method='projective_image', source_rep=src,
                     mobius_matrix=matrix, noncollinear_per_line=count)
            continue
        r.update(status='IN_PROGRESS', method='anchored_exact_cover', branches=[])
        count = search(p, s, r['branches'])
        r.update(status='COMPLETE', noncollinear_per_line=count)
        table = images.setdefault(len(s), {})
        for matrix, perm in maps:
            mask = sum(perm[i] for i in s)
            if mask in table:
                assert table[mask][1] == count
            else:
                table[mask] = (r['rep'], count, matrix)
    out['periodic_labelled'] = planes + sum(r['weight']*r['noncollinear_per_line'] for r in rows)
    out['status'] = 'COMPLETE'
    out['summary'] = 'All period-line orbits closed. Per_3(23) = ' + str(out['periodic_labelled']) + '.'

out = dict(status='PARTIAL', summary='Partial search. The periodic total is unresolved.')
try:
    run(out)
except Deadline:
    out['stop_reason'] = 'internal deadline'
except Exception as exc:
    import traceback
    out.update(status='CHECK_FAILED', summary='A validation or execution check failed.', error=repr(exc), traceback=traceback.format_exc())
rows = out.get('line_orbits', [])
out['closed_orbits'] = sum(r['status'] == 'COMPLETE' for r in rows)
out['open_representatives'] = [r['rep'] for r in rows if r['status'] != 'COMPLETE']
with open('result.json', 'w') as fp:
    json.dump(out, fp, separators=(',', ':'))
