# MathResearchLab experiment 38d9a93a-c73e-47ad-8931-5bd4ea12e046
# Seven-sign witnesses and the exact three-dimensional family size
# sha256(code) = ba0bb353de505474c029a289f47c18cbbeb3d5792ecc6368d6c2c01b418e1723
# parameters: {"p_max": 1000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
import time
import numpy as np

params = json.load(open(os.environ['MRL_PARAMS']))
limit = int(params['p_max'])
assert 137 <= limit <= 1000
deadline = time.monotonic() + 90

def prime(p):
    return all(p % q for q in range(2, int(p ** 0.5) + 1))

def shifts(p, alpha):
    return sorted({(c + e * alpha) % p for c in (-1, 0, 1) for e in (-1, 0, 1)})

def direct_signature(p, t, moves, squares):
    residues = [(t + m) % p for m in moves]
    if 0 in residues:
        return None
    return tuple(r in squares for r in residues)

def first_pair(valid, codes):
    seen = {}
    for a in np.flatnonzero(valid).tolist():
        key = int(codes[a])
        if key in seen:
            return [seen[key], a]
        seen[key] = a
    return None

rows = []
small = []
explicit = None
next_prime = None
for p in range(2, limit + 1):
    if not prime(p):
        continue
    if time.monotonic() >= deadline:
        next_prime = p
        break
    squares = {t * t % p for t in range(1, p)}
    square = np.array([int(i in squares) for i in range(p)], dtype=np.int32)
    # triple[t] encodes the three signs centered at t. Exclude zeros separately.
    triple = np.roll(square, 1) + 2 * square + 4 * np.roll(square, -1)
    good = np.array([t % p not in {0, 1, p - 1} for t in range(p)])
    total = 0
    affine = 0
    witness = None
    seven = None
    for alpha in range(2, p // 2 + 1):
        # The remaining admissible coefficients are their negatives, with identical M.
        valid = good & np.roll(good, alpha) & np.roll(good, -alpha)
        codes = triple + 8 * np.roll(triple, alpha) + 64 * np.roll(triple, -alpha)
        hist = np.bincount(codes[valid], minlength=512).astype(np.int64)
        ordered = int(hist @ (hist - 1))
        total += 2 * ordered
        affine += 2 * int(valid.sum())
        if p in (11, 29) or (29 <= p <= 137 and witness is None and ordered):
            moves = shifts(p, alpha)
            assert int(valid.sum()) == p - len(moves)
            if p in (11, 29):
                independent = {}
                for t in range(p):
                    sig = direct_signature(p, t, moves, squares)
                    if sig is not None:
                        independent[sig] = independent.get(sig, 0) + 1
                assert ordered == sum(c * (c - 1) for c in independent.values())
            if ordered and witness is None and 29 <= p <= 137:
                a, b = first_pair(valid, codes)
                sig = direct_signature(p, a, moves, squares)
                assert a != b and sig is not None and sig == direct_signature(p, b, moves, squares)
                witness = [alpha, a, b]
                if alpha == 2:
                    seven = [a, b]
    polynomial = (p - 5) * (p - 7)
    if p >= 11:
        assert affine == polynomial
    if p == 29:
        known = [direct_signature(p, a, shifts(p, 2), squares) for a in (11, 18)]
        assert known[0] is not None and known[0] == known[1] and seven is not None
    if p == 137:
        sig = direct_signature(p, 22, shifts(p, 2), squares)
        assert sig is not None and sig == direct_signature(p, 115, shifts(p, 2), squares)
        explicit = {'alpha': 2, 'a': 22, 'b': 115, 'window': [1 if (22 + j) % p in squares else -1 for j in range(-3, 4)]}
    if 29 <= p <= 131:
        small.append({'p': p, 'alpha_2_pair': seven, 'witness_alpha_a_b': witness})
    rows.append({'p': p, 'N': total, 'p_cubed_over_512': p ** 3 / 512, 'ratio_to_benchmark': 512 * total / p ** 3, 'affine_normalized': affine, 'polynomial_at_p': polynomial, 'N_minus_affine': total - affine})

crossings = [r['p'] for r in rows if r['N_minus_affine'] > 0]
out = {'summary': 'Exact ordered signature-collision counts for each completed prime. The affine comparison uses normalized placements. A null witness means exhaustive absence for that prime.', 'complete': next_prime is None, 'first_unprocessed_prime': next_prime, 'rows': rows, 'small_prime_witnesses': small, 'small_primes_without_character_placement': [r['p'] for r in small if r['witness_alpha_a_b'] is None], 'explicit_137': explicit, 'first_prime_N_exceeds_affine': min(crossings, default=None), 'sanity_checks': 'Direct signature histograms for every coefficient up to sign at 11 and 29, direct verification of witnesses, and affine polynomial comparison for every completed prime at least 11.'}
with open('result.json', 'w') as f:
    json.dump(out, f)
