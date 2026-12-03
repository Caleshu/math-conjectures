# Divisibility for the straight, skew and square Aztec-diamond tilings

Let B(n) count tilings of an Aztec diamond of order n by the horizontal straight and horizontal skew tetrominoes and square tetrominoes. This is A356514. Then

    2^floor(n/2) divides B(n) for every n≥0.

This supplies an independent proof of the unnumbered divisibility statement in Section 6 of James Propp’s 2023 paper; the [earlier repository proof](ProppAztecThreeTetrominoDivisibility.md) uses binary nullity. It implements the approach suggested in Section 7 using Ciucu’s Lemma 1.1. The treatment below gives an exact reduced-graph formula at odd orders as well as even orders. [Propp, §§6–7](https://math.colgate.edu/~integers/x30/x30.pdf#page=12) · [Ciucu, Lemma 1.1](https://www.mat.univie.ac.at/~kratt/akkomb/ciucfact.pdf#page=2) · [A356514](https://oeis.org/A356514)

## Reflection and the central edge

Split each tile into two horizontal dominoes. Each row of the diamond has a unique all-horizontal domino tiling. The allowed tetrominoes then correspond to adjacent pairs of these dominoes: neighboring dominoes in one row give straight tiles, staggered dominoes in consecutive unequal rows give skew tiles, and aligned dominoes across the equal middle rows give square tiles. Thus B(n) is the perfect-matching count of a plane graph G_n with rows of lengths 1,2,…,n,n,…,2,1. Index the vertices in a row of length r by x=−r+1,−r+3,…,r−1. The edges join immediate neighbors in a row, vertices with x coordinates differing by one in adjacent unequal rows, and corresponding vertices of the two middle rows. The straight drawing is planar.

The reflection x↦−x fixes a vertex exactly in rows of odd length. Thus the axis contains 2 ceil(n/2) vertices. The only possible edge lying on the axis is the edge e between the two center vertices of the middle rows, present exactly when n is odd. Edges that cross the axis without lying on it are allowed here. The proof uses Ciucu’s equality of reduced counts, not his bipartite factorization formula.

For a graph H with an even list of axis vertices and no edge on the axis, define R(H) by going through its axis vertices in order and deleting all edges on the right at every other vertex, starting with the first. Ciucu’s Lemma 1.1 gives the same matching count for any choices of right versus left deletions at these chosen vertices. Each matching of H belongs to exactly one of these reduced graphs, since at each chosen vertex it uses an edge on exactly one side. With 2w axis vertices this proves M(H)=2^w M(R(H)). The lemma applies even when edges cross the axis between two off-axis vertices.

If n is even, apply this identity directly to G_n. If n is odd, split according to whether e is present in the matching. The graph G_n−e has 2 ceil(n/2) axis vertices and no axial edge. The graph G_n−{ends of e} has 2 floor(n/2) axis vertices and no axial edge. Deleting the endpoints gives a bijection for the matchings that use e. Therefore

    B(2m) = 2^m M(R(G_(2m))),
    B(2m+1) = 2^m [2 M(R(G_(2m+1)−e)) + M(R(G_(2m+1)−{ends of e}))].

Orders zero and one also satisfy these formulas by the empty matching convention. If n≥3 both modified odd graphs remain connected; each half is connected and at least two middle joining edges remain. This proves the claimed divisibility. With any reflection-invariant integer edge weights the same argument holds, with the weight of e multiplying the second term for odd n.

## Exact parity criterion for equality in the bound

For even n let H_n=R(G_n), and for odd n let H_n=R(G_n−{ends of e}). The formula above gives

    B(n)/2^floor(n/2) ≡ M(H_n) (mod 2).

For a simple graph over F₂ its adjacency determinant equals its perfect-matching count modulo two. This follows by pairing permutation cycles of length at least three with their reversals, or by taking the square of its Pfaffian. Consequently the lower bound is attained exactly when the adjacency matrix of H_n is nonsingular over F₂.

Through n=80 the computed nullity is two for n≡6,7,8 modulo 12 and zero otherwise. This is a finite observation. It supplies a concrete target to classify sharpness at every size. The divisibility theorem and parity reduction are all-order statements independent of that pattern.

## Verification

Orient the horizontal edges right in even-indexed rows and left in odd-indexed rows, starting the row index at zero. Between unequal rows orient all downward-left edges upward and the downward-right edges downward precisely when their upper row index is even. Orient the equal-middle-row edges down. Each triangular face and middle rectangle has an odd number of clockwise edges, so the signed skew matrix is Pfaffian. Restricting to a spanning subgraph keeps the orientation Pfaffian for its matchings. After deleting the two middle endpoints in an odd order, add the fixed central edge to each matching to see that the remaining signed terms also agree.

The fraction-free Pfaffian checker verifies both reduced-graph formulas through order 14 and reproduces all thirteen terms displayed in the OEIS entry. Two subsequent exact counts are

    B(13) = 27750283524986166806054754496,
    B(14) = 1720324263368314210643406715107456.

It independently checks the reduced mod-two nullities through order 80. The scoped literature search located Propp’s proposed use of the earlier lemma. It did not establish priority for the complete application and does not support a first claim. [Checker](check-propp-straight-skew-square-reduction.cjs)

Run `node ResearchNotes/check-propp-straight-skew-square-reduction.cjs` from the repository root.

**Follow-up:** The [all-order sharpness classification](ProppAztecThreeTetrominoSharpness.md) proves the three exceptional classes observed above. The higher exponents in those classes remain open.
