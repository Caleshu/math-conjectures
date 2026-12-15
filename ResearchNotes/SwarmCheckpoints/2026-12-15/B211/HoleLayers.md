# A two-layer obstruction for arbitrary independent sets

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let L be the exponent lattice, T the label vectors of 1,...,211,
and p=211. Choose a nonempty set of primes R and define the height
of a site as the sum of its exponents on R. Use any of these R.

* One, two or three primes from 107,...,211.
* One prime from 71,...,103, with optionally one prime from 107,...,211.
* Two primes from 71,...,103.

All the primes in a selection are distinct. Each label has height
zero or one. In this note a layer is the whole affine lattice at
a specified height, with no further coordinates fixed.

**Theorem.** For any independent set and any height j, it is
impossible that every x+T at height j of the base x and every
y−T at height j+1 of the base y meet the independent set. In fact
even the forward tests on any two consecutive heights alone must
have a missed clique. The same holds for the reverse tests alone.

No coloring, density, period or action on colors is assumed. The
only arithmetic input about B_211 is the absence of an additive
injection of all the labels into the cyclic group of order 211,
as in Wang–Wang Section 3 and Blackburn–McKee Section 9.3.

## A sufficient spectral obstruction

Fix a height-one label u. In the height-zero lattice M write A for
the height-zero labels and B for the height-one labels shifted by
−u. Use the letters also for the sums of their translation operators.
Both sets contain zero. Write a=|A|, b=|B|, so a+b=p. In the
hypothetical pair of layers take f,f' to be the indicators on
the two layers, using ju and (j+1)u as origins. The tests read

    A f+B f'=1,        B* f+A* f'=1.

Thus with D=A* A−B* B,

    D f=a−b,             D(1)=(a−b)p.

Since a≠b, PrimeFrequency.md applied to D(p f−1)=0 gives a
nontrivial character χ of M of p-power order N such that

    |A(χ)|²=|B(χ)|².                                        (1)

We will show that (1) is impossible for the listed selections.
This argument also shows that for any bounded integer function
F on M with D F constant, the constant is divisible by p. Otherwise
apply PrimeFrequency.md to D(D(1) F−D F)=0, viewing D F inside
the parentheses as that constant.

For the claimed same-orientation conclusion let P sum the
translations by T on L and write h=1−P f_0, h'=1−P* f_0 for the
two hole indicators of the independent set on all of L. They
satisfy P* h=P h'. If h is zero throughout heights j−1 and j,
then P h'=0 on height j, forcing h' zero on heights j and j+1
by nonnegativity. The original forbidden pair is now present.
Reflection gives the reverse claim.

## When B(χ) is a unit times a product of twos and threes

Let ζ generate the Nth roots of unity. The two sums A(χ),B(χ)
do not vanish since their lengths are positive below p, by the
cyclotomic polynomial. Suppose B(χ) is a unit of Z[ζ] times a
product of factors 2 and 3, allowing an empty product. Then (1)
makes A(χ)/B(χ) an algebraic integer.

Indeed for either prime l=2,3, some power of l is −1 modulo N.
This follows from l^105=−1 modulo 211 by the quadratic residue
criteria, then raising to powers of 211 by the binomial theorem.
Modulo l the ring Z[ζ] has no nonzero nilpotents since X^N−1 is
separable. Conjugation there is a power of Frobenius. If l divides
B(χ) then (1) therefore forces l to divide A(χ), since a positive
power of A(χ) vanishes modulo l. Cancel both factors and repeat.

All conjugates of the ratio have absolute value one by (1).
It is a root of unity, for instance by finiteness of the possible
monic integer polynomials with these conjugates for its successive
powers. The roots of unity in this cyclotomic field are ±ζ^i by
the cyclotomic degrees. The positive sign in A(χ)=±ζ^i B(χ) is
impossible modulo 1−ζ since a≠b modulo p. In the negative case
extend χ to L=M⊕Z u by giving u the value ζ^i. The sum over all
p labels is zero. A vanishing sum of exactly p roots of p-power
order is a single coset of the pth roots used once each, by
comparison with Φ_N(X)=Σ_(i=0 to p−1) X^(i N/p). It contains one,
so this is an additive injection into order p, impossible.

This deals with b=1,2. Indeed 1+z is a unit for z of nontrivial
odd order r, since (1+z)(1+z²+...+z^(r−1))=1. Two primes in
71,...,103 give two cofactor pairs 1,2, so B(χ) is a product of
two such binomials up to a root of unity, including possibly factors
two. The case of three identical B phases is also covered.

## The three-label case

For b=3 the B labels are either three single-prime labels or the
pair q,2q and one single-prime label, shifted by −u. Write μ_p
for the subgroup of pth roots of unity. To evaluate the mean over
Galois conjugates of a squared sum of roots, let n_z count individual
roots in the sum and m_r their counts by coset of μ_p. The mean is

    (p Σ_z n_z² − Σ_r m_r²)/(p−1).                          (2)

Indeed the conjugate mean of a ratio of two different roots is
−1/(p−1) within a coset of μ_p and zero across cosets, by summing
over the units modulo N. The means in (2) for A and B must agree.

If the three B roots are distinct, their mean is at most three.
For A it is at least a(p−a)/(p−1)=3−6/(p−1), since a=p−3.
Any repetition increases the lower bound by at least 2p/(p−1).
Spreading A over two or more cosets increases it by at least
2(a−1)/(p−1). Thus A uses a distinct roots of μ_p, since it
contains one, and B likewise lies in μ_p by equality of (2) and
the presence of one.

Identify μ_p with the additive field Fp. In its integral group ring
let C be the complement of the A values. Then

    C*C* = B*B*                                               (3)

as difference histograms, where a star on a vector reverses it
and the middle star denotes convolution. In fact the character
evaluations agree at a primitive root by (1), and the augmentations
agree by size, so this follows by Φ_p. For singleton primes we can
simply assign the three unused values as their weights. For the pair
q,2q take two points of C with the difference χ(t_2) in additive
notation, guaranteed by (3). Assign q the first point of that
ordered pair and the singleton prime the other unused value. In
each case these assignments and the χ values on all unselected
primes give the forbidden injection.

## One repeated B root

Here the right side of (2) for B is at most five. If A spreads
over cosets of μ_p the only possible split is a−1 and one. Indeed
the next loss from a² in the sum of squares is at least 4(a−2),
which makes (2) greater than five. A split into a−1 and one also
forbids any repetition. It cannot occur. In the coset difference
from the main coset to the other one, A has a−1=p−4 ordered
pair differences, while B has at most two. The reverse coset
difference is distinct by odd order. By (1) the differences of
the two histograms must be constant on each coset of μ_p, again
by Φ_N. Hence the difference of these two totals must be divisible
by p, a contradiction.

Thus A lies in μ_p, and B does too by the same comparison on any
other coset of differences. The A values can have repetitions.
In Fp write C now for the signed difference between the all-ones
vector and the histogram of A. Equation (3) still holds. Thus C
has total three, squared norm five, and all entries at most one.
Since Σ c(c−1)=2 over its entries, it has four ones and one minus
one. Translate the negative point to zero. Rescale so the difference
between the distinct B positions is one. Write U for the set of four
positive positions. For each unordered class ±d of nonzero differences
the number r_d of pairs of U at that distance satisfies

    r_d=|U∩{d,−d}|+2·[d=±1],                                 (4)

by expanding (3).

The following short check rules out (4) on the 211-cycle.
If U contains both neighbors of zero then r_1=4, impossible.
If it contains one, r_1=3 makes U a string of four consecutive
points, necessarily 1,2,3,4 up to negation. The count at d=2 fails.
Otherwise r_1=2 gives two possibilities.

* Suppose U consists of a−1,a,a+1 and an isolated b. Write d=b−a.
  The four unordered sign classes of the entries, with multiplicity,
  must be those of 2,d−1,d,d+1 by (4). If the triple contains
  a representative of ±2, normalize it to 2. The triple must then
  be 2,3,4, since 0 and ±1 are absent. Thus one of b−2,b−3,b−4
  equals ±b, leaving only b=107 after excluding 1 and 2. The
  remaining sign classes then fail to be 3 and 4. If the triple
  contains no representative of ±2 it must have the three classes
  of d−1,d,d+1. In the cycle avoiding 0 and ±1 the classes along
  any three consecutive points have the form of three consecutive
  integers or are 104,105,105 in some order, using representatives
  1 through 105. Since d≠0,±1,±2 the same applies at d. In either
  case the middle point is d or −d. Thus a=±d, and b is zero or
  2d. The latter would have class 2, again impossible.
* Suppose U consists of a,a+1,b,b+1. Write d=b−a. The remaining
  four differences have classes d,d,d−1,d+1. Thus U has to contain
  both d and −d, with neither of d±1 in their sign class. These two
  points are not neighbors since 2d=±1 would violate that condition.
  They lie in different pairs. The other members are d+ε and −d+η
  for ε,η in {1,−1}. If ε=η the two pairs have starting points
  differing by ±2d, impossible since their difference is ±d.
  If ε=−η the remaining sign classes coincide, while the classes
  of d−1 and d+1 are distinct. This is the final contradiction.

This completes the proof for all the heights listed. No search
over additive maps of order 212 is used.
