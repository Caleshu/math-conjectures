# Two coordinates for the exceptional case

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This is a private supplementary note. The identities here are exact, but the constraints in the last section do not close the tail. Use h=2^m≥8, b=h−1, C=2h, M=h+1 and T=bC−M as in four-delay.md. Let E take the value 1 when its arguments sum to 1, and 0 otherwise.

## A paired square

Put i=2u+Cv and set A(u,v)=f_i and B(u,v)=f_{i−b}. The letters here label the two parities and are local to this note. The relation at the edge of the square is (u+h,v)=(u,v+1) in both arrays. Write S=A+B pointwise. At a positive output index the exact four-delay rule becomes

    A(u,v) = E(S(u−1,v), A(u,v−1), B(u,v−b+1))
    B(u,v) = E(S(u,v−1), B(u−1,v), A(u+1,v−b)).

Indeed T=(b−1)C+b and T+b=bC−2. The displayed sums S count both bits of a neighboring cell.

On 0≤u,v<h with i<T, put P(u,v)=[the binary AND of u and v is zero]. Then

    A(u,v) = P(u,v) [u≥v or u is odd]
    B(u,v) = P(u,v) [v>u or v is odd].

Thus the union of the two supports is exactly Pascal parity. The two bits are both 1 when the smaller coordinate is odd and P=1.

For the proof, on v=0 the pair is (1,0), and on u=0 with v positive it is (0,1). The first axis follows from the starting terms. For the second, use §2 of three-delay.md at z=2v,t=v and z=2v−1,t=v. The second lies at the outer right endpoint of the evolving row, and the first just beyond it. For v=1 this is the explicit starting row. Here i<T ensures v≤b−2.

At interior points the long inputs are zero. Suppose u>v. Put L=P(u−1,v), D=P(u,v−1). The left cell has bits (L,L[v odd]), and the lower cell has (D,D[v even]). If the left cell is diagonal its bits are zero, as required by these formulas. For v even the resulting bits are (L xor D,0). For v odd they are (L xor D,L xor D), since in evaluating A the sum is 2L+D and L=1 implies D=1 in that case. To see this last implication, u−1 is even when L=1 and v odd, so u and u−1 differ only in the low bit. The higher bits of v and v−1 agree too. Pascal parity says P(u,v)=L xor D. Interchanging the coordinates and lanes proves the other strict inequality. On the positive diagonal L=D, and either both predecessors are empty or the two output sums are both at least 2. This proves the formulas.

## Constraints at a later sum

Write g_j=f_{n−j}. Assume n>4T and g_j=0 wherever f_j=1 on 0≤j≤T+2C. In particular this holds if there are no odd pairs at all. A singleton pair can invalidate the assumption if its smaller index lies there. For each index j used as an output below, j<n, so g_j=E(g_{j+2},g_{j+M},g_{j+C},g_{j+T}).

We obtain

    g_{2u}=0                              (0≤u≤b)
    g_{M+Cj}=0                            (0≤j≤b−3)
    g_{T+2u}=0                            (2≤u≤b−1)
    g_{M+2u}=g_{C+2u}=c_u                 (2≤u≤b−1)
    c_u=0                                 (u even in this range)
    g_{M+C+2u}=c_u,  g_{2C+2u}=0,
    g_{2T+2u}=0                           (3≤u≤b−2, u odd).

The first two lines are the axes. For the necessary later entries write H_z(t)=f_{T+bz+2t}. The two starting rows H_{−2},H_{−1} on 0≤t≤b have supports {0,1,b} and {1}, as in four-delay.md §C. The inputs f_{bz+2t} for z=0,1,2 are respectively all ones, the odd times and the odd times at least 3. Using H_z(0)=H_{z−2}(b) and the four-delay update in increasing t gives

    H_0 has support {0} and the odd t≥3,
    H_1 has support the even t≥2,
    H_2 has support {0} and the even t≥4.

For example H_0(1)=H_0(2)=0, after which its bit toggles. H_1(1)=0 and H_1(2)=1, and the two incoming bits from H_0 and the odd-time input thereafter force the displayed alternation. The first three positive times on H_2 are zero and the update then alternates.

For even u≥2 up to b−1 the square formula gives both f_{M+2u} and f_{C+2u} equal to 1. At j=2u the three short successors therefore vanish in g and the reverse equation forces g_{T+2u}=0. For odd u≥3 use H_0 directly. The same equation with g_{T+2u}=0 gives the equality defining c_u. At odd u in the stated range H_1(u+1)=H_2(u+1)=1. Using the reverse equations at M+2u and C+2u and c_{u+1}=0 gives c_u=g_{M+C+2u} and then c_u=E(c_u,g_{2C+2u}), forcing g_{2C+2u}=0. Finally the three short successors of T+2u all vanish in g, so the reverse equation there forces the last zero.

The last conclusion reaches past the interval of assumed disjointness. It still leaves odd c_u undetermined and gives no block of T consecutive zeros. No assertion of a fifth-term exclusion follows from this note alone.
