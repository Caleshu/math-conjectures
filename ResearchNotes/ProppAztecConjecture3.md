# Propp's Conjecture 3 on square and horizontal skew tetrominoes

Let L(n) count tilings of the order-n Aztec diamond by square tetrominoes and the two horizontal skew tetrominoes. For every $n\ge1$,

- if n is even, $v_2(L(n))=n-1$;
- if n is odd, $v_2(L(n))=(n-1)/2$.

This proves [Conjecture 3 in §4 of James Propp’s 2023 paper](https://math.colgate.edu/~integers/x30/x30.pdf#page=7), for [OEIS A356513](https://oeis.org/A356513). It also gives an exact determinant of size ⌈n/2⌉ for L(n). No priority claim is made. The normalized periodicity in Conjecture 4 is a separate question.

## A signed planar graph

Splitting each tile into two horizontal dominoes gives the unique all-horizontal domino tiling. Hence it suffices to count perfect matchings of the graph on its dominoes. This is Propp's graph in Figure 11. In each half the rows have lengths 1,2,…,n from the tip toward the center. Domino i of row r joins dominoes i and i+1 of row r+1. Across the two length-n middle rows join corresponding dominoes. There are no other edges. This straight-line drawing at domino centers is planar and the rows alternate colors, with the colors reversed in the second half under reflection.

In either half assign +1 to the edge from i to i. Assign −1 to the edge from i to i+1 if r has parity opposite to n, and +1 otherwise. Give the middle matching edges +1. Every bounded face in a half is a quadrilateral across three consecutive rows and has one negative edge. Each bounded face across the middle is a hexagon containing two middle edges and reflected two-edge paths, so its sign product is +1. To see that these are all the faces, there are r quadrilaterals across the triple of rows starting at r≤n−2 in each half, and n−1 middle hexagons. Their total (n−1)² is the number of bounded faces by Euler's formula, since the graph is connected with n(n+1) vertices and 2n(n−1)+n edges. The planar bipartite Kasteleyn determinant rule therefore applies.

## An exact Gram determinant

In one half, take the signed adjacency block C from rows of parity opposite to n to rows of parity n. Let J denote the diagonal projection on the length-n row in the latter set of vertices. After ordering the bipartition appropriately, the full bipartite signed adjacency matrix is

    [ 0    C ]
    [ Cᵀ   J ].

A vector in ker C has values in the rows of parity n. Write a for the vector in a row of length r and b for the next such row of length r+2. With coordinates starting at 1 and a_0=a_(r+1)=0, the equation is

    b_(i+1) − b_i = a_(i−1) + a_i       (1≤i≤r+1).       (1)

The first entry of each variable row is free. For even n this includes the row of length two, where the single length-one constraint says the two entries agree. For odd n the first row has no constraint on its entry. Selecting all columns except the first in each variable row gives a square triangular pivot matrix with unit diagonal up to sign: each successive constraint row solves for the next entry of the following variable row, and uses only preceding rows otherwise. Thus C is onto over the integers.

For each m≤n of the same parity as n, make a kernel vector that is zero on rows shorter than m and has all ones at row m. Extend it by (1), using the following choice of head. If a is symmetric under reversal, take b_1=−sum(a), which makes b antisymmetric. If a is antisymmetric, take b_1=0, which makes b symmetric. Indeed the differences on the right have the same reversal sign as a, the differences reverse sign under reversal of b, and the sum of all differences is 2 sum(a). These seed vectors form a lattice basis of ker C because the matrix of their first coordinates across variable rows is triangular with unit diagonal. Let v_m denote the length-n boundary vector of the seed m.

Choose integral preimages of the unit coordinate vectors of C and adjoin the kernel basis to obtain a unimodular change of basis in the variable-row lattice. Apply it to the variable-row columns of the full matrix and its transpose to the variable-row rows. Then the transformed C is [I 0]. Expanding along the rows and columns with a single unit pivot removes all coordinates except the kernel-to-kernel part of J. Consequently L(n)=det G, where G=(v_m·v_l) is the boundary Gram matrix. Its determinant is nonnegative as G is a Gram matrix. The dimension is ⌈n/2⌉. Vectors of opposite reversal sign are orthogonal.

## Even n=2k

Index the seeds by m=2i for 1≤i≤k. For two seeds i,j having the same reversal sign at the boundary, we claim

    (v_(2i)·v_(2j))/2 ≡ min(i,j) mod 4.             (2)

For a same-sign pair the left-half dot product is half the full dot product. To track it directly, take a left half x of length h and put x_0=0. For a symmetric input, (1) and the chosen head give new left half −P_h(x). For an antisymmetric input the new half is A_h(x), where, for 1≤p≤h+1,

    P_h(x)_p = x_(p−1) + 2 ∑_(q≥p) x_q,
    A_h(x)_p = x_(p−1) + 2 ∑_(q≤p−2) x_q.

Here the sums run only over 1≤q≤h. Both operations shift the vector one place to the right modulo 2. Each seed i therefore has, modulo 2, a suffix of i ones at all later rows. For two seeds with the same reversal sign, their indices have the same parity. For either operation, the change of the dot product modulo 4 is twice the sum of x_p y_q over p≠q, because the two corrections use complementary strictly ordered pairs and correction products have a factor 4. The negative sign on −P_h cancels when taking a pair of dot products. Modulo 2 the off-diagonal sum is ij−min(i,j), which is even for i,j of the same parity. Thus the left-half dot product stays fixed modulo 4 once both seeds have appeared.

When the later seed appears, its left half is all ones. The earlier seed then has taken an even number of steps since the seeds have the same parity. Its left-half sum is still i modulo 4. To verify this, a pair of steps starting at a symmetric row of half-length h is −A_(h+1)P_h. Modulo 4 the sum of this vector is −(1+2h) times the former sum. In the two corrections a coordinate q contributes with multiplicities q and h−q, respectively. If h is odd the multiplier is 1 modulo 4. If h is even it is −1, which leaves the sum unchanged modulo 4 because h has the parity of i and the suffix has even size. Starting with sum i proves the assertion and establishes (2), including equal seeds.

All entries of G are even. Group the seeds of odd and even indices into the two reversal blocks of G/2. In each block, (2) makes it congruent modulo 4 to the matrix with entries min(i,j). Take consecutive row differences, followed by consecutive column differences, both from last toward first. These unimodular operations make that comparison matrix diagonal with the first listed index followed by successive increments. In the odd-index block this gives 1,2,2,… modulo 4. In the even-index block it gives 2,2,… modulo 4. Thus after these operations G/2 has one odd diagonal entry, all other diagonal entries 2 modulo 4, and off-diagonal entries zero modulo 4. Divide each row except the odd one by 2. The resulting matrix reduces to the identity modulo 2, proving v₂(det(G/2))=k−1 and v₂(L(2k))=2k−1.

## Odd n=2k+1

Index the seeds by m=2i+1 for 0≤i≤k. For an old seed (m<n), its first extension modulo 2 has ones exactly at the two endpoints and zeros elsewhere. This follows from the centered recurrence and the odd initial sum, since the ordinary shift gives a centered block of ones between zero endpoints and the chosen head complements it. Every subsequent extension modulo 2 just pads by one zero at each end. For an antisymmetric input the head is zero. For a symmetric input after the first extension the sum is even because its only two odd coordinates are a reflected pair. The two odd positions of the old seed are at distance i+1 from the center at all later stages and are disjoint for distinct seeds.

Each old seed has norm 2 modulo 4. Two old seeds with the same reversal sign have dot product zero modulo 4, since it is twice an even left-half dot product, plus the product of their even center coordinates. Opposite signs were already orthogonal. The final seed is the all-ones vector, of odd norm n. An old antisymmetric seed has zero dot product with it. For an old symmetric seed, its center entry is 2 modulo 4. Indeed its last step comes from an antisymmetric vector with center zero and odd left-half sum. Summing the differences in (1) up to the new center gives twice that former left-half sum. Its own left-half sum is odd. Its dot product with all ones is therefore zero modulo 4. We conclude G is diagonal modulo 4, with k entries 2 and one entry n. Divide the k old rows by 2. The resulting matrix reduces to the identity modulo 2, proving v₂(L(2k+1))=k. This also covers n=1.

## Checks and sources

The [standalone checker](./check-propp-conjecture-3.cjs), run with `node ResearchNotes/check-propp-conjecture-3.cjs`, compares the determinant to every published value through n=15, verifies the exact valuation and the Gram congruences through n=100, and independently evaluates the full signed bipartite adjacency determinant through n=16. These are cross-checks. The proof above uses no finite cutoff.

- Propp's journal paper, Conjecture 3 and Figure 11: https://math.colgate.edu/~integers/x30/x30.pdf
- OEIS A356513: https://oeis.org/A356513
- Bipartite determinant face criterion, Kuperberg, *Kasteleyn cokernels*, Theorem 2: https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_9/PDF/v9i1r29.pdf

A separate [modulo-four proof for Conjecture 4](./ProppAztecConjecture4ModuloFour.md) gives exact period-four formulas for both normalized sequences. The [modulo-eight follow-up](./ProppAztecConjecture4ModuloEight.md) also proves period-eight formulas for both sequences at all orders. The [modulo-sixteen follow-up](./ProppAztecConjecture4ModuloSixteen.md) proves period sixteen modulo sixteen at every order. The assertion for all powers of two remains open.
