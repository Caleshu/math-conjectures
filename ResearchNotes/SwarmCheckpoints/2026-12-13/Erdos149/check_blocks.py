#!/usr/bin/env python3
"""Check a strong edge coloring extension lemma for deleted matchings, 4 <= d <= 19.

Independent of the size of the exterior. The two tests verify sufficient
conditions, so no negative result from a failed heuristic is used as a proof.
Python 3.9+, standard library only. The default checks all stated degrees.
"""
import sys
from collections import Counter
from itertools import product


def cases(d):
    r, odd = divmod(d, 2)
    sizes = (r + odd, r + odd, r, r, r)
    # m[i] counts lost edges from i to i+1, with indices modulo five.
    bounds = [min(sizes[i], sizes[(i+1)%5]) for i in range(5)]
    for m in product(*(range(b+1) for b in bounds)):
        if any(m[i-1]+m[i] > sizes[i] for i in range(5)):
            continue
        if odd:
            # Reflection interchanging the two largest parts.
            if m > m[:1] + m[1:][::-1]:
                continue
        elif any(m > v[i:]+v[:i] for v in [m,m[::-1]] for i in range(5)):
            continue
        yield m


def instance(d, m):
    r, odd = divmod(d, 2)
    k = d*d + r*r if d != 5 else 31
    groups = []
    n = 0
    for size in (r+odd,r+odd,r,r,r):
        groups.append(list(range(n,n+size)))
        n += size
    edges = [(x,y) for i in range(5) for x in groups[i] for y in groups[(i+1)%5]]
    lost = [(groups[i][j],groups[(i+1)%5][-1-j]) for i in range(5) for j in range(m[i])]
    assert len({v for e in lost for v in e}) == 2*len(lost)
    assert set(lost) <= set(edges)
    lost_set = set(lost)
    edges = [e for e in edges if e not in lost_set]
    nei = [set() for _ in range(n)]
    left = [[] for _ in range(n)]
    right = [[] for _ in range(n)]
    for i,(a,b) in enumerate(edges):
        nei[a].add(b)
        nei[b].add(a)
        left[b].append(i)
        right[a].append(i)
    p = [d-len(x) for x in nei]
    assert min(p) >= 0
    # Check the greedy cut condition by counting internal edges seen at
    # every possible attachment point. The block is triangle-free.
    for u in range(n):
        if p[u]:
            h = sum(len(nei[v]) for v in nei[u])
            assert k+h > 2*d*(d-1)
    incident = [nei[x] | nei[y] for x,y in edges]
    L = [k - (d-1)*(p[x]+p[y]) - sum(p[v] for v in incident[i])
         for i,(x,y) in enumerate(edges)]
    # A candidate pair uses a vertex in each of the two neighboring bags
    # outside the missing link. The final test rechecks every nonconflict.
    choices = [(set(left[x]),set(right[y])) for x,y in lost]
    return k,edges,L,incident,choices


def candidates(L, choices, rule):
    capacity = Counter(v for pair in choices for side in pair for v in side)
    def rank(v):
        if rule == 0: return capacity[v], L[v], v
        if rule == 1: return L[v], capacity[v], v
        if rule == 2: return capacity[v], -L[v], v
        return -L[v], capacity[v], v
    used = set()
    pairs = []
    while True:
        old_size = len(pairs)
        for a,b in sorted(choices,key=lambda pair: min(len(x-used) for x in pair)):
            x,y = a-used,b-used
            if x and y:
                i,j = min(x,key=rank),min(y,key=rank)
                pairs.append((i,j))
                used.update((i,j))
        if len(pairs) == old_size:
            return pairs


def greedy(L, pairs, k):
    used = {i for pair in pairs for i in pair}
    sizes = sorted(L[i]+L[j]-k for i,j in pairs)
    if any(v <= h for h,v in enumerate(sizes)):
        return False
    remaining = sorted(v for i,v in enumerate(L) if i not in used)
    return all(v > len(pairs)+h for h,v in enumerate(remaining))


def hall(L, pairs):
    # Assign any pair having a common unused color until that is impossible.
    # Assume t pairs have been consumed. Each remaining list has size >= L_i-t.
    # A deficient set of size s uses only i with L_i < s+t. Two vertices of
    # a surviving pair in it must also satisfy L_i+L_j < s+2t, since their
    # residual lists are disjoint. Subtract the t smallest contributions,
    # giving the largest possible upper bound over all consumed pairs.
    n = len(L)
    for t in range(len(pairs)+1):
        for s in range(1,n-2*t+1):
            low = [v < s+t for v in L]
            total = sum(low)
            if total < s: continue
            scores = []
            for i,j in pairs:
                c = low[i]+low[j]
                if c == 2 and L[i]+L[j] >= s+2*t:
                    total -= 1
                    c = 1
                scores.append(c)
            if total - sum(sorted(scores)[:t]) >= s:
                return False
    return True


def check(d):
    counts = Counter()
    for m in cases(d):
        k,edges,L,incident,choices = instance(d,m)
        for rule in range(4):
            pairs = candidates(L,choices,rule)
            assert len({v for pair in pairs for v in pair}) == 2*len(pairs)
            for i,j in pairs:
                # Each endpoint of edge i belongs to incident[i]. This
                # excludes shared endpoints as well as every cross edge.
                assert incident[i].isdisjoint(edges[j])
            if greedy(L,pairs,k):
                counts['greedy'] += 1
                break
            if hall(L,pairs):
                counts['hall'] += 1
                break
        else:
            raise AssertionError((d,m,'no extension certificate'))
    print(f"d={d:2}  k={k:3}  patterns={sum(counts.values()):5}  "
          f"greedy={counts['greedy']:5}  Hall={counts['hall']:3}",flush=True)
    return sum(counts.values())


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so all checks are enabled.')
    degrees = list(map(int,sys.argv[1:])) if sys.argv[1:] else list(range(4,20))
    if not all(4 <= d <= 19 for d in degrees):
        raise ValueError('The finite check uses d=4 through 19.')
    print('Total verified patterns',sum(check(d) for d in degrees))
