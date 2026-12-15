# Two independent parity directions at period 848

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let A be the injective image of the 211 arithmetic labels in a group
G of order 848 as in Period848Projection.md. Suppose A packs by

    U={0,a,b,a+b},

where a,b generate G and are independent modulo 2G. Then at least
one of a,b has zero projection to the factor of order 53. Thus this
case is impossible when the four projected positions are distinct
or when the projection has a double at the center and two singletons.

## The rotation rule

Write H=2G, d=2a, e=2b. Thus |H|=212 and d,e generate H. Express
each label image uniquely as

    u_i+x_i a+y_i b,     u_i in H,     x_i,y_i in {0,1}.

For every μ,ν in {0,1} the 211 positions

    u_i+μ x_i d+ν y_i e                                     (1)

are distinct in H. These are exactly the contributions to the
U-sum in a given parity class, after subtracting its representative.
For instance to end with even a-coordinate one adds a precisely to
the labels with x_i=1, producing the carry x_i d. To end with odd
a-coordinate there is no carry. The two coordinates are independent.

Translate to make zero the missing position of the unshifted list.
Let S,T be the positions whose x,y bits respectively equal one.
Here T denotes this subset of H only. On each nonzero coset of
K=⟨d⟩, the set S is either empty or the entire coset. On K it has
the form

    −d,−2d,...,−r d,     0≤r≤|K|−1,

with the empty set allowed. Indeed the successor by d of a shifted
position must itself shift unless it is the hole. The hole after
the shift is −r d. The same statements hold for T and N=⟨e⟩,
using s in place of r. They hold after shifting the other bit as
well, by the fourth injection in (1). In a new alignment with hole
h all these statements are read relative to h. In particular r,s
are determined by the respective cardinalities modulo |K| and |N|.

For later use, neither bit can be constant and neither value of
either bit can occur fewer than four times. In the original additive
coordinates zero occurs at all 14 squares. If a prime q≤13 has bit
one then q n² gives at least four such labels. Otherwise the bit
agrees on all labels with the integer sum of the prime bits since
17²>211. For example for the y bit, subtract y_p b from every prime
weight. The new images on the 211 labels are exactly u_i+x_i a.
They pack with {0,a} inside the subgroup H+⟨a⟩ of order 424, by
(1) or by choosing the appropriate pieces of U−b in the original
packing. This contradicts Period.md. The x case is identical.
Translations of A may complement either bit and preserve the bound.

## When e generates H

Put w=[H:K] and suppose w≤4. Identify H with the cycle of step e.
Here T is the interval of |T| positions immediately before the hole.
Apply the x shift, then recenter at the new hole. The new T must be
the same interval, since it has the same size and N=H. Hence T is
invariant under the permutation of the 211 nonzero positions

    u ↦ u+(r+1_S(u)) d.                                       (2)

If w=1, order those 211 positions as d,2d,...,211d. Formula (2) is
rotation by r on that list, with r=|S| between 1 and 210. Indeed
the last r positions shift by one extra step on passing the missing
zero. Since 211 is prime the rotation has just one orbit, contrary
to T being a proper nonempty subset.

If w>1, every nonzero coset of K meets T in a proper nonempty
interval of its cyclic order of step w e. This follows by taking
the positions of one residue modulo w in the cycle of e, since
|T|≥w and its complement in H has at least w positions. Such an
interval has no nonzero translational period. On this coset (2)
is translation by (r+c)d, with c the constant bit of S there.
Thus r+c=0 modulo |K|. Either r=0 and every c=0, or r=|K|−1
and every c=1. Both contradict the nonconstant x bit.

## When neither generates H

Suppose both a,b have nonzero projection modulo 53. Then |K| and
|N| are multiples of 53 and the product of their indices divides
four, by |K+N|=|H| and 53 dividing |K∩N|. This puts us either in
the preceding case after an exchange, or in the case where both
indices are two.

In the latter case we may complement each bit independently by
translating A by a or b and then recentering. Choose |S|,|T|≤105.
Since both subgroups have order 106, there are no full other cosets.
Thus S,T are proper nonempty intervals in K,N, ending at −d,−e
respectively. Again (2) preserves T, since in the new list T still
has fewer than 106 elements and must be the unique interval of its
length relative to the new hole. As d is outside N, the coefficient
r+1_S(u) must be even at every u of T. Thus 1_S is constant on T.
Formula (2) on T is now a translation, and a proper nonempty interval
in N has no nonzero period. Hence either r=0 or r=105. In the second
case T⊂S⊂K, although −e in T is outside K. In the first case S was
empty. Both are impossible.

This proves the asserted reduction. It does not assume the coloring
itself has an additive palette, but it does assume the existence of a
packing in this particular quotient with these two generating steps.
