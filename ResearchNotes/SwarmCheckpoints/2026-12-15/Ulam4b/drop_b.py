"""Exhaustion used in drop-b.md. No parameter h occurs in this test."""
from itertools import product


def advance(q, rows):
    result = set()
    for s, z in rows:
        for a, d in product(range(2), repeat=2):
            v, w = [], []
            for j in range(q+1):
                u = s[j] + int(q & j == j)
                a = int(a + u == 1)
                d = int(d + u + z[j] == 1)
                v.append(a)
                w.append(d)
            if v[-1] == w[-1] == 0:
                result.add((tuple(v[:-1]), tuple(w[:-1])))
    return result


def verify():
    rows = set(product(product(range(2), repeat=8), repeat=2))
    counts = [len(rows)]
    for q in reversed(range(3, 8)):
        rows = advance(q, rows)
        counts.append(len(rows))
    print(counts)
    assert counts == [65536, 479, 105, 72, 33, 17]
    final = sorted((s, z) for s, z in rows
                   if s[2] + z[2] == 1 and (s[2] or s[1] == 0))
    print(final)
    assert len(final) == 3
    assert all(s == (1, 0, 1) for s, z in final)


if __name__ == "__main__":
    verify()
