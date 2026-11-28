"""Finite integer inequalities in the endpoint proof in ASTRA_RESULTS.md."""

from functools import cache
from math import comb, isqrt


def pairs(n):
    return n * (n - 1) // 2


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def strong(M, m):
    return pairs(M - 1) + 2 * (m - M)


def degree_bounds(M):
    """Edge bounds on all q-sets of a valid graph of minimum degree three."""
    s = M + 1
    n = 2 * M - 2
    edges = [0]
    for q in range(1, n + 1):
        degree = q - 1
        if q >= s:
            for d in range(2, q):
                bad = choose(q - 1 - d, s - 1) + d * choose(q - 1 - d, s - 2)
                if q * bad < choose(q, s):
                    degree = d - 1
                    break
        else:
            sufficient = 2
            for u in range(q, s):
                remaining = n - u
                radius = (remaining + 2).bit_length() - 1
                step = min(remaining, 2 * radius + 1)
                excess = u + step - s
                if excess <= 0:
                    continue
                protected = 2 * (u - q + 1)
                if protected + excess > q:
                    sufficient = q
                    break
                sufficient = max(sufficient, excess + 2)
            degree = min(degree, sufficient - 1)
        edges.append(min(pairs(q), edges[-1] + degree))
    return edges


@cache
def one_absent(q, p):
    """Edge bound for a good q-set in which order p is absent."""
    if p > q:
        return pairs(q)
    if p == q:
        return -1
    if p == 3:
        return q * q // 4
    if p == 4:
        return (q + isqrt(q * q * (4 * q - 3))) // 4
    n = 2 * p - 4
    if q <= n:
        return strong(p - 1, q)
    return pairs(q) * (pairs(p - 1) + p - 3) // pairs(n)


def absent(q, orders):
    bound = pairs(q)
    for p in orders:
        bound = min(bound, one_absent(q, p))
    g = 2
    while g < q and g + 1 in orders:
        g += 1
    return min(bound, q * (q - 1) // g)


def forced(q, edges, s):
    return {p for p in range(3, min(q, s - 3) + 1) if edges > one_absent(q, p)}


def split_bound(M, m, edges):
    """Bound every split into a largest good set of size <= M and its complement."""
    s = M + 1
    best = -1
    for a in range(3, M + 1):
        r = m - a
        if r < 3 or a < r <= M:
            continue
        cut = r if a == M else r - 2
        forbidden = set(range(a + 1, M + 1)) | set(range(3, s - a + 1))
        for ea in range(a, edges[a] + 1):
            other_orders = {s - p for p in forced(a, ea, s)}
            upper = min(edges[r], absent(r, forbidden | other_orders))
            for er in range(upper, r - 1, -1):
                first_orders = {s - p for p in forced(r, er, s)}
                if ea <= absent(a, first_orders):
                    best = max(best, ea + er + cut)
                    break
    return best


def verify():
    totals = [0, 0]
    margins = []
    for M in range(7, 128):
        edges = degree_bounds(M)
        worst = None
        for m in range(M + 2, 2 * M - 1):
            target = strong(M, m)
            bound = edges[m]
            split_needed = bound > target
            totals[int(split_needed)] += 1
            if split_needed:
                bound = min(bound, split_bound(M, m, edges))
            if bound > target:
                raise ValueError((M, m, bound, target))
            if worst is None or bound - target > worst:
                worst = bound - target
        margins.append(worst)
    print("degree bound:", totals[0], "split bound:", totals[1])
    print("maximum bound minus target:", max(margins))
    print("worst differences for M = 7 through 24:", margins[:18])


if __name__ == "__main__":
    verify()
