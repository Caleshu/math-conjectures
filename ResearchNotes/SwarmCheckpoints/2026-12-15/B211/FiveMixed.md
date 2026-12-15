# The mixed profiles D and E

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiveCounts.md. A class of profile D with holes of profile
bar(E), or a class E with holes bar(D), cannot occur. We use
the notation D and E only for the normalized phase masks in
that note. In particular, as sets of phases with multiplicity,

    D=(1,1,0,2,1),     E=(1,2,2,0,0).

We write five-point sets in G=H × C5 as lists of their H
entries over each phase. The H coordinate has an F53 projection.
The four-element subgroup is denoted by H[4]. Negation bar
on a full set negates both components. On individual entries
we use additive notation.

## The two orientations

Let P have mask D, and Q have mask E. Consider first the case
U has mask D. Negate both coordinates of the packing to put
the masks of U,V,bar(V') in the order bar(D),E,E. By
FiveDouble.md the last two are translates, using just its
homometry argument for E. Since V*bar(U)=U*V', the 25-term
multiset of differences V−U has reflection symmetry and hence
a fixed point. Its reflection constant is a double, so by a
translation of A we may take V=bar(V'). Put P=bar(U), Q=V.

If U instead has mask E, negate to obtain U=bar(Q), V=P,
P'=bar(V') with P,P' both of mask D. We have

    P*bar(P)=P'*bar(P'),      P*Q=bar(P'*Q).                   (1)

In the first orientation these also hold with P'=P.
Translate the single point of Q in phase zero to zero by
a shift in H. Shift P and P' oppositely to Q, preserving
the products. This is a translation of the class and both
corresponding holes in the required directions.

## Homometry for D

Write P as (a,b,∅,{u,v},c). Translate P' temporarily to make
its double pair {u,v} as well. This is possible from the
phase-zero autocorrelation since two-point differences
determine a pair up to translation. The two multisets of
differences in phases one and two are

    {b−a,a−c,c−u,c−v},                                      (2)
    {u−b,v−b,a−u,a−v,b−c}.                                  (3)

Summing each, the other singles must have form

    a'=a+ε,    b'=b+δ,    c'=c−δ,      2ε=0.

Suppose first that δ has nonzero F53 projection. Over that
field cancel the common terms a−u,a−v in (3). Then
{u−b,v−b} must overlap its shift by −δ, so after exchanging
u,v we have δ=v−u in the field. Comparing the remaining terms
gives c=2b+v−2u. In (2), the pair {b−a,a−c} shifts by δ
and the other pair shifts by −δ, so {c−u,c−v} is the first
pair shifted by δ. Indeed their signed difference with
this shift would have period δ, impossible for a nonzero
difference supported on at most four sites. Taking sums gives
5(b−u)=0. Thus b=u, c=v and a equals u or v in the field.

These equalities lift in H. Exchange P,P' and rename u,v
if necessary to arrange a=u in projection. Subtract u and
scale just the F53 coordinate so its values on u,v are 0,1.
In (3), the bucket at zero gives on summing
δ=v−u+ε. The unique term at one then gives c=2b+v−2u.
The unique terms at one and minus one in (2) give
a=2u−b and a=4b−3u−ε. Thus 5(b−u)=ε and b=u+ε.
Now comparing both terms at zero in (3) gives
{ε,ε}={0,0}. So ε=0 and the two lists agree up to
interchanging b=u with c=v.

In this case the H sums of the two aligned P lists agree.
In the original (1) the unaligned translation is therefore
a double. Indeed summing entries of the product in H shows
that five times this translation is a double, and five is
invertible on H. Translate A to align the lists in (1)
without changing Q. Subtract the reflection of the second
equation in (1) from that equation. In the group ring,
P−P'=(z−z^(−1))([u]−[v]), where [u] denotes an H entry.
Its reflection is [−u−v](P−P'). Consequently

    (z−z^(−1))([u]−[v]) (Q+[−u−v]bar(Q))=0.

The difference of consecutive phase slices at step two
of the last factor must be invariant under u−v of order
at least 53, hence zero by size. Thus the slices of
Q+[−u−v]bar(Q) are all equal. The slice at zero consists
of 0,−u−v. In particular Q has an H entry zero in each of
its occupied phases 0,1,2. Such a Q is impossible for
U=bar(Q) since its differences then contain all vertical
shifts and A would project injectively to H. This finishes
the case δ nonzero in projection.

## Alignment in the remaining case

If δ projects to zero, the aligned lists P,P' agree in
projection. As above apply the translation in A to center
the product, now only in F53, so the projections of (1)
satisfy P*Q=bar(P*Q). This is automatic when P=P'
in the first orientation. FiveMixedField.md shows that
the projected lists have one of four shapes, in its table.
The first bucket comparison (2) for each shape contains
one entry of {b−a,a−c} and one of {c−u,c−v} with unique
projected difference in the whole bucket. The projected
values in order in (2) are

    1    −1, 1, 0,−1
    2    −2, 1, 1, 0
    3    −2, 0, 3, 4
    4    −2, 3,−1,−2

using the listed units and, if necessary, ordering u,v.
Thus in H both δ+ε and δ vanish. Now P,P' agree after
alignment in H. The translation in (1) is a double as before,
so we can center in H as well. This additional translation
can keep the F53 entries unchanged.

The result is the exact symmetry P*Q=bar(P*Q). The lifts
of the four projected shapes are derived in FiveMixedLift.md,
which also finishes the exclusion. No enumeration of
assignments of label weights is involved.
