# Two consecutive doubles in both masks at order 1060

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiveCounts.md with m=E and v=bar(E). In phase order
0,1,2,3,4 the class U has counts 1,2,2,0,0 and V has
counts 1,0,0,2,2. Put W=bar(V'), which has the same phase
counts as V. The identities from FiveOther.md give

    V*bar(V)=W*bar(W),     V*bar(U)=U*bar(W).                  (1)

Here and below the bar reflects all coordinates. We show
that such a packing is impossible.

## Homometry for a mask of type E

Any two graphs or sets of profile 1,2,2,0,0 with the same
difference multiset are translates. Indeed align the single
points at zero. If the pairs are P in phase one and Q in
phase two, the differences of phase two give Q exactly.
Those of phase zero then recover P up to translation, since
it is a pair. Write the other pair as P+h. Differences in
phase one give the multiset equation

    P ∪ (Q−P) = (P+h) ∪ (Q−P−h).

In the group ring of H, writing [h] for a monomial and
p for the sum of the two members of P, this says

    (1−[h])P (1−[−h−p]Q)=0.

The last factor has no zero Fourier coefficient since two
roots of order dividing 212 cannot sum to another such root.
Hence P+h=P. The proof also holds with phases negated.

Thus W is a translate of V. Translate U and V together so
the singleton of U is zero, translating W by the same amount.
By (1) in phase zero the singleton of W is then the negative
of that of V. Translating A so V and W shift oppositely,
we may take both singleton entries to be zero and W=V.

## Two pair equations

Write U as zero and the two pairs B,C in H at phases 1,2.
Write V as zero and D,F at phases −1,−2. For multisets in H
take all differences in expressions such as C−F, and write
−B for reflection. Comparing phases −1,−2 in (1) yields

    D ∪ (−B) = C−F,
    F ∪ (−C) ∪ (D−B) = (C−D) ∪ (B−F).                        (2)

With b,c,d,f the sums of the pairs these imply

    d−b=2(c−f),      4(d−b)=3(c−f).

Thus b=d and c=f since five is a unit. Also C−F is symmetric
about zero since both pairs have the same sum. Thus the
signed difference of the pair indicators D and B is invariant
under b, using −B=B−b and similarly for D.

If b≠0 and D≠B, then D and B are disjoint by equal sums
and each is a coset of the subgroup of order two generated
by b. Each has both F53 coordinates zero since its sum is b.
The first equation of (2) now gives one common F53 coordinate
for all entries of C and F. This value must be zero as well
by the four zeros from D−B in the second equation. This
contradicts generation of G by U−U as in FiveOther.md.

## Equal pairs B and D

If also C=F then U,V have the same multiset projection U_H to H.
The equation for the projected A is

    (A_H+1) U_H = 5J

in the group ring with 1 at zero and J the constant one.
Every Fourier coefficient of U_H is nonzero by the five-root
observation of FiveOther.md. Thus A_H+1=J, a forbidden
injection to H by SixAxes.md.

Assume C≠F, so C and F are disjoint since c=f.
The second equation of (2) has at least two zeros from B−B,
so B must meet C and F in two points in total. Write B={x,y}
with x in C, y in F. Then x,y are nonzero since C−F omits
zero. Write C={x,r}, F={y,s}. The difference x−y occurs
in B ∪ (−B), so x=2y or y=2x. We can exchange C and F
and negate the second equation of (2), since D=B, to assume
x=2y. Put y=t. Then r=s−t and x−s must be ±2t because
x−y=t and r−s=−t already use the other two entries.

If s=0 the second equation of (2), after canceling common
terms, gives {0,−t}={−3t,2t}. If s=4t it gives
{4t,−t}={t,2t}. Both require 2t=0 or 3t=0, impossible since
2t and t are nonzero and three is a unit.

## Zero sum b and different pairs

In the remaining case b=0, write B={x,−x} and D={y,−y}.
The first identity of (2) and c=f let us write

    C={r,r+x+y},      F={r+x,r+y}

after sign choices. Indeed take r in C. Its two differences
to F must come from distinct opposite pairs, since the
other member of C contributes their negatives.
Canceling the common entries in the second equation gives

    {x+y,x−y,−x+y,−x−y}
       = {r−y,r+x+2y,−r−2x,−r+x−y}.

Pair sums now put both 2x+y and x−2y in {0,±2x,±2y}.
Project to F53. If either coordinate is zero, both vanish.
Otherwise the ratio y/x would belong to both

    {−2,−4,2,−2/3},        {1/2,−1/2,3/2,1/4},

disjoint even modulo 53. Thus x,y and then r project to
zero, again contrary to generation. This finishes the proof.
