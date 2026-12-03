# Propp's divisibility conjecture for three tetromino types

For every $n\ge0$, the number $a(n)$ of tilings of the order-n Aztec diamond by square tetrominoes, horizontal straight tetrominoes, and both horizontal skew tetrominoes is divisible by $2^{\lfloor n/2\rfloor}$. This is exactly the claim at the end of [§6 of James Propp’s 2023 paper](https://math.colgate.edu/~integers/x30/x30.pdf#page=12), also recorded in [OEIS A356514](https://oeis.org/A356514). No priority claim is made.

## The graph

Start from the unique all-horizontal domino tiling. The row lengths in dominoes are 1,2,…,n,n,…,2,1. Splitting each allowed tetromino into two horizontal dominoes is unique and gives this tiling. Thus the tetromino tilings are in bijection with perfect matchings of a graph G_n on those dominoes.

Consecutive dominoes in the same row are joined (straight tetromino). In increasing consecutive rows of lengths r and r+1, domino i of the shorter row is joined to dominoes i and i+1 of the longer row (the two skew orientations), indexing from the left starting at 1. This follows because the horizontal domino centers in an unequal adjacent row are displaced by one unit from either neighbor in the other row: one unit is a skew, while zero is a square. Decreasing consecutive rows have the reflected pattern. The equal middle rows are joined by corresponding dominoes (square tetromino), with no other edges between those rows. Drawing at the domino centers with straight edges is planar. Each strip between unequal rows is a zigzag with noncrossing edges. The middle strip consists of parallel matching edges, and the within-row edges connect consecutive vertices.

## Exact binary nullity

Work over F₂. In one triangular half, let u_r ∈ F₂^r be the values on row r for r=1,…,n, with u_0 empty. Define D_r from F₂^(r+1) to F₂^r by (D_r x)_i = x_i + x_(i+1). Let E_(r−1) = D_(r−1)^t, with E_0 the zero map from the empty row. Let T_r be the adjacency operator of the r-vertex path. The zero-adjacency equations on the rows r<n read

    D_r u_(r+1) = T_r u_r + E_(r−1)u_(r−1).

The half-solutions form a space of dimension n. Each solution starts with one freely chosen entry of u_1. At each later row D_r is onto with one-dimensional kernel, because every coordinate is determined by the first and the successive differences.

All the u_r are palindromes. For the inductive step the right side is a palindrome because the operators commute with row reversal. Its sum is zero. For T_r u_r the sum is the sum of the two endpoints of u_r (for r=1 they coincide and cancel), and each column of E_(r−1) has two ones. If D_r x is a palindrome of sum zero, then D_r(x+reverse(x))=0 and the first coordinate of x+reverse(x) is x_1+x_(r+1)=sum(D_r x)=0. Thus x+reverse(x) is the zero vector.

Record the middle-row values u=u_n and the within-half middle-row adjacency contribution f=T_n u_n+E_(n−1)u_(n−1). Both are palindromes, and f has sum zero by the same endpoint and column-sum argument. The map from half-solutions to pairs (u,f) is injective. If both are zero, E_(n−1)u_(n−1)=0 forces u_(n−1)=0 since the transpose of an onto map is injective. The interior equations then repeat this deduction down to row 1. For n=1, u alone already determines the half.

Write P for the palindrome space of length n and P₀ for its zero-sum subspace. The boundary image is contained in P×P₀, which has dimension n: at even n both factors have dimension n/2, and at odd n their dimensions are (n+1)/2 and (n−1)/2. By injectivity and the dimension of the half-solutions, the image is exactly P×P₀.

Now glue to the reversed triangular half across the middle matching. If the first half has boundary pair (u,f), the zero-adjacency equations for the two middle rows force the other half to have pair (f,u). Consequently the full kernel is isomorphic to P₀×P₀, with dimension 2⌊n/2⌋. This computation also works when all within-row edges are deleted, by taking T_r=0. The square-and-horizontal-skew graph then has the same binary nullity. The same lower bound follows for that graph. It equals the exponent predicted by Propp's Conjecture 3 when n is odd, and is weaker than the prediction at even n>2. The bound alone does not prove the full exact-valuation conjecture.

## Divisibility

Apply the planar matching divisibility theorem of Barkley and Liu, Theorem 3.5. For completeness, the skew adjacency matrix K of a Pfaffian orientation of G_n is integral and reduces modulo 2 to the unsigned adjacency matrix. By choosing a column basis modulo 2 and subtracting integer combinations of those columns from the others, one makes at least 2⌊n/2⌋ columns even while preserving the determinant up to sign. Hence 2^(2⌊n/2⌋) divides det K. Since det K=a(n)^2, this gives exactly the claimed lower bound. The empty order n=0 has one tiling and satisfies the assertion.

The [standalone checker](./check-propp-three-tetromino-divisibility.cjs), run with `node ResearchNotes/check-propp-three-tetromino-divisibility.cjs`, recovers every published value through n=12 by exact matching enumeration. It verifies the binary nullity through n=32 and independently counts literal tetromino tilings through n=7. The computations are cross-checks of the construction.

- Propp, §6 and Figure 13: https://math.colgate.edu/~integers/x30/x30.pdf#page=12
- OEIS A356514: https://oeis.org/A356514
- Barkley and Liu, Theorem 3.5: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i2p51

The separate [proof of Propp’s Conjecture 3](./ProppAztecConjecture3.md) now determines the exact valuation for the square-and-horizontal-skew palette.

An [independent reflection proof](ProppAztecStraightSkewSquareDivisibility.md) gives exact reduced-graph counting identities and an all-order criterion for when the bound is sharp.
