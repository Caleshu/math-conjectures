# Lucky two-labelling with one side of degree at most three

**Theorem.** Let `G=(A,B;E)` be a finite simple bipartite graph. If every vertex on B has degree at most three, then G has a lucky labelling using 1 and 2. The degrees on A are unrestricted. By swapping the parts, either side may be the bounded one.

**Proof.** Start by assigning 1 to every vertex of A and 2 to every vertex of B. The neighbour sums are 2d(a) for a in A and d(b) for b in B. Call b conflicting if one of its neighbours a satisfies d(b)=2d(a). More generally, assume that each conflicting b has a degree-one neighbour in A. For each such b, change one such leaf's label from 1 to 2. It affects only that b's sum, and different b's cannot choose the same leaf. The changed b's sums are now odd, so cannot equal any A sum. Every other B sum and every A sum is unchanged. When d(b) ≤3, a conflicting edge has d(b)=2 and d(a)=1, so the sufficient condition always holds. The construction needs only one pass over the degrees and adjacency lists. One label suffices iff no edge joins vertices of equal degree.

**Scope.** This is an all-orders structural result for the stated class, not a proof of the entire bipartite case of [Czerwiński, Grytczuk and Żelazny's conjecture](https://doi.org/10.1016/j.ipl.2009.05.011). Priority for this argument has not been established.

## A limit on making one side constant

The [checker](check-additive-bipartite-leaf-repair.cjs) supplies a connected 28-vertex symmetric bipartite graph of maximum degree 4 with a successful two-label assignment. Neither side can be constant under either label. The adjacency lists and successful assignment are embedded in the checker and use zero-based indices. Symmetry permits fixing the left side.

* Fix every left label at 2. Right sums are twice the right degrees. Left vertices 6, 7 and 8 have degree 4 and each sees right degrees 2, 3 and 4, hence each sum must be 5 or 7. Their neighbourhoods together contain each of right vertices 0 through 5 exactly twice, so the sum of those three odd sums would be even.
* Fix every left label at 1. Right sums are right degrees. Left vertex 9 has degree 2 and sees degrees 2 and 3, so its sum must be 4, requiring two neighbours of label 2. Left vertex 10 has degree 2 and sees degrees 3 and 4, so its sum must be 2, requiring two neighbours of label 1. They share right vertex 12.

This is a counterexample only to a restriction on the construction, not to the lucky-labelling conjecture. Running `node ResearchNotes/check-additive-bipartite-leaf-repair.cjs` verifies the witness and checks the repair on all 58,006 four-by-four masks that meet its hypothesis.
