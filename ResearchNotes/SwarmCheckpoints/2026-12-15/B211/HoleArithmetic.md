# Excluding minimum count two for a missing-color period of 212

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This finishes the c=2 case of Hole53.md for an entire periodic
missing-color rule of order 212. Use HoleSign.md, HoleDouble.md
and HoleOdd.md. We retain the original additive map h on labels
and use K for its component of order four. Write λ for the
projection modulo K_0, so λ takes values in C2. Call a prime
marked if λ(p)=1. All labels of one parity form S with h injective
and the 105 labels of the other parity form E with only n=105/d
distinct values, n≤35. Let q be the least marked prime and
m=floor(211/q). Here q≤23 as there are 132 labels through 211
with all prime factors ≤23. We use the smooth counts of SixAxes.md
and Cylinders.md. By a label we mean its integer as well as its
exponent vector, so that h(rs)=h(r)+h(s).

For any prime l dividing d there is a character χ of l-power order
as in HoleOdd.md. On S its two possible values are fixed by the
two K coordinates, with 53 occurrences apiece if distinct. In E the
sum over its two K coordinates of the maximal multiplicities of
χ is at most 105/l≤35. In particular 36 occurrences of one value
on E are impossible. All these facts hold without any assumption
on χ at labels outside the two given rows.

Multiplying the members of E up to m by q gives labels of S. Thus
these E labels have distinct h values. Also the labels q times
members of S through m are in E with distinct h values. Therefore

    m ≤ 2n ≤ 70.

This excludes q=2.

## S has odd parity

Suppose first q=3. Then m=70 forces exactly 35 labels of each parity
through 70. The h values on E through 70 are the entire h(E), as
are those on 3 times S through 70. Choose s∈S through 70 with
h(3s)=h(1). If e=2^j≤70 and 2^j s≤70, then, as long as 2e≤70,
the value h(2e) equals h(3s') for some s'∈S through 70, by this
same equality of sets. Consequently h(s')=h(2^(j+1) s). The latter
label is in S through 140, so injectivity gives s'=2^(j+1) s.
Induction gives 64s≤70, impossible since s must be marked in parity.

For q≥5, write u=χ(q), and let v be the value of χ on the other K
coordinate in S. For an unmarked prime p with p² q≤211, using
q,pq,p²q shows χ(p)=1, since a nontrivial odd-order root gives
three different values. For q=5 this applies to 2,3. For
7≤q≤23 it still applies to 2,3. There are 25 labels smooth
through 3, all then in E with χ value 1.

Suppose q≥7. The unmarked primes 5,7 if smaller than q and with
p q≤211 have χ in {1,v/u}. When q=7, χ(5)=1 also follows by
using p² q≤211. There are 46 labels smooth through 5, impossible.
For q≥11 both 5 and 7 are smaller than q and multiply q within
the label range. If either has χ equal to 1, the 25 labels above
and their further multiples by that prime contribute at least
25+12 occurrences of 1. In fact there are 14 labels smooth through
3 up to 42, and 12 up to 30. If both have the nontrivial value v/u,
then 2,3 have K value zero. Indeed otherwise multiplying q by
one of them would interchange the two different χ values. The
two primes 5,7 both have the nonzero K value in K_0. Thus the
25 labels of χ value 1 lie in one K coordinate, and the 14+12
multiples with χ value v/u lie in the other. This also exceeds
the bound 35.

It remains to consider q=5. The 25 labels on 2,3 have χ value 1
and the six obtained by multiplying numbers smooth through 3 up
to 8 by 25 have value u². If u=v then u³=u by 125, so u=v=1.
In this case χ is 1 on 2,3,5,7, using 7 or 35 according to its
parity. If 7 is unmarked use its 12 multiples of labels smooth
through 3 up to 30. If it is marked use the six multiples by 25
and the five by 35 with cofactors smooth through 3 up to 6.
Either way there are at least 36 equal values in E.

Now let u≠v. Then 2,3 have K value zero. If 7 is unmarked its
χ value is 1 or v/u. In the first case 25+12 occurrences of
1 suffice. In the second, the 25 labels are in K coordinate zero
and the 12 multiples by 7 are in the other K coordinate of E,
again impossible. If 7 is marked and K is cyclic, write K(5)=1.
Then v=u³ by 125. If K(7)=3 then 175=25·7 forces u=u² v=u^5,
contrary to u≠v and odd order. Hence K(7)=1. The six multiples
by 25 and five by 35 all give u² in K coordinate 2, in addition
to the 25 in K coordinate zero. If K is a Klein group, 125
forces u³=u and hence u=1. The six multiples by 25 then join the
25 in K coordinate zero. The five multiples by 35 have a common
χ value, either in the other coordinate or equal to 1 in the
same coordinate. This finishes the case.

## S has even parity

If q≥11 the 68 labels smooth through 7 would inject into the
group C53 × K_0 of order 106. This is impossible by smooth106()
in period.py. Thus q=3,5,7.

The χ values on S are 1 and possibly v≠1, since 1∈S. Every
unmarked prime through 13 has χ value 1, by considering it and
its square. Each marked prime through 13 has χ value whose square
is 1 or v, and the products of any two of these values are also
in {1,v}, as 13²≤211. On a group of odd order squaring is injective.
If v≠1 its square root lies outside {1,v}, so the marked primes
through 13 all have the same χ value u, with either u=1 or u²=v.
For q=3 we must have u=1 since q⁴ is also a label of S.

### Nontrivial u

If u≠1, all unmarked primes through 13 have K value zero. Otherwise
the two χ values at the two K coordinates of S would be equal.
The marked primes through 13 must have the same K value of order
four because all products of two, including squares, have K in the
nonidentity position of S. Among the 100 labels smooth through 13
the members of E have one or three marked factors, counted with
multiplicity. Their χ values are u and u³ respectively in two
different K coordinates. Hence E contains at most 35 of these
100. At most 53 of the 100 have no marked factor since those are
all in the zero K coordinate of S.

For q=7, if 11 or 13 is unmarked there are more than 53 with no
marked factor. Use the 46 smooth through 5 and at least another
eight by multiplying small 5-smooth labels by that prime. Otherwise
7,11,13 are marked. Exactly 11 of the 100 have two marked factors,
from 49,77,91,121,143,169 with 4,2,2,1,1,1 choices respectively
of 5-smooth cofactor. Thus E contains 100−46−11=43, impossible.

For q=5 the following table records counts with zero or exactly
two marked factors. Count by
listing the products of two marked primes, including squares, and
multiplying each by all permitted unmarked cofactors through 211
divided by that product.

    marked through 13     zero      two
    5                     ≥58        —
    5,11                   53       11
    5,13                   54       11
    5,7                    47       15
    5,7,11                 35       21
    5,7,13                 36       21
    5,11,13                41       16
    5,7,11,13              25       28

Here an entry exceeding 53 in the zero column would itself exclude
the case. Otherwise the sum in every remaining row is strictly less
than 65, again impossible.

### Trivial u

Assume u=1. If v≠1 then all 100 labels smooth through 13 have χ
value 1, of which at most 53 can lie in S and at most 35 in E.
Hence χ is 1 throughout S. Every prime p≤m has χ equal to 1,
using p itself when unmarked and pq otherwise. For q=3 or 5 this
gives χ equal to 1 on all labels smooth through 41. There are
155 of these, since the larger primes account for only 56 labels.
At least 49 occurrences of 1 would be in E.

For q=7 there are 139 labels smooth through 29. At least 33 of
them are in E. This holds for the character associated to any
prime l dividing d. Thus every such l satisfies 33≤105/l, and
since d divides 105 and exceeds one, d=3. None of 11,13,17 can
be marked. Here is the count, allowing any other marked primes.

For marked primes in {7,11,13,17,19,23,29}, count labels through
211 having exactly one of these factors and all factors at most
29. For 7 alone there are 26. One further p=11,13,17 increases
the count by respectively 19−4−1, 16−4−1, 12−2, giving at least
36. Adding a marked prime r to a set containing 7 changes the
count by

    floor(211/r)−floor(211/r²)
      −2 Σ_(p already marked) floor(211/(pr)).

There are no triples of factors at least 7. After adjoining the
first of 11,13,17 as above, adjoin others in increasing order.
The increases are nonnegative throughout. For example even with
every other allowed factor present, the possible products at 11
give at most 2+1+1+1=5 in the sum, at 13 at most 2+1=3, at
17 and 19 at most 1+1=2, and at 23 and 29 at most 1. Thus the
claimed three primes must be unmarked.

The d=3 conclusion gives a further constraint. By HoleDouble.md
the 35 positions of E, after translation into the cyclic group of
order 106, form a set U with U+D equal to the complement of zero
by unique sums for a three-element D. Such a U is an arithmetic
progression of length 35. Indeed reflecting D still gives distinct
sums with U, by the same difference condition. The omitted point
is possibly different, so after translation of the reflected D
the sum multiset agrees. Convolution by U is invertible since its
product with D has no zero Fourier coefficient. Thus D agrees with
a translate of its reflection. The reflection has a fixed member
by oddness, and cannot fix all three in a cyclic group of even
order. Translate D to {−b,0,b}. The step b generates the group
since otherwise each coset not containing the hole would have
order divisible by three. In that cyclic order U is the set of
centers of disjoint triples covering the 105 points away from one
hole, hence a progression with step 3b.

Take all 5-smooth m≤30 and also 11,13. All are unmarked and
7m∈E. Thus their h values lie in a common translate of U.
Pairwise sums lie in a set of size at most 69. But they include
the h values of 46 labels smooth through 5 up to 211, 13 more
of the form 11 times a 5-smooth number up to 19, and 12 more
of the form 13 times a 5-smooth number up to 16. Every 5-smooth
number up to 211 is a product of two through 30. For a number
over 30 form a divisor by multiplying prime factors until first
reaching 8. The previous divisor is at most six since it cannot
be seven, so the chosen divisor is at most 30 and the remaining
factor is less than 27. All 71 of the displayed labels are in S,
contradicting injectivity on S.

This finishes the minimum-two exclusion. It depends only on the
earlier cited finite checks and the arithmetic above. It addresses
a period quotient for the missing colors, without asserting such
a quotient for an arbitrary coloring.
