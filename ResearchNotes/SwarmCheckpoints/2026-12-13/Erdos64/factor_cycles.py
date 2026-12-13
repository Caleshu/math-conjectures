#!/usr/bin/env python3
"""Find and check a dyadic cycle in graphs with specified pentagon or heptagon factors.

Within a factor the labels are t*i,...,t*i+t-1 in cyclic order. The
remaining edges are a perfect matching. For t=7 the contracted graph
must be simple. The returned cycle is a vertex list with no repeated start.
No third-party packages are needed. Running this file checks the lemmas
and exercises the constructive algorithms on a deterministic sample.
"""
from itertools import product
from random import Random


def is_power(n):
    return n >= 4 and n & (n - 1) == 0


def distance(t, p, q):
    return min((p - q) % t, (q - p) % t)


def check_input(t, mate):
    n = len(mate)
    assert t in (5, 7) and n > 0 and n % t == 0
    seen = set()
    for x, y in enumerate(mate):
        assert 0 <= y < n and x != y and mate[y] == x
        if x // t == y // t:
            assert t == 5 and distance(t, x, y) > 1
        if x < y:
            pair = x // t, y // t
            assert t == 5 or pair not in seen
            seen.add(pair)


def check_cycle(t, mate, vertices):
    # Direct check on original vertices, independent of lifting decisions.
    assert is_power(len(vertices))
    assert len(set(vertices)) == len(vertices)
    assert all(0 <= u < len(mate) for u in vertices)
    for i, u in enumerate(vertices):
        v = vertices[i-1]
        assert (mate[u] == v or (u // t == v // t and
                (u - v) % t in (1, t - 1)))


def lift(t, edges):
    # An oriented edge is a pair of original vertices in two successive blocks.
    # A single chord is handled by the same formula.
    steps = []
    reachable = [1]
    for i, (v, _) in enumerate(edges):
        u = edges[i-1][1]
        assert u // t == v // t and u != v
        a = (v - u) % t
        steps.append((u, a))
        reachable.append((reachable[-1] << (1+a)) |
                         (reachable[-1] << (1+t-a)))
    s = 4
    while s <= t * len(edges) and not (reachable[-1] >> s) & 1:
        s *= 2
    if s > t * len(edges):
        return None
    pieces = []
    for i in reversed(range(len(edges))):
        u, a = steps[i]
        if s >= 1 + a and ((reachable[i] >> (s - 1 - a)) & 1):
            sign = 1
        else:
            a, sign = t - a, -1
        pieces.append([u - u % t + (u + j * sign) % t for j in range(a+1)])
        s -= a+1
    assert s == 0
    return [v for piece in reversed(pieces) for v in piece]


def find_cycle(t, mate):
    check_input(t, mate)
    initial = (0, mate[0])
    if initial[1] // t == 0:
        return lift(t, [initial])
    path = [initial]
    where = {0: 0, initial[1] // t: 1}
    # Heptagon order is reversed so that the four instructions read
    # backwards from the current vertex are a rotation of 1,2,2,3.
    schedule = (1, 1, 2) if t == 5 else (3, 2, 2, 1)
    while True:
        entry = path[-1][1]
        d = schedule[(len(path) - 1) % len(schedule)]
        closes = {}
        for sign in (1, -1):
            u = entry - entry % t + (entry + sign*d) % t
            v = mate[u]
            if v // t not in where:
                path.append((u, v))
                where[v // t] = len(path)
                break
            j = where[v // t]
            loop = path[j:] + [(u, v)]
            c = lift(t, loop)
            if c is not None:
                return c
            assert len(loop) in (3, 5)
            closes[len(loop)] = (u, v)
        else:
            # Both choices would close. The other perimeter uses four blocks.
            assert set(closes) == {3, 5}
            a, b = closes[3]
            perimeter = path[-4:-2] + [(b, a), closes[5]]
            result = lift(t, perimeter)
            assert result is not None
            return result


def direct_lengths(t, turns):
    # Independent Cartesian product for the small local arithmetic cases.
    return {sum(v) for v in product(*[(d+1, t-d+1) for d in turns])}


def hit(t, turns):
    return any(map(is_power, direct_lengths(t, turns)))


def local_checks():
    assert all(hit(5, v) for k in (2, 4) for v in product((1, 2), repeat=k))
    for t, schedule in ((5, [1, 1, 2]), (7, [1, 2, 2, 3])):
        for phase in range(len(schedule)):
            w = (schedule * 5)[phase:]
            for k in (4, 6, 7, 8):
                for h in range(1, (t+1)//2):
                    assert hit(t, w[:k-1]+[h])
            if t == 7:
                # Both candidate exits point back. At the common old block
                # the turn to the other path edge can have either orientation.
                for h, a in product(range(1, 4), repeat=2):
                    if hit(t, w[:2]+[h]) or hit(t, w[:4]+[a]):
                        continue
                    for sign in (-1, 1):
                        y = distance(t, w[2], sign*h)
                        if y:
                            assert hit(t, [distance(t, 0, 2*w[0]), y, w[3], a])
    print("Short closures and all simultaneous-return cases checked.")


def sample(t, nblocks, rng, simple=True):
    assert nblocks > t and nblocks % 2 == 0
    if not simple:
        while True:
            verts = list(range(t*nblocks))
            rng.shuffle(verts)
            if all(u//t != v//t or distance(t, u, v) > 1
                   for u, v in zip(verts[::2], verts[1::2])):
                mat = [None] * len(verts)
                for u, v in zip(verts[::2], verts[1::2]):
                    mat[u] = v
                    mat[v] = u
                return mat
    # t independent random bijections with no repeated pair give a simple
    # bipartite t-regular quotient. Small cases use a random cyclic family.
    b = nblocks // 2
    assert b >= t
    blocks = []
    for i in range(nblocks):
        ports = list(range(i*t, (i+1)*t))
        rng.shuffle(ports)
        blocks.append(ports)
    edges = {(i, b+(i+k) % b) for i in range(b) for k in range(t)}
    edges = sorted(edges)
    present = set(edges)
    for _ in range(5*len(edges)):
        i, j = rng.sample(range(len(edges)), 2)
        a, x = edges[i]
        c, y = edges[j]
        if (a, y) not in present and (c, x) not in present:
            present.remove((a, x))
            present.remove((c, y))
            present.update(((a, y), (c, x)))
            edges[i], edges[j] = (a, y), (c, x)
    mat = [None] * (nblocks*t)
    for i, j in edges:
        u, v = blocks[i].pop(), blocks[j].pop()
        mat[u] = v
        mat[v] = u
    return mat


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    local_checks()
    rng = Random(64)
    for t, simple in ((5, False), (5, True), (7, True)):
        checked, lengths = 0, set()
        for nblocks in (16, 30, 80, 156):
            for _ in range(32):
                mat = sample(t, nblocks, rng, simple)
                cycle = find_cycle(t, mat)
                check_cycle(t, mat, cycle)
                lengths.add(len(cycle))
                checked += 1
        print(f"factor {t}, simple quotient required by sampler {simple}, "
              f"checked {checked}, observed powers {sorted(lengths)}")


if __name__ == "__main__":
    main()
