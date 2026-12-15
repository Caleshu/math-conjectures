# Additive group labels of the missing colors modulo 53

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Suppose a palette with 212 colors is partitioned into 53 groups
of four and the group of H_+(x) is h(x), an additive map onto
C53. The ordinary color C(x) may be arbitrary. In particular this
hypothesis holds for an entire missing-color period quotient of
order 212, by projecting the quotient onto C53 after renaming the
colors. The following are necessary conditions.

Let a_j count the labels t∈T with h(t)=j. Then

    a = c J + d N,        N * M = (4−c) J − δ_0,               (1)

where J is the all-ones vector on C53, * is ordinary convolution,
N,M are nonnegative integer vectors with min N=0, and Σ M=d.
The group of the ordinary color at x has the form h(x)+s with
s in the support of M, at least after taking a translation limit
of the coloring. The list of possibilities is

    c=2,    d=3,5,7,15,21,35,
    c=3,    d=2,4,13,26,52.

For c=3 the vectors N,M are sets and their sums cover all nonzero
residues exactly once, omitting zero. For c=2 all entries are at
most two. The parameter c is the minimum of a and d is the gcd
of the differences of its entries.

## The inverse and its dilations

Let f be the indicator that C belongs to group zero and let P be
the sum of translations by the labels. Thus P f=4−1_(h=0).
Take conditional frequencies u_j of f on phases h=−j by averaging
on boxes, passing to a common subsequence. The equation says

    a * u = 4 J − δ_0,       Σ u=1.                             (2)

All entries are nonnegative. On the 53 phases this convolution is
invertible. At nontrivial characters it is nonzero because the 211
terms cannot add to zero at a primitive 53rd root, by the cyclotomic
polynomial. Thus u is unique and rational. The same computation at
each group j gives conditional probability u_s of group h(x)+s on
each phase. Zero entries can be assumed absent everywhere in a
translated limit. Indeed each has frequency zero, so every finite
box can avoid all such events after a translation by ker h by the
union bound and the fixed-shift boundary estimate. Then pass to a
pointwise subsequence, preserving the hypothesis on H_+.

For every unit k modulo 53 we have

    a^(k) * u is integral,     a^(k)_j=a_(j/k).               (3)

To see this, the bounded rational function f(x)−u_(−h(x)) lies
in ker P. Multiply by a common denominator. For any prime l larger
than 211 times its new supremum norm, Frobenius modulo l gives
annihilation also by the polynomial with shifts multiplied by l.
Indeed it gives zero modulo l, and the bound gives exact zero.
The same bound permits iteration for products of such primes.
Choose a positive integer r congruent to k modulo 53 and avoiding
all small primes up to the bound, by the Chinese remainder theorem.
Any common prime divisor 53 is automatically avoided. The polynomial
with shifts multiplied by r thus still annihilates the difference.
Applying it to f gives integers, proving (3).

## The integer vectors

Let ζ be a primitive 53rd root and A=Σ a_j ζ^j. Write hats for
evaluation at ζ. By (2), û=−1/A. By (3), every conjugate of A
is divisible by A in Z[ζ]. The Fourier inversion formula without
division therefore gives

    A divides 53(a_i−a_j) for all i,j.

Indeed the constant character cancels in the difference. We may
cancel 53 from this divisibility. Modulo 53 the ring is
F53[X]/(X−1)^52 and A is a unit because its value at X=1 is 211.
If 53b=Aq then q is divisible by 53 and so A divides b.

Let d be the positive gcd of the differences. We have proved that
A divides d. Also d divides A since Σ ζ^j=0. Thus A/d is a unit.
Choosing c=min a gives a=cJ+dN as stated. Let M=d u. Then
M̂=−d/A belongs to Z[ζ], so all differences M_i−M_j are integers,
by the power basis and the cyclotomic relation. Equation (2)
becomes N*M=(4−c)J−δ_0. As Σ M=d, the common fractional part of
the M_j has denominator dividing 53. By the last convolution it
also has denominator dividing Σ N=(211−53c)/d, prime to 53.
This proves (1) and integrality.

If d=1 then M is a point and the translation limit above has ordinary
color group equal to h plus a constant. This is impossible by
SpectralComplete.md. For larger d use d dividing 211−53c. Each
entry of N and M is at most 4−c by (1) and nonnegativity.

## Small exclusions

* For c=0 the only possible d is 211, making h constant on the
  labels that generate the lattice.
* For c=1 and d=2, the entries of M are either a single two or
  two ones. The former violates (1) at any nonzero residue.
  In the latter case the two shifted N vectors add to three except
  at one place where they add to two. In cyclic order along the
  difference of the shifts this gives a path with successive sums
  three, closing by a sum two. Its endpoints are both one, and all
  values are one and two, contradicting min N=0.
* For c=1 and d=79 or 158 at most two phases have counts greater
  than one. If h(2)≠0, along each chain of powers of two times a
  fixed odd number the phases are distinct. Thus at least 52
  labels are in singleton phases, by counting the labels after
  the first two of each chain (the multiples of four). If two
  large phases are present there are only 51 singleton phases,
  impossible. With just one large phase the count is even stronger,
  at least 105 singleton labels. If h(2)=0, all labels through 105
  have a second occurrence by doubling, hence use at most two
  phases including zero. Every composite through 211 is a product
  of two labels through 105, giving at most three phases total
  together with those through 105. Only 20 singleton primes remain,
  so all 53 phases cannot occur.
* For c=2 and d=105 one phase has 107 labels. This is impossible
  when h(2)≠0 by the 106 odd chains. Otherwise all labels through
  52 are in that phase by doubling twice. The phase must be zero,
  so every prime through 52 has value zero. At most one larger
  prime can occur in a label. There are just 32 such primes and
  again not all 53 phases can occur.

The remaining divisors give the list at the start. These are
necessary conditions for the missing-color rule, with no claim
that the ordinary group labels come from an additive map.
