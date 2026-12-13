#!/usr/bin/env python3
"""Exact flat-coordinate check of the twelve-element defect example.

Python 3.10+ standard library.  Run with --bases or --flats to print
the complete corresponding list.  Bit 2*i+b labels (i+1,b), i=0,...,5.
All ranks of operator spaces are over Q. Only the matroid is binary.
"""
from argparse import ArgumentParser
from collections import Counter
from math import factorial, gcd, lcm

# Least significant bit is the new coordinate. The projected vectors
# are 1, 2, 4, 8, 15, 16, respectively.
V = (2, 3, 4, 5, 8, 9, 16, 17, 30, 31, 32, 33)
N, R = len(V), 6
FULL = (1 << N) - 1
BITS = tuple(1 << i for i in range(N))


def bits(x):
    while x:
        b = x & -x
        yield b
        x ^= b


def geometry():
    assert len(set(V)) == N and 0 not in V
    rk, cl = [], []
    layers = [[] for _ in range(R + 1)]
    basis_count = Counter()
    bases = []
    for s in range(1 << N):
        space = {0}
        for b in bits(s):
            a = V[b.bit_length() - 1]
            space |= {x ^ a for x in space}
        j = len(space).bit_length() - 1
        assert len(space) == 1 << j
        f = sum(b for b, a in zip(BITS, V) if a in space)
        rk.append(j)
        cl.append(f)
        if s == f:
            layers[j].append(f)
        if s.bit_count() == j:
            basis_count[f] += 1
            if j == R:
                bases.append(s)
    assert rk[FULL] == R
    assert all(rk[a | b] == 2 for a in BITS for b in BITS if a != b)
    beta = {f: factorial(rk[f]) * basis_count[f] for f in set(cl)}
    assert all(beta.values())
    return rk, cl, layers, beta, bases


def independent_columns(columns):
    """Primitive integer column elimination, retaining original columns."""
    pivots, original = {}, []
    for u in columns:
        v = u[:]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                g = gcd(*v)
                pivots[i] = [a // g for a in v]
                original.append(u)
                break
            w = pivots[i]
            g = gcd(w[i], v[i])
            a, b = w[i] // g, v[i] // g
            for j in range(i, len(v)):
                v[j] = a * v[j] - b * w[j]
            if abs(a) > 1:
                g = gcd(*v)
                if g > 1:
                    v = [x // g for x in v]
    return original


def maps(j, cl, layers, beta):
    """Matrices in the original e_X basis, cleared of denominators.

    The coordinate maps share a scalar L, with L divisible by beta[Y].
    The radial map has scalar L*K, where K is divisible by every s(X).
    """
    src, out = layers[j], layers[j - 1]
    index = {f: i for i, f in enumerate(src)}
    L = lcm(*(beta[f] for f in src))
    K = lcm(*(N - f.bit_count() for f in out))
    coord = [[] for _ in range(N)]
    radial = []
    for i, x in enumerate(out):
        s = N - x.bit_count()
        frequencies = Counter()
        for b in bits(FULL ^ x):
            y = cl[x | b]
            assert x & y == x and y in index
            coef = beta[x] * (L // beta[y])
            coord[b.bit_length() - 1].append((i, index[y], coef))
            frequencies[y] += 1
        for y, m in frequencies.items():
            coef = beta[x] * (L // beta[y]) * j * m * (K // s)
            radial.append((i, index[y], coef))
    test = [0] * len(out)
    for i, h, a in radial:
        test[i] += a * beta[src[h]]
    assert test == [L * K * j * beta[x] for x in out]
    return coord, radial


def propagate(operators, columns, dim):
    for op in operators:
        for col in columns:
            image = [0] * dim
            for i, j, a in op:
                image[i] += a * col[j]
            g = gcd(*image)
            if g:
                yield [a // g for a in image]


def hilbert(cl, layers, beta, weighted):
    cols = [[beta[FULL]]]
    result = [len(cols)]
    for j in range(R, 0, -1):
        ops, radial = maps(j, cl, layers, beta)
        if weighted:
            ops.append(radial)
        cols = independent_columns(propagate(ops, cols, len(layers[j-1])))
        result.append(len(cols))
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--bases", action="store_true")
    parser.add_argument("--flats", action="store_true")
    args = parser.parse_args()
    rk, cl, layers, beta, bases = geometry()
    if args.bases:
        for mask in bases:
            print(f"{mask:03x}")
    if args.flats:
        print("rank\tmask_hex\tordered_bases")
        for layer in layers:
            for f in layer:
                print(f"{rk[f]}\t{f:03x}\t{beta[f]}")
    if args.bases or args.flats:
        return
    print("Binary representation, ordered-basis weights, integer elimination")
    print("Bases", len(bases))
    print("Flats by rank", [len(layer) for layer in layers])
    h0 = hilbert(cl, layers, beta, False)
    hb = hilbert(cl, layers, beta, True)
    defect = [b - a for a, b in zip(h0, hb)]
    print("h0    ", h0)
    print("hbeta ", hb)
    print("defect", defect)
    assert h0 == h0[::-1]
    assert all(0 <= a <= b <= len(layers[R-k])
               for k, (a, b) in enumerate(zip(h0, hb)))
    assert defect[1] > defect[2] < defect[3]


if __name__ == "__main__":
    main()
