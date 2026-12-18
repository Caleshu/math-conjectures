# Classifying the minimum-order equality graphs for the dissociation bound

[Pingshan Li, Ke Yang, Min Xu and Wei Jin, *Sharp bounds relating the independence and dissociation numbers of subcubic graphs*, arXiv:2612.26071v1](https://arxiv.org/html/2612.26071v1#S8) ask in Section 8 which ways of joining their pentagons give minimum-order equality graphs. The following criterion answers that question. It does not assume that every equality graph has minimum order.

## Criterion

Fix an integer t≥0. A simple connected triangle-free subcubic graph of order 16t+2 has dissociation number 12t+2 and independence number 7t+1 if and only if:

1. Its only cycles are 2t pairwise vertex-disjoint pentagons.
2. There is a partition into D and R, where |R|=4t, the vertices in R are independent and cubic, and G[D] is a disjoint union of edges.
3. The induced forest obtained by removing all pentagon vertices has a perfect matching (the empty graph has the empty perfect matching).

For an extremizer the partition exists for every maximum dissociation set D by the source's Theorem 7.1. The last condition is a test on the joining itself. In the source's structure every R vertex lies on a pentagon, exactly two per pentagon. Thus the vertices off the pentagons all belong to D, and they must occur in pairs joined by edges. Equivalently, the unique vertex of each pentagon that has no D-neighbor *within* that pentagon must be paired by a bridge with the corresponding vertex of another pentagon, not with a vertex off the cycles.

## Proof

For necessity, Theorem 7.1 gives conditions 1 and 2. Let S be an arbitrary choice of one vertex per pentagon. Then G−S is a forest on 14t+2 vertices. Since its independence number is at most α(G)=7t+1, its independence number equals half its order. By König’s theorem it has a perfect matching.

Let e be any bridge incident to a pentagon. First choose S to delete a pentagon endpoint of e. The sides of G−e then each have an even number of surviving vertices, since G−S has a perfect matching and there is no edge between the surviving sides. This parity holds for *every* transversal S: each whole pentagon is on one side of the bridge and always contributes exactly one deletion on that side. Therefore for any S and any perfect matching of G−S, e cannot be used: if it survives and is used, it leaves an odd number of vertices to be matched within each side, with no other crossing edge. All edges from a pentagon to its exterior are bridges because the listed pentagons are the only cycles. It follows that the restriction of a perfect matching of G−S to the vertices off all pentagons is a perfect matching there. This proves condition 3.

Conversely, assume conditions 1–3. The graph has m=n−1+2t edges. A dissociation set D' of size d induces at most d/2 edges; all other edges are incident to the n−d vertices outside D', so their number is at most 3(n−d). Thus m≤d/2+3(n−d), i.e. 5d≤4n+2−4t=60t+10. Condition 2 attains d=12t+2.

Every pentagon contributes at most two vertices to an independent set. The 6t+2 off-pentagon vertices contribute at most 3t+1 by condition 3. Consequently α(G)≤7t+1. Deleting one vertex of every pentagon gives a forest on 14t+2 vertices, whose bipartition provides an independent set of at least 7t+1 vertices. Therefore α(G)=7t+1, giving equality in (3) of the source.

Finally the equivalence with the exposed-vertex description follows because G[D] is a matching, the two R vertices in each pentagon are nonadjacent, and the three D vertices on it consist of one adjacent pair and one exposed vertex. Every violation of the exposed-vertex pairing condition produces a singleton off-cycle component of G[D], and every such singleton has its mate on a pentagon. Thus the perfect matching test is equivalent to the stated bridge-pairing test.
