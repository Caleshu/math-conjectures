"""Structural regression examples, independent output checks, and edge cases.

No range of graph orders is searched. The examples are built from the cases
in the proof. Two trees below test the geometry of the double exchange.
"""
from collections import Counter
from itertools import combinations
import construct as c


def edges_of(*paths):
    return [(u,v) for p in paths for u,v in zip(p,p[1:])]


def named(*paths):
    """Relabel vertices with consecutive numbers in order of appearance."""
    pairs = edges_of(*paths)
    convert = dict.fromkeys(u for p in paths for u in p)
    convert = {u:i for i,u in enumerate(convert)}
    return len(convert), [(convert[u],convert[v]) for u,v in pairs], convert


def independent(n, pairs, witness):
    """Split by color and check ordinary degrees, ignoring construction states."""
    expected = {tuple(sorted(uv)) for uv in pairs}
    assert len(expected) == len(pairs)
    assert set(witness) == expected
    assert set(witness.values()) <= {0,1,2}
    for k in (0,1,2):
        part = [edge for edge,value in witness.items() if value == k]
        d = [0]*n
        for u,v in part:
            d[u] += 1
            d[v] += 1
        assert all(d[u] != d[v] for u,v in part)


def example(title, n, pairs, positive=True):
    pairs = list(pairs)
    answer = c.coloring(n, pairs)
    if positive:
        assert answer is not None, title
        independent(n, pairs, answer)
    else:
        assert answer is None, title
    print("ok", title, n, len(pairs), "witness" if positive else "no coloring")


def labeled(title, *paths):
    n, pairs, _ = named(*paths)
    example(title, n, pairs)


def cycle(k, start=0):
    return list(range(start,start+k)) + [start]


def arm(i, length):
    return ['u'] + [(i,k) for k in range(1,length)] + ['v']


def main():
    example("isolated vertex", 1, [])
    example("lone edge", 2, [(0,1)], False)
    example("odd path", 6, edges_of(list(range(6))), False)
    example("odd cycle", 7, edges_of(cycle(7)), False)
    example("even cycle", 6, edges_of(cycle(6)))
    example("long cycle with attached cycles", 272,
            edges_of(cycle(256), [12,256], cycle(3,256),
                     [258,259], cycle(13,259)))
    example("complete graph", 4, combinations(range(4),2))
    labeled("triangle with common exterior vertex", arm(1,1), arm(2,2), arm(3,2))
    labeled("triangle and long exterior path", arm(1,1), arm(2,2), arm(3,117))
    labeled("triangle with two exterior neighbors", arm(1,3), arm(2,3), arm(3,3),
            [(2,1),'new',(2,2)])
    labeled("three ports with a repeated neighbor", "abcd", "ac", "bd", "aed")
    labeled("triangular prism", "abca", "defd", "ad", "be", "cf")
    labeled("leaf reduction", arm(0,3), arm(1,3), arm(2,4), [(2,2),'l'])
    labeled("bridge between noncacti", "abca", "bdc", "efge", "fhg", "ae")
    labeled("bridge with a rooted path", "abca", "bdc", "aef")
    labeled("bridge with a rooted triangle", "abca", "bdc", "aefge")
    example("complete bipartite cubic graph", 6,
            [(a,b) for a in range(3) for b in range(3,6)])
    labeled("cycle remainder", "sa", "sc", "se", "abcdefa")
    n, k = 101, 17
    example("generalized Petersen", 2*n,
            edges_of(cycle(n)) + [(i,n+i) for i in range(n)]
            + [(n+i,n+(i+k)%n) for i in range(n)])
    final_case()
    branch_case(True)
    branch_case(False)
    print("PASS")


def final_case():
    n, pairs, idx = named("se","te","sm","tn","sf","tf","eamnqf")
    g = c.graph(n,pairs)
    removed = {idx['s'],idx['t']}
    assert c.marks_attempt(g, removed) is None
    witness = c.final_path(g, removed)
    independent(n, pairs, witness)
    example("two middle terminals and two even tails", n, pairs)


def branch_case(immediate):
    if immediate:
        # In T the median for r is w, and in T' it is p.
        paths = ["sa","rc","tA","vw","vAYQa","vBb","wCc","wpxqd",
                 "sb","sx","rp","rY","td","tb"]
        first, second = 'w', 'p'
    else:
        # p is the distant terminal of r. In T' a second internal
        # branch x appears on the unchanged median-to-p path.
        paths = ["sa","rc","te","vw","wpxh","hj","vAa","vBb","wEe",
                 "hFf","jCc","jDd","sb","sx","rp","rd","tf","ta"]
        first, second = 'j', 'j'
    n, pairs, idx = named(*paths)
    g = c.graph(n,pairs)
    S = {idx[v] for v in "srt"}
    assert not c.bridges(g)
    assert all(not (g[a] & g[b]) for a,b in pairs)
    h = c.sub(g, g.keys()-S)
    assert len(c.edges(h)) == len(h)-1
    S1 = S - {idx['s']} | {idx['v']}
    assert S1 in list(c.exchanges(g,S))
    for removed, median in ((S,first), (S1,second)):
        assert (removed-{idx['r']} | {idx[median]}) in list(c.exchanges(g,removed))
    if not immediate:
        h1 = c.sub(g, g.keys()-S1)
        for t, required in ((h,1),(h1,2)):
            trail = c.path(t,idx['j'],idx['p'])
            assert sum(len(t[v]) == 3 for v in trail[1:-1]) == required
    example("second star with " + ("immediate" if immediate else "distant") +
            " terminal", n, pairs)


if __name__ == "__main__":
    main()
