# Weighted sharpness for the three-tetromino Aztec counts

Give each horizontal straight tetromino a nonnegative integer weight that may depend on its position. Square and horizontal skew tetrominoes have weight one. Let W(n) be the sum of the products of tile weights over tilings of the order-n Aztec diamond. Reflect positions across the vertical axis of the diamond.

Suppose all the straight weights have the same parity. Then W(n) is divisible by 2^floor(n/2). Suppose also that every reflected pair of straight weights is congruent modulo four. Then the following sharpness statements hold at every order.

- With odd straight weights, the lower bound is sharp exactly when n is outside the classes 6, 7 and 8 modulo 12.
- With even straight weights, the lower bound is sharp exactly when n is odd or n=0,2.

The weights in a reflected pair may differ by any multiple of four. No assumption about reflection across the horizontal axis is needed. [Propp’s three-tetromino model](https://math.colgate.edu/~integers/x30/x30.pdf#page=12) · [Unweighted sharpness theorem](https://github.com/Caleshu/math-conjectures/blob/75e068ba562b00bedffc5dd1ff0e346841646236/ResearchNotes/ProppAztecThreeTetrominoSharpness.md)

## Reduce to a form on the binary kernel

Use the plane matching graph of horizontal dominoes. Give the within-row edges the straight weights and all other edges weight one. Use the established Pfaffian orientation, with a common horizontal direction in each row. Its skew matrix K has det K=W(n)^2. Compare K with the matrix K₀ with all straight weights zero in the even case, or with K₁ with all straight weights one in the odd case. Denote the relevant reference matrix by K_ref. The binary matrices coincide because the straight weights all have the same parity.

For both references, the binary kernel has dimension 2h for h=floor(n/2), and every vector in it is palindromic along each row under vertical reflection. This is the all-order binary-nullity theorem for the graph with or without the horizontal edges. Hence 2^(2h) divides det K and 2^h divides W(n). [Binary-nullity theorem](https://github.com/Caleshu/math-conjectures/blob/27b60ef6e423d527b742bdf8a860e736061f688e/ResearchNotes/ProppAztecThreeTetrominoDivisibility.md)

As in the unweighted sharpness proof, the bound is sharp exactly when the alternating form on the binary kernel given by xᵀKy/2 modulo two is nonsingular. Lift x and y to their palindromic zero-one vectors. A horizontal edge fixed by reflection has its endpoints exchanged, so its wedge x_i y_j−x_j y_i is zero. For a pair of distinct reflected horizontal edges, the wedge changes sign when their endpoints are both written left-to-right. The horizontal orientation sign in that row is the same for both edges. Their net contribution to xᵀ(K−K_ref)y is therefore the difference between the two weights times the same wedge, up to that common sign. Under the modulo-four hypothesis this vanishes modulo four. All off-row edges have the reference weights. The divided alternating form is consequently the same as for K_ref.

The odd conclusion follows from the known all-order sharpness classes at straight weight one. At straight weight zero, the exact known exponent for the square plus horizontal skew palette is (n−1)/2 at odd n and n−1 at positive even n. The latter equals h only at n=2. The empty order has count one. [Exact valuation at straight weight zero](https://github.com/Caleshu/math-conjectures/blob/75e068ba562b00bedffc5dd1ff0e346841646236/ResearchNotes/ProppAztecConjecture3.md)

## When reflected weights differ by two modulo four

With common parity but without the pairwise congruence, the same proof gives an explicit correction to the divided form. For each distinct reflected pair choose the edge e=(i,j) in one half, use left-to-right ordering, and let e* be its reflected edge. The correction modulo two is the sum of

    ((w_e−w_(e*))/2) (x_i y_j+x_j y_i).

A fixed edge contributes zero, and the common orientation sign has no effect modulo two. This gives an exact kernel-based criterion with arbitrary weights of common parity.

In an unweighted exceptional order the divided form has a two-dimensional radical R. Raising a single non-fixed edge from weight one to three adds the wedge of its two endpoint evaluation maps. If those maps are independent on R, the new form is nonsingular. To check this, any vector in the new radical pairs trivially with R. Since the two maps are independent on R, both evaluations of that vector must be zero. The old form then vanishes on it as well, so the vector lies in R and independence forces it to be zero. Conversely if the two maps are dependent on R, some nonzero vector of R has both evaluations zero and remains in the radical. This is an exact criterion for when one such change removes the extra factor.

For example, the following single-edge changes restore the lower bound at the three smallest exceptional orders. Rows start at one at the top. Horizontal coordinates in a row of length r are −r+1,−r+3,…,r−1, and the coordinate shown is the left endpoint. All other edges retain weight one.

    Order   Row   Left coordinate   Weighted count
      6      6          −5             294760
      7      5          −2           42626808
      8      6          −3        15396760176

Each count has valuation floor(n/2). The checker obtained these values by both signed Pfaffians and unsigned matching enumeration. It also checked 84 weight assignments obeying the pairwise modulo-four condition through order 14, including 30 independent unsigned replays. [Checker](check-propp-three-tetromino-weighted-sharpness.cjs)

## Exact weighted determinant when the two triangular halves agree

If in addition the weights are invariant under horizontal reflection, the order-n boundary determinant applies verbatim. In the recurrence for a row r and position i, replace

    h_r(u_(r,i+1)−u_(r,i−1))

by

    h_r(w_(r,i)u_(r,i+1)−w_(r,i−1)u_(r,i−1)).

The inter-row unit pivots and row signs are unchanged. The determinant, with a fixed overall sign, is the weighted matching polynomial in the top-half edge weights. To see the sign statement, the original Pfaffian has one common orientation sign for all matchings. The block reflection identity squares the boundary determinant, so the two polynomials have equal squares in an integral domain and differ by a fixed sign. [Order-n boundary determinant proof](ProppAztecThreeTetrominoBoundaryDeterminant.md)

Run `node ResearchNotes/check-propp-three-tetromino-weighted-sharpness.cjs` from the repository root.

See also the [all-order single-position classification](ProppAztecThreeTetrominoSingleEdgeWeights.md).
