# Two profiles with one doubled phase, projected calculation

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the normalized mask D in FiveCounts.md for both P and Q.
In F53 × C5 suppose their product is symmetric about zero.
Throughout, lists in a phase have multiplicity. Arrange by
opposite translations that

    P=(0,b,∅,B,c),     Q=(e,f,∅,C,g),

where B,C are pairs. Suppose not both lists are constant in F53.
Then after common scaling, and possibly exchanging P,Q followed
by opposite translations to restore the displayed normalization,
the following seven possibilities suffice. The entries for C
are specified by giving F=−C. For the table put t=b+f.

    No.    t    b    c     B        F
     1     0    0    0    0,2      0,2
     2     0    4    0    6,8      6,8
     3     0   −4    0    0,−2     0,−2
     4     0    2    2    0,2      0,2
     5     0   −2    2   −2,4     −2,4
     6     1    2    1    1,2      1,2
     7     1    1    0   −1,2      0,1

In all cases e=−2t, f=t−b, g=t−c.

## Phase sums, valid also in H of order 212

Write d,h for the sums in B,C and let T=e+(b+f)+(c+g).
The phase-zero terms e,b+g,c+f are symmetric, hence 2T=0.
The terms in the four other phases cancel in opposite
pairs and their total is zero. Thus 5(T+d+h)=T. Since 2T=0
this gives d+h=0. We use this last identity.

Putting t=b+f and s=c+g, the phase one and two sums against
their negatives give respectively

    T+e+2t+3(d+h)=0,       T+e+2s+2(d+h)=0.

Thus 2(t−s)=0. Since e=T−t−s and 2T=0, the first equation
gives t=s. Consequently e=T−2t. In the field T=0. In H one
may translate Q by T to obtain T=0 as well. This preserves
symmetry of the product, and will be used only where such
a translation is permitted.

With T=0 the exact comparisons from product symmetry are

    {−2t,t+b−c,t+c−b} symmetric,                                (1)
    {t−b,b−2t} ∪ (B−F)
        = {c−t,2t−c} ∪ (b−t−B) ∪ (F−b),                        (2)
    {t} ∪ (B+t−c) ∪ (c−F)
        = {−t} ∪ (2t−B) ∪ F.                                   (3)

Here F=−C and d is also its sum. In the field put
B={l±x}, F={l±y}, w=l−b.

## t=0 in the field

Equation (2) is

    {±b, ±x±y} = {±c, −w±x, w±y}.

The right side is symmetric. Its third power sum gives
w(x²−y²)=0. Comparing second and third power sums in (3)
gives (l−c)²=l² and (2l−c)(x²−y²)=0.

If x²≠y² then b=l, c=2l, and up to sign on individual
entries we have

    {l,x+y,x−y} = {2l,x,y}.

For l=0 this is impossible. Indeed equate x+y to ±x
after exchanging x,y if needed. Then y=0 or y=−2x, and
x−y=±y forces both zero. For l≠0, take x=l by signs and
exchange. Then l±y must include ±2l, so y=±l or ±3l.
The former is excluded and the latter would require
4l=±3l. This proves x²=y².

We now compare {b,0,2x} and {c,w+x,w−x} up to individual
signs. If c=0 we need one of w±x to be ±2x and the other
to be ±b. With x=0 everything is zero, otherwise normalize
x to one up to sign and arrange w=1 or 3. The choices give
the first three rows. If c=2l≠0 we need w=±x and b=±2l.
Normalizing l=1 gives rows 4 and 5.

## t nonzero in the field

By (1), b−c=±t. Exchange the two lists if necessary,
since after restoring the zero at the start this reverses
b−c and preserves t. Normalize t=1, b−c=1. Then
(2) and (3) become

    {1−b, ±x±y} = {3−b, −w−1±x, w±y},                        (4)
    {1,w+2±x, −w−1±y} = {−1,2−l±x, l±y}.                     (5)

In (4) we canceled the common term b−2. Choose signs so
x+y=3−b. Cancel this as well and name the remaining list

    A=x+y−2,  B0=−x−y,  C0=x−y,  D0=y−x.

One pair has mean −w−1 and difference ±2x, the other
mean w and difference ±2y. Also comparing squares in (5)
gives, on substituting l=w+3−x−y,

    (2x+2y−1)(4w+7−2x−2y)=3.                                (6)

Here is the full two-pair calculation. The middle column
gives the conditions before (6) and the last column gives
the triples (x,y,w) left by (6), allowing repeats of triples.

    first pair    conditions                             surviving
    A,B0          w=0, (x,y)=(0,1),(2,1),(2/5,1/5)        none
    C0,D0         w=−1, (x,y)=(1,0),(1,2),(1/5,2/5)       none
    A,C0          w=−x, y=1±x                            I,II
    B0,D0         w=x−1, y=1/2, x=±1/2                   I
    A,D0          w=−y, x=1/2, y=±1/2                    I
    B0,C0         w=y−1, x=1±y                           I,III

    I=(1/2,1/2,−1/2),   II=(−1/8,7/8,1/8),
    III=(3/2,1/2,−1/2).

For example for A,C0 the case y=1+x requires
16x²−6x−1=0, giving x=1/2 or −1/8. The case y=1−x
gives x=1/2. Triple II is impossible since the left side
of (5) then has no −1. The other two give rows 6 and 7.
This proves the projected table.
