# MathResearchLab experiment 1ef5aee6-3002-4ab2-9a3b-dde35d625ade
# Positive symbolic word certificates checked against the insertion-weight cycle polynomial
# sha256(code) = aea8880e13a4ab4efa8556e83efdbf065b91d4333f8253ff6b52d9ff969771cb
# parameters: {"n_max": 8, "seconds": 100, "per_word_seconds": 0.4}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
params = json.load(open(os.environ['MRL_PARAMS']))
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from time import monotonic

N = int(params['n_max'])
assert 1 <= N <= 8
stop = monotonic() + min(104.0, float(params['seconds']))

# Generator 2*i is X at zero-based i. Generator 2*i+1 is E there.
def left(a): return a // 2
def right(a): return a // 2 + 1 + a % 2
def interval(a): return [left(a) + 1, right(a) + 1]
conflict = [sum(1 << b for b in range(2*N) if max(left(a), left(b)) <= min(right(a), right(b))) for a in range(2*N)]

def sources(w):
    seen = 0
    for j, a in enumerate(w):
        if not (seen & conflict[a]): yield j
        seen |= 1 << a

def omit(w, j): return w[:j] + w[j+1:]

@lru_cache(maxsize=40000)
def canonical(w):
    # Lexicographically least linear extension of the commutation constraints.
    out = []
    while w:
        j = min(sources(w), key=w.__getitem__)
        out.append(w[j])
        w = omit(w, j)
    return tuple(out)

def monotone(w):
    return all(left(a) <= left(b) and right(a) <= right(b) for a,b in zip(w, w[1:]))

def prefix_moves(w):
    for i in sources(w):
        a = w[i]
        v = omit(w, i)
        for j in sources(v):
            b = v[j]
            if not (conflict[a] & (1 << b)): continue
            tail = omit(v, j)
            if left(a) <= left(b) and right(b) <= right(a):
                yield ((6 if b % 2 else 2, (a,) + tail),)
            elif left(b) <= left(a) and right(a) <= right(b):
                yield ((6 if a % 2 else 2, (b,) + tail),)
            elif a % 2 == b % 2 == 0 and abs(a-b) == 2:
                for k in sources(tail):
                    if tail[k] == a:
                        rest = omit(tail, k)
                        yield ((1, (min(a,b)+1,) + rest), (1, (a,) + rest))
                        break

class Budget(Exception): pass
solved = {}
dead = set()

def reduce_trace(raw, deadline):
    start = canonical(raw)
    if start in solved: return solved[start]
    if start in dead: return None
    q = deque([start, canonical(raw[::-1])])
    visited = set()
    while q:
        if monotonic() >= deadline: raise Budget
        w = q.popleft()
        if w in visited: continue
        visited.add(w)
        ans = solved.get(w)
        if ans is None and monotone(w): ans = {w: 1}
        if ans is None:
            for branches in prefix_moves(w):
                total = Counter()
                for scalar, shorter in branches:
                    sub = reduce_trace(shorter, deadline)
                    if sub is None: break
                    for m,c in sub.items(): total[m] += scalar*c
                else:
                    ans = dict(total)
                    break
        if ans is not None:
            for equivalent in visited: solved[equivalent] = ans
            return ans
        # Move each commutation-accessible first factor around the trace.
        for i in sources(w):
            v = canonical(omit(w,i) + (w[i],))
            if v not in visited: q.append(v)
    dead.update(visited)
    return None

def cycle_type(p):
    used = 0
    cycles = []
    for i in range(len(p)):
        if used & (1 << i): continue
        j, size = i, 0
        while not (used & (1 << j)):
            used |= 1 << j
            size += 1
            j = p[j]
        cycles.append(size)
    return tuple(sorted(cycles, reverse=True))

@lru_cache(maxsize=None)
def local_orders(a): return tuple(permutations(range(left(a), right(a)+1)))

@lru_cache(maxsize=None)
def word_poly(n, m):
    weights = {tuple(range(n)): 1}
    for a in m:
        new = Counter()
        lo, hi = left(a), right(a)+1
        for p, wt in weights.items():
            for order in local_orders(a):
                u = p[:lo] + tuple(p[i] for i in order) + p[hi:]
                new[u] += wt
        weights = new
    ans = Counter()
    for p, wt in weights.items(): ans[cycle_type(p)] += wt
    return ans

def serialize_poly(poly):
    return [[list(t), int(c)] for t,c in sorted(poly.items()) if c]

def insert(p, k):
    shifted = tuple(x+1 for x in p)
    return shifted[:k] + (0,) + shifted[k:]

def extend_word(old, b, k):
    w, d = old
    w = tuple(a+2 for a in w)
    if k == 0: return w, d
    if k == 1: return w+(0,), d
    if b[0] < b[1]: return w+(0,2), d
    return w+(1,), 2*d

# Sanity checks exercise multiplication orientation, the braid branch, and E.
assert word_poly(3,(0,2)) == {(1,1,1):1,(2,1):2,(3,):1}
assert word_poly(3,(0,2,0)) == word_poly(3,(1,)) + word_poly(3,(0,))
assert sum(word_poly(3,(1,)).values()) == 6

prev_perms = [()]
prev_words = [((),1)]
prev_rows = [{0:1}]
records, unresolved, mismatches, coverage = [], [], [], []
halted = False
for n in range(1,N+1):
    slots = min(n,3)
    perms = [insert(b,k) for b in prev_perms for k in range(slots)]
    types = [cycle_type(p) for p in perms]
    old_id = {p:i for i,p in enumerate(prev_perms)}
    swap = [old_id[(p[1],p[0])+p[2:]] for p in prev_perms] if n >= 3 else []
    assert len(set(perms)) == (1 if n==1 else 2*3**(n-2))
    words, rows = [], []
    counts = {'n':n, 'expected':len(perms), 'attempted':0, 'verified':0}
    coverage.append(counts)
    for index,z in enumerate(perms):
        if monotonic() >= stop:
            halted = True
            break
        parent,k = divmod(index,slots)
        b = prev_perms[parent]
        w,d = extend_word(prev_words[parent], b, k)
        words.append((w,d))
        # Separate weight computation. The extra j=0 contribution pushes a to a*s_1.
        row = {}
        extra = k==2 and b[0]<b[1]
        for a,v in prev_rows[parent].items():
            for j in range(k+1):
                u = slots*a+j
                row[u] = row.get(u,0)+v
            if extra:
                u = slots*swap[a]
                row[u] = row.get(u,0)+v
        rows.append(row)
        target = Counter()
        for u,v in row.items(): target[types[u]] += v
        name = ''.join(str(i+1) for i in z)
        if name=='3412':
            assert target == {(4,):2,(3,1):4,(2,2):2,(2,1,1):6,(1,1,1,1):2}
        counts['attempted'] += 1
        try:
            ans = reduce_trace(w, min(stop, monotonic()+float(params['per_word_seconds'])))
        except Budget:
            unresolved.append([name,'TIME_LIMIT'])
            continue
        if ans is None:
            unresolved.append([name,'REDUCTION_SYSTEM_EXHAUSTED'])
            continue
        actual = Counter()
        terms = []
        for m,c in sorted(ans.items()):
            assert c>0 and monotone(m)
            for t,v in word_poly(n,m).items(): actual[t] += c*v
            f = Fraction(c,d)
            terms.append({'intervals':[interval(a) for a in m], 'numerator':f.numerator, 'denominator':f.denominator})
        diff = {t:actual[t]-d*target[t] for t in actual.keys() | target.keys()}
        if any(diff.values()):
            mismatches.append({'z':name,'denominator':d,'difference_numerator':serialize_poly(diff),'terms':terms})
        else:
            counts['verified'] += 1
            records.append([name,terms])
    if halted: break
    prev_perms, prev_words, prev_rows = perms, words, rows
expected = sum(1 if n==1 else 2*3**(n-2) for n in range(1,N+1))
complete = len(records)==expected
result = {'summary':f'{len(records)} of {expected} indices have positive certificates with exactly matching cycle polynomials.', 'all_certified':complete, 'coverage':coverage, 'terms_multiply':'unnormalized interval group sums; endpoints are one-based and inclusive', 'certificates':records, 'unresolved':unresolved, 'mismatches':mismatches, 'global_limit_reached':halted or (monotonic()>=stop and not complete)}
with open('result.json','w') as f: json.dump(result,f,separators=(',',':'))