"""Independent check of the block-resolution identity via subset recurrence."""
from itertools import product


def enumerator(n, blocks, rotations, mask):
    # Larger ordinary indices beat smaller ones across blocks.
    edges = [list(map(lambda j: j < i, range(n + 1))) for i in range(n + 1)]
    for i in range(n):
        edges[n][i] = bool(mask >> i & 1)
        edges[i][n] = not edges[n][i]
    for a, rotation in zip(blocks, rotations):
        v = [a, a + 1, a + 2]
        if rotation is None:
            arcs = [(v[j], v[(j + 1) % 3]) for j in range(3)]
        else:
            v = v[rotation:] + v[:rotation]
            arcs = [(v[j], v[k]) for j in range(3) for k in range(j + 1, 3)]
        for i, j in arcs:
            edges[i][j], edges[j][i] = True, False

    # The original last-letter recurrence; no division or transitive kernel.
    count = [2] * n + [1]
    p = [[1]]
    for s in range(1, 1 << (n + 1)):
        present = [i for i in range(n + 1) if s >> i & 1]
        mass = sum(count[i] for i in present)
        out = [0] * (1 + sum(count[i] * count[j]
                             for i in present for j in present if i < j))
        for i in present:
            prev = p[s ^ (1 << i)]
            shift = sum(count[j] for j in present if edges[i][j])
            # Multiply by [mass-1]_q for a doubled letter, via prefix sums.
            running, width = 0, mass - 1 if count[i] == 2 else 1
            for j in range(len(prev) + width - 1):
                if j < len(prev):
                    running += prev[j]
                if j >= width:
                    running -= prev[j - width]
                out[shift + j] += running
        p.append(out)
    return p[-1]


def check(n, blocks, mask):
    cyclic = enumerator(n, blocks, [None] * len(blocks), mask)
    lhs, rhs = [0] * (len(cyclic) + 4 * len(blocks)), [0] * (len(cyclic) + 4 * len(blocks))
    for coeff_shift in product((0, 2, 4), repeat=len(blocks)):
        for j, v in enumerate(cyclic):
            lhs[j + sum(coeff_shift)] += v
    for order in product(range(3), repeat=len(blocks)):
        for j, v in enumerate(enumerator(n, blocks, order, mask)):
            rhs[j + 2 * len(blocks)] += v
    assert lhs == rhs, (n, blocks, mask)


if __name__ == "__main__":
    cases = [(n, (a,), m) for n in range(3, 6) for a in range(n - 2)
             for m in range(1 << n)]
    cases += [(n, b, m) for n, b in ((6, (0, 3)), (8, (1, 5)))
              for m in (0, 1, 17, 33, 42, 63, (1 << n) - 1)]
    for case in cases:
        check(*case)
    print(f"Triangle identity independently matched all coefficients in {len(cases)} cases.")
