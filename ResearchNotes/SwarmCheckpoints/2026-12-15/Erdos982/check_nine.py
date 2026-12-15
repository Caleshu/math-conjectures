"""Exhaustive finite rank check for 'Nine opposite vertices'.

No third-party imports. Run with python3 -B check_nine.py.
All logical tests are necessary for an actual polygonal distance table.
"""
from itertools import product
from functools import lru_cache
from bisect import bisect_right


def lnds(seq):
    ends = []
    for item in seq:
        pos = bisect_right(ends, item)
        if pos == len(ends):
            ends.append(item)
        else:
            ends[pos] = item
    return len(ends)


def prune(graph):
    """Keep a superset of vertices and edges on directed cycles."""
    while True:
        incoming = {v for out in graph.values() for v in out}
        keep = {v for v in graph if v in incoming and graph[v]}
        if len(keep) == len(graph):
            return graph
        graph = {v: tuple(w for w in graph[v] if w in keep) for v in keep}


def rows(k, extra=0):
    length = 2*k + 1 + extra
    graph = {x: () for x in product(range(k), repeat=length)
             if lnds(x[1:]) <= k and lnds(x[-2::-1]) <= k}

    @lru_cache(None)
    def followers(left):
        def extend(y):
            i = len(y)
            if i == length:
                if y in graph:
                    yield y
                return
            # Every weak increase of the preceding row, within the
            # overlap, forces a strict increase of this row.
            lo = max((y[j]+1 for j in range(i)
                      if i < length-1 and left[j] <= left[i]), default=0)
            for a in range(lo, k):
                yield from extend(y+(a,))
        return tuple(extend(()))

    for x in graph:
        graph[x] = followers(x[1:])
    print('initial', k, extra, len(graph), sum(map(len, graph.values())))
    return prune(graph)


def rank_consistent(strip):
    """A pair of parallel blocks of s pins, m steps apart.

    Each pin has four labelled length variables. Identify the same
    distance seen from its two endpoints. Check for a strict cycle.
    """
    s = len(strip)
    dim = 8*s
    parent = list(range(dim))

    def root(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for i in range(s):
        for j in range(max(0, i-4), min(s, i+5)):
            a = root(8*i + strip[i][0][4+j-i])
            b = root(8*j + 4 + strip[j][1][4+i-j])
            parent[b] = a
    outgoing = {root(i): set() for i in range(dim)}
    for i in range(dim):
        if i % 4 != 3:
            a, b = root(i), root(i+1)
            if a == b:
                return False
            outgoing[a].add(b)
    finished = set()
    stack = set()

    def acyclic(a):
        if a in finished:
            return True
        if a in stack:
            return False
        stack.add(a)
        for b in outgoing[a]:
            if not acyclic(b):
                return False
        stack.remove(a)
        finished.add(a)
        return True

    return all(acyclic(x) for x in outgoing)


def paired(base):
    """At stage s the edges are strips of s+1 columns."""
    current = {((x, y),): tuple(((u, v),)
                               for u in base[x] for v in base[y])
               for x in base for y in base}
    trace = []
    for size in range(1, 7):
        current = prune({v: tuple(w for w in out
                                  if rank_consistent(v+(w[-1],)))
                         for v, out in current.items()})
        trace.append((len(current), sum(map(len, current.values())),
                      len({v[0][0] for v in current})))
        print('paired', size, *trace[-1], flush=True)
        if size < 6:
            current = {v+(w[-1],): tuple(w+(z[-1],) for z in current[w])
                       for v, out in current.items() for w in out}
    assert trace == [(5041, 12996, 71), (12996, 29584, 71),
                     (18478, 34014, 71), (4670, 7666, 71),
                     (124, 148, 16), (4, 4, 2)]
    A = tuple(map(int, '002131200'))
    B = tuple(map(int, '021323120'))
    assert {v[0][0] for v in current} == {A, B}
    for v, out in current.items():
        for w in out:
            for j in (0, 1):
                assert {v[0][j], w[0][j]} == {A, B}
    return current


if __name__ == '__main__':
    assert not rows(2)
    assert not rows(3)
    assert not rows(4, 1)
    graph = rows(4)
    print('cyclic core', len(graph), sum(map(len, graph.values())))
    assert (len(graph), sum(map(len, graph.values()))) == (71, 114)
    paired(graph)
    print('Only the two alternating words survive.')
