# No fixed-label completion in any cyclic quotient

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Restricted theorem.** For every positive integer N, no cyclic image
of the exponent lattice maps T injectively to 211 points which become
a translational tile of C_N after adding one point. No upper bound on
the period is needed. This improves the cyclic part of Completion.md.

Use Coven and Meyerowitz, Tiling the integers with translates of one
finite set, Theorems B1 and B2 at https://arxiv.org/pdf/math/9802122 .
Let A be the 212-point tile represented in [0,N), and let B be its
tiling complement. A tiles the integers with B+N Z. Its cardinality
2²·53 has two distinct prime divisors. Thus its mask polynomial vanishes
at primitive roots of exactly two orders 2^a and 2^b with a<b, and
one order 53^c among the prime powers. It also vanishes at the two
mixed orders 2^a·53^c and 2^b·53^c. Each of these orders divides N.
Indeed every prime power dividing N must be a root order of A or B,
and the products in (T1) for A and B give exactly N, leaving no
unused factors or double-counted orders.

Reduce the image to C_(2^b) × C_(53^c). Let D_2 consist of numbers
having arbitrary binary digits except zeros at positions a−1,b−1,
with position zero least significant. Let D_53=[0,53^(c−1)) in the
second factor, and write D=D_2 × D_53. In each factor the character
sum on the digit set vanishes precisely when the order of the
character is a prime power corresponding to an arbitrary digit.
This follows by multiplying the geometric sums for the individual
digits. Hence the Fourier support of D is exactly the product of
the orders {1,2^a,2^b} and {1,53^c}. At every nontrivial character
of this support the transformed multiset A vanishes by the preceding
root conditions. Convolution with D is therefore constant one,
including multiplicities. In particular A has no repeated points
in this projection. The same conclusion holds after independently
multiplying each of the two coordinates of A by any unit.

Write X,Y for the two homomorphisms of the exponent lattice into
these factors. Two distinct labels of T must satisfy at least one
of these conditions:

* their X difference has 2-adic valuation a−1 or b−1,
* their Y difference has 53-adic valuation c−1.

A zero difference satisfies neither condition in its coordinate.
If both tests failed, suitable units would send each difference
to zero or to a single allowed digit of its digit set. The translates
of D at these two labels would then meet.

The positions of the two selected binary digits give four colors
on the X factor, separating every pair with the first property under
every base translation. If the two digits coincide at the base zero,
the Y values agree modulo 53^(c−1). Hence at most four distinct
lower remainders occur on T.

## Removing the lower phase

Write r(n) for the lower remainder of Y(n) on 1≤n≤211 and set r(1)=0.
Introduce a variable for each nonzero remainder, thus at most three
variables. Impose all integer linear equations

    z_(r(m))+z_(r(n))−z_(r(mn))=0  (mn≤211),     z_0=0.

Every nonzero invariant factor of this matrix is prime to 53. Each
row has Euclidean norm at most √5, since it is the sum of two unit
vectors minus a unit vector, with zero also allowed. Every minor of
positive order at most three therefore has absolute value below
53 by Hadamard's bound. The existing solution z_r=r modulo 53^(c−1)
lifts to a solution modulo 53^c by Smith normal form. With c=1
there are no variables and the same statement is immediate.

Assign each prime the lifted weight z_(r(p)). Their additive extension
Z has value z_(r(n)) at every input n by the displayed product
relations. Then Y−Z is divisible by 53^(c−1) on every prime basis
vector, so division gives a homomorphism Y' to C53. It separates
all label pairs that had the second property: those had identical
lower remainders and hence identical Z values. The coloring formed by
Y' and the two selected binary digits is proper. Its additive group
index contradicts SpectralComplete.md.

This rules out a fixed extra label in a cyclic tiling, including a
periodic rule in which every tile's missing color is obtained at one
fixed translated position and the rule factors through a cyclic group.
It does not imply that a coloring must exhibit such a missing-position
rule, and does not require a hypothetical 212-coloring in general to
obey either algebraic condition.
