# Two improved Archimedean gonality upper bounds

The discrete divisorial gonality is **at most 20 for the truncated icosidodecahedron** (120 vertices, previously bounded by 24 in this repository) and **at most 40 for the snub dodecahedron** (60 vertices, previously bounded by 42). Neither certificate gives a matching lower bound.

For each graph, let $D$ be the indicated initial divisor and use the graph Laplacian $Lf(v)=\sum_{w\sim v}(f(v)-f(w))$. Each displayed firing vector $f$ gives an effective divisor $D-Lf$; the union of their supports covers the full graph. That proves rank at least one. The direct check below does not require the search method or any assumption that a minimum divisor is symmetric.

## Truncated icosidodecahedron

Use the [120-vertex graph file](PolytopeGonality/graphs/truncated_icosidodecahedron.txt). Each line of the following list defines a class, indexed from 0. Place one chip per vertex in classes 0, 1, 22 and 23, zero elsewhere.

```text
0 5 21 28 9
1 11 30 20 3
2 10 31 36 16
4 17 37 29 8
6 14 42 48 24
7 25 49 40 12
13 19 51 60 41
15 43 61 50 18
22 27 63 72 56
23 57 73 62 26
32 47 77 88 58
33 46 76 89 64
34 59 90 75 45
35 65 91 74 44
38 53 85 96 66
39 67 97 84 52
54 69 101 104 78
55 79 105 100 68
70 81 109 112 86
71 87 113 108 80
82 93 111 116 102
83 103 117 110 92
94 99 115 118 106
95 107 119 114 98
```

Each digit is a firing count common to the corresponding class. The following rows cover every listed target class.

| Target classes | Firing vector |
|---|---|
| 0, 1, 22, 23 | `000000000000000000000000` |
| 2, 3, 20, 21 | `110000000000000000000011` |
| 4, 5, 18, 19 | `221100000000000000001122` |
| 6, 7, 16, 17 | `332211000000000000112233` |
| 8, 9, 14, 15 | `443322110000000011223344` |
| 10, 12 | `554433221101011122334455` |
| 11, 13 | `554433221110101122334455` |

## Snub dodecahedron

Use the [60-vertex graph file](PolytopeGonality/graphs/snub_dodecahedron.txt). Place one chip on vertices 0, 2, 8, 14, 5, 33, 41, 54, 56, 45; place three on vertices 21, 29, 43, 50, 35, 47, 51, 57, 59, 53. All other vertices start empty. Here each digit is a firing count for the corresponding original vertex (0 through 59).

```text
000000000000000000000000000000000000000000000000000000000000
000000010011010022002312031123131423231424234425343535444545
000000000000000011001201020012020312120313123314232424333434
000000000000000000000100010001010201010202012203121313222323
000000000000000000000000000000000100000101001102010202111212
```

## Replaying the certificates

For each string, expand the class counts to the original vertices where needed. Compute the final chip count at vertex `v` as `D[v] - sum(f[v] - f[w] for w in neighbors[v])`. Verify nonnegativity at each vertex and mark all vertices with a positive count. For the 120-vertex graph, a direct integer replay additionally checked $D-Lf-[q]\ge 0$ on all 120 coordinates for each of 120 individual demands $q$. For the snub graph, five 60-coordinate vectors cover every vertex. The divisors were found using a fivefold rotation quotient and checked independently on the original labeled graphs.

These are upper bounds for two graphs from the [polytope gonality portfolio](PolytopeGonality.md), not new exact values or a claim of discovery priority.
