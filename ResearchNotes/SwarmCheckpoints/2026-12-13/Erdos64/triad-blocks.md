# Mixed three-terminal constructions and uniform subdivisions

Private draft for Erdős #64, 13 December 2026. The block library and path intervals come from [Garcia, September 2026](https://arxiv.org/pdf/2609.04686). The check file [tripods.py](tripods.py) contains explicit adjacency lists with ordered ports and independently enumerates the intervals and local routings. The general subdivision obstruction for a smallest counterexample is from [Ducoffe and Dumitru, Theorem 3.8](https://arxiv.org/pdf/2609.28594). The two-edge case and its limitations are studied in [Fang, Sections 6, 7 and 11](https://hexagonmath.org/pdf/2612.01080v1).

## 1. A counting condition for arbitrary mixtures

Let \(B\) be a nonempty finite simple cubic graph. Replace each vertex by a three-terminal graph, attaching its three incident edges to the three ports in any order. Let \(S,T,F,G,H\) denote the respective numbers of singletons, triangles, symmetric seven-vertex blocks, asymmetric seven-vertex blocks, and fifteen-vertex blocks. The singleton has all three ports at its sole vertex. For a given pair of incident edges the selectable length is the number of edges of the internal path plus one for the next external edge. The table gives the full integer intervals for the three possible pairs in each type. The last column sums \(b-2a\) over its three intervals \([a,b]\).

| Type in the script | First two pairs | Last pair | Sum |
|---|---|---|---|
| single | \([1,1]\) | \([1,1]\) | \(-3\) |
| triangle | \([2,3]\) | \([2,3]\) | \(-3\) |
| s7 | \([3,7]\) | \([3,7]\) | \(3\) |
| g7 | \([3,7]\) | \([4,7]\) | \(1\) |
| g15 | \([4,15]\) | \([6,15]\) | \(17\) |

**Proposition.** For bridgeless \(B\), the expanded graph has a power-of-two cycle whenever
\[
 3F+G+17H\ \ge\ 3(S+T).
\]
In particular, if all blocks have seven or fifteen vertices, a power-of-two cycle exists even for bases with bridges.

**Proof.** In a bridgeless cubic graph choose uniformly an even subgraph, that is, a subset of edges with even degree at every vertex. This is the uniform distribution on the binary cycle space. At each vertex each possible turn occurs with probability \(1/4\). Indeed the projection to the three incident edges is uniform on a linear space. Each incident edge is on a cycle. Thus the image cannot have dimension zero or one, as a line would omit one edge from all turns, and it lies in the two-dimensional even parity space.

The chosen edges are a disjoint union of simple cycles. Give each turn its weight \(b-2a\). By the inequality the expected sum is nonnegative. Consequently some cycle has nonnegative weight, since the empty selection contributes zero and nonempty selections exist. For that cycle all integer lengths from the sum of the lower endpoints to the sum of the upper endpoints are realized by simple cycles in the expansion. The blocks are disjoint and each is used once. The upper sum is at least twice the lower, so the interval contains a power of two.

If all blocks have seven or fifteen vertices and the base has a bridge, choose a leaf component after deleting all bridges in one connected component with bridges. Exactly one vertex in that leaf component has degree two and the others have degree three. Each remaining edge lies on a cycle in that component. The single available turn at the exceptional vertex has probability \(1/2\) and weight at least \(-1\). Each other vertex contributes at least \(1/4\) in expectation. There are at least two such other vertices by simplicity, so the same reasoning applies.

## 2. A test for subdivisions with length four

Suppose a simple cubic graph \(Q\) has no 4- or 8-cycle. Let \(A\) be a nonempty set of vertices at mutual distance at least three, \(B=N_Q(A)\) its neighbors and \(C=V(Q)\setminus(A\cup B)\). Form the bipartite graph \(I\) on \(B,C\) using all the edges between them.

**Claim.** A uniform four-edge subdivision of a cubic graph with branch vertices exactly \(A\) exists if and only if every component of \(I\) contains an even number of vertices in \(B\). Conversely, all branch sets of such subdivisions have the stated separation. Moreover, if at most one component has odd count, there is a uniform subdivision whose kernel has at most one vertex of degree two and all others of degree three.

A branch vertex uses all three incident edges. No two branches can be adjacent or share a neighbor, so each \(B\)-vertex has exactly one branch neighbor. It must select exactly one incident edge to \(C\), while each \(C\)-vertex used as a midpoint selects exactly two edges to \(B\). By the degree limits the same conditions are imposed by requiring odd degree at \(B\) and even degree at \(C\) in the selected bipartite edge set. Such an edge set exists exactly when the number of odd prescriptions in every component is even, by summing degrees and, conversely, solving on a spanning tree from the leaves. The two halves of each chain cannot go to the same branch by exclusion of a 4-cycle, and two chains cannot have the same pair of branch ends by exclusion of an 8-cycle.

If one component is odd, choose a \(B\)-vertex to omit so that every remaining component has even count. In a nontrivial odd component, regard each \(B\)-vertex of degree two in \(I\) as an edge between its two \(C\)-neighbors, and each of degree one as a pendant edge to a fresh leaf. A connected graph with an odd number of edges has an edge whose removal leaves only components with even edge count. A non-bridge works, and in a tree a pendant edge works. Thus we can remove the corresponding \(B\)-vertex and its incidences, ignoring isolated new leaves. An isolated \(B\)-vertex may simply be dropped. Leave its edge from the corresponding branch unused. Applying the even test to the remaining \(B\)-vertices proves the last assertion.

A kernel with one degree-two vertex and no power-of-two cycle would give a genuine cubic counterexample by taking two copies and joining their degree-two vertices by a bridge. The order is at most \(2|A|\le |V(Q)|/2\) since the closed neighborhoods of the branches were disjoint. Thus in a minimum-order cubic counterexample, *every* nonempty set \(A\) of this kind has at least two odd components in \(I\). The parity criterion does not assert that a suitable branch set must exist.

## 3. A family that distinguishes lengths four and eight

For the fifteen-vertex block with ports \(u=4,v=6,w=9\) in the script, \(u\) is the one port whose distances to both others are three. Consider an expansion using this block at every vertex of a connected simple cubic base.

**Length four can fail.** If even one external edge joins two \(u\) ports, the expansion contains no nonempty uniform four-edge subdivision of a cubic graph. The following finite check is local to the block. Give the ends of each edge roles from \(0,1,2,3,4\), with allowed pairs \(00,12,21,34,43\). They record unused edges, edges from a branch to its neighbor, and edges from that neighbor to the midpoint. At each vertex the incident roles must be a permutation of
\[
 000,\quad111,\quad023,\quad044.
\]
Enumerating the resulting assignments gives only the following ordered external roles on \(u,v,w\), with the indicated number of internal branches.

| External roles | Number of branches |
|---|---|
| 000 | 0 |
| 122 | 1 |
| 114, 113, 131, 141 | 3 |

The function **transfer** selects one vertex at a time, tries each allowed triple agreeing with the assigned incidences, and propagates complementary roles across all internal edges. It checks this entire table. Thus any active block uses all three external edges and has role 1 at \(u\). Activity would propagate to the entire connected base, contradicting the edge with roles 11.

**Length eight always works.** Split the three incident edge ends at each base vertex into the lone \(u\) end and the pair \(v,w\). The pairings concatenate edges into trails and closed trails. Orient each trail consistently. Every vertex now has one of \(v,w\) incoming and one outgoing, with no restriction at \(u\). Assign an internal arm of length 2 to an outgoing edge and length 5 to an incoming edge. The four possible arm-length triples are realized by disjoint arms from a common center, as the following explicit vertex sequences show.

| Lengths | Arm to 4 | Arm to 6 | Arm to 9 |
|---|---|---|---|
| \(2,2,5\) | 14 10 4 | 14 1 6 | 14 7 2 12 3 9 |
| \(5,2,5\) | 2 7 14 1 10 4 | 2 13 6 | 2 12 8 0 5 9 |
| \(2,5,2\) | 0 11 4 | 0 8 12 2 13 6 | 0 5 9 |
| \(5,5,2\) | 12 8 0 5 11 4 | 12 2 7 14 1 6 | 12 3 9 |

Each base edge consequently lifts to a chain of length \(2+1+5=8\) and different chains have disjoint interiors. This gives a uniform subdivision of the whole base, independently of port orientations. The direct argument in Section 1 already provides a power-of-two cycle without any induction on the base.
