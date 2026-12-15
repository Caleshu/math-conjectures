# Unequal pairs at period 848

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let A be the injective image of the labels in D × P as in
Period848Projection.md. If a four-point packing set U projects
to two doubles in P, it must be a parallelogram. Normalize

    U_0={0,d},    U_1=t+{0,e}

in the D coordinates, using the two P positions 0,1. Both steps
have order at least four by Period848Projection.md. Assume e≠±d.

## The 52 full columns

Write A_y for the y column in D, and T_v for translation by v in D.
Use indicators

    F_y=(1+T_d) A_y,        H_y=(1+T_e) A_y.

Each is binary by packing and F_y+T_t H_(y−1)≤J_D, the all-one
function. The deficit V in this inequality is the holes of A+U.
Each column has even deficit, so V projects to a multiset W
concentrated at one position or two doubles. The reflected holes
V' of A−U, translated forward by 1 in P, project to the same W.
This follows also from V*bar(U)=V'*U after translating bar(U)
and the original reflected holes forward by 1 in P and canceling
the projected mask 1+Z.

For a character η of D put u=1+η(d), v=η(t)(1+η(e)), and write
Z for the P coordinate. The two masks are

    Q=u+vZ,    Q*=conjugate(v)+conjugate(u)Z.

There is an η with |u|≠|v|. Otherwise the pair autocorrelations
would coincide by Fourier inversion, giving e=±d. For any such η,
the η sum of V over all columns is nonzero since u+v≠0 and A has
odd cardinality. An odd sum of dyadic roots cannot vanish. In

    V_η Q* = V'_η Q

the contributions of any isolated position of W can be compared
at that position and the next. The coefficient matrix is invertible
by the unequal magnitudes, so the η sums there both vanish.
Therefore W must consist of doubles at two consecutive positions.

Translate A to put W at 0,1. For every η with |u|≠|v| the last
polynomial equation now has no wraparound and gives V_η=C Q for
a scalar C. Indeed Q and Q* are coprime and for zero leading or
constant term the conclusion follows immediately by comparison.
Since Q does not vanish on the unit circle, the packing identity
A_η Q=−V_η makes A_η zero outside column zero. Consequently for
each y≠0,

    |(F_y)_η| = |(H_y)_η|    for every η,
    (1−T_(d−e))(1−T_(d+e)) A_y = 0.                         (1)

The second equality follows since |1+η(d)|=|1+η(e)| implies
η(d)=η(e) or its inverse. Counting the columns in the packing
identity gives |A_0|=3 and |A_y|=4 otherwise. These numbers solve
the equations, uniquely since 1+Z is invertible on a 53-cycle.

## An exchanging translation

We prove that for some v in D and one full column, T_v F_y=J_D−F_y.
The first part of (1) then gives the same property for H_y by
Fourier inversion. All 52 full columns are linked by

    F_(y+1)=J_D−T_t H_y,      1≤y≤51,

so the property propagates in both directions. Finally
F_0≤J_D−T_t H_52 implies F_0 and T_v F_0 disjoint as well.
Thus {0,d,v,v+d} packs with every A_y in D. Its four translates
by any one full A_y partition D and separate the entries of every
column at all base translations. Together with the P coordinate
this gives a coloring with additive index 53, impossible by
SpectralComplete.md.

It remains to prove existence of v. Set

    K=⟨d−e⟩,      N=⟨d+e⟩.

Both are nontrivial. On each coset of K+N a full column is a
union of K-cosets or a union of N-cosets. Indeed (1) holds also
for differences by arbitrary elements of K,N by telescoping.
The binary matrix (A_y(x+k+n))_(k in K,n in N) has zero mixed
differences. Such a matrix has identical rows or identical columns,
since two distinct rows differ by a nonzero constant.

If any full column is a whole coset of a subgroup of order four,
then F_y projects to a pair in a group of order four and is the
full preimage of that pair. Every pair in a group of order four
is exchanged with its complement by a translation. We are done.
Thus one of K,N has order two, since otherwise the decomposition
above and |A_y|=4 give just such a coset.

### Just one has order two

Replace e by −e and adjust t if necessary so K has order two.
All full columns are invariant under K by the decomposition and
the case already disposed of. Project to D/K of order eight.
Denote the projected step d by a, which is also the projected e.
Then F_y=H_y. The projection of F_1 is a translate of

    {0,a,z,z+a},

where a has order at least four. Indeed if a has order two,
then 2d belongs to K, giving e=−d or a step of order two,
contrary to the assumptions. The four displayed points are distinct.

If a has order four, then z=2a gives a whole subgroup, with
an exchanging shift outside it. Otherwise z is outside ⟨a⟩ and
2a is an exchanging shift. If a has order eight, the complement
of the displayed set also splits into pairs of step a, by the
identity with F_2 and H_1 above. A perfect matching on this
eight-cycle alternates, so the two displayed starts differ by an
even step z. For z=±2a use the exchanging shift 4a and for z=4a
use 2a. Lift the resulting shift back to D.

### Both have order two

Here K and N are distinct since 2e≠0. Let σ generate K and τ=2d
be the other nonzero involution in K+N besides the generators of
K and N. Thus K+N has order four, d has order four, and
B=⟨d,e⟩ has order eight. In a B-coset the full column has an even
number of points by the decomposition, and at most four by packing
with d. If all four points lie in one B-coset then F_y is a full
B-coset, with a shift outside B as desired.

Otherwise each B-coset contains a single pair of type K or N,
lying in one coset of K+N. In F_y that pair is repeated in the
other coset of K+N by adding d. Translation by τ exchanges each
of these pairs with its complement in its K+N coset. The same
τ works in both B-cosets. This proves the claimed translation and
finishes the contradiction.

Consequently every possible four-point packing in period 848
now has the form {0,d,b,b+d} after translation, with d in D and
b having nonzero P projection. For this conclusion also use the
singleton and constant projection arguments cited at the end of
Period848Central.md and in Period848Projection.md. This still
leaves the equal-pair packing to be decided.
