# Gonality 10 for the truncated icosahedron and truncated dodecahedron

**Theorem.** The discrete graphs of the truncated icosahedron (soccer-ball graph) and truncated dodecahedron both have gonality 10.

The [merged polytope searches](PolytopeGonality.md) excluded rank-one effective divisors of degree nine on both graphs. The two search chunks on each graph had exact matching coverage counts; see the [independent audit](PolytopeGonalityAudit.md#exact-size-check-for-archived-exhaustive-chunks). The lower bound is computer-assisted. This note closes both upper-bound gaps by explicit degree-ten divisors; it makes no priority claim and does not concern metric graphs.

## A short layer-firing proof of both upper bounds

There is a more geometric certificate than the firing vectors below. Start at a pentagonal face of the truncated icosahedron, or a decagonal face of the truncated dodecahedron, and partition the graph into layers by distance from that face. In both graphs the cuts between successive layers are biregular: all vertices on the same side of a cut have the same number of cut edges. The layer sizes and cut sizes are:

| Graph | Layer sizes in order | Successive cut sizes |
|---|---|---|
| Truncated icosahedron | 5, 5, 10, 10, 10, 10, 5, 5 | 5, 10, 10, 10, 10, 10, 5 |
| Truncated dodecahedron | 10, 5, 5, 10, 10, 5, 5, 10 | 10, 5, 10, 10, 10, 5, 10 |

Put 10 chips uniformly on the starting face (two per pentagon vertex or one per decagon vertex). If the 10 chips are spread uniformly on layer $L_i$, fire the union of $L_0$ through $L_i$ exactly $10/e_i$ times, where $e_i$ is the number of edges in the cut to $L_{i+1}$. Biregularity ensures this transports all 10 chips uniformly to $L_{i+1}$ without debt. This produces equivalent effective divisors whose supports cover every vertex.

For the truncated icosahedron, view vertices as oriented original edges. From a pole $N$, write $A$ for its five neighbors, $B$ for the five neighbors of the opposite pole $S$. The layer types, in order, are $N\to A$, $A\to N$, edges internal to $A$, $A\to B$, $B\to A$, edges internal to $B$, $B\to S$, and $S\to B$. Reversing an oriented edge and moving one place in the cyclic order of the edges at its tail are precisely the three neighbors in the truncation. This gives the cut counts above.

For the truncated dodecahedron, use a pair of opposite pentagonal faces $P,Q$ of the original dodecahedron. The other ten vertices form a decagon whose alternate vertices $A,B$ attach to $P,Q$ respectively, with one attachment per vertex. In the truncation the oriented-edge types are edges internal to $P$, $P\to A$, $A\to P$, $A\to B$, $B\to A$, $B\to Q$, $Q\to B$, and edges internal to $Q$. Each degree-three vertex in the original dodecahedron becomes a triangle, which gives the alternating cut sizes in the table.

For a direct check on the linked graphs, the starting face cycles are `0,2,7,11,3` and `0,1,4,7,12,19,18,10,6,2`, respectively. BFS distance layers from these sets give the table. The icosahedral layer proof was found independently by Gemini Neon; the analogous dodecahedral layer proof was also independently derived by Neon and separately constructed and checked on the committed graph. The lower bounds remain the archived degree-nine searches.

## Upper-bound certificates

The vertices are numbered from 0 to 59 in the committed graph files. Put one chip at each of the following vertices and none elsewhere:

- [Truncated icosahedron](PolytopeGonality/graphs/truncated_icosahedron.txt): 0, 1, 7, 9, 18, 19, 33, 34, 42, 43.
- [Truncated dodecahedron](PolytopeGonality/graphs/truncated_dodecahedron.txt): 0, 1, 12, 16, 19, 21, 32, 36, 41, 43.

These were obtained by removing chips from the previously recorded upper-bound divisors and rechecking rank. For each target vertex $q$, the corresponding row below gives a firing vector $f$ such that the chip vector $D-\mathbf 1_q-Lf$ is nonnegative coordinatewise. Here $L$ is the graph Laplacian. Each string has 60 digits: digit $i$ gives the firing count at vertex $i$. There is no need to trust a search or a burning implementation for this upper bound: the nonnegativity test is a direct integer check. All 60 targets on each graph passed an independent check against these vectors.

### truncated icosahedron

| Targets $q$ | Firing vector $f$ |
|---|---|
| 0, 1, 7, 9, 18, 19, 33, 34, 42, 43 | `000000000000000000000000000000000000000000000000000000000000` |
| 2, 4, 23, 24, 32 | `110101010111110011111100011111110111111111111111111111111111` |
| 3, 5, 11, 13, 28, 29, 38, 39, 50, 51 | `111010111100001100110011100000001110000000110000000000000000` |
| 6, 8, 14, 15, 22 | `221212020222220022222201122222221222222222222222222222222222` |
| 10, 12, 20, 21, 30, 31, 46, 47, 54, 55 | `222121222201012200220022200011002220001100220000001100000000` |
| 16, 17, 25, 27, 40, 41, 48, 49, 58, 59 | `333232333312123300331133300022113330002200330011002200110000` |
| 26, 35, 36, 56, 57 | `444343444423234411442244410133224440003311440022113300220011` |
| 37, 44, 45, 52, 53 | `555454555534345522553355521244335551104422550033224400331122` |

### truncated dodecahedron

| Targets $q$ | Firing vector $f$ |
|---|---|
| 0, 1, 12, 16, 19, 21, 32, 36, 41, 43 | `000000000000000000000000000000000000000000000000000000000000` |
| 2, 3, 18, 20, 22, 27, 47, 49, 52, 53 | `120022020200220022010100202000022002200001010000000000000000` |
| 4, 5, 7, 9, 13, 17, 24, 26, 31, 35 | `212200202022102210222222020222201220122222222222222222222222` |
| 6, 8, 10, 14, 28, 37, 39, 45, 55, 57 | `231133030300330033121210303100033003300002020001010011000000` |
| 11, 15, 38, 44, 59 | `342244141410441044232320404210044004410103030102020022010100` |
| 23, 25, 46, 50, 58 | `453355252521552155343430505320055005521204041203030033020201` |
| 29, 30, 33, 34, 40, 42, 48, 51, 54, 56 | `675577474743774377565651717540077007743406063415051055040413` |

## Replay

For the lower bound, run the original degree-nine search scripts and compare the archived counts. For the upper bounds, check each coordinate using
`D[i] - (i == q) - degree(i) * f[i] + sum(f[j] for j adjacent to i) >= 0`
for every target $q$ in its row. The original independent rank checker can also replay the two degree-ten divisors directly.
