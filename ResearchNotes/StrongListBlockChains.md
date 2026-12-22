# Two-block extension for strong edge lists

**Scope:** a verified restricted-family result and a local extension lemma toward Knor–Škrekovski, [Problem 14](https://arxiv.org/html/2612.27530v1#S6), not a resolution of either unrestricted value 8 or 9. AI-assisted Astra Persistent exploration, independently checked December 22, 2026. No claim of priority.

Let D = K₃,₃ − e; the endpoints of the erased edge are its two ports. Two edges conflict when they share a vertex or have adjacent endpoints. The strong list chromatic index is the choice number of the resulting conflict graph.

**Theorem.** In a simple subcubic graph, let two vertex-disjoint copies of D be connected by a link between one port of each. Assume that the other two ports are not connected to each other. Every strong list coloring of the exterior after deletion of the twelve block vertices extends to the whole graph when the original lists have size at least eight.

**Corollary.** Open chains of one or more copies of D linked port-to-port have both indices eight. Cyclic chains of n copies have both indices eight for n≥3 and nine for n=1,2. Consequently none gives a gap at eight or nine.

## Proof

Within each D all eight edges conflict. Write A, B for the two internal edges meeting its first and second port respectively and C for the other four. A port link s conflicts with A∪C, and t with B∪C. A conflict polynomial of a single block including its link constraints is, up to overall sign,

`T(x;s,t) = det(x_i^(j-1))_(i,j=1..8) · ∏_(i in A∪C)(x_i-s) · ∏_(i in B∪C)(x_i-t).`

Order the block variables A,B,C. For two blocks and the outer and middle links s0,s1,s2, multiply the two block polynomials by ∏(u-v) over u∈B1, v∈A2, reflecting conflicts through the middle link. Let p,q be the exterior endpoints of s0,s2. Missing exterior links can be added to fresh leaves and discarded after coloring. There are three cases: p,q distinct and nonadjacent (0), distinct and adjacent (1), or equal (2). In cases 1 and 2 also include (s0-s2); in case 2 include the four further factors (s2-u) for u∈A1 and (s0-v) for v∈B2. These account for all conflicts among the remaining edges.

After deleting colors used on conflicting precolored exterior edges, lists at A1,B2 have size at least 6,6,7 in these three cases: at most two exterior edges are incident with a distinct contact, or one if the contacts coincide. At s0,s2 the residual sizes are at least 2,3,5 respectively: a port link can see two exterior edges at its contact and up to four beyond, one fewer when the contacts are distinct adjacent, and only one immediate exterior edge and two beyond when they coincide. All other lists retain size at least 8.

The following exponent vectors have nonzero coefficients of full total degree in the corresponding polynomial. A and B have two entries each, C four.

| Case | s0 | A1 | B1 | C1 | s1 | A2 | B2 | C2 | s2 | Coefficient |
|---|---:|---|---|---|---:|---|---|---|---:|---:|
| 0 | 1 | 45 | 67 | 2347 | 7 | 67 | 45 | 1347 | 1 | -2 |
| 1 | 2 | 45 | 67 | 2347 | 7 | 67 | 45 | 0347 | 2 | 3 |
| 2 | 4 | 56 | 67 | 2347 | 7 | 67 | 46 | 0137 | 4 | 2 |

The coefficient computation is exact integer arithmetic. For completeness the accompanying [checker](check-strong-list-block-chains.py) reconstructs the products as follows. In one block, process determinant rows in order; record the set of already chosen distinct determinant powers j∈{0,…,7} and the two link exponents. For row target d, let α,β be its membership indicators for A∪C,B∪C. If a,b indicate choosing the link terms, the required determinant exponent is j=d−α−β+a+b. Its sign is (-1)^(a+b+number of previously chosen powers greater than j). This computes the exact two-link coefficient table. Expanding the at-most-nine cross factors separately and convolving the link tables gives the three integers above.

Every displayed exponent is strictly smaller than the corresponding residual list bound. By the coefficient form of the combinatorial Nullstellensatz, there is a nonzero evaluation on the product of lists. Explicitly, replace the colors by real numbers, trim each list to one more than the exponent, and use univariate Lagrange interpolation in each variable. The coefficient is the sum of evaluations weighted by the products of inverse interpolation denominators; every other monomial of the same or lower degree has a deficient exponent in at least one variable. A nonzero coefficient therefore forces a nonzero evaluation, which is a strong list coloring. This proves the extension theorem.

Remove two consecutive blocks from a longer open chain, color what remains by induction, then extend. The base cases are an empty chain and the eight-edge clique D. The same deletion in a ring with n≥3 leaves an open chain. The eight internal edges force the lower bound eight.

The one-block ring is K3,3. The two-block ring requires nine ordinary colors: with eight, both blocks must use every color once. If its two links have the same color, their neighborhoods cover either entire block, making that color impossible there. If their colors differ, the color on either link must occur in both blocks at the port opposite that link, and those occurrences conflict via the other link. For the nine-list upper bound, color one block first. The remaining block and two links have residual list sizes at least (3,7,7,9,3) on (s,A,B,C,t), with no link-link conflict. The single-block T coefficient at (2,56,36,2347,2) is -1; the same interpolation argument applies.

There is also a sharp local obstruction for a single block when its links do not conflict. With residual bounds six on A,B, eight on C and link bounds a,b, universal extension holds exactly when min(a,b)≥3 and max(a,b)≥4. Sufficiency follows by reflection from the T coefficient -1 at (2,45,35,2367,3). For necessity give the whole block colors from a common palette Q of eight, restrict A,B to a common six-element subset U, and give C all Q. The two colors in Q∖U must occur in C and therefore cannot color either link. If both links have lists consisting of those colors and the same third color in U, they must both use the third color; that color would need to occur simultaneously on A and B, impossible. A link with only the first two colors is also impossible.

The five coefficient values were independently recomputed from the explicit polynomial by the included small integer checker. The larger Persistent archive contains additional research drafts and finite calculations; they are not asserted or counted as solved here.
