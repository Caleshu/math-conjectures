# MathResearchLab experiment 5e261778-fcd1-4142-856f-48d553a52d17
# Exact minimum in the eight-by-eight box
# sha256(code) = f88883b206d363c381bcf056cc75852eabc0c88cd00fbe499c136563420a64db
# parameters: {"seconds": 98}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, time, math, itertools
from collections import Counter, defaultdict
from functools import cache
from bisect import bisect_left

params = json.load(open(os.environ['MRL_PARAMS']))
start = time.monotonic()
limit = min(103, params.get('seconds', 98))
def guard():
    if time.monotonic() - start >= limit:
        raise TimeoutError

L = (4, 3, 1)
target = (6, 4, 2)
@cache
def parts(n, cap=12):
    if n == 0:
        return ((),)
    return tuple((a,) + p for a in range(min(n, cap), 0, -1) for p in parts(n-a, a))

def z(rho):
    return math.prod(r**c * math.factorial(c) for r, c in Counter(rho).items())

def dec(xs):
    return tuple(sorted(xs, reverse=True))

@cache
def character(lam):
    # All indices used by this program have distinct parts.
    assert len(set(lam)) == len(lam) and 1 <= len(lam) <= 3
    p = Counter({lam: 1})
    for i, j in itertools.combinations(range(len(lam)), 2):
        p[dec([lam[i]+lam[j]] + [v for k, v in enumerate(lam) if k not in (i, j)])] -= 1
    if len(lam) == 3:
        p[(sum(lam),)] += 2
    return {r: a*z(r) for r, a in p.items() if a}

def cycle_type(w):
    seen = set()
    sizes = []
    for i in range(len(w)):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = w[j]
        sizes.append(length)
    return dec(sizes)

@cache
def perm_groups(n):
    groups = defaultdict(list)
    for w in itertools.permutations(range(n)):
        groups[cycle_type(w)].append(w)
    assert all(len(ws)*z(r) == math.factorial(n) for r, ws in groups.items())
    return groups

@cache
def feasible(floors, lam):
    # Row entries increase strictly in the column index before applying h.
    return tuple((w, c) for rho, c in character(lam).items() for w in perm_groups(len(floors))[rho] if all(j >= b for j, b in zip(w, floors)))

def encode(mu, nu):
    return ''.join(map(str, mu)) + '/' + ''.join(map(str, nu))

@cache
def unpack(key):
    a, b = key.split('/')
    return tuple(map(int, a)), tuple(map(int, b))

def rect(mu, nu):
    return any(mu[i+2] - nu[i] >= 2 for i in range(len(mu)-2))

# Base 16 digits count the positive h factors of each degree. There are at most eight factors.
def weight_code(p):
    return sum(1 << (4*(r-1)) for r in p if r)

@cache
def block(key, lam):
    mu, nu = unpack(key)
    n = len(mu)
    assert n == sum(lam)
    vals = [[mu[i]-nu[j]-i+j for j in range(n)] for i in range(n)]
    floors = tuple(bisect_left(row, 0) for row in vals)
    entries = [[1 << (4*(v-1)) if v > 0 else 0 for v in row] for row in vals]
    ans = defaultdict(int)
    for w, c in feasible(floors, lam):
        code = sum(row[j] for row, j in zip(entries, w))
        ans[code] += c
    return {x: c for x, c in ans.items() if c}

@cache
def assignments(heights):
    if len(heights) > len(L):
        return ()
    out = []
    for places in itertools.product(range(len(heights)), repeat=len(L)):
        groups = tuple(tuple(v for v, t in zip(L, places) if t == i) for i in range(len(heights)))
        if tuple(map(sum, groups)) == heights:
            out.append(groups)
    return tuple(out)

@cache
def kostka(t, p):
    if not p:
        return int(not t)
    r = p[0]
    return sum(kostka(u, p[1:]) for u in parts(sum(t)-r) if len(u) <= len(t) and all(a >= (u[i] if i < len(u) else 0) >= (t[i+1] if i+1 < len(t) else 0) for i, a in enumerate(t)))

weights = {weight_code(p): p for d in range(13) for p in parts(d) if len(p) <= 8}
kt = {weight_code(p): kostka(target, p) for p in parts(12) if len(p) <= 8}

def expansion(poly, area):
    out = {}
    for t in parts(area):
        v = sum(a*kostka(t, weights[c]) for c, a in poly.items())
        if v:
            out[','.join(map(str, t))] = v
    return out

def coefficient(keys, allocations):
    total = 0
    for labels in allocations:
        poly = {0: 1}
        for key, lab in zip(keys, labels):
            b = block(key, lab)
            if not b:
                poly = {}
                break
            if poly == {0: 1}:
                poly = b
                continue
            combined = defaultdict(int)
            for x, a in poly.items():
                for y, c in b.items():
                    combined[x+y] += a*c
            poly = combined
        total += sum(a*kt[c] for c, a in poly.items())
    return total

# Independent pair count by stripping the top row of both partitions.
@cache
def pair_count(h, outer, inner, area):
    if not h:
        return int(area == 0)
    if area > h*outer:
        return 0
    return sum(pair_count(h-1, a, b, area-a+b) for a in range(outer+1) for b in range(max(0, a-area), min(a, inner)+1))

catalog = defaultdict(list)
c6 = {}
component_exp = {}
nonzero = {}
hists = [Counter(), Counter()]
witness = [{}, {}]
visited = 0

def register(mu, nu, area):
    h, width = len(mu), mu[0]
    if (8-h)*(8-width) < 12-area:
        return
    key = encode(mu, nu)
    flag = rect(mu, nu)
    catalog[h, area].append((key, width, flag))
    if flag and h == 8 and area == 12:
        c6[key] = expansion(block(key, L), area)
    # A positive remaining area can occupy a separate block iff it fits
    # in the complementary (8-h) by (8-width) rectangle.
    if flag and area < 12:
        for lam in ((4, 3), (4, 1), (3, 1)):
            padding = sum(lam)-h
            if padding >= 0:
                padded = encode(mu + (0,)*padding, nu + (0,)*padding)
                component_exp.setdefault(','.join(map(str, lam)), {})[key] = expansion(block(padded, lam), area)

def grow(mu, nu, area):
    guard()
    register(mu, nu, area)
    if len(mu) == 8:
        return
    for length in range(1, min(8, 12-area)+1):
        for overlap in range(1, min(length, mu[0]-nu[0])+1):
            left = mu[0]-overlap
            if left+length <= 8:
                grow((left+length,)+mu, (left,)+nu, area+length)

# Sorted dimension profiles, followed by sorted block keys within ties.
def profiles(h, a, first, dims, prefix=()):
    if h == 0:
        if a == 0:
            yield prefix
        return
    for i in range(first, len(dims)):
        H, A = dims[i]
        if H > h:
            break
        if A <= a:
            yield from profiles(h-H, a-A, i, dims, prefix+((H, A),))

def place(keys):
    # Stack from right to left, with zero gaps, in top-to-bottom order.
    offset = sum(unpack(key)[0][0] for key in keys)
    mu, nu = [], []
    for key in keys:
        a, b = unpack(key)
        offset -= a[0]
        mu.extend(x+offset for x in a)
        nu.extend(x+offset for x in b)
    return [mu, nu]

def visit(profile):
    heights = tuple(d[0] for d in profile)
    alloc = assignments(heights)
    k = len(profile)
    def walk(pos, lower, width, keys, has_rect, orders):
        global visited
        if pos == k:
            visited += 1
            if visited % 256 == 0:
                guard()
            multiplicity = orders * math.comb(8-width+k, k)
            val = coefficient(keys, alloc) if alloc else 0
            if val:
                nonzero[' '.join(keys)] = val
            for j in range(1 if has_rect else 2):
                if not hists[j] or val < min(hists[j]):
                    witness[j] = {'value': val, 'mu_nu': place(keys)}
                hists[j][val] += multiplicity
            return
        d = profile[pos]
        group = catalog[d]
        for i in range(lower, len(group)):
            key, w, flag = group[i]
            if width+w > 8:
                continue
            multiplicity = keys.count(key)+1
            # Incremental multinomial for arbitrary block ordering.
            new_orders = orders*(pos+1)//multiplicity
            next_lower = i if pos+1 < k and profile[pos+1] == d else 0
            walk(pos+1, next_lower, width+w, keys+(key,), has_rect or flag, new_orders)
    walk(0, 0, 0, (), False, 1)

expected = pair_count(8, 8, 8, 12)
complete = False
try:
    assert character(L) == {(4,3,1): 12, (7,1): -7, (5,3): -15, (4,4): -32, (8,): 16}
    assert kostka(target, target) == 1 and kostka(target, (12,)) == 0
    # Two adjoining one-box rows in a column, m_(2) = p_2.
    assert block('11/00', (2,)) == {weight_code((2,)): 2}
    # Test the alphabet-splitting calculation against the direct S_8 sum.
    check_keys = ('2222/0000', '1111/0000')
    a, b = place(check_keys)
    direct = block(encode(a, b), L)
    assert coefficient(check_keys, assignments((4,4))) == sum(v*kt[c] for c,v in direct.items())
    register((0,), (0,), 0)
    for r in range(1, 9):
        grow((r,), (0,), r)
    for group in catalog.values():
        group.sort()
    dims = sorted(catalog)
    for profile in profiles(8, 12, 0, dims):
        guard()
        visit(profile)
    assert sum(hists[0].values()) == expected
    complete = True
except TimeoutError:
    pass

result = {'summary': 'Exact exhaustive minima and attaining pairs.' if complete else 'Partial enumeration. Global minima remain undetermined.', 'complete': complete, 'expected_pairs': expected, 'visited_pairs': sum(hists[0].values()), 'visited_classes': visited, 'histograms_all_then_rectangle_free': [dict(c) for c in hists], 'minimum_witnesses_all_then_rectangle_free': witness, 'nonzero_coefficients_by_class': nonzero, 'class_encoding': 'For each pair cut after every i with mu[i+1] <= nu[i]. Translate each block so its last inner part is zero. Write the outer digits, slash, inner digits, including 0/0 for an empty row. Sort blocks by (row count, area, block string) and join with spaces. On a complete run an absent key has coefficient zero. All attaining pairs are precisely the keys with value equal to the reported minimum, including default zeros when it is zero. For the restricted minimum discard keys with any block containing the rectangle. Every order and every distribution of the leftover width among gaps and margins is included.', 'connected_eight_row_rectangle_count': len(c6), 'matches_requested_47': len(c6) == 47, 'connected_eight_row_rectangle_schur': c6, 'component_schur_by_index_then_shape': component_exp, 'expansion_encoding': 'Comma-separated Schur indices. Omitted coefficients are zero. Component shapes are translated to the origin and padded below with zero rows to the indicated dimension. A disconnected product coefficient is read from the same class table as a connected coefficient.', 'elapsed_seconds': time.monotonic()-start}
if complete:
    result['minimum_is_negative'] = min(hists[0]) < 0
    result['attaining_pair_counts_all_then_rectangle_free'] = [c[min(c)] for c in hists]
with open('result.json', 'w') as f:
    json.dump(result, f, separators=(',', ':'))