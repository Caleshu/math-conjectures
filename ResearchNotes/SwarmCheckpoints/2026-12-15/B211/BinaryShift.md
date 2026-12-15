# An arbitrary two-valued correction cannot repair an additive coloring

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let T be the 211 exponent vectors in L as in SixAxes.md. Write t_n
for the vector of n and e_p for that of a prime. Let G be any abelian
group of order 212, a:L→G additive and d in G. Even for an entirely
arbitrary function f:L→{0,1}, the rule

    C(x)=a(x)+d f(x)

cannot give a proper coloring. A common constant in the two shifts
is immaterial. There is no periodicity, separability, or prescribed
smaller phase space for the choice f.

## Local constraints and the one remaining hole

Write K=⟨d⟩ and m=|K|. For m=1 this is the direct additive check,
for m=2 the additive pair index of Pairs.md, and for m=4 the
additive index 53 excluded in SpectralComplete.md. Suppose henceforth
m=53,106 or 212. Two rules apply to the labels i,j.

* If a_i=a_j and i≠j, then f(x+t_i) and f(x+t_j) are opposite for
  every x. Here a_i=a(t_i).
* If a_i−a_j=±d, we can take the two functions to agree for every x.
  Indeed properness forbids one of the two possible strict orders.
  Average the translates of f over growing boxes and pass to a weak
  limit on the compact binary configuration space. It is invariant
  under translations and supported on the configurations satisfying
  all the properness requirements, which are closed and invariant.
  The two functions have equal means, so the non-strict inequality
  is equality almost surely. Choose a configuration for which all
  these equalities hold simultaneously at every translate. We
  continue with this choice.

Thus inside each K-coset the multiplicities of the a_i are 0,1,2 on
a cycle of step d, and a double position has two empty neighbors.
Every coset contains at most m labels since the corrected rule keeps
the coset. All cosets are full with m labels except one of size m−1.

A full cycle is either entirely single, or alternates doubles and
empty positions, the latter possible only for even m. Indeed an empty
neighbor is needed after each double and a full cycle has the same
number of each. Every empty position must then have a double on both
sides. The deficient cycle has k doubles and k+1 empty positions for
some k. They form one alternating interval beginning and ending with
an empty position, and the other m−1−2k positions are consecutive
singles. To see this, each run of alternating doubles with its empty
ends costs one more empty than double. Two such runs with a common
empty end are one run. When there are no doubles the assertion means
one empty position. All singles in such a consecutive string have
identical f-translates by the second rule.

For even m put r=m/2−1−k. The deficient cycle has 2r+1 singles.
The two parities of positions, i.e. the cosets of 2K, have r labels
and m−1−r labels respectively. All the r minority labels are singles,
as are r+1 labels in the other parity. Call the subgroup of periods
of f on L simply R. Identical f-translates imply that the difference
of the input vectors belongs to R.

## Three useful reductions

Write L_6 for the first six axes through prime 13. If R contains
ker(a)∩L_6, then C has a common period subgroup of index at most
212 on these axes. This contradicts SixAxes.md.

For an additive A:L→C2 call a prime marked if A(e_p)=1. If the
f-translates agree on every label with A=0, then R contains
ker(A)∩L_6. Indeed the labels 1 and every unmarked small prime
occur, as do all products of two marked small primes including
squares. Their differences generate that kernel. If the f-translates
agree on every label with A=1, then all marked primes have the same
class t in L/R. Let q be the least marked prime, if there is one.
Every unmarked prime through 211/q belongs to R by multiplying q
by it. If q≤5, the labels q and q³ also show 2t=0. In that case
again R contains ker(A)∩L_6. In these applications A always factors
through a. Furthermore if 11≤q≤17, all of e_2,e_3,e_5,e_7 belong
to R. If a maps them into a subgroup of order 106 this is impossible.
The 68 labels supported on those four axes would inject into C106,
contrary to smooth106 in period.py.

A second reduction splits G into 106 pairs. For m=106 put
J=G/K and write A for the projection of a to J. Let Y:G→F53
be the additive coordinate normalized by Y(d)=1. Suppose there is
an additive Z:L→F53 such that, within each J class of labels,

* Z is constant on each of the two classes modulo 2K,
* if both such classes occur their Z values differ by ±1.

In comparing labels, the classes modulo 2K always refer to a_i.
Use the additive index

    (A, Y∘a−Z).

Its target J × F53 has order 106. Choose a bit function b on G that reverses at shifts by
d and is constant modulo 2K, separately in each K-coset. Use residual
bit f(x)+b(a(x)) modulo two. Two labels at the same index and in
the same class modulo 2K have identical a-values since 2K has
order 53. Thus their f-values are opposite. If in opposite classes
their a-values differ by ±d since the difference has odd parity
in K and its 53-coordinate is ±1. Thus f agrees and the bit b
is opposite. This is precisely the forbidden additive pair index
of Pairs.md.

For m=212 identify G with C212 taking d=1. If the parity of a
has an additive integer lift L0 on the lattice whose values on
T are all 0 or 1, use

    (a−L0)/2 in C106,      residual bit f(x)+a(x) modulo two.

Here the subtraction is even on the whole lattice. At equal indices
the a-values are identical or differ by ±1 according to the two
lift values. The same bit argument gives the contradiction.

## The case m=53

All three full cycles consist entirely of singles. Thus R contains
all internal differences of the three full fibers of A=a mod K.
Take the residual coordinate Y(C(x)) with Y:G→F53 normalized at
d. On every coset of the subgroup generated by those differences
this coordinate is affine. Its linear part on that subgroup is
nonzero by the full fibers. Thus every symbol there is a hyperplane
modulo 53 times that subgroup. This is excluded by Cylinders.md,
which uses the same three full fibers.

## The case m=212

Take d=1, A=a mod 2. If the minority parity is zero the first
reduction on L_6 applies. Suppose it is one. If there are no marked
primes or the least marked prime q exceeds 14, the ordinary count of
marked factors with multiplicity is the lift L0 above since 17²>211.
If q≤5 or q=11,13 use the reductions on the small axes, since all
odd labels are singles in the same string. Here and below “odd labels”
in a parity argument means A=1, independently of ordinary integer
parity.

This leaves q=7. All marked primes have the same class t modulo R,
and all unmarked primes through 30 belong to R. If any 29-smooth
label with no marked factors is a single, comparing with 7 gives
t=0 and the first reduction applies. Otherwise all such smooth labels
use double positions. Their a-values are distinct since their
f-translates agree. There are at most k=105−r of them. At most r
more 29-smooth labels have one marked factor. But there are 139
such smooth labels in total, by 100+12+11+9+7. At most 17 labels
through 211 have two or more prime factors at least 7, counted
with multiplicity. The possible pairs start with 7 paired with
7,11,13,17,19,23,29, contributing 4+2+2+1+1+1+1, then 11 paired
with 11,13,17,19, contributing four, then 13² contributing one.
Three such factors are impossible. We get 139−17>105, a contradiction.

## The case m=106

Write A=a mod K again, now a bit. There are exactly 106 labels in
the full class and 105 in the deficient one. Some prime is marked.
The least one q is at most 17, since only 99 labels through 211 have
a prime factor exceeding 17, from the 100 smooth labels through 13
and the 12 additional labels for 17.

### The full cycle consists of singles

If the full class is A=0 apply the first reduction on L_6. If the
full class is A=1 and q≠7, the small-axis reductions above apply again.
Thus assume the full class is A=1 and q=7. In L/R every marked prime
has class t and every unmarked prime through 30 has class zero.
We show that changing the abelian extension of K would give an
additive injection.

Write f_0=f(0), f_2=f(2e_7), f_p=f(e_p) for an unmarked prime
p>30, and v=a(e_7). Form the abelian group generated by K and
a new element w with the relation

    2w = 2v + d(f_2−f_0)   in K.

It contains K with index two, as is seen by adjoining an infinite
cyclic generator and quotienting by this one relation. Assign the
following additive prime weights in the new group.

    unmarked p≤30      a(e_p)
    unmarked p>30      a(e_p)+d(f_p−f_0)
    marked p           w+(a(e_p)−v)

Every label has at most two marked factors. A label with one has
no prime above 30 except possibly that marked prime. Thus all the
labels with A=1 are still distinct in the other coset of K since
their previous a-values were distinct. A label with two marked
factors now has value a_i+d(f_2−f_0) and has input class 2t in
L/R. A label with no marked factor has either input class zero or
that of one unmarked prime p>30, with exactly the prescribed
correction. Consequently on all labels with A=0 the new weights
give C(t_i)−d f_0, distinct as well. This would be an additive
injection of order 212, excluded by SixAxes.md.

### The full cycle alternates doubles and holes

Write B=a mod 2K, a homomorphism to the order-four group G/2K.
Here B is constant on the full class. We will construct the
function Z of the additive pair reduction or obtain a direct
contradiction. Put c=floor(211/q).

First suppose the full class is A=0. Its constant B-value is zero
by label 1, so all unmarked primes have B=0. If q≤13, every marked
prime through c has the same B as q, since q² and the products
with q are in the full class. A marked prime above c can never
occur with another marked factor. If q>13, every marked prime
is isolated in this way. Give Z-weight one to marked primes whose
B differs from B(e_q), and zero to all other primes. Then Z=0
on the full class. On the deficient class, labels with B different
from B(e_q) get one and the others get zero. Indeed any product
of an odd number of nonisolated marked primes has B equal to
B(e_q) since 2B(e_q)=0 in that case. This gives the forbidden pair
reduction.

Now suppose the full class is A=1. All marked primes have one
common B-value v. Every unmarked prime through c has B=0 by
multiplication with q. If q≤13, an unmarked prime above c exceeds
14 and cannot occur with a marked factor or with a second prime
above c. Assign Z-weight one to such unmarked primes with nonzero
B and zero to other unmarked primes. If 2v=0, give all marked
primes Z-weight zero. Then on the full class Z is constant zero,
and on the deficient class it marks exactly the nonzero B-values.
If 2v≠0 then q≥7 since otherwise q³ would be in the full class
but would have B=3v≠v. Give every marked prime Z-weight 1/2 in
F53. The full class now has Z=1/2, and on the deficient class
Z is one on the nonzero B-values, including products with two
marked factors, and zero otherwise. Both alternatives give the
pair reduction.

It remains that q=17, c=12. All primes through 11 have B=0.
If 13 has B=0 as well, the 100 labels supported on the first
six primes have that same B-value, so their additive Y-values
would have capacity two each. This is excluded by smallcaps.py.
Otherwise the 84 labels through 211 supported on primes at most
11 have B=0, so the other B-value in the deficient class is in
the minority. The labels 13,26,39,65 all have this minority
value, hence identical f-translates. Thus e_2,e_3,e_5 are periods
of f. The labels supported on these three primes would now have
to inject additively into 2K of order 53, also excluded by
smallcaps.py. This finishes the proof.

## Verification and scope

The short checks smooth106 in period.py and both tests in smallcaps.py
are exhaustive prime-by-prime insertion with the indicated capacities.
The other finite dependencies are the ones in SixAxes.md, Pairs.md,
SpectralComplete.md and Cylinders.md. No new search is used here.
This rules out an arbitrary binary choice between translates of one
additive map. Arbitrary 212-colorings need not admit that description.
