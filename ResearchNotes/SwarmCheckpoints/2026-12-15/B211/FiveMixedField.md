# The four projected shapes in the mixed case

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

The hypotheses are the projection of FiveMixed.md. In F53 × C5
write the entries over the five phases in order as

    P=(a,b,∅,D,c),    Q=(0,B,C,∅,∅),

using letters B,C,D for pairs with multiplicity. Their product
P*Q is symmetric about zero, and the two lists are not both
constant in F53, since one is the class up to negation
and generates in differences by FiveOther.md.

The following table gives all possibilities up to a common
nonzero scaling of field entries. The proof below does not
need sufficiency of each row.

    No.  a,b,c       D          B           C
     1   1,0,0       0,1        0,−1        0,−1
     2   3,1,2       1,2       −2,−3       0,−4
     3   1,−1,1     −2,−3       0,1         1,2
     4  −1,−3,−4    −3,−2       2,5         2,4

## Equations

Write h,k,l for the means of B,C,D and x,y,z for their radii,
so B={h±x} and similarly for the others. In multiset notation,
comparing product entries in phases one and two against their
negatives gives

    {b} ∪ (a+B) ∪ (c+C) = {−c} ∪ (−D−B),
    (b+B) ∪ (a+C)       = (−D) ∪ (−b−C).                      (1)

In phase zero the following must be symmetric

    {a} ∪ (c+B) ∪ (D+C).                                      (2)

Summing each of the three identities gives

    c=a+3b+2k,   h=−b−a/2,    l=h−2k.

For instance writing X,Y,Z for twice h,k,l, the equations
are b+2a+3c+3X+Y+2Z=0, 4b+2a+X+2Y+Z=0 and
a+2c+X+2Z+2Y=0. Put

    r=a+b+2k,    d=(a−b)/2,    F=a/2−2b.

In the second line of (1), −b−C is a+C shifted by −r.
The first line, subtracting b+r throughout, reads

    {−r, F−r±x, −d+r/2±y} = {−2r−3b, ±x±z}.                  (3)

Here all four sign combinations are taken on the right.

## r=0

Cancel the common pair in the second line of (1). This gives
z=±x. Equation (3) now reduces to

    {F±x, −d±y} = {−3b, 0, 2x, −2x}.

Selecting the first pair by its difference 2x, there are
just two possibilities up to changing the sign of x.
The pair can be 0,2x, with F=x, or 2x,4x with F=3x and
−3b=4x. This includes x=0, when the chosen pair must be
two zeros. A pair 2x,−2x would require x=0.

For F=x take a=4b+2x and y=(3b−2x)/2. In (2) cancel
a matched pair ±b, leaving the symmetric five-list

    4b+2x, −b−2x, b−2x, −2b+2x, −2b.

It must contain zero. If b=0 we have row 1 unless all entries
are zero. If b≠0 the four possibilities for x/b are
−2,−1/2,1/2,1, of which only −1/2 gives symmetry by
substitution. This gives row 2. In the other case F=3x,
−3b=4x with x nonzero, we get a=2x/3 and may take y=x.
The list (2) in units of x/3 is 2,−2,−8,8,2,2,−4,
not symmetric.

## Disjoint shifted pairs

Let r≠0 and suppose a+C and −b−C are disjoint. Then
B=−2b−C and D=−a−C, so a=2b+2k and x,z are ±y.
Put M=b+k and N=−4b−3k. Equation (3) becomes

    {−7M−N,N±y,M±y} = {N−5M,0,0,2y,−2y}.

If y=0 the four zeros force M=N=0 and the all-zero case.
Otherwise we need two zeros. If M,N both belong to {±y},
only M=−N works. The alternative is N=−7M with either
M=±y or N=±y. Neither works by substitution: normalize
the indicated signed value to one, and the two nonzero
residual entries from the other pair are −7±1 or −1/7±1,
incompatible with the right side. Thus we have M=−N=y
after a sign choice, giving row 3.

## Shifted pairs with a single coincidence

Finally let r≠0 with the pairs meeting. Then a+C={d,d+r}
and −b−C={d−r,d}. Cancel d in (1). The two remaining
pairs must take the two unmatched points with a common
extra point. Using their sums we get

    B={d−b−r, −3d−2b+r},
    C={−d−b, −d−b+r},
    D={−d−r, 3d+b−r}.

Substitution in (3) and cancellation of one −r give

    {3d−b−2r,−d−2b,−d,−d+r}
          = {−2r−3b,r,4d+b−r,−4d−b+r}.                       (4)

In (2) remove ±a. The remaining symmetric list is

    d+b, −3d+2r, −2d−b−r, 2d−r, 2d.

It contains a zero and the four other entries split into
opposite pairs. Here is the short substitution table, using
a common rescaling in each row. The first entry column gives
the relation providing the zero. When that relation holds,
pairing the four other entries gives the listed options.

    zero from        units    remaining options          passes (4)
    d=0              r=1      b=−2,1                     none
    r=2d             d=1      b=−2,−3                    b=−3
    b=−d             d=1      r=4,1,1/2                  none
    b=−2d−r          d=1      r=4,1,1/2                  none
    2r=3d            d=2      b=−3,−6                    none

For example in the third line (4) compares
{4−2r,1,−1,r−1} with {3−2r,r,3−r,r−3}, and in the fourth
it compares {5−r,3+2r,−1,r−1} with {6+r,r,2−2r,−2+2r}.
All numbers are in F53. The surviving choice gives row 4.
