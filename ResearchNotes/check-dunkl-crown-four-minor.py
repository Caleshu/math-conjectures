from itertools import permutations
from math import prod

P = list(permutations(range(4)))
P = [p for p in P if all(i != v for i, v in enumerate(p))]
C = [15, 23, 27, 39, 43, 51, 53, 77, 85]
rows = []
for p in P:
    coeff = {}
    for mask in range(16):
        bits = sum(1 << (4 + v if mask >> i & 1 else i) for i, v in enumerate(p))
        coeff[bits] = (-1) ** mask.bit_count()
    rows.append([coeff.get(c, 0) for c in C])
assert len(rows) == len(C) == 9
def term(p):
    v = prod(rows[i][j] for i, j in enumerate(p))
    if not v:
        return 0
    return v * (-1) ** sum(a > b for i, a in enumerate(p) for b in p[i+1:])
det = sum(map(term, permutations(range(9))))
assert det == -1
print("Four-by-four crown: nine matchings, determinant -1")
