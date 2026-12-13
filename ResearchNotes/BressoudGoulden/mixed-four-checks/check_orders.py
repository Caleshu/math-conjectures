#!/usr/bin/env python3
"""Exact last-order envelope for mixed four-blocks, using Python integers.

Usage: python3 check_orders.py [--first 4] [--last 49] [--one] [--rows]
--one limits the run to u=1,t=0.  --rows gives the full interval table.
No inputs, packages or files are needed.  Time is dominated by the largest n.
"""
from argparse import ArgumentParser
from itertools import permutations
from math import factorial


def require(test, msg):
    if not test:
        raise ArithmeticError(msg)


def local_orders():
    # Enumerate all 64 labeled tournaments. Strong iff each out-reach is full.
    pairs = [(i, j) for i in range(4) for j in range(i)]
    hist = set()
    strong = 0
    for mask in range(64):
        arcs = {(j, i) if mask >> k & 1 else (i, j)
                for k, (i, j) in enumerate(pairs)}
        reaches = [{v} for v in range(4)]
        for _ in range(3):
            for s in reaches:
                s.update({j for i, j in arcs if i in s})
        if all(len(s) == 4 for s in reaches):
            strong += 1
            hist.add(histogram(4, arcs))
    require(strong == 24 and hist == {(0, 1, 6, 10, 6, 1, 0)}, (strong, hist))
    tri = histogram(3, {(0, 1), (1, 2), (2, 0)})
    require(tri == (0, 3, 3, 0), tri)
    print("24 labeled strong fours and the directed triangle have the stated order counts.")


def histogram(m, arcs):
    h = [0] * (m * (m - 1) // 2 + 1)
    for order in permutations(range(m)):
        pos = {v: j for j, v in enumerate(order)}
        h[sum(pos[i] < pos[j] for i, j in arcs)] += 1
    return tuple(h)


def uniform(p, width, step=1):
    # p times 1 + q^step + ... + q^((width-1)*step).
    r = p + [0] * ((width - 1) * step)
    for j in range(width * step, len(r)):
        r[j] -= p[j - width * step]
    for j in range(step, len(r)):
        r[j] += r[j - step]
    return r


def unif_div(p, width, step):
    # Invert uniform(). Check the remainder even on a padded or signed input.
    size = len(p) - (width - 1) * step
    require(size > 0, "invalid length")
    r = p[:]
    for j in range(step, len(r)):
        r[j] -= p[j - step]
    for j in range(width * step, len(r)):
        r[j] += r[j - width * step]
    require(not any(r[size:]), "nonexact uniform division")
    return r[:size]


def four_step(f):
    # z=q^2. Multiply by (1+4z+z^2) / ((1+z+z^2)(1+z^2)).
    a = unif_div(unif_div(f, 3, 2), 2, 4)
    r = a + [0] * 4
    for j, x in enumerate(a):
        r[j+2] += 4*x
        r[j+4] += x
    return r


def difference(p):
    return [x-y for x, y in zip(p+[0], [0]+p)]


def extremes(p, r):
    # Min and max of q^(3i)*p, i=0..r.  Zero padding at BOTH ends.
    pad = [0] * (3*r)
    pp = pad + p + pad
    lo, hi = [], []
    for j in range(len(p)+3*r):
        w = pp[j:j+3*r+1:3]
        lo.append(min(w))
        hi.append(max(w))
    return lo, hi


def bare_envelopes(n, b):
    # The result is not multiplied by W yet. None allows every b at once.
    size = n*n + 2*n + 3
    L, U, V = ([0]*size for _ in range(3))
    d = [1]
    for j in range(1, n+1):
        d = uniform(d, 2*j-1)
    word_count = 0
    for k in range(n+1):
        m = n-k
        require(len(d)-1 == n*n-m and min(d) >= 0, ("D", n, k))
        word_count += factorial(n)*sum(d)
        a, c = (0, m) if b is None else (max(0, b-k), min(m, b))
        offset = k+3*a
        p = difference(d)
        low, high = extremes(p, c-a)
        _, concavity = extremes(difference(p), c-a)
        for data, target in ((low, L), (high, U), (concavity, V)):
            require(len(data)+offset <= size, ("support", n, k, b))
            for j, val in enumerate(data, offset):
                target[j] += val
        if m:
            d = uniform(unif_div(d, 2*m-1, 1), 2*m)
    require(word_count == factorial(2*n+1)//(2**n), ("mass", n))
    return L, U, V


def test(n, b, t, u, poly):
    # poly is divided by 3^t q^(2(t+u)), common to all three envelopes.
    L, U, V = poly
    length = 2*n*n+n+3-4*(t+u)
    require(len(L) == len(U) == len(V) == length, ("degree", n, t, u))
    A = next((i for i, v in enumerate(L) if v < 0), length)
    Z = next((i for i in range(length-1, -1, -1) if U[i] > 0), -1)
    for i in range(A+1, Z+1):
        require(V[i] <= 0, ("positive second difference bound", n, b, t, u, A, Z, i))
    return A, Z, sum(v == 0 for v in V[A+1:Z+1])


def certificates(n, one):
    bs = range(n+1) if n <= 13 else [None]
    for b in bs:
        # Multiply by C. Each exact division is justified by the block sizes.
        triple = bare_envelopes(n, b)
        for j in range(2, n+1):
            triple = [uniform(f, j, 2) for f in triple]
        for u in range(1, 1+(1 if one else n//4)):
            triple = [four_step(f) for f in triple]
            current = triple
            for t in range(1+(0 if one else (n-4*u)//3)):
                if t:
                    current = [unif_div(f, 3, 2) for f in current]
                A, Z, zero = test(n, b, t, u, current)
                yield b, t, u, A, Z, zero


def main():
    opt = ArgumentParser(description=__doc__)
    opt.add_argument("--first", type=int, default=4)
    opt.add_argument("--last", type=int, default=49)
    opt.add_argument("--one", action="store_true")
    opt.add_argument("--rows", action="store_true")
    args = opt.parse_args()
    if not 4 <= args.first <= args.last <= 49:
        opt.error("require 4 <= first <= last <= 49")
    local_orders()
    print("n  triples  tests  max_width  V_entries  V_zeros")
    if args.rows:
        print("# row n b t u A Z zeros   (* means all b)")
    counts = [0]*4
    for n in range(args.first, args.last+1):
        rows = list(certificates(n, args.one))
        if args.rows:
            for b, t, u, A, Z, zero in rows:
                print("row", n, "*" if b is None else b, t, u, A, Z, zero)
        triples = len({r[1:3] for r in rows})
        expected = 1 if args.one else sum(1+(n-4*u)//3 for u in range(1, 1+n//4))
        require(triples == expected and len(rows) == expected*(n+1 if n <= 13 else 1),
                ("coverage", n))
        widths = [max(0, r[4]-r[3]) for r in rows]
        zeros = sum(r[5] for r in rows)
        print(n, triples, len(rows), max(widths), sum(widths), zeros, flush=True)
        for j, value in enumerate((triples, len(rows), sum(widths), zeros)):
            counts[j] += value
    print("PASS: triples=%d tests=%d V_entries=%d V_zeros=%d" % tuple(counts))


if __name__ == "__main__":
    main()
