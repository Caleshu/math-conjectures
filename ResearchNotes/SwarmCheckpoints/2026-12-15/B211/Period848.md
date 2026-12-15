# The remaining cases of order 848

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This completes the exclusion of 212-colorings through any period
quotient of order 848. More strongly, there is no four-point set U
in such a group which packs with the injective additive image A
of the 211 labels. Use the preceding Period848 notes as summarized
at the end. We need only consider generators d,b with

    U={0,d,b,d+b},   ord d in {4,8},

where d projects trivially and b nontrivially modulo 53, and some
d-cycle has no label. Write h_i for the original additive label
locations, with h_1=0. Let a_i be the projection of h_i onto the
cyclic quotient by ⟨d⟩, identifying b with one.

## Step of order four

Here the quotient has order 212. On a duplicate a_i=a_j, i≠j,
the difference h_i−h_j must be 2d. On a directed contact
a_i−a_j=1, the difference must be b+2d. Indeed the other three
possibilities use forbidden differences of U.

Choose a dyadic character η of G taking d to a primitive fourth
root, by extension from ⟨d⟩. Thus η composed with the additive
label map is −1 on duplicates and has the constant phase η(b+2d)
on directed contacts. If the projection to order 212 is onto,
this gives the forbidden bipartition of two fibers by TwoFibers.md.
If its image is proper then it must have order 106, since each
position has at most two labels. A semicircle bit for η flips on
every duplicate, giving the coloring excluded by Pairs.md.
This part does not need any empty cycle.

## Step of order eight

Now a has values in C106. Put m_j equal to the number of labels
with a_i=j. Since A and its translate by b together pack with
{0,d}, we have

    m_j+m_(j−1)=4−q_j,     q_j≥0,     Σ q_j=2.

There is one unit of q on each parity by the alternating sum.
The recurrence m_(j+2)−m_j=q_(j+1)−q_(j+2) shows that each parity
has range at most one, with any higher positions consecutive in
the step-two order. The parity with an empty cycle therefore has
t singleton positions, 0≤t≤52, called the minority. The string of
singletons is flanked and interleaved by t+1 triples, and the
remaining 52−t majority positions are quadruples. This also follows
by starting at a minority zero and following the two unit changes.
If t=0 all labels are in the even subgroup, since h_1=0. They pack
there with {0,d}, impossible by Period.md.

In each majority position all labels are in one coset of ⟨2d⟩.
For a quadruple this follows by alternation on the d-cycle.
For a triple, use its neighboring singleton. Together with the
singleton shifted by b or −b into this cycle it has four points
and packs with {0,d}. This forces alternation, and the position
which completes the triple is unique. For an interior triple,
the two neighboring singletons therefore agree after the respective
shifts by b and −b. In particular the singleton locations in G,
in their order, are an actual arithmetic progression of step 2b.

## Which parity can be the minority

Call a prime marked when a_p is odd and let p be the least such
prime, which exists since both parities occur. We first show that
there are at least 53 even labels.

* If p=2, the 53 pairs (n,2n) for odd n≤105 give the count.
* If p=3, use (n,3n) for n≤70 not divisible by 3, and
  (9n,27n) for n≤7 not divisible by 3. These are 47+5 disjoint
  pairs. Add the unpaired square 100.
* If p=5, use the 34 pairs (n,5n) for n≤42 not divisible by five.
  Add the even labels 48,54,64,72,81,96,108,128,144,162,192
  on primes 2,3, the five squares 49,100,121,169,196 and the
  three labels 25,50,75. None was paired.
* If p≥7 the 46 labels smooth through 5 are even. At p=7 add
  49,98,147,196,121,169 and either 11 or 77. At p>7 use all
  68 labels smooth through 7.

Thus the odd labels are the minority. In particular p≠2 by its
53 pairs. Also p≤13. Otherwise we could subtract b from each marked
prime weight and obtain additive images in the even subgroup packing
with {0,d}, by choosing the appropriate pieces of U−b. Indeed only
one marked factor could then occur in an input, and only once.

## Many products of unmarked cofactors

Set B=floor(211/p). Call an integer unmarked here if every prime
factor is unmarked. We claim there are at least 54 distinct labels
which are products of two unmarked positive integers at most B,
allowing 1. We give the elementary counts.

For p=3 there are already 52 disjoint opposite-parity pairs listed
above. Hence t=52 and all unpaired labels are even. For each prime
l≤29 other than 3 take a power of two times l in [71,140]. This
is not divisible by three and unpaired. Thus all such l are
unmarked. Of the 139 labels smooth through 29 at least 139−70
are unmarked by removing multiples of three.

At p=5 consider the 155 labels smooth through 41. At most 52 are
odd. Among the even labels with a marked factor there must be at
least two factors ≥5 with multiplicity. There are at most 45 such
labels altogether. Those divisible by 5 account for at most
42−14=28 by removing the 2,3-smooth cofactors through 42. Those
with two factors ≥7 account for at most 17. For this last count
start with 7 paired with 7,11,13,17,19,23,29, contributing at
most 4+2+2+1+1+1+1. Next use 11 paired with 11,13,17,19 and
finally 13², contributing five. Thus at least 155−52−45=58
are unmarked.

At p=7 use the 139 labels smooth through 29 and the last count
to get at least 139−52−17=70 unmarked. The smooth counts follow
from the 100 labels through prime 13 by adding block sizes
12,11,9,7 for primes 17 through 29 and then 6,5,5 through 41.
In all three cases considered so far the unmarked labels counted
have prime factors at most B and B≥30. If one factor is at least
seven, split it off, leaving at most 30. For labels on primes 2,3,5
with value at least eight, multiply factors until first reaching at
least eight. The previous product is at most six, so this produces
a divisor in [8,30], leaving at most 26. Smaller labels are immediate.

For p=11 or 13, B≥16 and all primes through seven are unmarked.
The following disjoint lists supply 24+14+5+11=54 products.
In each line the final factor ranges over all powers of two up
to the stated limit. The separate entries at the right are included
as well.

    1·(≤128), 3·(≤64), 9·(≤16), 27·(≤4), 81
    5·(≤32), 15·(≤8), 45·(≤4), 135
    25,50,75,100,150
    7·(≤16), 21·(≤8), 63·(≤2)

Each splits into factors at most 16. For each power-of-two string
the largest member has such a split and all smaller members divide
it. For example 192=12·16, 108=9·12, 180=15·12, 168=14·12 and
126=14·9. This finishes the count.

## The interval obstruction

For each unmarked n≤B, both p and pn occur in the singleton
progression. Subtracting their positions shows that

    h_n=2k_n b

for ordinary integers k_n in one interval of t consecutive integers.
Thus the at least 54 labels just counted have locations 2k b with
distinct integers k in an interval of 2t−1≤103 consecutive integers.
Their projected positions are 2k modulo 106.

If b generates G, two of these integers differ by 53 by pigeonhole
and the length bound. Their locations differ by 106b, a generator
of ⟨d⟩. But they are at the same majority position, where differences
are all multiples of 2d. This is impossible.

Otherwise put H=⟨b,2d⟩. It has index two in G. Indeed 106b is in
⟨d⟩ and cannot generate it, so 106b is already in ⟨2d⟩. At least
one of the counted labels occurs at a triple position. Otherwise
their number is at most both 2t−1 by the interval and 2(52−t)
because at most two k in that interval can occupy one of the
52−t quadruple positions. The minimum of these two bounds is at
most 51.

The triple in question has one member in H, hence all three and
its shifted neighboring singleton in H by alternation. Therefore
all singleton labels belong to H by their progression. In particular
all marked primes are in H, and all unmarked primes through B were
already in H. Any remaining prime with weight outside H is larger
than B≥16 and occurs only once and only with smaller cofactors.
Subtract d from every such weight. The labels now have additive
locations in H and pack there with {0,b}, since they use the
corresponding pieces of the original packing by U−d. This is
the impossible order-424 packing. The proof is complete.

## Scope and proof path

Start with Period848Projection.md. Use Period848Distinct.md and
Period848Central.md for the singleton cases, with
Period848Subgroup.md, Period848Rotation.md and Period848Cyclic.md.
Period848Double.md treats unequal internal steps. Then
Period848Generate.md, Period848Adjacent.md and Period848Isolated.md
reduce to the cases proved here. The cited earlier notes contain
the separate finite checks and proofs. In particular TwoFibers.md
has its own proof path through BinaryShift.md and the period bounds
through order 424. No bound of 848 is assumed there.

At period 848 every independent set has size at most four by the
211 disjoint translates. The absence of a four-set packing excludes
a coloring by 212 classes. Together with Period.md, Period846.md,
Period847shape.md and Period847.md there is therefore no 212-coloring
with period subgroup of index at most 848. This statement does not
bound a possible larger period or exclude arbitrary colorings.
