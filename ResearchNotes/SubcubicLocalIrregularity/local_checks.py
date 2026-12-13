"""Verify the closed forms for every thread and the explicit lift formulas.

Python 3, standard library only. The recurrence extends paths by a vertex
of degree two. A repeated relation plus determinism gives all lengths.
All exterior colors and degrees are tested, even if repeated exterior
vertices would make some tuples inconsistent.
"""
from itertools import product
from collections import Counter


def require(statement, *info):
    if not statement:
        raise AssertionError(info)


C = (0,1,2)
S = list(product(C, (1,2,3)))


def edge(x, y):
    return x[0] == y[0] and x[1] != y[1]


def step(R):
    out = set()
    for (x, (a,i)), b, y in product(R, C, S):
        if i == (2 if a == b else 1) and edge((b,i), y):
            out.add((x,y))
    return out


def claimed(k, x, y):
    a,i = x
    b,j = y
    L = i != 2 and j != 2
    H = i != 1 and j != 1
    M = (i != 2 and j != 1) or (i != 1 and j != 2)
    if k == 1:
        return edge(x,y)
    if k == 2:
        return L if a == b else H
    if k == 3:
        return M and a != b
    if k == 4:
        return H or (L and a != b)
    return M if k % 2 else H or L


def region(ports, internal):
    """ports is a list of (inside vertex, actual exterior state) pairs.
    internal is a list of triples (inside vertex, inside vertex, color).
    """
    d = Counter()
    for u,(c,i) in ports:
        d[u,c] += 1
    for u,v,c in internal:
        d[u,c] += 1
        d[v,c] += 1
    for u,(c,i) in ports:
        require(d[u,c] != i, ports, internal, "at port", u,c)
    for u,v,c in internal:
        require(d[u,c] != d[v,c], ports, internal, "on edge", u,v,c)


def lifts(x, y):
    if x[1] == 2 or y[1] == 1:
        x,y = y,x
    a,i = x
    b,j = y
    require(i != 2 and j != 1 and a != b, x,y)
    (other,) = set(C) - {a,b}
    region([(0,x),(0,y)], [(0,1,a)])
    region([(0,x),(1,y)], [(0,1,a),(0,2,other),(1,2,other)])
    classes = Counter()
    for c,k in S:
        if k == 1:
            continue
        if c in (a,b):
            small = [(0,1,a),(0,2,other),(1,2,other)]
            classes["repeated"] += 1
        elif k == 2:
            small = [(0,1,a),(0,2,c),(1,2,c)]
            classes["third has 2"] += 1
        elif j == 2:
            small = [(0,2,a),(0,1,b),(1,2,b)]
            classes["second has 2"] += 1
        else:
            small = [(0,1,a),(1,2,b),(2,0,c)]
            classes["both have 3"] += 1
        region([(0,x),(1,y),(2,(c,k))], small)
    return classes


def main():
    R = {1: {(x,y) for x,y in product(S,repeat=2) if edge(x,y)}}
    for k in range(2,9):
        R[k] = step(R[k-1])
    for k in R:
        require(R[k] == {(x,y) for x,y in product(S,repeat=2) if claimed(k,x,y)},
                "thread table", k)
    require(R[7] == R[5] and R[8] == R[6], "two-step period")
    print("Thread relation sizes", [len(R[k]) for k in range(1,9)])
    for k in range(2,7):
        require(((0,3),(1,2)) in R[k], "theta", k)
        if k % 2 == 0:
            require(((0,2),(1,2)) in R[k], "final path", k)
    region([], [(0,1,0),(0,2,1),(0,3,2),(1,2,0),(2,3,1),(3,1,2)])
    counts = Counter()
    for x,y in R[3]:
        counts.update(lifts(x,y))
    print("Leaf and two-port triangle cases", len(R[3]))
    print("Three-port triangle cases", sorted(counts.items()))
    print("PASS")


if __name__ == "__main__":
    main()
