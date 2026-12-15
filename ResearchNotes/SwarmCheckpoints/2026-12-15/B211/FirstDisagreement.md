# Twenty-eight omissions at a first disagreement

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Order the exponent lattice by the positive rational value of an
exponent vector, equivalently by its scalar product with the
logarithms of the primes. This is a translation-invariant strict
total order by unique factorization. All statements below apply to
arbitrary proper colorings with 212 colors. A first disagreement
need only be first in a single closed neighborhood.

Suppose c is different from C(x), and none of the earlier neighbors
of x have color c. Let k_c(x) be the number of labels j for which
the clique x+t_j−T misses c. Then

    k_c(x) ≥ 28.                                            (1)

It also counts the cliques x−t_j+T missing c, by LocalPairs.md.
If two proper colorings agree on all earlier neighbors of x and
differ at x, each of their colors at x satisfies (1) for the
other coloring. In particular, each changed site with none of its
earlier neighbors changed forces at least 27 colors other than its
current color to occur in all cliques through it of both orientations,
by the final count in LocalPairs.md. The same conclusions hold in
reverse order by reflecting L.

## Reduction to divisibility

Write x+t_j−t_i as the displacement j/i from x. In reduced form
every displacement having color c is some a/b with a>b≥1 and a≤211.
Moreover, whenever this displacement has color c, every multiple
j of a through 211 has color c in its row x+t_j−T, at i=jb/a.
A given numerator cannot be used with two different denominators.
Two distinct such numerators a,a' must have lcm(a,a')>211, since
otherwise the common multiple would put two occurrences of c in
one row.

Let A be the set of those numerators. The missing rows are exactly

    D={1,...,211} ∖ ⋃_(a∈A) a·N,

where N consists of positive integers. In particular D is closed
under taking divisors. We give the elementary bound |D|≥28.
Two convenient rules are as follows.

* If a is in A and d divides a then dm belongs to D whenever
  m≤floor(211/a) and a does not divide dm. Indeed dm has a common
  multiple am≤211 with a. Any selected divisor of dm must be a.
* If two numbers have lcm at most 211 and their gcd belongs to D,
  at least one belongs to D. Otherwise their selected divisors would
  have to agree, contradicting the gcd condition.

## Counting the missing rows

Call a number smooth if all its prime factors are at most 7. Take
a to be the least smooth member of A, or infinity if there is none.
All smooth positive integers smaller than a and at most 211 are in D.

For a≤6 the first rule with d=1 already gives 28 numbers. For a=7
it gives the 26 nonmultiples of 7 through 30. If 32 is covered it
must itself be selected since all its proper divisors were missed.
Then 48 and 80 are missed by the first rule. If 32 is missed,
at least one of 36,48 is missed by the second rule with gcd 12.

For the next possibilities through 16 the first rule suffices.
The second column counts the nonmultiples of a up to floor(211/a).
The last column lists extra missed numbers or sets of them, all
above this interval. At d·[r,s] retain only the nonmultiples of a.

    a    count     extra
    8     23       28 30 34 36 38
    9     21       3·[8,23]
    10    19       2·[11,21]
    12    16       6·[3,17] and 20 28 32 40
    14    14       7·[3,15] and 2·[8,15]
    15    14       5·[4,14] and 3·[6,14]
    16    13       14 18 22 26 20 28 36 44 52 24 40 56 72 88 104

For a≥18 we can add three nonsmooth missed numbers to the smooth
ones. At least one q of 11,13 belongs to D by the second rule.
If 2q is in D then at least one of 3q,4q is there too by the second
rule. If 2q is covered it must itself be selected as both 2,q were
missed. Then 3q and 5q are missed by the first rule.

Here is the remaining count. The column b is the number of smooth
numbers below a. The listed extra smooth numbers are forced by
the first rule. Each pair in parentheses contributes at least
one further missed number by the second rule, with gcd smooth and
below a.

    a   b    extra
    18  14   27 45 63 81 24 30 42 48 60 20 21
    20  15   30 50 70 25 35 45 24 28 32 36
    21  16   28 35 49 56 70 24 27 30 (25,40)
    24  17   36 60 84 32 40 56 64 30 42 28
    25  18   30 35 40 (27,36) (28,42) (32,48) (45,60)
    27  19   36 45 63 (28,42) (32,48) (30,50)
    28  20   42 70 98 35 49
    30  21   45 75 105 40
    32  22   48 80 40
    35  23   42 (36,48)
    36  24   54

For a≥40 there are already 25 smooth numbers below 40. This proves
(1). The count uses no condition on the denominators except that
each one be smaller than its numerator.

## A consequence for low multiplicity

If k_c(x)≤27 for all colors and sites, every site is determined by
the colors on its earlier neighbors. All 211 colors other than its
actual color occur there. Thus restrictions to any finite box in
such a family are determined by the values within seven lattice
steps in maximum norm of the boundary. To see this, use the stated
order on the finite box and proceed from smaller to larger points.
All earlier neighbors of an interior point are in the box, since
every displacement in T−T has coordinates between −7 and 7.
Consequently this family has zero entropy per site.

The argument does not exclude a coloring determined by its past.
It also does not bound the largest k_c(x) in a general coloring.
