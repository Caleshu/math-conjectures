# A 20-chip sweep on the rhombicosidodecahedron

The discrete gonality of the [committed 60-vertex graph](PolytopeGonality/graphs/rhombicosidodecahedron.txt) is **at most 20**, matching the existing upper bound in the [polytope notes](PolytopeGonality.md). This note does not settle its exact value.

## Uniform sweep

Start at the pentagonal face `0, 1, 4, 7, 14`. Its BFS layers have sizes $5,10,10,10,10,10,5$. The triples of neighbor counts into the previous, current and next layers are, respectively, $(0,2,2)$, $(1,2,1)$, $(1,1,2)$, $(2,0,2)$, $(2,1,1)$, $(1,2,1)$ and $(2,2,0)$. These counts are the same at every vertex of a given layer, as can be checked directly from the adjacency file. The six cuts have sizes 10, 10, 20, 20, 10, 10.

Put four chips on each face vertex. Successively fire the BFS prefixes 2, 2, 1, 1, 2, 2 times. Each step moves all 20 chips uniformly to the next layer, leaving an effective divisor. The seven supports cover the entire graph. This gives a direct rank-one certificate without search. Gemini Neon independently derived the sweep using incident vertex-face pairs in the dodecahedron; the layer counts were also checked separately against the committed graph.

## Restriction tested for smaller divisors

Split the central layer into two five-vertex cells according to whether a vertex has a neighbor in the previous layer in its own pentagonal face. The following eight cells were tested; vertex labels are the ones in the graph file.

- Cell 0: `0, 1, 4, 7, 14`
- Cell 1: `2, 3, 5, 6, 10, 12, 15, 16, 20, 21`
- Cell 2: `8, 9, 11, 13, 22, 23, 28, 29, 32, 33`
- Cell 3: `18, 19, 34, 35, 44`
- Cell 4: `17, 24, 25, 40, 41`
- Cell 5: `26, 27, 30, 31, 36, 37, 45, 46, 50, 51`
- Cell 6: `38, 39, 42, 43, 47, 48, 54, 55, 56, 57`
- Cell 7: `49, 52, 53, 58, 59`

An effective divisor constant on each of these cells has degree a multiple of 5. Exhaustive enumeration of the constant chip counts gives:

| Degree | Profiles | Profiles of rank one or more |
|---:|---:|---:|
| 5 | 4 | 0 |
| 10 | 14 | 0 |
| 15 | 36 | 0 |

Each divisorial rank test allowed arbitrary chip-firing on the full graph. Replay method: enumerate the eight nonnegative cell counts under the indicated degree constraint, expand each into a vertex divisor, and test every one-chip demand by Dhar reduction. To pay at a vertex without a chip, repeatedly fire the unburned set from that vertex; if the graph burns before the target receives a chip, the demand fails. The zero divisor also fails. Thus this class of starting divisors has no witness below degree 20, even with a nonsymmetric firing sequence. Nonconstant starting divisors remain unrestricted.
