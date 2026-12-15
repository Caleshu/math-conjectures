# The last D,D phase profiles at order 1060

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiveCounts.md and suppose m=D and v=bar(D). Negate
all coordinates. Put P=bar(U), Q=V and Q'=bar(V') with
V,V' the holes of A+U,A−U. All three sets have the phase
profile D=(1,1,0,2,1), and

    Q*bar(Q)=Q'*bar(Q'),      P*Q=bar(P*Q').                   (I)

The goal is to show that Q and bar(P) project identically
onto H, allowing translations. Indeed the class U=bar(P)
has a nonvanishing Fourier transform by FiveOther.md.
If Q_H=U_H after translation, the projected packing
(A_H+1)*U_H=5J, with 1 a point at zero and J constant one,
gives A_H+1=J. This would be the forbidden additive injection
to H. We may translate P,Q oppositely, translate Q alone
by an involution, or exchange P,Q in the symmetric product
analysis, since the desired equality of H projections up
to a translation is preserved by all these changes.

## Aligning the two hole sets

Use the D homometry analysis (2),(3) in FiveMixed.md,
now with Q,Q' in place of P,P' there. Align the double
pair temporarily and denote the shifts of the three singles
as in that note by ε,δ,−δ in phases 0,1,4.

If δ has nonzero F53 projection, Q,Q' differ after alignment
by swapping positions u,v in phases 1 and 4, with [u−v]
of order divisible by 53. Exactly as in FiveMixed.md we may
align by translation of A in (I), then subtract the reflection
of the second identity. This gives

    (z−z^(−1))([u]−[v]) (P+[−u−v]bar(P))=0.

Thus every phase of the last factor has the same H multiset
since the differences along the phase step two are invariant
under u−v and have support less than 53. Write P entries
as a,b,B,c in phases 0,1,3,4 with B the double. The common
multiset must be B, by phase three, and phase one gives
B={b,−u−v−c}. At phase zero it has sum −u−v, so b=c.
The H coordinate b therefore occurs at three distinct phases
of the class up to sign. As in FiveOther.md, its differences
fill the vertical subgroup, which would make A_H injective.

Suppose now that δ projects to zero. The argument in
FiveMixed.md gives a translation of A centering (I) modulo
53 so the projected P*Q is symmetric. Apply FiveDField.md.
To check that alignment actually holds in H, the next
table gives the two pairs in (2) of FiveMixed.md with a
vertical bar separating them. In rows 1 through 5 we list
those values for P. The Q values are their negatives. We
give both lists for rows 6,7 as the projection argument
can exchange P and Q. A common translation does not change
any of these differences.

    row      P                         Q if needed
     1       0,0  | 0,−2
     2       4,0  | −6,−8
     3      −4,0  | 0,2
     4       2,−2 | 2,0
     5      −2,−2 | 4,−2
     6       2,−1 | 0,−1                1,−2 | 1,2
     7       1,0  | 1,−2                2,−3 | 2,1

In every row a unique second-pair entry gives δ=0.
A unique first-pair entry also gives ε=0 except in rows
1 and 5. In these use the second bucket (3) of FiveMixed.md.
Among its terms coming from the single in phase zero minus
the double, the values −2 and 2 respectively are unique
in the P version, and their negatives in the Q version.
Thus ε=0 as well. We can therefore align Q=Q' in H by
translating A as in FiveMixed.md, keeping the chosen F53
alignment. We have the full symmetry of P*Q.

## Lifting the seven rows

Use the notation and the equations (1),(2),(3) of
FiveDField.md with T=0, now in H. Write B={p,q} and
F=−C={P0,Q0} in the order of the table there. Thus
p+q=P0+Q0. For rows 1 through 5 set P0=p+h and Q0=q−h.
Here h,t are in H[4], the subgroup of order four. In
these rows it suffices to prove t=h=0, which makes
the H projections of P and bar(Q) the same. Uniqueness
of a comparison below means uniqueness by the F53 entry.

### Rows 1 and 3

In (3), comparing at the projected q and −q gives

    q+t−c=Q0,    c−Q0=2t−q.

Thus h=c−t=2t−c. Since c,t are in H[4], this gives t=2c
and h=−c. Compare the three remaining entries and cancel
t=−t to obtain

    {p+c,t−p}={−p,p−c}.

If t≠0 this forces 2p=−c, impossible since 4p=0.
Thus t=0. In row 1 use (2) at −2 and 2. It gives
p−Q0=b−q and q−P0=Q0−b, hence b=p+h=p. In row 3
the values −4 and 4 give b=b−p and −b=P0−b.
Thus in both rows h=0.

### Row 2

Equation (1) gives 2t=0 by pairing the two nonzero
opposite projections at 4 and −4. In (3) the four
positions at ±6,±8 give

    p+t−c=P0,   q+t−c=Q0,   c−P0=−p,   c−Q0=−q.

Thus h=−h=c and t=0. Comparing (2) at −4 and 4
gives −b=b−q and b=Q0−b. Hence q=Q0 and h=0.

### Row 4

At −2 and 2 in (3) we get p+t−c=2t−q and c−P0=Q0.
So c=p+q and t=0. The two pairs of comparisons in (2)
at 2 and −2 are

    {b,q−p−h}={c,b−p},
    {−b,p−q+h}={−c,p+h−b}.

Summing gives h=−p and p=0 respectively.

### Row 5

Again 2t=0 by (1). At −4 and 4 in (3) we get
p+t−c=−q and c−P0=Q0. Thus c=p+q and t=0.
Compare (2) at −6 and 6 just as in row 1 to get h=0.

### Row 6

The projected pair at −2 and 2 in (1) gives b−c=t.
In (3), comparison at −1,2,0 gives

    c−Q0=−t,    q+t−c=Q0,     c−P0=2t−q.

Hence Q0=b, q=2c, P0=3c−2t, p=2c−t. The remaining
two terms give {t,c}={3t−2c,3c−2t}, so s=c−t satisfies
2s=0 since three is a unit. At −1 in (2) we now have

    {−t−s,−t−s}={−t+s,−t}.

Thus s=0. The H projections become {0,2t,t,t,2t}
for P and the same multiset for bar(Q).

### Row 7

Again b−c=t. In (3) comparison at 1,−1,3 yields
Q0=t, c−Q0=−t and q+t−c=2t−p. Thus c=0, b=t,
p+q=t, P0=0. At 2 in (2) we get q=2t, so p=−t.
The projections of P and bar(Q) both have the multiset
{0,t,0,−t,2t}. This proves the required contradiction
in the last case.
