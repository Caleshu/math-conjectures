# Cyclic 53-part of the original labels suffices

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Let G be a finite abelian group, h:L→G additive, T the
211 arithmetic labels and z an arbitrary extra point. Suppose the
Sylow 53-subgroup of h(L) is cyclic. The 212 labels h(T) and z
cannot tile G with unique sums. The extra point is allowed to
generate a second 53-direction.

In particular no periodic proper 212-coloring with a proper missing
color can factor through any finite abelian quotient with cyclic
Sylow 53-subgroup. Apply MissingLift.md, whose last coordinate
carries only the extra label. The theorem strengthens Sylow.md in
the direction needed here.

Remove the factors of G of order prime to 106 as in CyclicTwo.md.
Write G=D × P with D a finite 2-group and P a finite p-group, p=53.
The projections of the original labels on P lie in a cyclic subgroup
C, identified with the additive group modulo p^k. We allow C trivial
initially. Let A be the multiset of labels including z, U a tiling
complement, and M the multiset of D projections of A, so |M|=4p.
Write U_y for the indicator on D at y∈P. Convolution uses ordinary
counts.

Take any nontrivial character (η,χ) of D × P with nonzero U sum,
called active. Its A sum is zero. Call the order of χ restricted to C
p^a. Then χ(z_P) also has order at most p^a. Indeed by the vanishing
sum it lies in the field of dyadic and p^a-th roots of unity, and the
next higher p-power roots have greater cyclotomic degree. If a=0
this gives χ(z_P)=1, hence the η sum on M vanishes.

If a>0 use as primitive p^a-th root the value of χ on the generator
1 of C. Associate to z the position j modulo p^a having this same
phase as χ(z_P). In the 211 original positions reduced modulo p^a
with j appended, at each lower remainder modulo p^(a−1) the η-sums
on all p high digits agree. This is cyclotomic irreducibility over
the dyadic field, as in Sylow.md.

There is an active pair with η trivial. Otherwise the sizes |U_y|
would all equal |D|/(4p), impossible. Its level b is positive, since
a=0 would have nonzero A sum. At that level append the associated
position j0 for z. In these ordinary positions each lower remainder
r has the same multiplicity m_r on each of its p high digits, and
Σ m_r=4. Fix any permutations of the high digits separately over
each lower remainder and make lists A_i on D by collecting the
i-th digit across the remainders, including the D coordinate of z
at its assigned digit. Each list has size four.

## Where the extra position matters

For every active pair at level b its extra position must equal j0.
In fact reducing the dyadic coefficients of the digit equalities
modulo a prime above 2 replaces each η value by 1, so the counts
have equal parity across the high digits. Comparing the two putative
extra positions, their mod-two difference has at most two entries.
No nonempty support of this size can be constant across p digits.
Hence all active pairs at level b give equal η sums on the A_i.

For a>b each lower remainder determines a whole position at level b,
hence contains at most four original labels. Even after including
the extra point at its associated position, there is an empty digit
and all the η sums are zero separately on each digit. Reducing modulo
two gives even counts everywhere. Project these counts to level b
and compare as before. The associated position of z reduces to j0.
Thus every A_i has zero η sum in this case.

For 0<a<b there are at most four original positions at level a, since
the original labels use at most four lower remainders at b. Therefore
an empty digit always exists and all η sums vanish separately, giving
zero η sum on M. No compatibility of the assigned extra position
at these lower levels is required. The proof does not claim that
the extra point has one common replacement in C at every frequency.

## Recovering the common complement

As in Sylow.md the values L(x,y)=(M*U_y)(x)/p are nonnegative integers.
For clarity, in the group ring modulo p with p^r killing P, apply
A^(p^r−1) to AU=J. The result is zero, so M^(p^r) U_y=0 by Frobenius.
Multiply by U_y^(p^r−1) and use that multiplication by p^r permutes D
to get M*U_y=0 modulo p.

Fix x and a coset of C in P. By the active-pair statements the Fourier
spectrum of L along that coset contains only the constant 1/p and
level b. Indeed all nonconstant terms of restriction level zero or
other than b are killed by M. Thus on this coset L depends only on
its coordinate modulo p^b. Over each lower remainder the p values
sum to one, hence are all zero except a single one. Meanwhile
(A_i−A_j)*U_y depends along the coset only on the position modulo
p^(b−1), because the active levels a≥b are killed by the difference.
It vanishes at each y where L is zero, by nonnegativity, so vanishes
identically. Consequently every A_i*U_y equals L. Summing U_y over
the p lifts of any one lower remainder in the coset gives a common
tiling complement on D.

Finally use the lower-remainder lifting in CyclicCompletion.md.
It applies to the original labels in C, since they use at most four
lower remainders. It changes their high digits to additive labels
modulo 53 by one shift per remainder. Choose those permutations
in the preceding proof. The common complement gives a four-color
rule on D separating every translated list, and its composition
with the D projection and the additive mod-53 coordinate contradicts
SpectralComplete.md. This proves the theorem.
