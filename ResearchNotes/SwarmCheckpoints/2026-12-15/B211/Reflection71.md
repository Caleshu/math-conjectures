# The 71-column reflection obstruction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This finishes the published-weight case of Transitive213.md. Let
h:L→C213 be the homomorphism in Wang–Wang Appendix A, reproduced in
vector.py. No proper 212-coloring admits a transitive permutation
action of ker h by translations. Equivalently here, no coloring

    b(x)+F(h(x)) with b:L→G additive, G=F53 × K, |K|=4,

works. In this assertion K is abelian and F is arbitrary. Indeed
ker h acts through an abelian group and a transitive abelian
permutation group acts regularly. The additive map on ker h giving
its action extends to b on L by b(x)=213^(-1)b(213x), since 213
acts invertibly on G. The difference factors through h.

The other proofs needed for this statement are Transitive213.md
and its dependencies. A proof of the stronger column obstruction
is provided here so Reflection213.md can be bypassed.

## The reflection condition

Write Y for the F53 coordinate of b and j_i for h(i) modulo 71.
Here and below writing a function on a label i means evaluation
at its exponent vector. The holes modulo 213 are 101 and 202. Thus
the pairs of reflected columns j and 19−j in C71 have equal sizes.
We claim there is a single S in F53 such that, as multisets,

    {Y_i : j_i=j} = {S−Y_i : j_i=19−j}                       (1)

for every j. The first alternative of Transitive213.md already
implies (1). In the second alternative F factors through C71.
Its scalar coordinate f must be nonconstant by SpectralComplete.md.
For clarity the following direct Fourier argument handles this case.

Put i'=j_i−19/2 in C71 and denote the centered holes by ±d.
At base t the lists of first coordinates

    Y_i+f(t+i'),      −Y_i+f(t−i')

each have four copies of every value except for one missing entry.
This uses the proper colorings of both forward and reverse cliques.
By summing, the two missing entries respectively are

    ∓Σ_i Y_i − 3Σ_u f(u) + f(t−d)+f(t+d).

Add Σ_i Y_i to each entry of the forward list and subtract it
from each of the reverse entries. Now their multisets coincide.
For ζ a primitive 53rd root, v(t)=ζ^(f(t)) has no vanishing Fourier
coefficients on C71. Its mean is nonzero by 53 not dividing 71.
All its nontrivial coefficients are nonzero by irreducibility of
Φ71 over Q(ζ) and nonconstancy. Thus summing the two lists after
exponentiating by ζ and canceling the translates of v gives (1)
with S=−2Σ_i Y_i. Here sums of equally many 53rd roots determine
their multisets by Φ53.

## A carry table

We will prove that (1) forces at least 172 labels to have Y_i=0.
All scalar computations below take place in F53. Use representatives
0≤j_i<71, and put

    x=Y_2,    X=71x,    w_i=Y_i−j_i x,    w_2=0.
    w_(mn)=w_m+w_n+[j_m+j_n≥71]X,  mn≤211.

For short names use the following table of normalized prime weights.

    prime   3   5   7  11  13  17  19  23  29  31  37  41  43
    phase  51  69  10  11  55  47  38  16  36  25   1  43  24
    name    a   b   c   d   e   f   g   h   i   j   k   l   m

    prime  47  53  59  61  67  71  73  79  83  89 101 103
    phase  44  58  39  53  16  50  64   7  27  31  23  42
    name    n   o   p   q   r   s   τ   u   v   w  B*   D

In particular h and f used locally in the rest of the calculation
mean w_23 and w_17. Set

    z=a+X,  t=b+X,  A=3a+2X,  a=A−2z,  X=3z−A,  2a+X=A−z,
    F=2z+f,  J=z+j,  G=z+g,  P=z+p,  B=c+t,  O=c+2t,
    R=S−19x,  T=R−X.

The entries below list actual labels then their w values. Every row
says that the left triple is the indicated constant minus the right
triple as a multiset. The constant is R when the ordinary column sum
is 19 and T when it is 90. Each question mark is an unused entry.

    col   labels          opposite labels      w values                 opposite w values
    R
     0    1,147,20        184,114,177          0,z+2c,t                 h,G,P
     1    2,37,40         92,57,179            0,k,t                    h,G,?
     2    4,74,80         46,134,174           0,k,t                    h,r,z+i
     5    32,93,163       88,112,115           0,J,?                    d,c,t+h
     6    64,186,175      44,56,108            0,J,O                    d,c,A
     7    128,79,153      22,28,54             0,u,F                    d,c,A
     8    35,158,167      11,14,27             B,u,?                    d,c,A
     9    70,135,55       140,7,110            B,A+t,d+t                B,c,d+t

    T
    21    189,77,98       100,5,171            A+c,c+d,2c               2t−X,t−X,2z+g−X
    22    121,154,196     50,138,211           2d,c+d,2c                2t−X,a+h,?
    23    123,155,101     25,69,201            z+l,t+j,B*               2t−X,a+h,a+r
    24    43,141,202      143,182,199          m,z+n,B*                 d+e,c+e,?
    25    86,139,31       146,91,125           m,?,j                    τ,c+e,3t−X
    26    172,161,62      73,132,168           m,c+h,j                  τ,a+d,a+c
    27    51,83,124       162,66,84            z+f,v,j                  4a+2X,a+d,a+c
    32    18,178,191      104,187,53           A−z,w,?                  e,d+f,o
    33    36,195,183      52,192,119           A−z,z+t+e,z+q            e,a,c+f
    36    29,95,78        122,24,130           i,t+g,z+e                q,a,t+e
    38    116,159,19      120,6,111            i,z+o,g                  a+t,a,a+k
    39    59,169,38       60,3,142             p,2e+X,g                 a+t,a,s
    41    205,63,152      15,68,209            t+l,A−z+c,g              a+t,f,g+d
    42    99,126,103      133,34,150           A−z+d,A−z+c,D            c+g,f,a+2t
    43    198,41,206      207,17,75            A−z+d,l,D                A−z+h,f,a+2t
    45    85,164,94       85,164,94            t+f,l,n                  t+f,l,n

## Three possibilities

Rows 6,7,8 and row 27 after adding z give

    L={0,J,O}={0,u,F}={B,u,?}={F,v+z,J}=R−{d,c,A}.

Cancel J to get F in {0,O}. Cancel u to see B=0 or B=F.
Thus t≠0 implies B=0 and c=−t. Row 9 gives three possibilities

    I     A=d+t,       R=c+d+2t.
    II    A=c−t,       d=c+t,       R=2(c+t).
    III   A=c−t,       d=c−t/2,     R=2c+t.

Indeed, if A+t pairs with c then the remaining common pair
{B,d+t} is symmetric, giving I. If A+t and c are paired to different
members of that common pair, the two remaining members must pair,
also giving I. Otherwise A+t=c and the triple {B,d+t,c} is symmetric.
Its midpoint c, B or d+t gives I, II or III respectively. This
argument counts distinct occurrences even at coincident values.

For t=0 all possibilities give I. For II and III with t≠0 scale all
field variables to t=1. Then c=−1, O=1, A=−2. In II we get d=R=0,
L={0,1,2}, J=2. Row 5 gives h=−3 and row 21 gives g=3−2z. Row 0 is

    {−3,3−z,P}={0,2−z,−1}.

It forces z=5 and then fails at 3−z. In III we get d=−3/2, R=−1,
L={0,1,1/2}, J=1/2. Rows 5 and 21 give h=−5/2, g=3/2−2z.
Row 0 says

    {−5/2,3/2−z,P}={−1,1−z,−2},

forcing z=7/2, g=−11/2 and T=−27/2. Subtracting rows 42 and 43
as signed counts, with δ denoting one point mass, gives

    δ_(A−z+c) − δ_l = δ_(T−c−g) − δ_(T−(A−z)−h).              (2)

The right side is nonzero since c+g=−13/2 differs from A−z+h=−8.
But A−z+c=−13/2 differs from T−c−g=−7, impossible.

## Case I

Here A=d+t and R=c+d+2t. Comparing L with R−{d,c,A} and using
rows 21,0 and (2), successively, yields

    {0,J}={d+2t,B},     g=R−2c−2z,    {h,P}={R,R−t},
    l=R−2z−h.

For the last formula use A−z+c=T−c−g. Also row 38 after adding z
and comparing with row 2 gives {2z+o,G}={h,r}.

First take t≠0, again scaled to 1. Then c=−1, R=A=d+1 and J=d+2.
Row 5 reads {0,d+2,?}={1,d+2,d−h}, so h=d, P=R and l=1−2z.
Row 22 after canceling c+d gives 1−z in {2d,−2}. Row 41 after
canceling d−z and adding 2z gives

    {2,d+3}={2d+2+z−F,z−1}.

Thus z=3 or z=d+4. In the latter case if z≠3 we need d+4=1−2d,
which gives z=3 anyway. Substitution now gives d=F−2 and J=F
in {0,1}.

If F=1, then d=−1, R=0 and h=G=−1. Row 1 forces k=1 and row 2
gives r in {0,−1}. But row 23 after adding z says

    {2z+l,t+J,B*+z}={R−2t+z,R−h,R−r},

with 2 on the left and only 1 or 0 on the right. Hence F=J=0.
We have d=−2, R=A=−1, z=3, X=10, a=−7, f=−6, g=−5, h=−2, j=−3
and T=−11. Row 26 gives m=−2 and τ=−8. Row 25 gives e=−8.
Row 36 gives i=−4 and q=−6. Row 1 forces k=1 and row 2 forces
r=−2. Thus row 38 gives o=−8. The reflected right side of row 32
is then {−3,−3,−3}, missing the required A−z=−4.

Now take t=0. Here R=c+d, A=d, O=B=c, {0,J}={d,c}, h=P=R
and l=−2z. Row 22 gives −z in {2c,2d}. Cancel R−z in row 41 and
add 2z to obtain

    {0,d−c}={c+2d+z−F,c+z},   hence F=3c+d+2z.

If c≠0 then d=0 and F=c by L, forcing z=−c, impossible. If c=0
then F=0 and z=−d/2, so d=0 by the choices for −z. Therefore

    c=d=z=X=x=a=b=f=g=h=p=j=l=u=v=0.

Row 33 gives e=q=0. Rows 36,39,42 and 45 give i=s=D=n=0 in
turn. Row 2 gives r=−k and row 23 gives B*=−r=k. Now row 24
implies m=0 or k=0.

The zero prime weights through 31 account for 100+12+11+9+7+6=145
labels, counting the 13-smooth labels first. Primes 41,47,59,61,
71,79,83,103 add 5+4+3+3+2+2+2+2=23. Either 43 or 37 adds at least
four further labels. This proves the claimed 172 zeros.

## Capacity

Among the 213 scalar correction values some field element occurs
at least five times. As the base varies over all 213 phases, each
of the 172 zero labels lands on that element at least five times.
The resulting 860 entries exceed the capacity 4·213=852. Equally,
when the correction factors through C71 one can use 172·2>4·71.
This proves the transitive-action obstruction. No invariance under
ker h is assumed for general proper colorings, which remain outside
the scope of this result.
