"""Exact finite proof for the cycle lemma. Python 3, standard library.

A relation takes the state reported by a preceding cycle vertex on the
incoming edge to the state reported locally on the outgoing edge.
Composition is in walk order.  No bound on cycle length is used.
"""

from itertools import product
from collections import Counter

colors = "rbg"
states = tuple(product(colors, (1, 2, 3)))
D = (None,)
R = (("r", 3),)
U = tuple((("b", i), ("g", i)) for i in (1, 2, 3))
alphabet = (D, R) + U


def step(side):
    pairs = set()
    for (a, i), b, t in product(states, colors, side):
        # a enters and b leaves. The third incidence may be absent.
        word = (a, b) if t is None else (a, b, t[0])
        if word.count(a) == i or (t and word.count(t[0]) == t[1]):
            continue
        pairs.add(((a, i), (b, word.count(b))))
    return frozenset(pairs)


def compose(P, Q):
    return frozenset((x, z) for x, y in P for w, z in Q if y == w)


def degrees(P):
    # The root's stem color can be b by symmetry between b and g.
    out = set()
    for (a, i), (b, j) in P:
        word = (a, b, "b")
        if word.count(a) == i and word.count(b) != j:
            out.add(word.count("b"))
    return tuple(sorted(out))


def need(ok, *info):
    if not ok:
        raise AssertionError(info)


def tree_case(sides):
    for child_states in product(*sides):
        word = ("b",) + tuple(c for c, i in child_states)
        if all(word.count(c) != i for c, i in child_states):
            return True
    return False


def check():
    for n in range(3):
        for sides in product((R,) + U, repeat=n):
            need(tree_case(sides), "bridge tree", sides)
    A = tuple(map(step, alphabet))
    length2 = {compose(x, y) for x, y in product(A, repeat=2)}
    for P in length2:
        need(degrees(P), "triangle", P)
    length3 = {compose(P, Q) for P in length2 for Q in A}
    relations = set(length3)
    todo = list(length3)
    histogram = Counter()
    while todo:
        P = todo.pop()
        out = degrees(P)
        need(len(out) >= 2, "long cycle", P, out)
        histogram[out] += 1
        for Q in A:
            W = compose(P, Q)
            if W not in relations:
                relations.add(W)
                todo.append(W)
    print("One-step sizes in D R U1 U2 U3 order", [len(x) for x in A])
    print("Distinct products at length 2 and 3", len(length2), len(length3))
    print("Distinct products of length at least 3", len(relations))
    print("Root degree sets", sorted(histogram.items()))
    print("PASS")


if __name__ == "__main__":
    check()
