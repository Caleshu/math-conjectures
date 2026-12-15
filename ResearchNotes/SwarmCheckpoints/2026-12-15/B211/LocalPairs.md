# Local pairing counts and full coverage

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

These observations use no additive model of the coloring. Let C be
a proper 212-coloring of L and let H_±(x) be the color omitted on
x±T. Write τ for translation, P=Σ_i τ_(t_i) and P*=Σ_i τ_(−t_i).

## A symmetric array at every base

Consider the symmetric 211 by 211 array C(x+t_i+t_j). Each row
contains distinct colors. For a fixed color c, its off-diagonal
entries give a matching of the 211 indices. The unmatched indices
are exactly those with

    C(x+2t_i)=c    or    H_+(x+t_i)=c.

The two alternatives are disjoint. Hence for each c their total
u_c is a positive odd integer. Summing over c gives 422. Thus

    Σ_c (u_c−1)/2 = 105,

and at least 107 colors have u_c=1 and give matchings of 105 edges.
Each such matching consists of whole sets of factor pairs. If ij
has another representation kl with k,l also in [211], then the
same color appears at k,l. This includes a possible diagonal.
For any two distinct products m,n appearing in a single color one
has max(m,n)/gcd(m,n)>211. The same results hold with every plus
replaced by minus.

## Full coverage in both directions

For a given color c write f for its indicator, U for its support,
and h_± for its indicators in H_±. The row and column defect counts
in the array C(x+t_i−t_j) coincide, since

    P* h_+ = 211−P*P f = P h_-.

Call their common zero set F_c. It consists of centers where c is
in every translate of T through the center, equivalently in every
translate of −T through it. In particular U⊂F_c. In set notation,

    F_c−T = U−T,     F_c+T = U+T.

For instance x∈F_c implies that for each i there is one j with
x−t_i+t_j∈U. This gives one inclusion in the first equality.
The same calculation in the opposite direction gives the second.
Thus a repeated application of the coverage test does not enlarge
F_c again. Every point of F_c is a barycenter of points of U. Indeed
the witnessing map i↦j is a permutation by the other clique orientation,
and summing t_j−t_i gives zero. In particular any real linear functional
bounded above on U has the same supremum on F_c and on U.

At each x let k_c be the common defect count. We have Σ_c k_c=211
and k_(C(x))=0. Consequently

    #{c≠C(x) : x∈F_c} = Σ_(c:k_c≥2) (k_c−1).

The left side vanishes for every x exactly in the proper missing-color
case of MissingLift.md. The matching count above does not force this
vanishing. In particular the two arrays have different centers of
reflection, and no claimed implication between their separate matching
conditions is used here.
