# Periodic palette events for the missing colors

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the exponent lattice L, labels T, a proper 212-coloring C
and missing colors H_± from LocalPairs.md. Take any set S in the
palette, with size s. Write f for the indicator of C∈S, and b_±
for that of H_±∈S. With P the sum of translations by T,

    P f=s−b_+,        P* f=s−b_−.                             (1)

There is no hypothesis of periodicity on C.

## A congruence

Suppose b_+ factors through a finite additive quotient h:L→G,
of order m, and is one on b of the phases. Then

    sm−b ≡ 0 mod 211.                                       (2)

The same holds with the other sign. In fact use representatives v
of the m phases and set F(x)=Σ_v f(x+v). This is a bounded integer
function with P F=sm−b. If that constant were not divisible by
211, PrimeFrequency.md applied with the prime 211 to

    P (211 F−(sm−b))=0

would give a character of 211-power order on which P vanishes.
A sum of 211 roots of 211-power order vanishes only if it is one
coset of the group of 211th roots, each once. This follows from
the minimal polynomial Φ_(211^k)(X)=Σ_(j=0..210) X^(j·211^(k−1))
by comparing coefficients in degrees below 211^k. One root here is
1, so the coset is that group itself. This would be a forbidden
additive injection of the labels into C211.

Every individual color occurs in each H_±, since otherwise (2)
for m=s=1 and b=0 would fail. This also follows by the tiling
argument of Wang–Wang.

## Connectivity at 211 phases

For every quotient h of order 211, no nonempty proper palette event
on H_+ or H_− depends just on the phase. Indeed (2) would require
b=0 or b=211, both impossible. Equivalently, the bipartite incidence
graph between phases and missing colors is connected.

For C itself there is a direct stronger argument. In every proper
nonempty subset of j phases the induced subgraph needs at least
j+1 colors. The number of labels from the subset in a translated
clique has mean j over the base phases. If this number were constant,
the phase histogram A of T convolved with the indicator of the
subset (up to reflection) would be constant. Every nonconstant
rational vector on C211 has nonzero transform at every nontrivial
character by the cyclotomic polynomial. Both vectors are nonconstant,
as a constant histogram of T would give the forbidden injection.
Thus the maximum is at least j+1. The complementary phases require
at least 212−j, so a disjoint palette split is impossible.
In particular if ker h acts by permutations on either C or one
of H_± then that action is transitive, since the phases can only
belong to one orbit each.

## When the entire missing color is periodic

Let H_+ factor through a finite additive quotient of order m.
For each color c let b_c be its number of phases. By (2),
a_c=(m−b_c)/211 is a positive integer and Σ_c a_c=m.
Each b_c is positive. Thus for m≤422 each a_c must be 1, giving
m=212. More generally all possible m lie in the intervals

    211k+1 ≤ m ≤ 212k

where k=max a_c. In particular the small order m=212 would require
the missing color to be a bijective labeling of the phases. This
does not make C a bijective labeling of the phases.

For a palette event b_+ periodic as above the event b_− always
factors through the same quotient, and conversely. Indeed by (1)
we have P b_−=P* b_+. Average the colors on each phase of h in
large boxes and take common subsequential limits. Let u,v be the
respective projected vectors of f and b_−. With A the operator
on functions of phases summing their translates by the h(t),
(1) gives

    A u=s−b_+,       A* u=s−v.

On each nontrivial character the magnitudes of the transforms of
v and b_+ agree, as do the constant coefficients. Thus v has the
same sum and squared norm as b_+, so is also binary because its
entries are in [0,1]. It is unique since A and A* have the same
kernel, by diagonalization on characters. Below we justify why
this conclusion holds pointwise and without passing to a limit.

## A pointwise argument

Suppose g is binary and v a binary vector on the phases of G.
If d=g−v(h(·)) is killed by a translation polynomial R and
1−2v lies in the range of the adjoint of the induced operator
R_G on G, then g=v(h(·)) everywhere. The range condition is
automatic when R_G is invertible.

In fact the sign of d is fixed on each phase. For
ε>0 sum d(x) separately on each phase, with weights exp(−ε|x|_1).
Denote the vector of sums by w. The sum of the absolute values of
all weighted terms is exactly ‖w‖_1. In the equations R d=0,
shift the weights back after each translation. A displacement z
changes a weight by a relative amount at most exp(ε|z|_1)−1.
Consequently ‖R_G w‖_1≤o(1) ‖w‖_1 with R_G the induced operator
on G, and the o(1) independent of w. Take a vector z with R_G* z=1−2v. Then

    ‖w‖_1=⟨1−2v,w⟩=⟨z,R_G w⟩≤‖z‖_∞ o(1) ‖w‖_1,

forcing w=0 for small ε. Hence d vanishes pointwise.

For b_− above, (1) gives P b_−=P* b_+ and A v=A* b_+.
Thus R=P annihilates d and 1−2v=(1−2s)1+2A* u belongs to the
range of A* since A*1=211·1. This proves the asserted equality
of periods even when A is singular.

## Maps of order 210 and 213

For the following maps A is invertible, and the palette event on
H_+ factors through h if and only if the same event on C does.
The same statement holds for H_−. One direction follows from (1).
For the other, average f to get u as above and put a=Σ u=(sm−b)/211.
A constant b_+ is possible only for a trivial palette. Otherwise
both of its values occur.

* If m=210 and T covers every phase with one extra copy of d,
  then a+u(t+d)=s−b_+(t). Thus a=s−1 and u(t+d)=1−b_+(t).
* If m=213 and T covers all but two phases d,e with e−d a generator,
  then u(t+d)+u(t+e)=a−s+b_+(t). By integrality and the two
  possible right sides, a−s is 0 or 1. An edge with sum zero or
  two forces both endpoint values to be integers. This propagates
  all the way around the phase cycle.

In both cases u is binary, and f−u(h(·)) is killed by P. At each
nontrivial character the multiplier is a root of unity in the
first case or the negative of the sum of two roots in the second,
nonzero by odd order. The pointwise argument proves the claim.
In particular the restrictions for disjoint ordinary palettes of
the published 213 map or the stated 210 maps apply to missing-color
palettes on those same phases.
