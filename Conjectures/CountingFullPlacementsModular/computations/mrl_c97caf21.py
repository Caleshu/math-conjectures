# MathResearchLab experiment c97caf21-1ba0-4405-8449-724a76e48f3c
# Exact root-orbit shards for the modular queens problem at order 19
# sha256(code) = 3951adc0e2cffa83523cb80566c0b99efe46efc787f567e31ac18ea1671a8fce
# parameters: {"p": 19, "shard_lo": 0, "shard_hi": null, "deadline": 90}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import itertools
import json
import os
import random
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np


VERSION = 'queens27v1'
REG = {11: (8, 24), 13: (348, 48), 17: (8276, 120)}
REPORT = {}
END = float('inf')


class Deadline(Exception):
    pass


def tick():
    if time.monotonic() >= END:
        raise Deadline


def emit(obj):
    print(json.dumps(obj, separators=(',', ':')), flush=True)


def atomic(path, data):
    tmp = path.with_name(path.name + '.' + str(os.getpid()) + '.tmp')
    tmp.write_bytes(data)
    os.replace(tmp, path)


def rot(v, k, p):
    k %= p
    return ((v << k) | (v >> (p-k))) & ((1 << p)-1)


def bits(v):
    while v:
        bit = v & -v
        yield bit.bit_length()-1
        v ^= bit


def centred_block(p, b, lo, hi):
    # Bitmask DFS in batches of independent prefixes. Each parent link is local
    # to its batch. x=0,1 are fixed and lo <= g(2) < hi partitions the work.
    full = (1 << p)-1
    U = np.uint32
    floor_mask = sum(1 << z for z in range(b, p-b+1))
    steps = np.array([rot(floor_mask, z, p) for z in range(p)], dtype=U)
    logbit = np.zeros(1 << p, dtype=np.uint8)
    for z in range(p):
        logbit[1 << z] = z
    found = bytearray()

    def walk(x, col, pos, neg, last, trail):
        tick()
        avail = U(full) & ~(col | pos | neg)
        if b > 2:
            avail &= steps[last]
        if x == 2:
            avail &= U((1 << hi)-(1 << lo))
        if x == p-1:
            avail &= U(floor_mask)
        parents = np.flatnonzero(avail).astype(np.int32)
        left = avail[parents]
        all_i, all_q = [], []
        while parents.size:
            q = left & (~left + U(1))
            all_i.append(parents)
            all_q.append(q)
            left = left ^ q
            keep = left != 0
            parents, left = parents[keep], left[keep]
        if not all_i:
            return
        ii, qq = np.concatenate(all_i), np.concatenate(all_q)
        for start in range(0, len(ii), 16384):
            idx = ii[start:start+16384]
            q = qq[start:start+16384]
            vals = logbit[q]
            path = trail + [(idx, vals)]
            if x == p-1:
                rows = np.empty((len(idx), p), dtype=np.uint8)
                rows[:, 0], rows[:, 1] = 0, b
                back = np.arange(len(idx))
                for j in range(p-1, 1, -1):
                    par, val = path[j-2]
                    rows[:, j] = val[back]
                    back = par[back]
                found.extend(rows.tobytes())
            else:
                plus, minus = pos[idx] | q, neg[idx] | q
                walk(x+1, col[idx] | q,
                     ((plus << U(1)) & U(full)) | (plus >> U(p-1)),
                     (minus >> U(1)) | ((minus & U(1)) << U(p-1)),
                     vals, path)

    q = 1 << b
    arr = lambda v: np.array([v], dtype=U)
    walk(2, arr(1 | q), arr(rot(2 | q, 1, p)),
         arr(rot((1 << (p-1)) | q, -1, p)), arr(b), [])
    return bytes(found)


def shifts(row, p):
    for k in range(p):
        yield bytes((v-row[k]) % p for v in row[k:]+row[:k])


def legal(row, p):
    return all(len({(v+a*x) % p for x, v in enumerate(row)}) == p for a in (-1, 0, 1))


def catalogue(p, state):
    rows = set()
    blocks = [(b, lo, min(lo+4, p)) for b in range(2, p//2+1) for lo in range(0, p, 4)]
    state['catalogue_blocks_total'] = len(blocks)
    state['catalogue_blocks_read_or_finished'] = 0
    for b, lo, hi in blocks:
        tick()
        path = Path(f'{VERSION}-{p}-prefix-{b}-{lo}.bin')
        if path.exists():
            data = path.read_bytes()
        else:
            data = centred_block(p, b, lo, hi)
            atomic(path, data)
        assert len(data) % p == 0
        for i in range(0, len(data), p):
            r = data[i:i+p]
            if r in rows:
                continue
            assert r[:2] == bytes([0, b]) and lo <= r[2] < hi and legal(r, p)
            rows.update(shifts(r, p))
            rows.update(shifts(bytes(-v % p for v in r), p))
        state['catalogue_blocks_read_or_finished'] += 1
    return sorted(rows)


def inverse(r):
    s = bytearray(len(r))
    for x, v in enumerate(r):
        s[v] = x
    return bytes(s)


def affine(r, p):
    return all(v == r[1]*x % p for x, v in enumerate(r))


def orbits(rows, p):
    unseen = set(rows)
    result = []
    for r in rows:
        if r not in unseen:
            continue
        tick()
        images = set()
        for a in range(1, p):
            for sign in (-1, 1):
                t = bytearray(p)
                for x, v in enumerate(r):
                    t[a*x % p] = sign*a*v % p
                for s in (bytes(t), inverse(t)):
                    images.update(shifts(s, p))
        assert min(images) == r and images <= unseen
        unseen.difference_update(images)
        result.append((r, len(images), affine(r, p)))
    assert not unseen and sum(s for _, s, _ in result) == len(rows)
    if p == 19:
        assert [s for _, s, a in result if a] == [4]*4
    return result


def graph(r, p):
    return sum(1 << (p*x+z) for x, z in enumerate(r))


def forb(r, d, p):
    full = (1 << p)-1
    col = [0]*p
    for x, z in enumerate(r):
        mask = (1 << z) | (1 << ((z+d) % p)) | (1 << ((z-d) % p))
        for xx in (x, (x+d) % p, (x-d) % p):
            col[xx] |= mask
    return sum((m & full) << (p*x) for x, m in enumerate(col))


def make_index(rows, p):
    # support[x][v] is a bitset of centred catalogue IDs.
    a = np.frombuffer(b''.join(rows), dtype=np.uint8).reshape(-1, p)
    return [[int.from_bytes(np.packbits(a[:, x] == v, bitorder='little').tobytes(), 'little')
             for v in range(p)] for x in range(p)]


def restricted(root, d, p, rows, support):
    tick()
    full = (1 << p)-1
    blocked = forb(root, d, p)
    allowed = [full ^ ((blocked >> (x*p)) & full) for x in range(p)]
    out = []
    for offset in bits(allowed[0]):
        # Necessary suffix constraints prune many legal-prefix branches at once.
        live = (1 << len(rows))-1
        for x in range(p-1, p//2, -1):
            union = 0
            for z in bits(allowed[x]):
                union |= support[x][(z-offset) % p]
            live &= union
            if not live:
                break
        if not live:
            continue
        path = [offset]

        def dfs(x, used, pos, neg, ids):
            if not (ids & (ids-1)):
                # Forced suffix of a known legal row. Check every remaining cell.
                r = rows[ids.bit_length()-1]
                h = bytes((v+offset) % p for v in r)
                if not (graph(h, p) & blocked):
                    assert h[:x] == bytes(path)
                    out.append(h)
                return
            assert x < p
            choices = allowed[x] & ~(used | pos | neg)
            for z in bits(choices):
                child = ids & support[x][(z-offset) % p]
                if child:
                    q = 1 << z
                    path.append(z)
                    dfs(x+1, used | q, rot(pos | q, 1, p), rot(neg | q, -1, p), child)
                    path.pop()

        q = 1 << offset
        dfs(1, q, rot(q, 1, p), rot(q, -1, p), live)
    assert len(out) == len(set(out))
    return sorted(out)


def verify_leaf(f, p):
    # The pivot coordinate has coefficient +1. Subtract its multiple of v
    # to obtain the unique coset representative with pivot coordinate zero.
    points = [(x, y, f[y][x]) for y in range(p) for x in range(p)]
    directions = 0
    for v in itertools.product((-1, 0, 1), repeat=3):
        k = next((i for i, t in enumerate(v) if t), None)
        if k is None or v[k] < 0:
            continue
        i, j = [a for a in range(3) if a != k]
        labels = {((u[i]-u[k]*v[i]) % p, (u[j]-u[k]*v[j]) % p) for u in points}
        assert len(labels) == p*p
        directions += 1
    assert directions == 13
    a, b = f[0][1], f[1][0]
    plane = all(z == (a*x+b*y) % p for x, y, z in points)
    if plane:
        return True, False
    for dx, dy in itertools.product(range(p), repeat=2):
        if dx or dy:
            dz = f[dy][dx]
            if all((f[(y+dy) % p][(x+dx) % p]-z) % p == dz for x, y, z in points):
                return False, False
    return False, True


def solve_root(root, p, rows, support):
    half = p//2
    dom = {d: restricted(root, d, p, rows, support) for d in range(1, half+1)}
    sizes = [len(dom[d]) for d in range(1, half+1)]
    ans = dict(domain_sizes=sizes, empty_deltas=[d for d in dom if not dom[d]],
               comp=0, planes=0, aperiodic=0, dfs_nodes=0,
               opposite_height_ordered_pairs=None, first_edgeless_heights=None,
               first_dfs_wipeout=None)
    if ans['empty_deltas']:
        return ans
    fold = lambda t: min(t % p, -t % p)
    heights = list(range(1, p))
    gs = {r: graph(r, p) for group in dom.values() for r in group}

    @lru_cache(None)
    def blocked(r, d):
        return forb(r, d, p)

    @lru_cache(None)
    def matrix(i, j, d):
        target = [gs[r] for r in dom[j]]
        result = []
        for h in dom[i]:
            tick()
            mask = blocked(h, d)
            result.append(sum(1 << k for k, g in enumerate(target) if not (mask & g)))
        return tuple(result)

    adj = {(y, t): matrix(fold(y), fold(t), fold(t-y)) for y in heights for t in heights if t != y}
    ans['opposite_height_ordered_pairs'] = [sum(mask.bit_count() for mask in adj[d, p-d]) for d in dom]
    ans['first_edgeless_heights'] = next(([y, t] for y, t in itertools.combinations(heights, 2)
                                          if not any(adj[y, t])), None)
    chosen = {}

    def visit(remaining):
        tick()
        ans['dfs_nodes'] += 1
        if not remaining:
            f = [root]+[dom[fold(y)][chosen[y]] for y in heights]
            plane, aper = verify_leaf(f, p)
            ans['comp'] += 1
            ans['planes'] += int(plane)
            ans['aperiodic'] += int(aper)
            if not plane and 'first_nonplane' not in ans:
                ans['first_nonplane'] = [list(r) for r in f]
            return
        y = min(remaining, key=lambda t: (remaining[t].bit_count(), t))
        for k in bits(remaining[y]):
            chosen[y] = k
            nxt = {}
            for t, mask in remaining.items():
                if t == y:
                    continue
                new = mask & adj[y, t][k]
                if not new:
                    if ans['first_dfs_wipeout'] is None:
                        ans['first_dfs_wipeout'] = dict(heights=[y, t],
                            branch_height_and_lex_row_index=list(chosen.items()),
                            previous_target_indices=list(bits(mask)))
                    break
                nxt[t] = new
            else:
                visit(nxt)
            del chosen[y]

    visit({y: (1 << sizes[fold(y)-1])-1 for y in heights})
    matrix.cache_clear()
    blocked.cache_clear()
    return ans


def check_pairs(rows, p):
    rng = random.Random(2700+p)
    for _ in range(128):
        g, h = rng.choice(rows), rng.choice(rows)
        offset = rng.randrange(p)
        h = bytes((v+offset) % p for v in h)
        d = rng.randrange(1, p)
        ok = not (forb(g, d, p) & graph(h, p))
        direct = all((h[(x+e*d) % p]-z) % p not in (0, d, p-d)
                     for x, z in enumerate(g) for e in (-1, 0, 1))
        assert ok == direct == (not (forb(h, d, p) & graph(g, p))) == (not (forb(g, p-d, p) & graph(h, p)))


def load_records(p, reps):
    # One atomic JSON-lines shard file per index permits independent workers.
    records = {}
    for i, (r, s, a) in enumerate(reps):
        path = Path(f'{VERSION}-{p}-root-{i}.jsonl')
        if path.exists():
            rec = json.loads(path.read_bytes())
            assert (rec['index'], bytes(rec['rep']), rec['s_O'], rec['affine']) == (i, r, s, a)
            assert rec['psi_comp'] == rec['comp'] and sorted(rec['psi_domain_sizes']) == sorted(rec['domain_sizes'])
            records[i] = rec
    return records


def main(p, shard_lo, shard_hi, deadline=90):
    global END
    assert p in (11, 13, 17, 19) and shard_lo >= 0
    END = min(END, time.monotonic()+min(float(deadline), 90))
    state = REPORT[str(p)] = dict(status='CATALOGUE', requested_range=[shard_lo, shard_hi])
    rows = catalogue(p, state)
    nc = len(rows)
    state['Nc'] = nc
    emit(dict(p=p, Nc=nc))
    if p in REG:
        assert nc == REG[p][0]
    reps = orbits(rows, p)
    state.update(total_rows=p*nc, orbit_count=len(reps), orbit_size_sum=sum(t[1] for t in reps),
                 orbit_sizes=[t[1] for t in reps], affine_indices=[i for i,t in enumerate(reps) if t[2]])
    if p == 19:
        state['matches_secondary_row_count_820496'] = (p*nc == 820496)
    emit(dict(p=p, total_rows=p*nc, orbit_count=len(reps), orbit_size_sum=state['orbit_size_sum']))
    check_pairs(rows, p)
    records = load_records(p, reps)
    state['records'] = records
    state['status'] = 'SEARCH'
    hi = len(reps) if shard_hi is None else min(int(shard_hi), len(reps))
    assert shard_hi is None or int(shard_hi) >= shard_lo
    support = None
    for lo in range(shard_lo, hi, 4):
        stop = min(lo+4, hi)
        for i in range(lo, stop):
            if i in records:
                continue
            tick()
            state['active_index'] = i
            start = time.monotonic()
            if support is None:
                support = make_index(rows, p)
            r, s, a = reps[i]
            rec = solve_root(r, p, rows, support)
            inv = inverse(r)
            psi = bytes((inv[(x-3) % p]-inv[-3]) % p for x in range(p))
            other = solve_root(psi, p, rows, support)
            assert other['domain_sizes'] == rec['domain_sizes']
            assert (other['comp'], other['planes'], other['aperiodic']) == (rec['comp'], rec['planes'], rec['aperiodic'])
            rec.update(index=i, rep=list(r), s_O=s, affine=a, psi_rep=list(psi),
                       psi_domain_sizes=other['domain_sizes'], psi_comp=other['comp'],
                       psi_dfs_nodes=other['dfs_nodes'], seconds=round(time.monotonic()-start, 5))
            data = (json.dumps(rec, separators=(',', ':'))+'\n').encode()
            atomic(Path(f'{VERSION}-{p}-root-{i}.jsonl'), data)
            records[i] = rec
            state.pop('active_index', None)
            emit(dict(p=p, **rec))
    state['missing_indices'] = sorted(set(range(len(reps)))-records.keys())
    if state['missing_indices']:
        state['status'] = 'SHARD_FINISHED'
        return False
    # Compute all quantities before asserting the proposed affine controls so
    # an unexpected nonplane and its checked witness survive in result.json.
    c0 = sum(t['s_O']*t['comp'] for t in records.values())
    affine_roots = [t for t in records.values() if t['affine']]
    ac = sum(t['s_O']*t['comp'] for t in affine_roots)
    aper = sum(t['s_O']*t['aperiodic'] for t in records.values())
    assert aper % (p*p) == 0
    state.update(C0=c0, F3=p*c0, affine_part=ac, affine_orbit_comps=sorted(t['comp'] for t in affine_roots),
                 aperiodic_centred=aper, translation_orbits_aperiodic_direct=aper//(p*p))
    assert all(t['planes'] == t['comp'] for t in affine_roots), 'nonplanar completion of an affine root; inspect first_nonplane'
    if p in REG:
        assert c0 == ac == REG[p][1]
    else:
        assert ac == 168 and state['affine_orbit_comps'] == [10, 10, 10, 12]
        assert (c0-168) % 361 == 0 and c0-168 == aper
        state['m19'] = (c0-168)//361
    state['status'] = 'COMPLETE'
    emit({k: v for k, v in state.items() if k in ('C0', 'F3', 'affine_part', 'm19', 'status')} | {'p': p})
    return True


if __name__ == '__main__':
    params = json.load(open(os.environ['MRL_PARAMS']))
    p_target = int(params.get('p', 19))
    assert p_target in (11, 13, 17, 19)
    budget = max(0.0, min(90.0, float(params.get('deadline', 90))))
    END = time.monotonic()+budget
    summary = 'Requested index range finished. Missing indices, if any, remain open.'
    try:
        for p in (11, 13, 17, 19):
            if p > p_target:
                break
            lo = int(params.get('shard_lo', 0)) if p == p_target else 0
            hi = params.get('shard_hi') if p == p_target else None
            complete = main(p, lo, hi, budget)
            if complete and p == p_target:
                summary = f'Complete finite enumeration at p={p}. C0={REPORT[str(p)]["C0"]}, F3={REPORT[str(p)]["F3"]}.'
                if p == 19:
                    summary += f' Aperiodic translation orbits: {REPORT[str(p)]["m19"]}.'
            if not complete:
                break
    except Deadline:
        summary = 'PARTIAL: deadline reached. Finished prefix blocks and finished representatives are checkpointed.'
        next(reversed(REPORT.values()))['status'] = 'PARTIAL'
    except Exception as exc:
        import traceback
        summary = 'CHECK_FAILED: '+repr(exc)
        if REPORT:
            next(reversed(REPORT.values()))['status'] = 'CHECK_FAILED'
        REPORT['error'] = traceback.format_exc()
    for st in REPORT.values():
        if isinstance(st, dict) and 'orbit_count' in st:
            st['missing_indices'] = sorted(set(range(st['orbit_count']))-set(st.get('records', {})))
    result = dict(summary=summary, findings=REPORT,
                  resume='Use the same working directory and parameters to continue. shard_lo is inclusive, shard_hi exclusive; null means through the last orbit. Indices are zero-based in lexicographic representative order.')
    atomic(Path('result.json'), json.dumps(result, separators=(',', ':')).encode())
    emit({'summary': summary})