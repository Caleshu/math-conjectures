#!/usr/bin/env python3
"""Independent exact test using bases, squarefree monomials and word images.

No binary linear algebra or flat enumeration. Python 3.10+ standard library.
The basis rule uses labels 0,1 for pair 1 through 10,11 for pair 6.
"""
import argparse
from itertools import combinations, product
from math import gcd, lcm


def bases_by_rule():
    # The exceptional pair 6 has Python index 5.
    for missing in range(5):
        for doubled in range(6):
            if doubled == missing:
                continue
            remaining = sorted(set(range(6)) - {missing, doubled})
            for signs in product(range(2), repeat=4):
                entries = [2*doubled, 2*doubled+1]
                entries += [2*i+s for i, s in zip(remaining, signs)]
                yield tuple(sorted(entries))
    for signs in product(range(2), repeat=6):
        if sum(signs[:5]) % 2 == 1:
            yield tuple(2*i + s for i, s in enumerate(signs))


def primitive(u):
    g = gcd(*u)
    if not g:
        return None
    if next(x for x in u if x) < 0:
        g = -g
    return tuple(x // g for x in u)


def next_words(words, support, target, weighted):
    """Every distinct nonzero word up to scalar, with no rank pruning.

    On independent monomial T, the coordinate output at a is the input
    at T union {a} if a is new, and zero otherwise. The radial output is
    proportional to the mean of these entries over independent extensions.
    """
    index = {s: i for i, s in enumerate(support)}
    columns = [[] for _ in range(12)]
    allowed = []
    for row, t in enumerate(target):
        ext = []
        for a in range(12):
            if a not in t:
                j = index.get(tuple(sorted(t + (a,))))
                if j is not None:
                    columns[a].append((row, j))
                    ext.append(j)
        assert ext
        allowed.append(ext)
    common = lcm(*(len(inds) for inds in allowed))
    result = set()
    for w in words:
        for column in columns:
            u = [0] * len(target)
            for i, j in column:
                u[i] = w[j]
            result.add(primitive(u))
        if weighted:
            # Omit only the common nonzero input degree and clear denominators.
            u = [sum(w[j] for j in ix) * (common // len(ix)) for ix in allowed]
            result.add(primitive(u))
    result.discard(None)
    return result


def gram_rank(words):
    """Exact rank via symmetric fraction-free elimination on a Gram matrix.

    Repeated monomial rows can be discarded without changing rank. Select
    the smaller side for the Gram product. A zero diagonal in a positive
    semidefinite Schur complement forces the whole row to vanish.
    """
    rows = sorted(set(zip(*sorted(words))))
    a = rows if len(rows) <= len(words) else list(zip(*rows))
    n = len(a)
    gram = [[sum(x*y for x, y in zip(s, t)) for t in a] for s in a]
    rank, previous = 0, 1
    for k in range(n):
        row = gram[k]
        pivot = row[k]
        if not pivot:
            assert not any(row[k:])
            continue
        assert pivot > 0
        for i in range(k+1, n):
            g = gram[i]
            for j in range(i, n):
                q, rem = divmod(pivot*g[j] - row[i]*row[j], previous)
                assert rem == 0
                g[j] = gram[j][i] = q
        previous = pivot
        rank += 1
    return rank


def compute(B, weighted):
    support = B
    words = {(1,) * len(B)}
    profile = [1]
    for d in range(5, -1, -1):
        target = sorted({t for s in support for t in combinations(s, d)})
        words = next_words(words, support, target, weighted)
        profile.append(gram_rank(words))
        print(f"{6-d:>2}  {len(target):>9}  {len(words):>11}  {profile[-1]:>4}")
        support = target
    return profile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bases", action="store_true")
    args = parser.parse_args()
    B = sorted(bases_by_rule())
    assert len(B) == len(set(B)) == 432
    assert all(len(set(b)) == 6 for b in B)
    if args.bases:
        for mask in sorted(sum(2**a for a in s) for s in B):
            print(f"{mask:03x}")
        return
    # Verify basis exchange directly from the list, including simplicity.
    family = {frozenset(s) for s in B}
    assert all(any({i, j} <= b for b in family)
               for i, j in combinations(range(12), 2))
    for s in family:
        for t in family:
            for i in s - t:
                assert any((s - {i}) | {j} in family for j in t - s)
    print("Basis exchange and simplicity checked for", len(B), "bases")
    print("Coordinate words")
    print(" k  monomials  word images  rank")
    h0 = compute(B, False)
    print("Coordinate and radial words")
    print(" k  monomials  word images  rank")
    hb = compute(B, True)
    delta = [b-a for a, b in zip(h0, hb)]
    print("h0    ", h0)
    print("hbeta ", hb)
    print("defect", delta)
    assert h0 == h0[::-1] and delta[1] > delta[2] < delta[3]


if __name__ == "__main__":
    main()
