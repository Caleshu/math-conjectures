#!/usr/bin/env python3
"""Optional exact checks of the deformation in ProppTriangularMatchingContinuityDraft.md.

No external packages or files. Run with Python 3.9+ from any directory.
For each of the first six nonempty admissible triangles, compare two independent
computations of the first five coefficients of the normalized Pfaffian.
The C++ verifier handles the separate finite least-period certificate.
"""

from fractions import Fraction as Q
from functools import lru_cache

ORDER = 4
HALF = Q(1, 2)


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def matrix(n, m, entry):
    return [[entry(i, j) for j in range(m)] for i in range(n)]


def transpose(a):
    return list(map(list, zip(*a)))


def multiply(a, b):
    bt = transpose(b)
    return [[sum(u * v for u, v in zip(row, col) if u and v)
             for col in bt] for row in a]


def linear(terms):
    terms = list(terms)
    n, m = len(terms[0][1]), len(terms[0][1][0])
    return matrix(n, m, lambda i, j: sum(c * a[i][j] for c, a in terms))


def identity(n):
    return matrix(n, n, lambda i, j: int(i == j))


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def convolution(a, b):
    return [sum(a[j] * b[i-j] for j in range(i+1)) for i in range(ORDER+1)]


def pfaffian(series):
    """Pfaffian via subset expansion in Q[z]/(z^(ORDER+1))."""
    @lru_cache(None)
    def expand(indices):
        if not indices:
            return [1] + [0] * ORDER
        coeff = [0] * (ORDER+1)
        i = indices[0]
        for pos in range(1, len(indices)):
            j = indices[pos]
            entry = [a[i][j] for a in series]
            rest = expand(indices[1:pos] + indices[pos+1:])
            sign = 1 if pos % 2 else -1
            coeff = [x+sign*y for x, y in zip(coeff, convolution(entry, rest))]
        return coeff
    return expand(tuple(range(len(series[0]))))


def integral(x, lower_bound):
    return (Q(x) / Q(2)**lower_bound).denominator == 1


def matching_counts(n):
    """Unsigned frontier recursion. Each affected edge has weight z-1.

    At z=2 the weight is 1. Every term has positive physical Pfaffian
    sign, so its weight away from 2 is a product of the changed ratios.
    This computation uses no boundary matrices or formal determinants.
    """
    size = n * (n+1) // 2
    shift = (n+1) // 4
    degree = shift + ORDER
    later = [[] for _ in range(size)]
    for r in range(1, n+1):
        for i in range(r):
            u = r*(r-1)//2 + i
            if i+1 < r:
                later[u].append((u+1, r % 2 == 0))
            if r < n:
                later[u].append((u+r, False))
                later[u].append((u+r+1, r % 2 == 0))

    @lru_cache(None)
    def visit(mask):
        if not mask:
            return 1, (1,) + (0,)*degree
        bit = mask & -mask
        u = bit.bit_length()-1
        total, coeff = 0, [0]*(degree+1)
        for v, changed in later[u]:
            if not (mask >> v) & 1:
                continue
            ways, sub = visit(mask ^ bit ^ (1 << v))
            total += ways
            for j, x in enumerate(sub):
                if changed:
                    coeff[j] -= x
                    if j:
                        coeff[j] += sub[j-1]
                else:
                    coeff[j] += x
        return total, tuple(coeff)

    total, coeff = visit((1 << size)-1)
    check(not any(coeff[:shift]), "low weights before normalization")
    visit.cache_clear()
    return total, list(coeff[shift:])


def rows(n, s):
    """Generate a seed to row n+1 by the divided difference (11)."""
    current = matrix(n+1, n+1, lambda i, j:
                     (int(i < s) + int(j < s) - 1) if s-1 <= i+j <= n else 0)
    yield current
    for _ in range(ORDER+1):
        out = matrix(n+1, n+1, lambda i, j: 0)
        for i in range(n+1):
            for j in range(n+1-i):
                v = current[i][j]
                if not v:
                    continue
                if (i+j) % 2:
                    terms = [(i+2, j, v), (i, j+2, -v), (i+2, j+1, -v)]
                else:
                    terms = [(i, j+1, v)]
                for a, b, c in terms:
                    if a+b <= n+1:
                        # (y^a - x^a) y^b / (x-y)
                        for k in range(a):
                            out[k][a+b-1-k] -= c
        for i in range(n+1):
            for j in range(n+1-i):
                if i:
                    out[i][j] += out[i-1][j]
                if j:
                    out[i][j] += out[i][j-1]
                if i and j:
                    out[i][j] -= out[i-1][j-1]
        current = out
        yield current


def boundary(n):
    """Compare (11) with every interior equation, and both versions of B."""
    u = [matrix(n, n, lambda i, j: 0) for _ in range(ORDER+2)]
    b = [matrix(n, n, lambda i, j: 0) for _ in range(ORDER+2)]
    for s in range(1, n+1):
        data = list(rows(n, s))
        for a, f in enumerate(data):
            def value(r, i, perturb=0):
                if r <= i or i < 0 or a < perturb:
                    return 0
                return data[a-perturb][i][r-1-i]

            for r in range(1, n+2):
                rhs = (int(r == s)-int(r == s+1)) if not a else 0
                lhs = value(r, r-1)-value(r-1, r-2)
                if r % 2:
                    lhs += value(r-1, r-2, 1)
                check(lhs == rhs, "right-edge normalization (9)")
            for r in range(1, n+1):
                for i in range(r):
                    defect = (value(r, i+1)-value(r, i-1)
                              -value(r-1, i)+value(r-1, i-1))
                    down = value(r+1, i)-value(r+1, i+1)
                    if r % 2:
                        defect -= value(r-1, i-1, 1)
                    else:
                        defect += value(r, i-1, 1)-value(r, i+1, 1)
                        down += value(r+1, i+1, 1)
                    check(defect == -down, "interior equation and (16)")
                    if r == n:
                        b[a][i][s-1] = defect
                        u[a][i][s-1] = f[i][n-1-i]
    return u, b


def inverse_lift(n):
    d = (n+1)//2
    if n % 2 == 0:
        return matrix(d, d, lambda i, j: int(i < j)-int(i > j))
    jmat = matrix(d, d, lambda i, j: 0)

    def wedge(i, j, weight=1):
        jmat[i-1][j-1] += weight
        jmat[j-1][i-1] -= weight

    for i in (1, 2):
        for j in range(2, d+1):
            wedge(i, j, 2 if i == d else 1)
    for i in range(2, d, 2):
        wedge(i, i+1)
        for k in (i, i+1):
            wedge(k, i+2, 2 if i+2 == d else 1)
    return jmat


def formal(n):
    d = (n+1)//2
    u, b = boundary(n)
    e = matrix(n, d, lambda i, j: int(i == j or i == n-1-j))
    et = transpose(e)
    rev = identity(n)[::-1]
    check(b[0] == linear([(1, rev), (-1, identity(n))]), "B_0")
    check(multiply(u[0], e) == e and u[0][::-1] == u[0], "U_0")
    w = [linear([(HALF, x), (-HALF, x[::-1]), (HALF, y), (HALF, y[::-1])])
         for x, y in zip(b, u)]
    winv = [linear([(HALF, rev), (HALF, u[0])])]
    check(multiply(w[0], winv[0]) == identity(n), "W_0 inverse")
    for i in range(1, ORDER+2):
        sub = linear((-1, multiply(w[j], winv[i-j])) for j in range(1, i+1))
        winv.append(multiply(winv[0], sub))
    # 2 G' = G tr(W^{-1} W').
    t = [sum((j+1)*trace(multiply(winv[i-j], w[j+1])) for j in range(i+1))
         for i in range(ORDER)]
    g = [1]
    for i in range(1, ORDER+1):
        g.append(Q(sum(t[j]*g[i-1-j] for j in range(i)), 2*i))
        check(integral(g[i], -4*i), "G denominator")
    r = []
    for i in range(ORDER+1):
        a = linear((1, multiply(b[j], winv[i+1-j])) for j in range(i+2))
        a = multiply(multiply(et, a), e)
        check(a == linear([(-1, transpose(a))]), "R skew")
        check(all(integral(x, -2*i) for row in a for x in row), "R denominator")
        r.append(a)

    def leading(i, j):
        if i == j:
            return 0
        if i > j:
            return -leading(j, i)
        return (n-1)//2 - j//2 + ((j+1) % 2)*(2*(i+1)-j)

    predicted = multiply(multiply(et, matrix(n, n, leading)), e)
    check(predicted == r[0], "explicit leading form (6)")
    jmat = inverse_lift(n)
    check(pfaffian([jmat]+[matrix(d, d, lambda i, j: 0) for _ in range(ORDER)])
          == [1]+[0]*ORDER, "Pf(J)")
    a = [multiply(jmat, x) for x in r]
    a[0] = linear([(1, a[0]), (-1, identity(d))])
    check(all(integral(x, 1) for row in a[0] for x in row), "J D modulo 2")

    # Q(z,t) from traces of powers of A(z)=J R(z)-I, without Pfaffians.
    zero = matrix(d, d, lambda i, j: 0)
    power = [identity(d)] + [zero]*ORDER
    traces = []
    q = [[1] + [0]*ORDER]
    for k in range(1, d//2+2):
        power = [linear((1, multiply(power[h], a[i-h])) for h in range(i+1))
                 for i in range(ORDER+1)]
        traces.append([trace(x) for x in power])
        coeff = [0]*(ORDER+1)
        for j in range(k):
            product = convolution(traces[j], q[k-1-j])
            coeff = [x+(-1)**j*y for x, y in zip(coeff, product)]
        q.append([Q(x, 2*k) for x in coeff])
        check(all(integral(x, k-3*b) for b, x in enumerate(q[k])), "Q denominator")
    check(not any(q[-1]), "excess t-degree")
    qsum = list(map(sum, zip(*q)))
    check(qsum == [(-1)**(d//2)*x for x in pfaffian(r)], "Pf(R) sign in (28)")
    return convolution(g, qsum)


def main():
    expected = {3: 2, 4: 6, 7: 2196, 8: 37004, 11: 2317631400, 12: 216893681800}
    for n, known in expected.items():
        count, coeff = matching_counts(n)
        check(count == known, "exact published count")
        check(coeff == formal(n), "matching polynomial versus formal trace expansion")
        print(f"n={n:2d}, count={count}, normalized coefficients {coeff}")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
