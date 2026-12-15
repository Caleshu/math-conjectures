# The period-71 arrangement on 108 published phases

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the notation of Phase107.md. Suppose S is invariant under the
shift by 71 in C213, with |S|=108. The subgraph on h^(-1)(101 S)
has chromatic number 108. There is no assumption that the coloring
has any periods. Together with Phase107.md this settles all 108-phase
sets having no run of three consecutive occupied phases, measured in
units of 101.

If two missing phases are consecutive use the clique argument there.
Otherwise work modulo 71. The occupied set consists of 36 phases
with 35 isolated unoccupied phases, so translate it to
S={0,2,...,70} in C71. Let M be the kernel of the reduction of h
modulo 71. As before let a_i=t_i−t_85 and write

    r_i=(h(i)−101)/101 modulo 71.

The labels now have groups of three at each offset r except groups
of two at r=0,1. For a base x write j=(h(x)+56)/101 modulo 71.
The two cliques x±{a_i} see offsets r_i or 1−r_i relative to j.
In particular at j=0 through 69 both cliques see 107 labels on S.
At j=70 they see 106.

## A prime-power character and its column sums

Suppose 107 colors are used. Fix one color and write f for its
indicator extended by zero outside S. Use its 36 individual
functions on M, choosing arbitrary origins on the cosets. With
B the sum over the a_i shifts, B* the reverse sum, we have

    Bf=1−m,     B*f=1−m',

where the binary m,m' are supported on the same phase j=70.
The full row equations have form R(T)f=1. The augmented matrix
has as its distinct rows those of 3J−I with J the all-ones
36 by 36 matrix. Its eigenvalues are 107 and −1, and it has
kernel spanned by the ones vector e modulo 107. Every maximal
minor annihilates each component of 107f−e on M, so by the
exceptional row it also annihilates g=107m−1 there, using m
now on its exceptional coset.

Commuting B and B* gives B*m=B m'. Choose a representative v_r
of the phase of the a_i with offset r. Evaluating this last equation
on the exceptional coset plus v_r gives the operator equation on M

    P_r g=Q_r g',    g'=107m'−1,
    P_r=Σ_(i:r_i=r) T^(v_r−a_i),
    Q_r=Σ_(i:r_i=1−r) T^(v_r+a_i).

The constants cancel since the two counts agree. Therefore all
P_r Q_s−P_s Q_r annihilate g as well.

By PrimeFrequency.md, all these polynomials together with the
maximal minors have a common zero at a character of M of exact order
107^k>1. Extend it to L with the same order, possible since the
index 71 is prime to 107. Write the character as ζ^Y, where ζ is
a primitive 107^k-th root and Y is additive to Z/(107^k). Put

    A_r=Σ_(i:r_i=r) ζ^(Y(a_i)).

The polynomial identities say that conjugate(A_r) and A_(1−r)
as arrays in r are proportional. All sums are nonzero by their
lengths, using Φ_(107^k)(1)=107. The proportionality factor has
modulus one by reflection. In particular the two double groups at
0,1 give equal moduli. Two nonzero sums of two unit complex numbers
of equal modulus differ by rotation, and once aligned the two
unordered pairs coincide. This follows by intersecting the two
unit circles for the two summands. Thus the common factor itself
is a power of ζ.

Consequently opposite groups are multiset reflections of each
other in Z/(107^k). Indeed equal sums of two or three 107^k-th roots
of unity give equal multisets. After collecting coefficients by low
digit residue modulo 107^(k−1), Φ_(107^k) forces each coefficient
difference to be constant over all 107 high digits, which cannot
be nonzero with only six terms.

## Reduction modulo 107

Write y for the reduction of Y modulo 107. It is nonzero on M
by exactness of the character order. Translating from a_i to t_i
only changes the common reflection constant. Thus y(t_i) satisfies
the multiset reflection condition (1) of Reflection71.md, now over
F107 and still using the published weights.

The carry table and case analysis from that note apply verbatim
over F107 through the end of Case I, before the capacity argument.
All divisions use units in both fields. In particular the possible
three cases from row 9 and the contradictions in cases II and III
are unchanged, as are the small distinct integers in case I.
The conclusion gives y(t_2)=0 and zero reflection constant, so
ordinary additivity now holds for all entries of the table and
y(t_85)=0. The primes through 31 and the further primes 41,47,
59,61,71,79,83,103 have value zero. Write

    k=y(t_37),    m0=y(t_43),    a=y(t_97).

Here k denotes a field element, no longer the exponent of the
character order. From the same calculation y(t_67)=−k,
y(t_101)=k and either m0 or k is zero. Row 38 gives y(t_53)=−k.
Row 26 gives y(t_73)=−m0. Since column 31 reflects to 59
and the latter contains 106 with value −k and two zeros, we have
y(t_89)=k. The labels in column 31 are 9,89,180.
Column 59 has 208,105,106.

Put u_r=Σ_(i:r_i=r) y(a_i). These sums are antisymmetric:
u_(1−r)=−u_r. The table gives every potentially nonzero column,
one representative per reflected pair. Each such column and
its opposite have at most one nonzero entry. The original column
index is h(i) modulo 71 and the offset is 45 times its difference
from 30 modulo 71.

    original   offset    sum       source of possible nonzero
       1         44       k        37
       2         18       k        74
       3         63       k        148
       4         37       q        129 or 131
      20         47      −k        107 or 137, opposite 185
      23         40       k        101
      24         14       m0+k     43 or 202
      25         59       m0       86
      26         33       m0       172
      29         26       v        149
      31         45       k        89
      32         19       k        178
      34         38       a        97
      35         12       a        194
      38          5      −k        159

Here q,v are free column sums until the next step. To check all
singleton labels, their column indices in prime order from 107
through 211 are

    20,30,44,61,4,20,25,29,40,61,5,8,15,18,28,32,55,56,66,68.

For each pair use the reflection j↔19−j of original column indices.
The two unknowns at 4 reflect to just one at 15. The two at 20
reflect to 185 and two zeros, and the two at 61 reflect to 149
and two zeros. At 25 and 32 the opposite columns already fix the
sum to m0 and k respectively, forcing 139 and 191 to vanish.
All remaining singleton entries are either listed or forced by
reflection to a column with at most one nonzero.

## Five first-order equations suffice

The common zero character gives a null vector for the full rows.
Apply the reduction ζ↦1+ε of PrimeFrequency.md to this same
character and normalize the vector to e+εv'. As in Phase107.md
the chosen coset origins do not affect the following comparison
of rows omitting the same coordinate. Put

    α_j=Σ_r u_r S_(j+r).

For every even s=2,4,...,68, the rows s−1,s have identical
augmented coefficients, so α_(s−1)=α_s. Also Σ u_r=0 by
antisymmetry and S_j+S_(j+1)=1+[j=70]. Hence

    α_j+α_(j+1)=u_(70−j).

Combining three consecutive such equations with the equalities
for paired rows gives

    2u_r=u_(r−1)+u_(r+1)      for r=4,6,...,68.

Indeed take j=70−r even with j,j+2 both in {2,4,...,68}.
The three sums with starts j−1,j,j+1 have forms 2α_j,
α_j+α_(j+1),2α_(j+1). For the displayed range the upper endpoint
j=66 meets this condition.

At r=18 we get 2k=k, so k=0. At 26 we obtain 2v=0.
At 14 we get 2m0=−m0 and at 12 we get 2a=0 after m0=0.
Finally at 38 we have 2a=q−m0, forcing q=0. Every column sum
therefore vanishes. Since each has at most one nonzero entry,
all prime weights vanish, contradicting the nonzero reduction
of the character on M. This proves the period-71 case.
