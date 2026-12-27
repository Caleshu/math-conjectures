#!/usr/bin/env python3
"""Check injective and weak antimagic counts on a star with one edge subdivided.

Python 3.9+ standard library. Run with python3 check_antimagic_periods.py.
All arithmetic is exact. The proof in the note does not require this script.
"""
from itertools import combinations, product, accumulate
from math import factorial, prod, lcm, comb


def falling(a, n):
    return prod(a - i for i in range(n))


def direct(r, cap, low):
    """Count using the vertex sums themselves, grouping short leaves by symmetry.

    Each successful assignment has distinct leaf labels. We enumerate the set of
    the r-1 short leaf labels and every label for each remaining edge. Permuting
    the short leaves then gives (r-1)! assignments. Sorting into bins by maximum
    edge label obtains all k <= cap in a single pass.
    """
    labels = range(low, cap + 1)
    weak, inj = [0] * (cap + 1), [0] * (cap + 1)
    scale = factorial(r - 1)
    for arms in combinations(labels, r - 1):
        total = sum(arms)
        for x, y in product(labels, repeat=2):
            sums = (*arms, y, x + y, total + x)
            if len(set(sums)) != r + 2:
                continue
            maximum = max(arms[-1], x, y)
            weak[maximum] += scale
            if len(set((*arms, x, y))) == r + 1:
                inj[maximum] += scale
    return list(accumulate(weak)), list(accumulate(inj))


def raw_weak(r, cap, low):
    """No symmetry, filtering or collision formulas. Check every edge coloring."""
    bins = [0] * (cap + 1)
    edges = [(0, i) for i in range(1, r + 1)] + [(r, r + 1)]
    for assignment in product(range(low, cap + 1), repeat=len(edges)):
        vertex = [0] * (r + 2)
        for (u, v), label in zip(edges, assignment):
            vertex[u] += label
            vertex[v] += label
        if len(set(vertex)) == len(vertex):
            bins[max(assignment)] += 1
    return list(accumulate(bins))


def parts(r, cap):
    """F_j(k) via removal of 1 from each distinct positive part.

    A j-set of sum s either has minimum 1 (remove the resulting zero)
    or minimum > 1 (keep all j entries after subtraction).
    """
    prev = [1] + [0] * cap
    result = {}
    for j in range(1, r + 1):
        curr = [0] * (cap + 1)
        for s in range(j, cap + 1):
            curr[s] = prev[s-j] + curr[s-j]
        if j in (2, r - 1, r):
            result[j] = [factorial(j) * t for t in accumulate(curr)]
        prev = curr
    return result


def counts(r, cap):
    """Return injective [1,k], weak [1,k] and weak [0,k] lists."""
    f = parts(r, cap + r)
    out = [[], [], []]
    j = r - 1
    prefix_positive = prefix_nonnegative = 0
    for k in range(cap + 1):
        a = falling(k, r + 1) - f[r][k] - (k-r)*f[j][k]
        a -= j * falling(k-3, r-2) * f[2][k]
        b = k * falling(k, r) - prefix_positive - k * f[j][k]
        b -= j * comb(k, 2) * falling(k-2, r-2)
        g = f[j][k+j]
        # If j=2 and a short label is 0 then its sum equals the other
        # short label. The central collision y=sum(arms) is then excluded.
        c = k * falling(k+1, r) - prefix_nonnegative - k * (f[j][k] if j == 2 else g)
        c -= j * comb(k+1, 2) * falling(k-1, r-2)
        prefix_positive += f[j][k]
        prefix_nonnegative += g
        for arr, value in zip(out, (a, b, c)):
            arr.append(value)
    return out


def difference(values, step):
    return [b - a for a, b in zip(values, values[step:])]


def reject_shorter(values, period, degree):
    """Given the proved upper bound, rule out all proper divisors by differences.

    The least quasiperiod divides every quasiperiod. It suffices to reject
    period/p for every prime p dividing period. The resulting witness is a
    nonzero (degree+1)-st difference on one arithmetic progression.
    """
    def witness(step):
        seq = values
        for _ in range(degree + 1):
            seq = difference(seq, step)
        if not seq:
            raise ValueError("not enough data")
        return next(((k, v) for k, v in enumerate(seq) if v), None)
    if witness(period) is not None:
        raise ArithmeticError("claimed upper bound fails")
    n, p = period, 2
    while n > 1:
        if n % p == 0:
            if witness(period // p) is None:
                raise ArithmeticError(("no witness for smaller period", period, p))
            while n % p == 0:
                n //= p
        p += 1


def main():
    print("Columns I, W+, W0 use injective positive, weak positive, weak nonnegative labels.")
    for r in range(3, 14):
        cap = 35 if r == 3 else 13
        actual_pos, actual_inj = direct(r, cap, 1)
        actual_zero, _ = direct(r, cap, 0)
        expected = counts(r, cap)
        if [actual_inj, actual_pos, actual_zero] != expected:
            raise ArithmeticError(("direct count mismatch", r))
        if r == 3:
            reject_shorter(actual_inj, 6, 4)
    print("Direct counting agrees for r = 3, k = 0..35 and r = 4..13, k = 0..13.")
    for low in (1, 0):
        vals = raw_weak(4, 13, low)
        if vals != counts(4, 13)[1 if low else 2]:
            raise ArithmeticError("raw count mismatch")
        odd = vals[1::2]
        line = odd
        for _ in range(6):
            line = difference(line, 1)
        if not line[0]:
            raise ArithmeticError("missing counterexample")
        print(f"All assignments on T_4 with labels {low}..k, k=1,3,...,13: {odd}")
        print(f"  sixth difference = {line[0]}")
    print("r     I    W+    W0    (least periods, integer differences)")
    for r in range(3, 11):
        L = lcm(*range(1, r+1))
        M = lcm(*range(1, r))
        values = counts(r, (r + 3) * L - 1)
        for seq, period in zip(values, (L, M, M)):
            reject_shorter(seq, period, r + 1)
        print(f"{r:2} {L:5} {M:5} {M:5}")
    print("All checks passed.")


if __name__ == "__main__":
    main()
