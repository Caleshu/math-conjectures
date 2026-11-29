# MathResearchLab experiment ec60f9e6-89d7-43b2-afce-caa4f19711f0
# Exact normalized trade census and characteristic-zero slope test
# sha256(code) = 4b62bb35752682d7c269831313235748797d447d0ae17dfa86d0a8c217f2b46b
# parameters: {"p_max": 500, "seconds": 100}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time
from collections import defaultdict
from math import gcd, lcm, isqrt
import sympy as sp

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
limit = min(106, params.get('seconds', 100))
M = range(-3, 4)

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))

def orders(p):
    out = {}
    for x in range(1, p):
        z, k = x, 1
        while z != 1:
            z = z*x % p
            k += 1
        out[x] = k
    return out

def support_csp(T, C, p):
    # Each option includes its seven projected labels, in fixed slope order.
    options = {}
    for y in T:
        options[y] = []
        for z in T:
            e = (z-y)*pow(C[0], -1, p) % p
            if not e or (y == 0 and e != 1):
                continue
            labels = tuple((y+c*e) % p for c in C)
            if all(v in T for v in labels):
                options[y].append((e, labels))
    used = [set() for c in C]
    answer = set()
    assignment = {}
    rows = sorted(T)
    def visit():
        if len(assignment) == len(T):
            answer.add(tuple(assignment[y] for y in rows))
            return
        best_y, best = None, None
        for y in rows:
            if y in assignment:
                continue
            choices = [(e, v) for e, v in options[y] if all(k not in s for k, s in zip(v, used))]
            if not choices:
                return
            if best is None or len(choices) < len(best):
                best_y, best = y, choices
        for e, labels in best:
            assignment[best_y] = e
            for v, s in zip(labels, used):
                s.add(v)
            visit()
            for v, s in zip(labels, used):
                s.remove(v)
            del assignment[best_y]
    visit()
    return answer

def census(p, beta, sizes, order):
    C = [pow((beta+m) % p, -1, p) for m in M]
    frame = {0, *C}
    prediction = defaultdict(set)
    if p in sizes:
        prediction[tuple(range(p))].add((1,)*p)
    for t in sizes:
        if (p-1) % t:
            continue
        G = [r for r in range(1, p) if t % order[r] == 0]
        for first in G:
            if first == 1:
                continue
            a = (first-1)*(beta-3) % p
            ratios = [(1+a*c) % p for c in C]
            if 0 in ratios or lcm(*(order[r] for r in ratios)) != t:
                continue
            center = -pow(a, -1, p) % p
            T = tuple(sorted(center*(1-r) % p for r in G))
            assert frame.issubset(T)
            prediction[T].add(tuple((1+a*y) % p for y in T))
    hits = []
    for T, expected in prediction.items():
        actual = support_csp(set(T), C, p)
        assert actual == expected, (p, beta, T, actual, expected)
        for errors in sorted(actual):
            hits.append({'p':p, 'beta':beta, 'T':list(T), 'e_in_T_order':list(errors)})
    return hits

def algebraic(t):
    x, B = sp.symbols('x B')
    phi = sp.Poly(sp.cyclotomic_poly(t, x), x, domain=sp.QQ)
    def reduce(expr):
        return sp.Poly(expr, x, domain=sp.QQ).rem(phi).as_expr()
    # (r-1) sum_j j r^j = t for nonidentity t-th roots r.
    W = {reduce(sum(j*x**((k*j) % t) for j in range(1, t))):k for k in range(1, t)}
    assert len(W) == t-1
    polynomials = set()
    progressions = []
    for u in W:
        for v in W:
            if u == v:
                continue
            step = v-u
            seq = [sp.expand(u+j*step) for j in range(7)]
            if not all(w in W for w in seq):
                continue
            indices = [W[w] for w in seq]
            if gcd(t, *indices) != 1:
                continue
            relation = sp.resultant(phi.as_expr(), sp.expand((B-3)*step-u), x)
            minimal = sp.Poly(relation, B, domain=sp.QQ).sqf_part().monic()
            assert minimal.is_irreducible
            polynomials.add(str(minimal.as_expr()))
            progressions.append(indices)
    return {'size':t, 'ordered_exponents':progressions, 'monic_minimal_polynomials':sorted(polynomials)}

sanity = census(11, 4, [10, 11], orders(11))
assert any(h['T'] == list(range(10)) and h['e_in_T_order'] == list(range(1, 11)) for h in sanity)
assert any(len(h['T']) == 11 and set(h['e_in_T_order']) == {1} for h in sanity)
char0 = [algebraic(t) for t in range(8, 13)]
hits, coverage = [], []
pmax = min(500, params.get('p_max', 500))
for p in range(11, pmax+1):
    if not prime(p) or time.monotonic()-start >= limit:
        continue
    order = orders(p)
    betas = []
    sizes = [8, 9, 10] + ([11, 12] if p <= 100 else [])
    for beta in range(4, p-3):
        if time.monotonic()-start >= limit:
            break
        hits.extend(census(p, beta, sizes, order))
        betas.append(beta)
    coverage.append({'p':p, 'sizes':sizes, 'completed_betas':betas})
complete = sum(len(c['completed_betas']) for c in coverage) == sum(p-7 for p in range(11, pmax+1) if prime(p))
with open('result.json', 'w') as f:
    json.dump({'summary':f'{len(hits)} normalized hits in the completed cases. Full requested parameter range completed: {complete}.', 'complete_for_p_max':complete, 'p_max':pmax, 'coverage':coverage, 'hits':hits, 'characteristic_zero':char0, 'sanity':'Known size-10 and size-11 witnesses recovered by independent row CSP.'}, f)
