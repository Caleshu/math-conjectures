"""Independently check the complement reduction and supplied construction."""
from itertools import combinations, permutations
from pathlib import Path
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

edges = list(combinations(range(5), 2))
templates = [
    [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)],
    [(x, y) for x in (0, 1) for y in (2, 3, 4)],
    [(0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)],
]
copies = {frozenset(tuple(sorted((p[i], p[j]))) for i, j in H)
          for p in permutations(range(5)) for H in templates}
for bits in range(1024):
    graph = {edges[i] for i in range(10) if bits & (1 << i)}
    minimum = min(sum(v in e for e in graph) for v in range(5))
    assert (minimum >= 2) == any(F <= graph for F in copies)
print("All 1024 five-vertex patterns checked.")

rows = Path(__file__).with_name("construction621.txt").read_text().splitlines()
assert len(rows) == 57 and all(len(s) == 57 and set(s) <= set("01") for s in rows)
A = [tuple(map(int, s)) for s in rows]
assert sum(map(sum, A)) == 621
for side in (A, list(zip(*A))):
    assert sorted(map(sum, side)) == [5] + [11] * 56
    for x, y in combinations(side, 2):
        assert sum(a*b for a, b in zip(x, y)) <= 2
print("The supplied bipartite graph has 621 edges and no K(2,3).")

