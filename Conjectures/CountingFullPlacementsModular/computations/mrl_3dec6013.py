# MathResearchLab experiment 3dec6013-1ebd-4382-9677-96fa1218a8d3
# Complementary attack-line sets at the unequal-slope root $(3,12)$
# sha256(code) = 452b2a5b8f73b91a0237867f22b249ef9971b209e1beaa89d1a03df826f6dfec
# parameters: {"seconds": 104}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from hashlib import sha256
from itertools import product

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
stop = start + min(108.0, float(params.get('seconds', 104)))
p = 29
F = range(p)
J = (0, 1, -1)
dirs = list(product(J, repeat=2))
H = {i*i % p for i in range(1, p)}
inv = [0] + [pow(i, -1, p) for i in range(1, p)]
assert len(H) == 14 and 2 not in H and 28 in H

def root(x):
    x %= p
    return (3 if x in H else 12)*x % p

def label(x, z):
    x, z = x % p, z % p
    if x:
        return 2*(z*inv[x] % p) + int(x not in H)
    if z:
        return 58 + int(z not in H)
    return -1

occupied = {label(x, root(x)) for x in F}
assert occupied == {-1, label(1, 3), label(2, 24)}
E = sum(1 << i for i in range(60) if i not in occupied)
assert E.bit_count() == 58
assert all(len({(root(x)-k*x) % p for x in F}) == p for k in J)

def signature(j, row):
    masks = []
    for a, k in dirs:
        mask = 0
        for t, w in enumerate(row):
            i = label(j*(t-a), j*(w-k))
            assert i >= 0 and (E >> i) & 1 and not (mask >> i) & 1
            mask |= 1 << i
        assert mask.bit_count() == p
        masks.append(mask)
    return tuple(masks)

def verify(A, B):
    board = [(x, 0, root(x)) for x in F]
    for y in range(1, p):
        row = A if y in H else B
        board.extend((y*t % p, y, y*w % p) for t, w in enumerate(row))
    sizes = [len({(x, y) for x, y, z in board})]
    sizes += [len({(y, (z-k*x) % p) for x, y, z in board}) for k in J]
    sizes += [len({((x-a*y) % p, (z-k*y) % p) for x, y, z in board}) for a, k in dirs]
    assert sizes == [841]*13
    return sizes

def quad(point):
    x, y, z = point
    return [x*x, x*y, y*y, x*z, y*z, z*z]

def determinant(rows):
    mat = [[v % p for v in row] for row in rows]
    value = 1
    for c in range(len(mat)):
        i = next((i for i in range(c, len(mat)) if mat[i][c]), None)
        if i is None:
            return 0
        if i != c:
            mat[c], mat[i] = mat[i], mat[c]
            value = -value
        pivot = mat[c][c]
        value = value*pivot % p
        for i in range(c+1, len(mat)):
            s = mat[i][c]*inv[pivot] % p
            mat[i] = [(x-s*y) % p for x, y in zip(mat[i], mat[c])]
    return value % p

def rank_test(A, B):
    basis = {}
    independent = [(1, 0, 3), (2, 0, 24)]
    for j, row in ((1, A), (2, B)):
        for t, w in enumerate(row):
            v = [t, 1, w, (w-3*t)*(w-12*t) % p]
            for c in sorted(basis):
                s = v[c]
                if s:
                    v = [(x-s*y) % p for x, y in zip(v, basis[c])]
            c = next((i for i, x in enumerate(v) if x), None)
            if c is not None:
                basis[c] = [x*inv[v[c]] % p for x in v]
                independent.append((j*t % p, j, j*w % p))
                if len(basis) == 4:
                    det = determinant([quad(q) for q in independent])
                    assert det
                    return 6, {'points': independent, 'det_mod_29': det}
    return 2+len(basis), None

# Construct controls f(x,y)=root(x+h*y)+b*y independently of the row DFS.
# On x=a*y+c with a+h nonzero, substitute s=(a+h)*y+c.
# Up to a common offset and nonzero scaling the slopes on the two classes
# are 3*(a+h)+b-k and 12*(a+h)+b-k. When a+h=0 both tests reduce to b!=k.
controls = {}
for h, b in product(F, repeat=2):
    for a, k in dirs:
        u, v = ((m*(a+h)+b-k) % p for m in (3, 12))
        if not u or not v or (u in H) != (v in H):
            break
    else:
        A, B = [bytes((root(j*(t+h))*inv[j]+b) % p for t in F) for j in (1, 2)]
        assert signature(1, A) == tuple(E ^ m for m in signature(2, B))
        verify(A, B)
        assert rank_test(A, B)[0] == 5
        controls[A, B] = [h, b]
assert len(controls) >= 2

class Cutoff(Exception):
    pass

def check_time():
    if time.monotonic() >= stop:
        raise Cutoff

def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit

index = {}
records = []
found_controls = set()
rank_counts = {}
full_count = 0
witness = None
join_digest = sha256()

def accept(j, row):
    global full_count, witness
    sig = signature(j, row)
    if j == 1:
        index.setdefault(sig, []).append(row)
        return
    for A in index.get(tuple(E ^ m for m in sig), ()):
        check_time()
        sizes = verify(A, row)
        rank, minor = rank_test(A, row)
        full_count += 1
        rank_counts[rank] = rank_counts.get(rank, 0)+1
        join_digest.update(A+row)
        if (A, row) in controls:
            found_controls.add((A, row))
        if rank == 6 and witness is None:
            witness = {'A': list(A), 'B': list(row), 'projection_sizes': sizes, 'six_column_minor': minor}

def search(j):
    options = []
    primary = [0]*(4*p)
    buckets = [[0]*60 for _ in dirs]
    columns = []
    keys = []
    lookup = {}
    for t, w in product(F, repeat=2):
        labs = [label(j*(t-a), j*(w-k)) for a, k in dirs]
        if any(i in occupied for i in labs):
            continue
        i = len(options)
        bit = 1 << i
        lookup[t, w] = i
        options.append((t, w))
        cols = [t, p+w, 2*p+(w-t) % p, 3*p+(w+t) % p]
        columns.append(cols)
        keys.append(labs)
        for c in cols:
            primary[c] |= bit
        for bucket, key in zip(buckets, labs):
            bucket[key] |= bit
    clear = []
    used = []
    for cols, labs in zip(columns, keys):
        bad = 0
        for c in cols:
            bad |= primary[c]
        for bucket, key in zip(buckets, labs):
            bad |= bucket[key]
        clear.append(~bad)
        used.append(sum(1 << c for c in cols))
    legal = [w for w in F if (0, w) in lookup]
    assert 0 not in legal and set(legal) == {(-w) % p for w in legal}
    rec = {'j': j, 'legal_heights_at_zero': legal, 'exhausted': False, 'shards': []}
    records.append(rec)
    row = [0]*p
    all_live = (1 << len(options))-1
    all_need = (1 << (4*p))-1
    for b in legal:
        if b > p-b:
            continue
        i = lookup[0, b]
        row[0] = b
        nodes = dead = leaves = edges = 0
        tree = sha256()
        emitted = sha256()
        tape = bytearray()
        shard = {'heights_at_zero': [b, p-b], 'status': 'PARTIAL'}
        rec['shards'].append(shard)
        def dfs(live, need):
            nonlocal nodes, dead, leaves, edges
            nodes += 1
            if nodes % 1024 == 0:
                tree.update(tape)
                tape.clear()
                check_time()
            if not need:
                tape.append(116)
                leaves += 1
                original = bytes(row)
                reflected = bytes((-row[-t % p]) % p for t in F)
                for out in (original, reflected):
                    emitted.update(out)
                    accept(j, out)
                return
            size = p+1
            for c in bits(need):
                choices = live & primary[c]
                n = choices.bit_count()
                if n < size:
                    chosen, best, size = c, choices, n
                    if n <= 1:
                        break
            tape.append(chosen)
            if size == 0:
                dead += 1
                return
            edges += size
            for q in bits(best):
                t, w = options[q]
                row[t] = w
                dfs(live & clear[q], need ^ used[q])
        try:
            check_time()
            dfs(all_live & clear[i], all_need ^ used[i])
            assert nodes == edges+1
            shard['status'] = 'EXHAUSTED'
        finally:
            tree.update(tape)
            shard.update(nodes=nodes, dead_leaves=dead, completed_leaves=leaves, child_edges_declared=edges, tree_sha256=tree.hexdigest(), row_stream_sha256=emitted.hexdigest())
    rec['exhausted'] = True

try:
    search(1)
    search(2)
    status = 'EXHAUSTED'
    assert found_controls == set(controls)
except Cutoff:
    status = 'PARTIAL'
complete = status == 'EXHAUSTED'
rank6 = rank_counts.get(6, 0)
summary = (f'Exhausted (3,12): {full_count} full ordered pairs, {rank6} of rank 6.' if complete else f'Partial (3,12) search: {full_count} verified joins so far, {rank6} of rank 6. Totals remain undetermined.')
result = {'summary': summary, 'status': status, 'root': [3, 12], 'fixed_labels': sorted(occupied), 'remaining_labels_per_direction': E.bit_count(), 'full_count': full_count if complete else None, 'rank6_count': rank6 if complete else None, 'verified_rank_histogram': rank_counts, 'witness': witness, 'positive_controls_h_b': sorted(controls.values()), 'controls_recovered_in_join': sorted(controls[key] for key in found_controls), 'first_rows_indexed': sum(map(len, index.values())), 'first_row_signatures': len(index), 'joined_pair_stream_sha256': join_digest.hexdigest(), 'branch_records': records, 'tree_encoding': 'One byte per visited node in preorder: chosen primary column 0..115, or 116 for a complete row. Children follow ascending (t,w). Each shard forces its smaller initial height before the first node.', 'elapsed_seconds': time.monotonic()-start}
with open('result.json', 'w') as out:
    json.dump(result, out, separators=(',', ':'))