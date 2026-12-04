# Every single-position weight change that restores sharpness

For the three-tetromino Aztec count A356514, the power of two in the unweighted count exceeds floor(n/2) exactly at n≡6,7,8 modulo 12. At each such order one can lower the exponent to exactly floor(n/2) by changing the weight of one straight tile from one to three. Moreover all the successful positions admit a periodic classification. Write n=12m+c with c∈{6,7,8}. The number of successful positions in the whole diamond is

    c=6: 46m²+30m+4,
    c=7: 56m²+60m+16,
    c=8: 48m²+60m+16.

Three choices that work in the indicated classes at every order are row 6 and column 1 for c=6, row 5 and column 2 for c=7, and row 6 and column 2 for c=8. Here the row is counted from the top and the column is the left endpoint of the horizontal matching edge in that row. Reflections supply equivalent positions. [Unweighted sharpness theorem](https://github.com/Caleshu/math-conjectures/blob/75e068ba562b00bedffc5dd1ff0e346841646236/ResearchNotes/ProppAztecThreeTetrominoSharpness.md) · [Single-edge perturbation criterion](ProppAztecThreeTetrominoWeightedSharpness.md)

## Explicit periodic radical vectors

All formulas in this section are binary. Let U_s denote the interval seed of a triangular half. In row r it is zero if r<s and otherwise is the sum of the initial segments of lengths s and r−s. Write a half vector as Σ_s α_s U_s. The two vectors below use 12-periodic seed coefficients truncated at n.

    n mod 24   word v         word w
        6      001010011011   001011100011
        7      001001001001   000010110100
        8      001101100101   001100011101
       18      001010011011   000001111000
       19      001001001001   001011111101
       20      001101100101   001100011101

The claimed radical vectors on the full diamond are (v,v) and (w,w+v), with lower halves read from the opposite tip. To verify them, use P_α(j)=Σ_(s≤j) α_s with starts at s=1. For the boundary values and within-half adjacency contribution,

    u_α(i) = P_α(n)+P_α(i−1)+P_α(n−i),
    f_α(i) = α_i+α_(n+1−i).

The first equality is the sum of the two initial-segment indicators in the seeds. The second holds for each seed by the interior difference recurrence. For half vectors α,β the binary adjacency equations at the joining rows are u_α=f_β and u_β=f_α.

It remains to check the divided form. The existing sharpness theorem evaluates it on two copies of the half form H plus the middle-edge pairing. For distinct seeds the half-form entry is F_n(max(s,t)), where F_n(t)=floor((n−1)/2)−floor((t−1)/2) modulo two. The diagonal is zero. Thus, setting Q_α(j)=Σ_(t≤j)F_n(t)α_t, one has

    H(α,U_s) = F_n(s)P_α(s−1)+Q_α(n)+Q_α(s).

For 1≤a≤h=floor(n/2), the half-solutions X_a=U_a+U_(n+1−a) and Y_a=Σ_(s=a)^(n−a)U_s have boundary coordinates (e_a,0) and (0,e_a) in the first h positions of the boundary palindrome space. The full binary kernel has basis (X_a,Y_a) and (Y_a,X_a). Because the centers are zero for these joining values when present, the full divided-form pairings of (α,β) with this basis are

    H(α,X_a)+H(β,Y_a)+u_β(a),
    H(α,Y_a)+H(β,X_a)+u_α(a).

These identities reduce the radical verification to a small periodic certificate. For a fixed n modulo 48, each word is 12-periodic, F_n is 4-periodic, and each prefix P_α and Q_α has period dividing 24. Thus H(α,U_s) has period dividing 24 in s and its prefix sum has period dividing 48. Both boundary equalities and both radical pairings therefore depend only on n and the relevant index modulo 48. One representative 96≤n<144 in each exceptional class modulo 48 has at least 48 positions in each applicable index range. Evaluating the displayed formulas at those representatives gives zero for each of the 5,808 boundary comparisons and 2,896 divided-form comparisons. The attached checker carries out these finite identities directly. It is enough to check these representatives because the formulas, including all prefixes beginning at zero, have the proved periods.

At each of the advertised edges, the two endpoint evaluations of (v,v) and (w,w+v) form an invertible two-by-two binary matrix. The evaluations depend only on the coefficient word and the fixed row and column. The determinant is one in each of the six residue classes in the table, checked directly at their least representative. This also proves that the two full radical vectors are independent. The earlier sharpness theorem proves that the dimension of the radical is two, so they form a basis.

## Classify and count the successful positions

For row r≤n in the top half and endpoint i, the two evaluations are the column vector

    e(r,i) = (P_v(r)+P_v(i−1)+P_v(r−i),
              P_w(r)+P_w(i−1)+P_w(r−i)).

Raising the straight weight from one to three restores sharpness exactly when det[e(r,i),e(r,i+1)]=1. This follows from the rank-two correction on the two-dimensional old radical. The bottom-half evaluation adds v to w, so exactly the same positions work when those rows are counted from the bottom tip. A reflected fixed edge cannot appear in the successful set since its endpoint evaluations coincide.

Each word has even weight, so P_v and P_w have period 12. In the 18 and 19 classes the word w differs from the 6 and 7 classes by v, and in classes 8 and 20 it is unchanged. Adding v to w does not affect the determinant. The position test consequently depends only on c, r mod 12 and i mod 12.

For a given c, let E be the number of successful residue pairs on the full 12 by 12 table with row and column in 1,…,12. Let L count those with an actual column smaller than the row within that table. Define E_c and L_c by restricting the row to 1,…,c. Evaluating the displayed endpoint formula gives

    c      E      L      E_c    L_c
    6     46     18       20      2
    7     56     32       26      8
    8     48     22       32      8

For row r=12q+a and column i=12p+b with 1≤a,b≤12, the condition i<r allows q preceding full column blocks, plus the columns b<a in the last block. Summing over the m full row blocks and the final c rows gives E binom(m,2)+(L+E_c)m+L_c top-half positions. Doubling gives the three stated polynomials. The proof classifies every position, including boundaries and the least exceptional orders.

The checker also counted the effect of each of the 128 straight positions at orders 6,7,8 directly by unsigned matching enumeration. For an edge e, its weighted count after the change is the original count plus twice the count with both endpoints of e removed. All direct parity results match the classification. The higher exponents of the unweighted model remain a separate question. [Checker](check-propp-three-tetromino-single-edge.cjs)

Run `node ResearchNotes/check-propp-three-tetromino-single-edge.cjs` from the repository root.
