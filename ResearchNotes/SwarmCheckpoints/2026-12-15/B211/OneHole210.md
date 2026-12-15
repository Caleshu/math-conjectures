# A necessary reflection in the singleton phase case

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Consider the two-orbit setting of Orbits210.md when one orbit occupies
one phase. The other occupies 209 phases and uses 210 colors.
Its section U of 209 points in the group G of order 210² has
A+U missing exactly one point, where A consists of the 211 original
labels. A sum with one hole is called a near-factorization. See Kreher,
Martin and Stinson, https://doi.org/10.1007/s10801-026-01542-7 .
The following necessary conditions have short self-contained proofs.

The Sylow subgroups at 2 and 3 in G must be cyclic. Otherwise G has
a quotient of order 12 and exponent six in the former case, or order
nine and exponent three in the latter. Use the fact that 2 and 3
each occur twice in |G|. At every nontrivial character of such a
quotient the two sums of A and U multiply to a root of unity times
−1. Both sums are integers of the field of sixth roots, hence units
of complex absolute value one, by taking the norm. For a quotient
of order m, Parseval would give sum of squared A multiplicities
(211²+m−1)/m. For r the remainder of 211 modulo m, even the most
evenly distributed multiplicities have sum of squares
(211²+r(m−r))/m. Both m=12 and m=9 violate r(m−r)≤m−1.

The reflection argument of Period.md shows A is centrally symmetric.
For clarity translate the factors so the hole is zero. In the rational
group ring their product is J−1 and has an inverse. Negating one
factor still gives a packing with one hole, so it differs from that
factor by translation after cancellation. Undo the translations to
obtain a reflection of A. Write d for the repeated phase of the
original h(T), without any centering. This reflection has phase
action t↦2d−t. The unique point of A above d+105 is fixed. Denote it
by r. The reflection is y↦2r−y. For all n,m with h(n)+h(m)=2d
and h(n)≠d one has

    a(n)+a(m)=2r,

where a is the additive label map into G. In particular, for p=2,3
the h projection modulo p must admit an additive lift to C_(p²)
satisfying all these reflection identities. Indeed use the cyclic
Sylow projection and a choice of unit to match h modulo p.

A direct test for failure is the following. Work modulo four, and let
t≤211 have repeated phase d. If t²=nm with n,m≤211 and neither n nor
m of phase d, then 2a(t)=a(n)+a(m)=2r is impossible in the lift.
In fact the parities of a(t) and r are opposite. For example when h
is the base-2 discrete log on 1,...,210 with h(211)=h(t), it is enough
that t be the geometric mean of two distinct members of 1,...,210.

For other cases one could check the reflection conditions by taking
integer representatives of the phase weights and adding p times
unknown corrections. Each relation, with its constant divided by p,
is then a linear equation over Fp in the corrections. No computational
exclusion based on that test is asserted here.
