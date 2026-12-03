# Propp’s triangle matchings count Hardin’s binary arrays

A binary triangle has entries 0 or 1 and rows of lengths 1 through m. Require every entry above the bottom row to equal at least one of the two entries immediately below it. This is the binary column of Hardin’s A214352. Flipping the bits in alternate rows turns the condition into forbidding monochromatic up-triangles of three neighboring entries. Hardin’s A183278 counts half the latter arrays, equivalent to fixing their top bit. Write A_m(w) for the number of the former arrays with bottom word w of length m, and A_m for the count with arbitrary bottom. Set A_0=1. [A214352, column 1](https://oeis.org/A214352) · [A183278](https://oeis.org/A183278)

Let E_n be the augmented equilateral triangle in Figure 15 of Propp’s survey, with n exterior vertices in the bottom row. For an even subset D of its bottom positions, let E_n(D) keep those bottom vertices, all vertices above them and all inserted centers. For a binary word w of length n−1, bracket it with zeros and retain exactly the positions at which consecutive bits differ. Denote this set by D(w). Every even D arises from exactly one such word. Then

    M(E_n(D(w))) = 3^(|D(w)|/2) A_(n−1)(w).

In particular, let M_n* be the ordinary perfect-matching count of E_n if n is even. If n is odd, let M_n* count perfect matchings after removing just the rightmost bottom corner. For every n≥2,

    M_n* = 3^floor(n/2) A_(n−2).

For n≥3 this is also 2·3^floor(n/2)·A183278(n−2). Thus the usual matching counts at every even side give a scaled even subsequence of Hardin’s sequence. Removing a single corner at odd sides supplies all intervening terms. [Propp’s Figure 15](https://library.slmath.org/books/Book38/files/propp.pdf#page=32)

## Group matchings by the corners assigned to each cell

Every edge belongs to one up-triangle block, namely the four vertices formed by its three exterior corners and inserted center. Assign each present exterior vertex to the block containing its matching edge. Each block receives either one corner, matched to its center, or three corners, matched together with its center by one of the three perfect matchings of K₄. Conversely any assignment of every exterior vertex to an incident block, with one or three assigned to every block, gives exactly those local choices.

There are n(n−1)/2 centers. The number of retained exterior vertices is the same plus |D|, since the rows above the bottom have lengths 1 through n−1. It follows that exactly |D|/2 blocks receive three corners in every assignment. Thus every assignment represents 3^(|D|/2) perfect matchings. This is the local grouping behind the published divisibility argument. The rest of the proof identifies the assignments explicitly with binary arrays. [Hwang, Sheikh and Hartke, Theorem 1](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1n10)

## Convert each corner assignment into a binary array

Number the exterior rows r=1,…,n from the top. Let a_(r,i) be the indicator that the exterior vertex at (r,i) is assigned to a cell whose apex lies in the preceding row. The top has a_(1,1)=0. At the bottom, a_(n,i) is exactly the indicator of D, including a zero for a removed vertex.

For a band of cells between rows r and r+1, abbreviate a_i=a_(r,i). The cell with apex i receives that apex if and only if a_i=0. Let b_i,c_i indicate its lower-left and lower-right corner assignments. The cell receives an odd number of corners if and only if b_i⊕c_i=a_i, where ⊕ means addition modulo two. At the next exterior row, put a′_j=a_(r+1,j)=c_(j−1)+b_j, with c_0=b_(r+1)=0. The sum is an ordinary sum and is at most one because a vertex is assigned only once. In particular Σ_j a′_j≡Σ_i a_i mod 2, so every a-row has even parity.

For each r make a row v of r+1 bits. Start it with v_1=0 and set v_(i+1)=v_i⊕a_i. Its final bit is zero by even parity. Write v′ for the next bit row. Taking prefix sums of a′_j=c_(j−1)+b_j and using c_i⊕b_i=a_i gives

    b_i=v_i⊕v′_(i+1),       c_i=v_(i+1)⊕v′_(i+1).

Hence at each position j the two predecessor-corner indicators c_(j−1), b_j are exactly the two disagreements of v_j with its lower neighbors v′_j and v′_(j+1). At most one of these disagreements is allowed. That is precisely the condition that v_j equals at least one of its lower neighbors. At the endpoints one neighbor is the retained side zero.

Conversely, start from such a bit array with zero left and right sides. Define a as consecutive differences within its rows, and b,c by the displayed diagonal differences. Every cell gets an odd number of assigned corners, and no lower vertex is assigned twice because v_j must match at least one of its two lower neighbors. A vertex above the bottom that was not assigned from above is assigned as the apex of its cell below. The bottom vertices assigned from above are exactly the changes in the final bit row. The two constructions are inverse.

The v-rows have lengths 2,3,…,n+1. Deleting the fixed zero at each end gives an empty top row followed by an ordinary binary triangle of side n−1. Its bottom is w. Every such ordinary triangle extends by adding the side zeros, because at both boundaries a zero has a lower neighbor zero. This proves the refined identity.

For even n take D to be all n bottom positions. Its inner word is 1010…1 of length n−1. For odd n take D to be all but the rightmost position. Its inner word is 1010…0 of length n−1. In both cases consecutive inner bits differ, so none of the bits immediately above this bottom word is forced by it. Deleting the alternating row leaves an arbitrary valid binary triangle of side n−2, which proves the unconditioned identity.

## A Pfaffian formula for every prescribed bottom row

Let J_n be the skew matrix with upper entry one at (i,i+1) and zero at other upper entries. Let T_n send a length-n row to its n−1 adjacent pair sums. Define S_1=(0) and S_n=J_n+T_nᵀS_(n−1)T_n. The integral boundary Pfaffian proof for E_n extends to E_n(D): each deleted vertex lies on the outer face, so any face it opens joins the outer face; all remaining bounded faces retain the same Pfaffian orientation. The center-incidence equations still have unit pivots at the apex vertices of the blocks. Give the retained bottom vertices independent values and the deleted bottom vertices value zero. The exterior evaluation maps are the same Pascal sums with those zeros. Thus the restricted skew matrix is exactly 3 S_n[D], the indicated principal submatrix. Equivalently,

    A_(n−1)(w)=|Pf(S_n[D(w)])|,

with empty Pfaffian one. This applies to every word, with matrix order at most n. The unconditioned formula above gives an explicitly computable Pfaffian for all indices of A183278. [Integral Pfaffian proof](ProppEquilateralTriangleExactValuations.md)

## Verification

A binary-row dynamic program checked all 4,094 bottom words through length 11 against the Pfaffian minors. Independent unsigned matching enumerations verified the unnormalized formula for all 62 bottom words through length 5. The unconditioned counts matched the row program through side 13 and all 16 values displayed in the OEIS entry, including both parities. The proof and checker cover every side. The scoped search found the prior sequence and the prior local grouping. Priority for the connection remains unverified. [Runnable checker](check-propp-hardins-binary-arrays.cjs)

Run the checker from the repository root:

```sh
node ResearchNotes/check-propp-hardins-binary-arrays.cjs
```

The same correspondence gives [a real-rooted run-count polynomial](ProppHardinRuns.md) at every size.
