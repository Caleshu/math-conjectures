#!/usr/bin/env python3
"""A rank-free certificate of the strict dip, read from the exported tables.

Uses matroid ranks from the exact bases. No linear algebra over operator
spaces is needed. D here omits the common nonzero input rank.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

root = Path(__file__).resolve().parent
B = [int(x, 16) for x in (root / "bases.hex").read_text().splitlines()]
assert len(B) == len(set(B)) == 432 and all(x.bit_count() == 6 for x in B)
E = range(12)
I = range(5)
L = [(2*i, 2*i+1) for i in range(6)]
rk = [max((x & b).bit_count() for b in B) for x in range(4096)]
cl = [sum(1 << a for a in E if rk[x | (1 << a)] == rk[x])
      for x in range(4096)]
flats = [[x for x in range(4096) if cl[x] == x and rk[x] == d]
         for d in range(7)]
table = (root / "flats.tsv").read_text().splitlines()[1:]
assert [(int(d), int(f, 16)) for d, f, w in (s.split() for s in table)] == [
    (d, f) for d in range(7) for f in flats[d]]


def c(f, *labels):
    # Classical column at any complementary flat.
    return int(rk[f | sum(1 << a for a in set(labels))] == 6)


def step(f, a, u):
    return 0 if (f >> a) & 1 else u(cl[f | (1 << a)])


def mean(values):
    v = list(values)
    return sum(v, Q(0)) / len(v)


# One linear functional kills every classical first derivative, but not 1.
top_I = (1 << 10) - 1
graph = [f for f in flats[5] if f.bit_count() == 6]
other = [f for f in flats[5] if f.bit_count() == 8]
assert len(graph) == 32 and len(other) == 10


def test1(u):
    return (mean(u(f) for f in graph) - Q(1, 2)*u(top_I)
            - Q(5, 4)*mean(u(f) for f in other))


assert all(test1(lambda f: c(f, a)) == 0 for a in E)
assert test1(lambda f: 1) == Q(-3, 4)
flag = lambda f: int(f == top_I)
for f in flats[5]:
    assert 1 - sum(Q(1 if a < 10 else -1, 4)*c(f, a) for a in E) == Q(3, 2)*flag(f)
print("degree 1: all 12 classical columns vanish under test1, constant gives -3/4")

# On every rank-four row express each new coordinate and radial image
# as a fixed rational combination of classical pair columns.
for f in flats[4]:
    d = [c(f, *p) for p in L]
    pair = lambda i, j: mean(c(f, a, b) for a, b in product(L[i], L[j]))
    h = [pair(i, 5) - Q(d[5] + d[i], 2) for i in I]
    k = [sum(pair(i, j) for j in I if j != i) - d[i] - Q(sum(d[:5]), 2)
         for i in I]
    H = sum(h) / 2
    for a in E:
        i = a // 2
        image = mean(c(f, a, b) for b in L[5]) - Q(d[i], 2) if i < 5 else 0
        assert step(f, a, flag) == image
        for b in E:
            assert step(f, b, lambda y: c(y, a)) == c(f, a, b)
        if i < 5:
            upper, special = 2*h[i] + 2*k[i], 2*(image - h[i])
        else:
            upper, special = 4*H, 6*d[5]
        total = sum(c(f, a, b) for b in E)
        assert Q(total, 12-f.bit_count()) == Q(total, 8) + Q(upper, 24) + Q(special, 56)
    Vflag = sum(step(f, a, flag) for a in E)
    assert Q(Vflag, 12-f.bit_count()) == Q(Vflag, 8) + Q(4*H, 24) + Q(5*d[5], 56)
print("degree 2: exact classical expansions checked on all 196 output flats")

# Page 5 of the proof uses one-based pair indices. Here they start at 0.
t = {(0, 1): 1, (2, 3): 1, (0, 2): -1, (1, 3): -1}
assert all(sum(v for p, v in t.items() if i in p) == 0 for i in I)
x = lambda f: sum(v*c(f, 2*i, 2*j) for (i, j), v in t.items())
weights = {}
for f in flats[3]:
    if f & (3 << 10):
        continue
    missing = tuple(i for i in I if not f & (3 << (2*i)))
    if f.bit_count() == 3:
        weights[f] = Q(t.get(missing, 0), 8)
    else:
        assert f.bit_count() == 4
        weights[f] = Q(sum(t.get(p, 0) for p in combinations(missing, 2)), 2)


def test3(u):
    return sum(w*u(f) for f, w in weights.items())


for T in combinations(E, 3):
    assert test3(lambda f: c(f, *T)) == 0
Vx = {f: sum(step(f, a, x) for a in E) for f in flats[3]}
assert test3(lambda f: Vx[f]) == 0
witness = test3(lambda f: Q(Vx[f], 12-f.bit_count()) - Q(Vx[f], 9))
assert witness == Q(1, 18)
print("degree 3: all 220 classical triple columns vanish, radial witness gives", witness)
print("strict dip certified: delta[1] = 1 > delta[2] = 0 < delta[3]")
