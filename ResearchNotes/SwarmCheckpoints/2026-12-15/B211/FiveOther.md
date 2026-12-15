# A nontransversal class at order 1060

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G=H × C5 with |H|=212. Let A be the injective image of
the 211 arithmetic labels. Suppose A+U is a packing with
|U|=5 and U does not meet all five phases. Then the
differences of U generate G and U is not centrally symmetric.
This does not exclude every nonsymmetric class.

## Basic facts

Let D be the span of U−U. Each D coset has at least one
hole, translating U into D. Indeed a full coset would require
five to divide |D| and would give an exact tiling with U and
|D|/5 centers. The latter count is prime to five. Projection
to C5 and evaluation at a primitive fifth root would force U
to be a transversal. If |D| is divisible by five, every coset
therefore requires at least five holes, forcing D=G. Otherwise
the index is at least five. With only five holes the index
would be five, but |D|=212 would require two holes per coset.

Write V,V' for the five holes of A+U and A−U. The three sets
U,V,V' have no zero Fourier coefficients. For any sum of five
roots of order dividing 1060, group the terms by their 53
component. Vanishing requires each bucket to vanish separately
by cyclotomic irreducibility and an empty bucket. For roots of
order dividing 20, group by the fifth-root component. The
fourth-root sums in those buckets must all coincide, so either
the bucket has even size in every case or all five fifth roots
occur once. Since the total is five the latter must occur.
Thus a zero five-term sum would require the set to be a
transversal. Neither V nor V' is one since at a pure phase
character the corresponding packing equation gives the
negative product of the sum on U or −U with the sum on A,
both nonzero.

In particular V' cannot be a translate of V if U is asymmetric,
by cancellation in V*bar(U)=V'*U. If V' is a translate of
bar(V), then A is centrally symmetric by canceling bar(U)
in J−V'=A*bar(U) and the reflected equation for J−V.

## Excluding central symmetry of U

Translate a fixed point to zero. If there are at least three
fixed points they span the subgroup of involutions of order
four, whose nonzero elements all occur as differences of U.
There cannot be five fixed points. Project along the subgroup
of order four. Then A projects injectively, and U projects to
a triple at zero and an opposite pair which generates the
quotient of order 265. Above each point only four sums fit,
so in these cyclic coordinates no three consecutive positions
can be occupied by A. This contradicts 211 labels.

Thus U={0,±a,±b} with a,b generating G. It cannot be a
progression because this would be a transversal. As in
Period1056.md there are at most ten bad centers in A,
each having some diagonal a signed sum of a and b away
from a hole. After a possible sign change of b a set Y of
at least 101 good centers has steps

    p=2a+b, q=a−2b,

with Y+{0,±p,±q} contained in A and adding at most ten points.
The two step phases are nonzero, since otherwise a,b have
phases in the ratio ±2 and U is a transversal, or both
phases vanish. Since p−2q=5b, the step phases are in ratio
two, so p,q generate G as they also generate 5a,5b in
their span.

Use the small separator in FiveCross.md with boundary ten,
replacing side 1.01 by 1.001 and the free side by 0.999.
The count in components without essential loops is then at
most (1.001·10)²+0.002·1.001·10+0.000001·10<101.
Thus we again have a relation i p+j q=0 of maximum norm
at most five, with i≡2j modulo five. The full table of Y
relations and the substitutions in FiveCross.md apply
unchanged. The relations giving 5(2a−b)=0 or 5(a+2b)=0
here give a vertical step 2a−b or a+2b, which need not
vanish. However these just say that the H projections
α,β satisfy β=2α or α=−2β. We treat this detail below.

The zero projections immediately imply an injection to H
using three points above zero, and involution or equal
projections are excluded by FiveColumns.md. The last case
there, of a vertical step p,q,p+q or p−q, only needs
|Y|>80 and nonzero phases of those steps, so it still applies.

## A vertical step of the other orientation

Suppose 5(2a−b)=0 or 5(a+2b)=0. After rotation (a,b) to
(b,−a) if needed, take β=2α. Here H is cyclic with unit α.
The element 2a−b=τ is of order five and generates the
vertical group. In H coordinates, p,q have values 4,−3.
The short relation 3p+4q=0 alone does not imply a full
vertical column. The argument in FiveVertical.md excludes exactly this last
case, completing the exclusion of centrally symmetric U.
