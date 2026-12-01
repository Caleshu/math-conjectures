# MathResearchLab experiment 08fcf608-4f59-43a7-8352-bcf54a70e123
# Dimension four, consecutive windows and the full coefficient search
# sha256(code) = dcec678c7821553866b19d811939712539c802d89a217f34a67f1adf1bb51384
# parameters: {"p_min": 17, "p_max": 2000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
from math import isqrt

params = json.load(open(os.environ['MRL_PARAMS']))
lo, hi = int(params['p_min']), int(params['p_max'])
assert 17 <= lo <= hi <= 2000
deadline = time.monotonic() + 90

def primes():
    return [p for p in range(lo, hi + 1) if all(p % q for q in range(2, isqrt(p) + 1))]

def window_pair(sign):
    p = len(sign)
    seen = {}
    # Centers 7 and p-7 are excluded because their windows contain zero.
    for a in range(8, p - 7):
        key = tuple(sign[a - 7:a + 8])
        if key in seen:
            return [seen[key], a]
        seen[key] = a
    return None

def admissible(p, u, v):
    forbidden = {0, 1, p - 1}
    return all(s % p not in forbidden for s in (u, v, u - v, u + v))

def moves(p, u, v):
    return {(c + e * u + f * v) % p for c in (-1, 0, 1) for e in (-1, 0, 1) for f in (-1, 0, 1)}

def verify(sign, u, v, a, b):
    p = len(sign)
    return a != b and admissible(p, u, v) and all(sign[(a + m) % p] == sign[(b + m) % p] != 0 for m in moves(p, u, v))

def shift(bits, k, p):
    # Output bit t is input bit (t+k) mod p, for 0 < k < p.
    return (bits >> k) | ((bits & ((1 << k) - 1)) << (p - k))

def three(bits, k, p):
    return bits & shift(bits, k, p) & shift(bits, p - k, p)

def general_pair(sign):
    p = len(sign)
    half = p // 2
    pos = sum(1 << i for i, s in enumerate(sign) if s == 1)
    neg = sum(1 << i for i, s in enumerate(sign) if s == -1)
    bases = []
    for delta in range(1, half + 1):
        equal = (pos & shift(pos, delta, p)) | (neg & shift(neg, delta, p))
        bases.append((delta, three(equal, 1, p)))
    for u in range(2, half):
        if time.monotonic() >= deadline:
            raise TimeoutError
        active = []
        for delta, base in bases:
            centers = three(base, u, p)
            # Any surviving v requires three distinct centers, t and t +/- v.
            if centers.bit_count() >= 3:
                active.append((delta, centers))
        if not active:
            continue
        for v in range(u + 1, half + 1):
            if not admissible(p, u, v):
                continue
            for delta, centers in active:
                matches = three(centers, v, p)
                if matches:
                    a = (matches & -matches).bit_length() - 1
                    return [u, v, a, (a + delta) % p]
    return None

# A synthetic character array with exactly two legal length-15 centers.
flat = [0] + [1] * 16
assert window_pair(flat) == [8, 9]
synthetic = general_pair(flat)
assert synthetic is not None and verify(flat, *synthetic)

rows = []
unfinished = None
for p in primes():
    if time.monotonic() >= deadline:
        unfinished = {'p': p, 'status': 'unstarted'}
        break
    residues = {x * x % p for x in range(1, p)}
    sign = [0] + [1 if i in residues else -1 for i in range(1, p)]
    assert moves(p, 2, 4) == {j % p for j in range(-7, 8)}
    fixed = window_pair(sign)
    if fixed is not None:
        assert verify(sign, 2, 4, *fixed)
    try:
        general = general_pair(sign)
    except TimeoutError:
        unfinished = {'p': p, 'window_pair': fixed, 'general_status': 'unfinished'}
        break
    if general is not None:
        assert verify(sign, *general)
    assert fixed is None or general is not None
    if p == 17:
        # Independent, with all ordered signed coefficients and all endpoint pairs.
        brute = any(verify(sign, u, v, a, b) for u in range(p) for v in range(p) if admissible(p, u, v) for a in range(p) for b in range(a + 1, p))
        assert brute == (general is not None)
    rows.append({'p': p, 'window_pair': fixed, 'general_u_v_a_b': general})

out = {'summary': 'Exact existential decisions for each completed prime. Witnesses use field residues. Null in a completed row means exhaustive absence in the indicated family.', 'complete': unfinished is None, 'first_unfinished': unfinished, 'rows': rows, 'no_length_15_pair': [r['p'] for r in rows if r['window_pair'] is None], 'no_admissible_coefficient_pair_with_collision': [r['p'] for r in rows if r['general_u_v_a_b'] is None], 'sanity_checks': 'Synthetic positive control, independent signed exhaustive comparison at 17 when in range, direct verification of every witness, and comparison of the two searches.'}
with open('result.json', 'w') as f:
    json.dump(out, f)
