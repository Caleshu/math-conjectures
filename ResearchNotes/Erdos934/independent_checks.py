#!/usr/bin/env python3
"""Independent finite checks for The 61-69 edge gap at maximum degree four.

Python 3.9+ with standard library only. Run python3 independent_checks.py.
There is no input data or invocation of the earlier audit. Tests cover discrete
inequalities and necessary local configurations, not all graphs.
"""
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product


def check(test, *data):
    if not test:
        raise AssertionError(data)


def wt(d, p):
    # Twice the weight from the PDF to keep all comparisons integral.
    return {3: [0, 1, 3, 4], 4: [0, 0, 2, 4]}[d][min(p, 3)]


def charges():
    states = edge_states = 0
    for d in (3, 4):
        for b in range(5):
            for contacts in combinations_with_replacement(range(1, d + 1), b):
                p = sum(contacts)
                for f in range(5 - b):
                    loss2 = (7 if d == 3 else 6)*p - 4*b - f*wt(d, p)
                    check(loss2 >= 0, d, contacts, f)
                    if d == 4:
                        check((loss2 == 0) == (p == 0 or (b, f, p) == (2, 2, 2)), contacts, f)
                    states += 1
        for p, q in product(range(4*d+1), repeat=2):
            if p + q >= d:
                check(wt(d, p) + wt(d, q) >= 4, d, p, q)
                edge_states += 1
    cap = max(12+4*a+25*q for a in range(5) for q in range(10-2*a))
    check(cap == 237 and cap//4 == 59, cap)
    # Exhaust the integer loss budget in the original page 4 argument.
    survivors = set()
    for m, a, q in product(range(61, 71), range(6), range(12)):
        if 2*a+q > 11:
            continue
        room = 8+2*a+11*q-2*m
        for k in range(0, room//3+1, 2):
            for r in range((room-3*k)//4+1):
                for db in range((room-3*k-4*r)//3+1):
                    delta = room-3*k-4*r-3*db
                    check((a, q) == (0, 11))
                    if k:
                        check((m, k, r, db, delta) == (61, 2, 0, 0, 1))
                        continue
                    if m-48+r+db <= 12+delta//4:
                        survivors.add((m, r, db, delta))
    check(survivors == {(61, 0, 0, 7)}, survivors)
    print("Charge tests:", states, "vertex states,", edge_states, "edge states.")
    print("Maximum 4m at degree 3:", cap, "before rounding. Original last case:", sorted(survivors))


ALL = 15
BR = range(4)
BIT = tuple(1 << i for i in BR)
PAIRS = tuple(combinations(BR, 2))
TWO = tuple(BIT[i] | BIT[j] for i, j in PAIRS)
THREE = tuple(ALL ^ bit for bit in BIT)
PART = (3, 5, 9)  # one representative from each complementary pair
size = lambda m: bin(m).count("1")


def quad():
    # Every possible multiplicity vector against four two-vertex sets R_i.
    types = []
    for contacts in product(range(3), repeat=4):
        s = sum(contacts)
        if s <= 4:
            mask = sum(BIT[i] for i in BR if contacts[i])
            types.append((s, mask, contacts))
    local = 0
    for s, mask, contacts in types:
        h = 4-s
        c = h*h//4
        j = size(mask)
        check(j*h-(4-j)*(h-c) <= [0, 0, 2, 2, 0][s])
        repeated = sum(x == 2 for x in contacts)
        check(repeated*4*h <= (8 if s == 2 and j == 1 else 4 if s == 3 else 0))
        # A neighbor must itself have positive degree in H.
        neighbors = set()
        for t, other, _ in types:
            union = mask | other
            covers = all(union & (BIT[i] | BIT[(i+1) % 4]) for i in BR)
            opposite = (union & 5) == 5 or (union & 10) == 10
            check(covers == opposite)
            if covers and t < 4:
                neighbors.add(other)
        for adj in combinations_with_replacement(sorted(neighbors), h):
            loss = 0
            for bit in BIT:
                if not mask & bit:
                    ell = sum(bool(y & bit) for y in adj)
                    item = c - ell*(h-ell)
                    check(item >= 0)
                    loss += item
            if s == 0:
                check(all(size(y) >= 2 for y in adj))
            if s == 1 and all(size(y) <= 1 for y in adj):
                check(loss == 6, mask, adj)
            if s == 2 and not any(adj):
                check(loss >= 2)
            local += 1
    profiles = Counter()
    for n, p, n2, n3, n4 in product(range(30, 36), range(13), range(13), range(9), range(7)):
        n1 = 24-2*p-2*n2-3*n3-4*n4
        n0 = n-12-n1-n2-n3-n4
        if min(n0, n1) < 0:
            continue
        c = 2*n2+n3-4*n0
        for b in range(n2+1):
            if c < 2*b:
                continue
            u = n1-c+2*b
            upper = 2*n2+6*n3+8*b+12*p
            original = 12*u+2*n2-2*c - 3*upper
            short = 6*u-upper-(c-2*b)
            check(original == 4*(14*n+13*p+11*n3+30*n4-432))
            check(short == 28*n+32*p+25*n3+60*n4+6*b-864)
            if n >= 31:
                check(original > 0 and short > 0)
            profiles[n] += 1
    print("Four-cycle test:", local, "local support multisets.")
    print("Count profiles by order, including the order-30 control:", dict(sorted(profiles.items())))


def grid():
    # z_uw touches at most one A' and one P' by girth at a and p.
    # For the bound we may forget which member and retain only occupied cells.
    vectors = set()
    for flags in product((0, 1), repeat=9):
        sizes = tuple(sum(flags[j::3]) for j in range(3))
        vectors.add((sum(flags), sizes.count(0)))
    checked = 0
    for n in range(31, 36):
        for (col_hits, empty_cols), (row_hits, empty_rows) in product(vectors, repeat=2):
            checked += 1
            if max(col_hits, row_hits) + 1 > 35-n:
                continue  # x,y themselves support a star at each other
            budget = 35-n
            extra = 2 if empty_cols and empty_rows else 0
            if col_hits+empty_cols+extra > budget or row_hits+empty_rows+extra > budget:
                continue
            if n == 32:
                check(col_hits+empty_cols == budget and (n-17) % 2 == 1)
                continue  # only even components
            check(n == 31 and min(empty_cols, empty_rows) == 0)
            if empty_cols:
                row_hits, col_hits = col_hits, row_hits
            check(col_hits == 3)
    # At a, three pentagons on ax give H_x=6. Check all shapes of 14
    # with at most one noncycle component and this low a branch count.
    possible = set()
    for kind, length in [('none', 0), ('isolate', 1), ('star', 4)] + [('path', k) for k in range(2, 15)]:
        left = 14-length
        if left and (left < 6 or left % 2):
            continue
        if kind == 'path':
            contrib = {sum(bool(y & 1) for y in path) for path in paths(length)}
        else:
            contrib = {'none': {0}, 'isolate': {1}, 'star': {1, 3}}[kind]
        for cnt in contrib:
            if left//2 + cnt == 6:
                possible.add((kind, length, left, cnt))
    check(possible == {('star', 4, 10, 1)}, possible)
    for pair in TWO:
        labels = (pair, pair ^ ALL)*5
        for positions in combinations(range(10), 3):
            if all(labels[j] & 2 for j in positions):
                check(len({labels[j] for j in positions}) == 1)
    print("Grid:", checked, "relaxed row/column count pairs across n=31..35.")
    print("Only candidate for H_x=6 before the last column test:", sorted(possible))


@lru_cache(None)
def paths(length):
    # Directly generate every ordered string of allowed supports on a path.
    def extend(prefix):
        choice = THREE if len(prefix) in (0, length-1) else TWO
        for m in choice:
            if prefix and (prefix[-1] | m) != ALL:
                continue
            newer = prefix + (m,)
            if len(newer) == length:
                yield newer
            else:
                yield from extend(newer)
    return tuple(extend(()))


def cycles(total):
    # Ordered sizes suffice up to permutations of components.
    if total == 0:
        yield ()
    for k in range(6, total+1, 2):
        for tail in cycles(total-k):
            if not tail or k <= tail[0]:
                yield (k,) + tail


def alternatives(t, p, f):
    # Return the supports, edges on outer vertices, cycle sizes and path order.
    check(p in (0, 1))
    for h in (range(2, t-f+1) if p else (0,)):
        for cs in cycles(t-f-h):
            for labels in product(PART, repeat=len(cs)):
                for path in paths(h) if p else ((),):
                    support = [ALL]*f + list(path)
                    edges = [(j, j+1) for j in range(f, f+h-1)]
                    for k, mask in zip(cs, labels):
                        start = len(support)
                        support.extend([mask, mask ^ ALL]*(k//2))
                        edges.extend((start+j, start+(j+1) % k) for j in range(k))
                    check(len(support) == t)
                    check(sum(size(support[i] & support[j]) for i, j in edges) == 2*p)
                    yield tuple(support), tuple(edges), cs, h


def components():
    quantities = Counter()
    for n in (31, 32, 33, 34, 35):
        t = n-17
        for r in range(36-n):
            # These are exactly the small-P implications invoked in the tables.
            if (n == 31 and r == 1):
                continue
            if (n == 31 and r == 2):
                continue  # treated by the separate labeled enumeration
            for p in range(min(1, 35-n-r)+1):
                if r == 0 and p:
                    continue
                f = 35-n-r-p
                for support, edges, cs, h in alternatives(t, p, f):
                    quantities[n] += 1
                    es = [sum(s in (x, ALL ^ x) for s in support) for x in PART]
                    for x, e in zip(PART, es):
                        together = sum(((s & x) == x) + ((s & (x^ALL)) == (x^ALL)) for s in support)
                        check(together == e+2*(p+f))
                    if min(es) < 2*n-64+r:
                        continue
                    check(r == 0 and n in (31, 32, 35), n, r, cs, h)
                    paircounts = [sum((s & x) == x for s in support) for x in TWO]
                    if all(q % 2 for q in paircounts):
                        check((n == 32 and sum(q > 0 for q in es) == 1)
                              or (n == 35 and es == [6, 6, 6]), n, es)
    # Enumerate every path orientation at the second root, including one edge.
    total = same = 0
    for h in range(2, 19):
        for seq in paths(h):
            total += 1
            check(sum(size(x & y) for x, y in zip(seq, seq[1:])) == 2)
            if seq[0] == seq[-1]:
                same += 1
                check(h % 2 == 1)
                missed = seq[0] ^ ALL
                for other in BIT:
                    if other != missed:
                        check(sum(bool(x & other)-bool(x & missed) for x in seq) >= 1)
    print("Tested ordered outer configurations by order:", dict(sorted(quantities.items())))
    print("Valid path strings through order 18:", total, "with matching omissions:", same)


def B_profiles():
    # Two internal edges chosen on the twelve labeled B vertices, 3 per branch.
    # Vertices u in B_i are numbered 3*i, 3*i+1, 3*i+2.
    edges = [(a, b) for a, b in combinations(range(12), 2) if a//3 != b//3]
    profiles = defaultdict(set)
    examined = legal = 0
    for e1, e2 in combinations(edges, 2):
        examined += 1
        adj = [set() for _ in range(12)]
        for a, b in (e1, e2):
            adj[a].add(b)
            adj[b].add(a)
        if any(len({u//3 for u in nbr}) != len(nbr) for nbr in adj):
            continue  # two neighbors in one branch would close a quadrilateral
        legal += 1
        inc = tuple(sum(len(adj[a]) for a in range(3*i, 3*i+3)) for i in BR)
        direct = Counter((u//3, v//3) for u, v in (e1, e2))
        links = Counter(tuple(sorted(y//3 for y in row)) for row in adj if len(row) == 2)
        cost = tuple(direct[p] + links[p] for p in PAIRS)
        profiles[inc].add((tuple(direct[p] for p in PAIRS), cost))
        for part in PART:
            inds = [j for j, m in enumerate(TWO) if m in (part, ALL ^ part)]
            count = sum(cost[j] for j in inds)
            inside = sum(direct[PAIRS[j]] for j in inds)
            check(count <= 2 and (count < 2 or inside == 2))
    print("Internal edge pairs tested:", examined, "passing the same-branch girth test:", legal)
    return profiles


def parents(support, edges, branch, mate, low):
    # For a single branch check all assignments to its three parents.
    # The unique direct parent is labeled 0. The others are labeled 1 and 2.
    # No relation between different branches is assumed for this relaxation.
    pos = [i for i, s in enumerate(support) if s & BIT[branch]]
    check(len(pos) == 8)
    adj = [set() for _ in support]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    conflict = {(u, v) for u, v in combinations(pos, 2) if v in adj[u] or adj[u] & adj[v]}
    kept = good = 0
    for two in combinations(pos, 2):
        remaining = [x for x in pos if x not in two]
        for three in combinations(remaining, 3):
            rest = tuple(x for x in remaining if x not in three)
            if three > rest:
                continue  # interchange of the two nondirect parents
            groups = (two, three, rest)
            if any(conflict.intersection(combinations(g, 2)) for g in groups):
                continue
            # A triple missing the mate needs the sole direct parent in this branch.
            if any(support[t] == (ALL ^ BIT[mate]) and t not in two for t in pos):
                continue
            # Direct edge or a common child supplies the required second route.
            labels = [BIT[branch] | (BIT[mate] if j == 0 else 0) for j in range(3)]
            for j, g in enumerate(groups):
                for t in g:
                    labels[j] |= support[t]
            if any(mask != ALL for mask in labels):
                continue
            kept += 1
            counts = [sum(bool(support[x] & BIT[low]) for x in g) for g in groups]
            if mate == low:
                check(counts == [0, 1, 1], branch, counts)  # both remaining z have two geodesics
                good += 1
            elif all(c != 2 for c in counts):
                good += 1  # none has 1+2 geodesics to the low root
    return kept, good


def selected_root():
    profiles = B_profiles()
    feasible = set()
    shapes = Counter()
    # No specific path orientation, missing partition or branch labeling imposed.
    for p in (0, 1):
        for s, es, cs, h in alternatives(14, p, 2-p):
            inc = tuple(9-sum(bool(x & b) for x in s) for b in BIT)
            allhits = tuple(sum((x & pair) == pair for x in s) for pair in TWO)
            overlaps = tuple(sum(bool(s[u] & s[v] & b) for u, v in es) for b in BIT)
            if max(i+o for i, o in zip(inc, overlaps)) > 2:
                continue
            for direct, cost in profiles.get(inc, ()):
                if any(a+b < 3 for a, b in zip(allhits, cost)):
                    continue
                lows = [i for i in BR if inc[i]+overlaps[i] <= 1]
                if not lows:
                    continue
                missing = [x for x in PART if not any(y in (x, x^ALL) for y in s)]
                check(len(missing) == 1 and inc == (1, 1, 1, 1), s, direct, cost)
                check(all(d == int(pair in (missing[0], ALL^missing[0]))
                          for d, pair in zip(direct, TWO)))
                for low in lows:
                    feasible.add((s, es, cs, h, direct, low))
    # Reduce by simultaneous branch permutation, reflection of the path,
    # and orientation/permutation of the cycles. Put the unique low branch
    # in question at 0 and its matched partner at 1.
    classes = {}
    for s, es, cs, h, direct, low in feasible:
        mate = {}
        for (i, j), d in zip(PAIRS, direct):
            if d:
                mate[i] = j
                mate[j] = i
        options = []
        for x, y in permutations(set(BR)-{low, mate[low]}):
            order = (low, mate[low], x, y)
            t = tuple(sum(BIT[k] for k, i in enumerate(order) if m & BIT[i]) for m in s)
            f = 1 if h else 2
            core = t[f:f+h]
            offset = f+h
            cy = []
            for length in cs:
                cy.append((length, min(t[offset], ALL ^ t[offset])))
                offset += length
            options.append((min(core, core[::-1]), tuple(sorted(cy))))
        classes[min(options)] = (s, es, cs, h, low, mate)
    details = []
    for s, es, cs, h, low, mate in classes.values():
        shapes[cs, h] += 1
        k = mate[low]
        both = parents(s, es, k, low, low)
        check(both[0] == both[1])
        # Test the original final argument on both nonmatched branches.
        others = [parents(s, es, a, mate[a], low) for a in BR if a not in (low, k)]
        check(all(after == 0 for before, after in others), s, es, cs, h, others)
        details.append((cs, h, both, sorted(others)))
    # The 10-cycle possibility in the supplied table is a size candidate only.
    # Its lone ab interior vertex plus the isolate give 2 links, but 3 are needed.
    check(set(shapes) == {((6, 6), 0), ((6,), 7), ((8,), 5)}, shapes)
    control = 0
    for s, es, cs, h in alternatives(14, 1, 1):
        if cs != (10,):
            continue
        middle = s[2]
        if any(y in (middle, middle ^ ALL) for y in s[-10:]):
            continue
        check(sum((y & middle) == middle for y in s) == 2)
        control += 1
    check(control == 48, control)
    print("10-cycle + order-3 path: all", control, "two-partition labelings fail a branch link.")
    print("Root 31: labeled support/edge types with a distinguished low branch:", len(feasible))
    print("After symmetry reduction:", len(classes), "classes.")
    print("Cycle orders, path order, matched branch, other branches.")
    print("Each pair gives parent assignments before/after the geodesic test.")
    for row in sorted(details):
        print(" ", row)


def distances(adj, start):
    d, count = {start: 0}, Counter({start: 1})
    q = deque([start])
    while q:
        node = q.popleft()
        for w in adj[node]:
            if w not in d:
                d[w] = d[node]+1
                q.append(w)
            if d[w] == d[node]+1:
                count[w] += count[node]
    return d, count


def odd_graph():
    # Generate by masks, with no input graph or certificate tables.
    verts = [m for m in range(128) if size(m) == 3]
    adj = {m: {w for w in verts if not m & w} for m in verts}
    edges = [frozenset((m, w)) for m, w in combinations(verts, 2) if not m & w]
    check(len(verts) == 35 and len(edges) == 70 and all(len(adj[v]) == 4 for v in verts))
    dg = {}
    for v in verts:
        d, ways = distances(adj, v)
        check(Counter(d.values()) == {0: 1, 1: 4, 2: 12, 3: 18})
        check(all(ways[x] == (2 if d[x] == 3 else 1) for x in verts))
        dg[v] = d
        # Check that the unused-parent step works at every root.
        branches = [adj[a]-{v} for a in sorted(adj[v])]
        outer = {x for x in verts if d[x] == 3}
        for x in outer:
            parent = adj[x] - outer
            for row in branches:
                if not (parent & row):
                    unused = row - set().union(*(adj[y] for y in adj[x] & outer))
                    check(len(unused) == 1)
                    z = next(iter(unused))
                    check(d[z] == 2 and d[x] == 3 and distances(adj, z)[0][x] == 3)
                    check(all(len(adj[z] & adj[u]) == 1 for u in parent))
    line = {e: {f for f in edges if e != f and e & f} for e in edges}
    hist = Counter()
    for idx, e in enumerate(edges):
        dist, _ = distances(line, e)
        for f in edges[idx+1:]:
            check(dist[f] == 1+min(dg[a][b] for a in e for b in f))
            hist[dist[f]] += 1
    check(hist == {1: 210, 2: 630, 3: 1575})
    print("Independent KG(7,3) check: 35 roots. Line distances:", dict(sorted(hist.items())))


if __name__ == "__main__":
    charges()
    quad()
    grid()
    components()
    selected_root()
    odd_graph()
    print("All finite tests passed.")

