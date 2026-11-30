# MathResearchLab experiment 3b9dd823-1b1c-4aec-b950-7fd0a754a336
# Exact covers, maximum disjoint packing, and independently counted layer stacks
# sha256(code) = 50fa5e94bf33e0406f20af79b7e09a4a04e93651f6151d310329cdd6365e780a
# parameters: {"seconds": 102}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import math
import os
import time

params = json.load(open(os.environ['MRL_PARAMS']))
end = time.monotonic() + min(105, params.get('seconds', 102))

class Cutoff(Exception):
    pass

def check(deadline):
    if time.monotonic() >= deadline:
        raise Cutoff

def phase(seconds):
    return min(end, time.monotonic() + seconds)

def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit

def permutations(n):
    full = (1 << n) - 1
    result = []
    def visit(p, columns, left, right):
        if len(p) == n:
            result.append(tuple(p))
            return
        choices = full & ~(columns | left | right)
        for y in indices(choices):
            b = 1 << y
            p.append(y)
            visit(p, columns | b, ((left | b) << 1) & full, (right | b) >> 1)
            p.pop()
    visit([], 0, 0, 0)
    return result

class Board:
    def __init__(self, n, distances):
        self.n = n
        self.p = permutations(n)
        self.all = (1 << len(self.p)) - 1
        self.items = [0] * (n*n)
        self.cells = []
        for i, p in enumerate(self.p):
            cells = [n*x + y for x, y in enumerate(p)]
            self.cells.append(sum(1 << c for c in cells))
            for c in cells:
                self.items[c] |= 1 << i
        self.table = {}
        for d in distances:
            offsets = (0,) if d == 0 else (-d, 0, d)
            forbidden = []
            for x in range(n):
                for y in range(n):
                    mask = 0
                    for dx in offsets:
                        for dy in offsets:
                            a, b = x + dx, y + dy
                            if 0 <= a < n and 0 <= b < n:
                                mask |= self.items[n*a+b]
                    forbidden.append(mask)
            rows = []
            for p in self.p:
                bad = 0
                for x, y in enumerate(p):
                    bad |= forbidden[n*x+y]
                rows.append(self.all & ~bad)
            self.table[d] = rows

def direct(p, q, d):
    return not any(abs(x-u) in (0, d) and abs(y-v) in (0, d)
                   for x, y in enumerate(p) for u, v in enumerate(q))

def covers(b, deadline, save_all=False):
    count = nodes = 0
    saved = []
    def visit(free, candidates, path):
        nonlocal nodes, count
        nodes += 1
        if nodes % 256 == 1:
            check(deadline)
        if not free:
            count += 1
            if save_all or not saved:
                saved.append(sorted(path))
            return
        best = None
        for cell in indices(free):
            group = b.items[cell] & candidates
            size = group.bit_count()
            if not size:
                return
            if best is None or size < best:
                best, choices = size, group
        # Every cover uses exactly one member of this cell's group.
        for i in indices(choices):
            visit(free ^ b.cells[i], candidates & b.table[0][i], path + [i])
    complete = True
    try:
        visit((1 << (b.n*b.n)) - 1, b.all, [])
    except Cutoff:
        complete = False
    return {'complete': complete, 'covers_seen': count, 'nodes': nodes, 'saved': saved}

def stacks(b, deadline):
    n = b.n
    total = 0
    witness = None
    prefixes = [0] * (n+1)
    def visit(path, domains):
        nonlocal total, witness
        h = len(path)
        prefixes[h] += 1
        check(deadline)
        if h == n:
            total += 1
            if witness is None:
                witness = [b.p[i] for i in path]
            return
        for i in indices(domains[0]):
            child = []
            for d, domain in enumerate(domains[1:], 1):
                narrowed = domain & b.table[d][i]
                if not narrowed:
                    break
                child.append(narrowed)
            else:
                visit(path + [i], child)
    complete = True
    try:
        visit([], [b.all] * n)
    except Cutoff:
        complete = False
    return {'complete': complete, 'ordered_stacks_seen': total, 'witness': witness,
            'visited_prefixes_by_length': prefixes,
            'ordered_compatible_pair_counts': {d: sum(mask.bit_count() for mask in b.table[d]) for d in range(1,n)}}

def analyze_seven(b, partitions, deadline):
    affine = {tuple((a*x+c) % 7 for x in range(7)) for a in range(7) for c in range(7)}
    records = []
    for cover in partitions:
        nonlinear = [i for i in cover if b.p[i] not in affine]
        row = {'solution_ids': cover, 'has_nonaffine': bool(nonlinear), 'nonaffine_ids': nonlinear,
               'orders_tested': 0, 'valid_orders_seen': 0, 'first_valid_order': None}
        records.append(row)
        for order in itertools.permutations(cover):
            if row['orders_tested'] % 128 == 0 and time.monotonic() >= deadline:
                break
            valid = all(b.table[h-k][order[k]] & (1 << order[h]) for h in range(1,7) for k in range(h))
            row['orders_tested'] += 1
            if valid:
                row['valid_orders_seen'] += 1
                if row['first_valid_order'] is None:
                    row['first_valid_order'] = order
    return records

def packing(b, cover_result, deadline):
    # A disjoint family uses distinct cells on every board row and column.
    n = b.n
    lines = [[b.items[n*x+y] for y in range(n)] for x in range(n)]
    lines += [[b.items[n*x+y] for x in range(n)] for y in range(n)]
    best = list(cover_result['saved'][0]) if cover_result['saved'] else []
    upper = n - int(cover_result['complete'] and not cover_result['covers_seen'])
    nodes = 0
    def search(candidates, path, need):
        nonlocal best, nodes
        nodes += 1
        if nodes % 128 == 1:
            check(deadline)
        if len(path) > len(best):
            best = path[:]
        if need == 0:
            return True
        if candidates.bit_count() < need:
            return False
        key = None
        for line in lines:
            groups = [candidates & item for item in line]
            groups = [g for g in groups if g]
            if len(groups) < need:
                return False
            small = min(groups, key=int.bit_count)
            score = (len(groups), small.bit_count())
            if key is None or score < key:
                key, pivot = score, small
        for i in indices(pivot):
            if search(candidates & b.table[0][i], path+[i], need-1):
                return True
        # Skipping this cell is possible only if at least 'need' groups remain.
        return key[0] > need and search(candidates & ~pivot, path, need)
    try:
        while upper > len(best):
            if search(b.all, [], upper):
                break
            upper -= 1
    except Cutoff:
        pass
    assert all(direct(b.p[i], b.p[j], 0) for i,j in itertools.combinations(best,2))
    return {'complete': upper == len(best), 'lower': len(best), 'upper': upper,
            'witness_permutations': [b.p[i] for i in best], 'nodes': nodes}

# The direct checker uses integer differences, independently of the table builder.
four = Board(4, range(4))
assert len(four.p) == 2
for d in range(4):
    for i,p in enumerate(four.p):
        for j,q in enumerate(four.p):
            assert bool(four.table[d][i] & (1 << j)) == direct(p,q,d)
c4 = covers(four, end)
assert c4['complete'] and c4['covers_seen'] == 0 and packing(four,c4,end)['lower'] == 2
five = Board(5, [0])
ref = sum(all(direct(p,q,0) for p,q in itertools.combinations(family,2)) for family in itertools.combinations(five.p,5))
c5 = covers(five,end)
assert ref > 0 and c5['complete'] and c5['covers_seen'] == ref
one = stacks(Board(1,[]),end)
assert one['complete'] and one['ordered_stacks_seen'] == 1

boards = {n: Board(n, range(n) if n in (7,10) else [0]) for n in (7,8,9,10)}
counts = {n: len(b.p) for n,b in boards.items()}
assert counts == {7:40,8:92,9:352,10:724}
for n in (7,10):
    b = boards[n]
    for d in range(n):
        for i in range(0,len(b.p),max(1,len(b.p)//17)):
            for j in range(0,len(b.p),max(1,len(b.p)//19)):
                assert bool(b.table[d][i] & (1 << j)) == direct(b.p[i],b.p[j],d)

out = {'permutation_counts': counts, 'sanity': {'side_4_max_packing': 2, 'side_5_brute_cover_count': ref, 'side_1_stacks': 1}, 'covers': {}}
b = boards[10]
out['covers'][10] = covers(b, phase(24))
out['side_10_stacks'] = stacks(b, phase(16))
for n in (7,8,9):
    out['covers'][n] = covers(boards[n],phase(6),save_all=(n==7))
b7 = boards[7]
out['side_7_permutations_by_zero_based_id'] = b7.p
records = analyze_seven(b7,out['covers'][7]['saved'],phase(7))
out['side_7_partitions'] = records
out['side_7_orders_complete'] = out['covers'][7]['complete'] and all(r['orders_tested']==math.factorial(7) for r in records)
out['side_10_max_packing'] = packing(b,out['covers'][10],end)
for n in (8,9,10):
    r = out['covers'][n]
    r['first_cover_permutations'] = [boards[n].p[i] for i in r.pop('saved')[0]] if r['saved'] else []
    r.pop('saved',None)
out['covers'][7].pop('saved')
c, s, m = out['covers'][10], out['side_10_stacks'], out['side_10_max_packing']
if s['witness'] is not None:
    w = s['witness']
    assert all(direct(w[i],w[j],j-i) for j in range(10) for i in range(j))
    assert not c['complete'] or c['covers_seen'] > 0
    verdict = '100 queens fit'
elif (c['complete'] and not c['covers_seen']) or (s['complete'] and not s['ordered_stacks_seen']):
    verdict = '100 queens cannot fit'
else:
    verdict = 'undecided within budget'
out['summary'] = f"Side 10: {verdict}. Covers seen {c['covers_seen']} (complete={c['complete']}). Ordered stacks seen {s['ordered_stacks_seen']} (complete={s['complete']}). Maximum disjoint packing in [{m['lower']},{m['upper']}]."
with open('result.json','w') as f:
    json.dump(out,f)
