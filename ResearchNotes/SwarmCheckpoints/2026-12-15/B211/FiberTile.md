# A full 106-label paired row forces exact tilings

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue FiberArith.md with |P|=106. The other two rows have
lengths 53 and 52. Write S for the full one, E for the shorter
one. Write s,e for their J values, so δ=s+e. Write L_j for the
J-fiber of j, H=L_0, and write Y for the additive F53 coordinate.
Then h=(J,Y). In L_0 the two distinguished colors occur precisely
on Y=0. In L_δ call their union D and its indicator g. No other
J-fiber can use them. In this file D is the set of actual
occurrences, replacing the set of candidate phases of SmallFiber.md.

Pass to an invariant measure under ker h as in SmallFiber.md.
Let g_b be the probability of D on any one site of Y-value b
in L_δ. For x in L_e the clique x+T has its L_0 positions coming
from E and its L_δ positions from S. There is exactly one of
the two colors at its L_0 positions unless −Y(x) is the missing
Y-value of E, when there are none. Thus the sum over x+S of g
is at most one in the former case and at least one in the latter.
Its expectation in either case is Σ_b g_b, since S covers all
Y-values once. Both cases are therefore equalities. On L_δ the
clique x+T can use the two colors only at x+P. Its expected
number of such uses is two, since P covers all Y-values twice.
Therefore it uses each exactly once. The same arguments work
for reverse cliques. Choose a sample satisfying these conclusions
at every translate. We have

    Σ_(t in S) g(x+t)=1            on L_e,
    Σ_(t in P) g(y+t)=2            on L_δ.

If a is the signed indicator on L_δ, giving values +1 and −1
to the two colors and zero elsewhere, then Σ_(t in P) a(y+t)=0.
On L_s there is a single occurrence on L_0 from S, so the sum
of g on the E positions is at most one.

## A signed sum on the full prime row

For a vector m in M, the duplicate subgroup of SmallFiber.md,
let ε(m) denote the sign of translation of the binary function
on h=0. This is a character, with ε(m)=−1 for each nontrivial
difference of equal-h labels. We claim the binary function

    F(x)=Σ_(t in S) a(x+t),       x in L_e

obeys F(x+m)=ε(m)F(x) everywhere.

For a duplicate difference m, this is immediate except possibly
on the one missing phase of bases. Elsewhere F is opposite to
the sign at the unique L_0 position of h-value zero, and that
sign flips at m. Thus B=(1+T_m)F is supported on the missing Y
phase, with T_m denoting translation. The P sum annihilates F
and B by commutation. On looking at a single Y-value of the base,
this last equation on B contains only the two labels of P having
one given Y-value. Hence (1+T_d)B=0 at all points for every
duplicate difference d. Taking d=m gives (1+T_m)²F=0. Boundedness
forces (1+T_m)F=0, by applying the second-difference recurrence
to the sequence (−1)^k F(x+km). This proves the claim.

## When the duplicate sign is nontrivial inside the prime row

Let R=⟨S−S⟩. Assume there is an m0 in M ∩ R with ε(m0)=−1.
Then

    D+M=D,                a(y+m)=ε(m)a(y) for m in M.         (1)

Here is a proof. On each R-coset the set D is periodic by 53R,
by applying the 53rd power of the S sum modulo 53 to its tiling
equation, first translating S by one label to put it in R. This
works since the sum of 53 shifted indicators is then either zero
or 53. The values F(y−t), t in S, are identical at every y in D.
By the translation law they are also identical at each point
in D−m for fixed m in M. These two tilings thus share a common
sign function F that is anti-invariant at m0.

For clarity, translate the cosets and S into R. Put Q=R/53R.
On Q form a graph joining each group of sites y−S for y in
either of the two projected tilings, and adding edges at m0
everywhere. We retain each displacement in R, including any
loops. Along a lifted edge of the first kind F is unchanged,
and along one of the second kind it changes sign.

For any connected component choose a root. Displacements of
closed walks from it form a subgroup of 53R with a well-defined
sign character, by lifting walks and using that F is never zero.
Extend this character to a character χ on R of two-power order
by a Smith basis. There is a function u on Q nonzero exactly on
that component for which χ(x)u(x mod 53R) satisfies all the edge
laws on R. To define u at a vertex use the sign of any path
from the root to that vertex divided by χ of the lifted path
displacement. Two such choices agree by the closed-walk rule.
In particular χ(m0)=−1, since 53 repetitions give a closed
walk with negative sign and χ has two-power order.

Write D_i for each of the two projected tilings. Fix t0 in S.
The function b_i(y)=1_(D_i)(y) u(y−t0)/χ(t0) satisfies

    Σ_(t in S) χ(t) b_i(x+t)=u(x)

using the unique tile at x. The operator on the left is invertible
on Q. At any Fourier frequency its multiplier is a sum of 53
terms χ(t)ζ^(λ(t)), where ζ is a primitive 53rd root and λ is
linear on Q. A zero would give equal coefficient sums of χ in
each of the 53 buckets by irreducibility of Φ_53 over the field
of two-power roots. The common sum cannot be zero, since an odd
number of two-power roots cannot sum to zero, as also seen by
reduction at a prime over two. Thus every bucket is occupied once
and all χ(t) are identical. This contradicts χ(m0)=−1 in R.

We conclude b_1=b_2. At any point of disagreement of D_1,D_2
choose the component of y−t0 to get a contradiction. This proves
D=D−m, and the sign law for a follows from F at the active sites.

## A case guaranteeing the hypothesis

If S is the row with J=v of FiberArith.md, the hypothesis for
(1) holds. In fact R contains every unmarked prime axis through c,
using q and its product with that prime, and the differences of all
marked primes of this row. For q=5 it also contains 2t_q by q³.
All P labels smooth through 41 are then in R. There are 155 labels
smooth through 41, since just 56 labels have a prime above 41,
giving at least 155−53=102 in P ∩ R. If q=7 the 139 labels
smooth through 29 have at most 17 with two prime factors at
least 7, counting multiplicities. The possible pairs are 7 with
7,11,13,17,19,23,29 contributing at most 4+2+2+1+1+1+1,
and 11 with 11,13,17,19 and 13 with itself contributing five.
After removing also the at most 53 marked labels at least 69
unmarked labels remain in R. For q=11 or 13 the 68 labels
smooth through 7 are all there. In every case two of these P
labels agree in Y and give the required m0.

This proves (1) for this case regardless of the rank of M.
The case |P|=105 does not have the initial counting equality.
