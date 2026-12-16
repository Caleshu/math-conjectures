# Gonality bounds for the three remaining Archimedean solids

These are inclusive bounds for **discrete divisorial gonality**. Ten of the thirteen values in the [portfolio](PolytopeGonality.md) are exact; none of the three below is settled here.

| Graph | Vertices | Lower | Upper |
|---|---:|---:|---:|
| Rhombicosidodecahedron | 60 | 10 | 20 |
| Snub dodecahedron | 60 | 15 | 36 |
| Truncated icosidodecahedron | 120 | 10 | 20 |

These AI-assisted results come with an [integer replay](PolytopeGonality/check_archimedean_bounds.cjs). From the repository root run `node ResearchNotes/PolytopeGonality/check_archimedean_bounds.cjs`; it needs no third-party packages.

## Lower bounds

By [Harp, Jackson, Jensen and Speeter](https://arxiv.org/abs/2006.01020), the order of a scramble is a lower bound on gonality. A scramble consists of connected vertex sets (eggs). Its order is the smaller of (1) the minimum number of vertices that hit every egg and (2) the minimum size of a cut with an entire egg on each side.

To check the second condition, it suffices to check bonds: for any two disjoint eggs separated by a cut, take a minimum edge set separating them. Each removed edge must join the two components containing the eggs, since otherwise restoring it would not reconnect them. As the original graph is connected, there are no other components. In a spherical embedding, a bond corresponds to a simple cycle in the dual. The replay verifies the embedding by checking two face incidences per edge, consistent face orientations, a single cyclic link at every vertex, connected dual, and Euler characteristic two. It then enumerates simple dual cycles below the target cut size.

* **Rhombicosidodecahedron.** Use all connected seven-vertex sets. The replay finds that every dual cycle of length at most nine has a smaller primal side of at most six vertices. The maximum induced edge counts on connected sets of sizes 1 through 6 are respectively 0, 1, 3, 4, 6, 8. If a hitting set deletes t vertices, every surviving component has at most six vertices, hence at most 4/3 edges per vertex. At least 120−4t edges survive. The inequality 120−4t ≤ (4/3)(60−t) gives t ≥ 15. Thus the scramble order is at least 10.
* **Snub dodecahedron.** Use all connected nine-vertex sets. Every dual cycle of length at most fourteen has a smaller primal side of at most eight vertices. The corresponding maximum induced edge counts for sizes 1 through 8 are 0, 1, 3, 5, 7, 9, 11, 13. The hitting-set inequality is 150−5t ≤ (13/8)(60−t), which gives t ≥ 16. Thus the scramble order is at least 15.
* **Truncated icosidodecahedron.** Use the twelve facial decagons, which partition the graph's vertices, as eggs. The hitting number is 12. The replay checks that no dual cycle of length at most nine leaves an entire decagon on each side. Thus the scramble order is at least 10.

For the uniform-size eggs above, an arbitrary connected component at least as large as an egg contains a connected subset of the required size (grow a connected subset one vertex at a time). The replay enumerates all smaller connected sets by the same extension principle, grouped by their least-numbered vertex.

## The 36-chip snub dodecahedron certificate

Use these ten classes (rows 0 through 9) on the [committed graph](PolytopeGonality/graphs/snub_dodecahedron.txt):

```text
0 1 38 39 50 51
2 3 40 41 46 47
4 6 32 33 48 49
5 7 24 25 56 57
8 10 27 29 52 53
9 11 36 37 42 44
12 13 19 21 54 55
14 15 16 17 58 59
18 20 26 28 43 45
22 23 30 31 34 35
```

Put two chips per vertex in class 5 and four per vertex in class 7. Each digit below is the firing count for all vertices in its class.

| Target class | Firing vector |
|---|---|
| 0, 1, 2 | `0001111211` |
| 3, 4, 6 | `0000000100` |
| 5, 7 | `0000000000` |
| 8, 9 | `1111111200` |

For each target vertex q, the replay verifies all coordinates of D − Lf − [q] are nonnegative, where L is the graph Laplacian. These 3,600 checks directly certify rank at least one and improve the [previous 40-chip witness](ArchimedeanGonalityUpperCertificates.md#snub-dodecahedron). For the two 20-chip upper bounds see the [rhombicosidodecahedron sweep](RhombicosidodecahedronSweep.md) and [truncated icosidodecahedron certificate](ArchimedeanGonalityUpperCertificates.md#truncated-icosidodecahedron).
