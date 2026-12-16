# Gonality of the 24-cell, the Archimedean solids, and second gonality of the Platonic solids

The [Platonic-solids primer](https://arxiv.org/abs/2407.05158) computes the gonality of the five Platonic solids and lists the 24-cell, the Archimedean solids and higher gonalities of the Platonic solids as open directions. This note settles the 24-cell, ten of the thirteen Archimedean solids and all five second gonalities, and bounds the other three Archimedean solids. Discovery priority is unverified; no published values were found.

## Results

**24-cell: gon = sn = 16.** The uniform scramble whose eggs are all connected 3-vertex sets has hitting number 16 and egg-cut number 18, so order 16. One chip on each vertex outside a maximum independent set (α = 8) gives the matching upper bound gon ≤ 24 − 8 = 16. See the [non-computational proof](24CellGonalityHandProof.md), which also proves metric gonality 16 for every choice of positive edge lengths.

**24-cell second gonality: 24.** The [rank-two proof](24CellSecondGonality.md) works discretely and for every positive metric edge-length assignment, with repeated demands allowed.

**600-cell: 54–96.** The [checked bounds](600CellGonalityBounds.md) hold for the discrete graph and every positive edge-length assignment. The exact value is not settled.

**120-cell: 17–180 (discrete).** The [checked bounds](120CellGonalityBounds.md) give the metric lower bound at all lengths and the upper bound for unit lengths and a specified larger family. The exact value is not settled.

**Second gonality of the Platonic solids** (least degree of a rank-2 divisor):

| Solid | Vertices | gon | gon₂ |
|---|---:|---:|---:|
| Tetrahedron | 4 | 3 | 4 |
| Octahedron | 6 | 4 | 6 |
| Cube | 8 | 4 | 6 |
| Icosahedron | 12 | 9 | 12 |
| Dodecahedron | 20 | 6 | 10 |

The gonality column is from the primer and was re-derived as a check of the code.

**Archimedean solids:**

| Solid | Vertices | Gonality | Lower bound from | Upper bound from |
|---|---:|---|---|---|
| Truncated tetrahedron | 12 | **4** | scramble, k = 4 | divisor found |
| Cuboctahedron | 12 | **6** | scramble, k = 2 | divisor found |
| Truncated octahedron | 24 | **6** | scramble, k = 6 | divisor found |
| Truncated cube | 24 | **6** | exhaustive: no degree-5 divisor | divisor found |
| Rhombicuboctahedron | 24 | **8** | scramble, k = 4 | divisor found |
| Snub cube | 24 | **16** | exhaustive: no degree-15 divisor | 24 − α, α = 8 |
| Icosidodecahedron | 30 | **10** | scramble, k = 6 | divisor found |
| Truncated cuboctahedron | 48 | **8** | exhaustive: no degree-7 divisor | divisor found |
| Truncated icosahedron | 60 | **10** | [scramble of order 10](TruncatedIcosahedralGonalityTen.md#an-independent-soccer-ball-lower-bound) | [explicit degree-10 divisor](TruncatedIcosahedralGonalityTen.md) |
| Truncated dodecahedron | 60 | **10** | exhaustive: no degree-9 divisor | [explicit degree-10 divisor](TruncatedIcosahedralGonalityTen.md) |
| Rhombicosidodecahedron | 60 | 10–20 | — | [Checked bounds](ArchimedeanGonalityBounds.md) |
| Snub dodecahedron | 60 | 15–36 | — | [Checked bounds](ArchimedeanGonalityBounds.md) |
| Truncated icosidodecahedron | 120 | 10–20 | — | [Checked bounds](ArchimedeanGonalityBounds.md) |

"Scramble, k" is the uniform scramble whose eggs are all connected k-vertex sets. Its order is a lower bound on gonality by [Harp–Jackson–Jensen–Speeter, Theorem 4.1](https://arxiv.org/abs/2006.01020). The snub cube is the one case where the best uniform scramble (order 11) is far from the gonality.

## Method

- **Graphs.** `build_graphs.py` builds every graph from standard vertex coordinates, joining pairs at minimum distance, and checks the vertex count, edge count, regularity, connectivity and planarity of each.
- **Scramble lower bounds.** `uscr.c` computes the exact hitting and egg-cut numbers of every uniform scramble by enumerating all 2ⁿ vertex subsets (n ≤ 30). `run_quick.py` recomputes the hitting and egg-cut numbers of the best one independently with an integer-programming solver (OR-Tools CP-SAT); both methods agree on every graph.
- **Exhaustive lower bounds.** Any positive-rank divisor is equivalent to an effective one with a chip on vertex 0, and adding chips keeps positive rank. So if no effective divisor of degree D with a chip on vertex 0 has positive rank, the gonality exceeds D. `gk.c` checks every such divisor with Dhar's burning algorithm. Each run is split into two chunks; `check_logs.py` confirms every chunk finished with nothing found and that the chunks checked at least the full count C(n + D − 2, D − 1). The largest run is the snub cube at degree 15, with 6,107,086,800 divisors.
- **Upper bounds.** Every upper bound has an explicit divisor in `certificates.json`, found by exhaustive search, simulated annealing, or as one chip on each vertex outside a maximum independent set. `rankcheck.py`, written separately from `gk.c`, re-verifies the rank of every certificate. The same files hold the rank-2 divisors for the Platonic solids, whose minimality comes from exhaustive rank-2 searches one degree lower.
- **Validation.** The same code reproduces the five known Platonic gonalities 3, 4, 4, 6, 9, with no divisor one degree lower.

## Reproducing

From `ResearchNotes/PolytopeGonality`:

```sh
pip install networkx ortools
python3 build_graphs.py
gcc -O3 -march=native -o gk gk.c -lm && gcc -O3 -march=native -o uscr uscr.c
python3 run_quick.py        # second gonalities, scramble bounds, certificates (about 15 minutes)
./run_exhaustive.sh         # exhaustive lower bounds (about 2.5 hours on two cores)
python3 check_logs.py && python3 rankcheck.py
```

The logs of the runs behind this note are in `logs/`.

## Open

The three remaining Archimedean solids need a new lower-bound idea: on these cubic and near-cubic graphs, small eggs are cut off by few edges, so uniform scrambles stay far below the upper bounds.

The computations were designed and run with Claude (Anthropic). They are not Lean-formalized or human-refereed.
