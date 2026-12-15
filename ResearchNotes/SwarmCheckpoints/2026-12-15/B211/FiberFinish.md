# No fiber of size at most two in palette

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** For any proper 212-coloring of the full exponent
lattice and any surjective homomorphism h to an abelian group
of order 212, every fiber of h uses at least three colors.
The same holds on the nonnegative lattice, by a translation
limit through multiples of 212 in every coordinate.

Use SmallFiber.md, FiberSteps.md, FiberArith.md and FiberLarge.md,
and the odd-index conclusion of FiberRigid.md. FiberTile.md and
the rest of FiberRigid.md are not needed for this proof. A fiber
using at most two colors would give the following data.

* h=(J,Y) where J takes values in the Klein group {0,v,w,v+w}
  and Y takes values in F53 with Y(2) nonzero.
* There is a bit A on the Klein group, with A(v)=A(w)=1.
  The least marked prime q with A(q)=1 is 5 or 7. Every label
  of A-value zero has J=0 and its Y-value occurs at most twice
  within that row. On the J=v row Y is injective. No label on
  primes through c=floor(211/q) has J=w.
* The character ε on the subgroup M of duplicate differences
  of h takes the value −1 at every nonzero such difference.
  With L6 the lattice through 13 and K=ker h ∩ L6, [L6:K]=106
  and [K:K ∩ M] is odd. The latter follows from the computation
  in Pairs.md as in FiberRigid.md since c≥30.

## The signs give an injection on the primes through c

Extend ε to a two-power character λ on L by using roots in a
Smith basis. On K this character takes only sign values, since
an odd power of each element lies in K ∩ M. The image G on L6
of the homomorphism

    t ↦ (A(t),Y(t),λ(t))

has order 106 or 212, since the first two coordinates map L6
onto a group of order 106 with kernel K. The first six axes
give an injection of all 100 labels smooth through 13, by
the duplicate signs. Order 106 is impossible by smooth106 in
period.py already on the four axes through 7. Thus G has order
212 and contains the element τ=(0,0,−1) of order two.

Use additive notation for G except in the last coordinate.
For each prime p above 13 through c choose a lift l_p in G
of its pair (A(p),Y(p)). Write ρ_p for λ(t_p) divided by the
last coordinate of l_p. Use a dummy index 0 with ρ_0=1 for
the smooth labels. Each other label on the prefix is in exactly
one block p n with n smooth through 13.

Group the ρ values by equality up to sign, choose a representative
of each group, using 1 for the group of index 0, and replace each
ρ by its quotient by the chosen representative. These quotients
are signs. Adjust l_p by τ when the quotient is −1. This retains
every required opposition. Indeed any two labels with equal
(A,Y) have equal h on this prefix, so their original λ values
are opposite. Their provisional G lifts have last coordinates
equal up to sign, since the kernel of the first two coordinates
in G is {0,τ}. Their two ρ values must consequently be in the
same group. The replacement has preserved their ratio.

We now have additive weights in G injective on all labels
smooth through c, and still projecting to (A,Y). The weight of
2 has order 53 or 106 since A(2)=0. For q=5 this already gives
an injection on all labels smooth through 41.

## Three additional blocks for q=7

Here c=30. There must be a second marked prime r≤29. Otherwise
among the 139 labels smooth through 29 at most 30 are marked,
leaving at least 109 of A-value zero where at most 106 can fit.

Write l(n) for the weights just obtained. Assign new weights

    l(31)=l(r)+τ,     l(37)=l(35)+τ,     l(41)=l(42)+τ.

The three new cofactor blocks have sizes 6,5,5. Before the τ
shift the copied labels are

    r·{1,...,6},       7·{5,10,15,20,25},       7·{6,12,18,24,30}.

All are at most 211, use only primes through 29 and have J=v.
Indeed the cofactors of r and of 7 have no marked prime.
The three lists are disjoint, since r>7 and the final two
cofactor lists are disjoint. Hence their (A,Y) values are
distinct and each occurs just once throughout that prefix.
Shifting by τ fills the unused partner of each. This gives an
injection on the labels smooth through 41 also in this case.

## Finite contradiction

The four logged cases in direct.log for K=212 and w2=2,4 in
each group C,V exclude precisely this conclusion for weights of
2 of order 106 or 53. The counter for a prime is incremented
on entry *before* placing that prime. In all four cases there is
no entry for prime 43, so no placement through 41. In the cyclic
group the two indicated weights represent the two orders up to
automorphism. In C106 × C2 the 53-component can be normalized
and GL(2,2) acts transitively on nonzero bit vectors. Sorting
the equal cofactor blocks at 37 and 41 does not affect existence.
For reproduction use direct.cpp as in SixAxes.md with arguments

    211 212 C 2
    211 212 C 4
    211 212 V 2
    211 212 V 4

All four runs are already recorded. This finishes the proof.

This is a restriction on arbitrary 212-colorings. No argument
here produces a fiber with at most two colors, so the original
question is still unresolved.
