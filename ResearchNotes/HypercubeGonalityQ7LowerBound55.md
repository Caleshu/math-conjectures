# The seven-cube has divisorial gonality at least 55

A computer-assisted proof gives **55 ≤ gon(Q₇) ≤ 64**. This strengthens the [lower bound of 53](HypercubeGonalityQ7LowerBound53.md). The upper bound is the same parity-class divisor. The exact value remains open here; discovery priority is unverified.

## Cut classification at degree 54

Use the signed-eigenvector eggs and the nested legal firing argument from the lower bound of 53. Any effective positive-rank divisor of degree at most 54 would produce a legal cut of at most 54 edges with an egg on each side. By the binary edge-isoperimetric bound, the smaller side W has at most 17 vertices: for each 18 ≤ m ≤ 64, the edge-isoperimetric boundary 7m − 2Σ_{i=0}^{m−1} popcount(i) is at least 56. In particular, the values at sizes 18–22 are 56, 59, 60, 63, and 64.

The component C containing an egg has boundary at most 54, and direction-preserving compression gives a downset containing all seven singletons, as in the previous proof. With r=|C|−8 in 5,…,9, at most 1,1,2,2,3 triples fit respectively. A four-set needs eleven nonsingleton sets; two triples need at least five pairs, three need at least six, and four also need at least six. Consequently the boundary is at least 42+3r minus twice the number of triples, which exceeds 54. Thus |C|≤12. The unique-neighbor argument from the lower bound of 53 then shows C contains a closed neighborhood. Translate so W=N[0]∪T.

Write r=|T|, a for the number of weight-two additions and q=r−a. The boundary is 42+7r−2(2a+e(T)). For r=5,…,9 the budget requires 2a+e(T)≥12,15,19,22,26 respectively. The unrestricted internal-edge bounds e(T)≤5,7,9,12,13 give a≥4,4,5,5,7 respectively, hence q≤3. Write b for the number of even additions other than weight two. Each odd addition meets at most three weight-two vertices and at most b higher even additions, giving e(T)≤(q−b)(3+b)≤3q. Hence 2a+e(T)≤2r+q, below each required threshold. This leaves r≤4.

For r=0 and 1 there is no new shape. For r=2, the new possibility is two adjacent vertices of weight at least three, giving boundary 54. For r=3 the new boundary 53 requires 2a+e(T)=5: two added pairs and one triple containing exactly one of those pairs. With only one weight-two vertex, e(T)≤2 since Q₇ is bipartite, so no other shape qualifies. For r=4 the new boundary 54 requires 2a+e(T)=8: four pairs, or three pairs and a triple containing exactly two. With at most two pairs, attaining e(T)=4 would require a 4-cycle with the two pairs on the same side and both odd additions adjacent to both pairs. Two distinct pairs have at most one common weight-three neighbor (their common weight-one neighbor is excluded from T), so this is impossible. With fewer pairs the score is even smaller.

## Rank zero for every cut in the classification

A legal firing across a cut requires its incident boundary chips plus an effective remainder. Firing the inside once carries the inside boundary divisor to the outside divisor. The nine cut types from the lower bound of 53 are all covered at the increased chip budget by the [closed-neighborhood proof](HypercubeGonalityQ7Degree54ClosedNeighborhood.md) and the [remaining old cut cases](HypercubeGonalityQ7Degree54RemainingCuts.md). For the four new types, the [exact checker](check-q7-degree54-new-cuts.cjs) enumerates every anchored cut and every allowed extra-chip placement. Every divisor has an empty sink with a full Dhar burn:

| New additions | Boundary size | Anchored cuts | Burn checks |
|---|---:|---:|---:|
| Two adjacent vertices of weight ≥3 | 54 | 294 | 294 |
| Two pairs and a triple containing exactly one | 53 | 1,890 | 243,810 |
| Four pairs | 54 | 5,985 | 5,985 |
| Three pairs and a triple containing exactly two | 54 | 1,890 | 1,890 |

These are exact checks, not simulations. The same checker also verifies the heavy-pile and one adjacent-pile exceptions used in the written analysis for the old cuts. This rules out every legal egg-separating firing at degree at most 54, proving the asserted interval.

Run both checkers from the repository root:

```sh
node ResearchNotes/check-q7-degree54-closed-neighborhood.cjs
node ResearchNotes/check-q7-degree54-new-cuts.cjs
```
