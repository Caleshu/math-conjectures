"""Checks for HypercubeScrambleNumberQ6.md.

1. The star tree-cut decomposition of Q6 described in the note has width 30.
2. Harper's edge-isoperimetric values: 6m - 2h(m) >= 32 for 11 <= m <= 32 (and symmetric up to 53).
3. Every cheap-28 set is cheap-30, so every egg of the signed-cube proof is an egg here.

Run from the repository root: python3 ResearchNotes/check-hypercube-q6-scramble-screewidth.py
"""
import itertools

N, n = 64, 6
pc = lambda x: bin(x).count("1")
nb = [[v ^ (1 << k) for k in range(n)] for v in range(N)]

# 1. Star decomposition: hub = even vertices except 000000 and 001111; two leaf bags N[000000], N[001111];
#    each remaining odd vertex is its own leaf bag.
centers = [0b000000, 0b001111]
assert pc(centers[0] ^ centers[1]) == 4
hub = {v for v in range(N) if pc(v) % 2 == 0} - set(centers)
leaves = [{c, *nb[c]} for c in centers]
covered = hub.union(*leaves)
leaves += [{v} for v in range(N) if v not in covered]
bags = [hub] + leaves
assert sorted(v for b in bags for v in b) == list(range(N)), "bags must partition V(Q6)"
where = {v: i for i, b in enumerate(bags) for v in b}
# Edges between two different leaves would "pass through" the hub; there must be none.
through_hub = sum(1 for u in range(N) for w in nb[u] if u < w and where[u] != where[w] and where[u] and where[w])
link_widths = [sum(1 for u in b for w in nb[u] if w not in b) for b in leaves]
leaf_widths = [len(b) for b in leaves]          # a leaf has no edges passing through it
hub_width = len(hub) + through_hub
width = max([hub_width] + link_widths + leaf_widths)
print(f"hub size {len(hub)}, edges passing through hub {through_hub}, max link width {max(link_widths)}, "
      f"max leaf width {max(leaf_widths)} -> decomposition width {width}")
assert width == 30

# 2. Harper's bound
h = lambda m: sum(pc(i) for i in range(m))
harper = {m: 6 * m - 2 * h(m) for m in range(1, 33)}
assert min(harper[m] for m in range(11, 33)) == 32 and harper[10] == 30
print("Harper: 6m-2h(m) is 30 at m=10 and at least 32 for 11 <= m <= 32")

# 3. Cheap-28 implies cheap-30 (closed neighborhoods have boundary 30, so none is cheap-28).
assert all(sum(1 for u in {v, *nb[v]} for w in nb[u] if w not in {v, *nb[v]}) == 30 for v in range(N))
print("every closed neighborhood has boundary 30, so cheap-28 sets are cheap-30 sets")
print("all checks passed")
