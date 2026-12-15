# Quadratic colorings, 15 December 2026

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This is a restricted negative result. It does not decide the chromatic number.

In the notation of Wang and Wang, https://arxiv.org/html/2609.15081v1#S7,
let L be the free abelian group on the 47 primes through 211. Write t(m) for
the prime exponent vector of m, T={t(1),...,t(211)}, D=(T−T) \ {0}.
The coloring condition on L is F(x+d) ≠ F(x) for all x and d in D. Any
finite obstruction in L translates into the nonnegative orthant, so
compactness gives equivalence with coloring the arithmetic graph.

Consider a palette G of order 212 with an abelian group law and a
coloring Q satisfying Q(0)=0 whose polarization
B(x,y)=Q(x+y)−Q(x)−Q(y) is biadditive. This includes all linear and
quadratic terms and integer binomial coefficients. A constant is immaterial.
Such a coloring is proper exactly if Q(d) is outside B(L,d) for every d in D.
The condition on a nonnegative orthant would be the same because the
homomorphisms B(·,d) have finite targets.

Write G=F53 × A with A=C4 or C2 × C2. In the first coordinate,
Y(x)=Q53(x)−B53(x,x)/2 is additive. If Y(d)=0, Q53(d) lies in B53(L,d).
The image B(L,d) is the product of its two projections by coprimality.
Thus we may replace Q53 by Y. Necessarily Y(t(2))≠0 since eight powers
of 2 must fit into rows of size four. Scale to Y(t(2))=1. In what follows
Q and B denote the A components only, and E is the set of d in D with Y(d)=0.
For a chosen integral basis e_i write q_i=Q(e_i). We have
Q(x)=Σ x_i q_i + Σ binom(x_i,2)B(e_i,e_i) + Σ_{i<j} x_i x_j B(e_i,e_j).
A basis modulo two always lifts to an integral basis by elementary operations.

## A=C2 × C2

B factors through W=L/2L. For v the reduction of a member of E, the image
B(W,v) has dimension at most one. Split W into the span U of such v and
a complement. In a lifted adapted basis replace all off-diagonal entries
involving complement vectors by zero, keeping the q_i and all diagonal
entries. For d in E all complement coefficients are even, so Q(d) stays
the same and the image B(L,d) can only decrease. Now W is spanned by vectors
whose image has dimension at most one.

For each of the three nonzero elements δ of A, let R_δ be the set of v
with B(W,v) contained in the span of δ. For distinct δ these subspaces
are orthogonal by symmetry. Their sum is W and is direct modulo the common
radical R. Indeed, any relation modulo R implies each summand is orthogonal
to its own subspace, hence to W. Lift a basis adapted to R and the three
blocks of W/R. For d in E all its odd coefficients off R occur in at most
one block. A nonzero diagonal entry in a block is its corresponding δ.

Put H=C4 × C4 × C2 and t_1=(1,0,0), t_2=(0,1,0), t_3=(1,1,1).
Identify A via j with J=2H by sending δ_i to 2t_i. Define an additive
h by h(e_i)=j(q_i) plus t_k when B(e_i,e_i)=δ_k, and j(q_i) otherwise.
If d reduces into R, h(d)=j(Q(d)), using binom(2n,2)=n modulo two.
If d reduces into R_δ off R, then h(d)=r t_δ+j(w) for r in {0,1}
and w≡Q(d) modulo the span of δ. This uses orthogonality of blocks and
the same even-coefficient identity on all other blocks.
Here Q(d) is outside that span by properness. Consequently all h(d) for
d in E belong to the following nine-element set

    (J minus zero) ∪ ⋃_i {t_i+j(w) : w outside the span of δ_i}.

For the unique representation b=j(a)+Σ ε_i t_i with ε_i in {0,1},
assign palette(b)=a. This is unique because the three t_i form a basis
modulo J. Every one of the nine displacements changes the palette
at every base. In quadratic.cpp the code is x+4y+16z.
The compatibility test directly checks all possible bases.

## A=C4

For d in E, B(L,d) must be even. Lift a basis adapted to U as above.
For i in the U block B(L,e_i) is even. Define an additive λ₁ to C4 by
λ₁(e_i)=2q_i within this block and λ₁(e_i)=B(e_i,e_i) on the complement.
Then λ₁(x)≡B(x,x) mod 2 for all x, and λ₁(d)=2Q(d) for d in E.
The latter follows by expanding the binomial formula, using even
complement coefficients and even values involving the U block.

Let K be the radical of B in L. On K, Q is additive. Extend the character
Q/4 of K to L with values in R/Z, possible by taking roots in a Smith basis.
As 4x is in K and Q(4x)=2B(x,x) mod 4, this character has the form λ₂/8
where λ₂ maps to C8 and λ₂(x)≡λ₁(x) mod 2. Encode the pair as x+8z,
where λ₂=x and λ₁=x+2z modulo 4, an element of H=C8 × C2.
For d in E, λ₁(d) is even. If Q(d) is odd, λ₁(d)=2. Otherwise Q(d)=2
and d must be in K, whence λ₂(d)=4. The five allowed displacements are
2,4,6,8,12. For each, either the high bit of λ₁ or that of λ₂ changes.

## Finite enumeration

Compile in this directory with clang++ -O3 -std=c++17 quadratic.cpp -o quadratic.
Run ./quadratic C 0 16 0 53 150 and ./quadratic V 0 32 0 53 150.
The last argument is a CPU timeout. Check for DONE, never infer exhaustion
from LIMIT. Logs c4.log and v4.log record DONE for these full ranges
(the C run used a smaller timeout). No branch assigned all primes through 61.

The search stores, for each column, a mask of possible additional rows
compatible with every previously assigned point. Assign one prime at a time,
inserting all n≤211 with this largest prime using its exact exponent and
the earlier cofactor. The roots procedure intersects the preimages of the
current masks before placement and the insertion loop checks interactions
within the new block. Zero starts occupied in column zero. For the first
six primes we may use only the least representative under automorphisms
fixing previously chosen rows. The listed maps preserve addition and
compatibility, checked at initialization, and are invertible by construction.
For primes ≥17 with equal floor(211/p) the blocks may be sorted since
no two such large primes can occur in one input and all their cofactors
are smaller than 17. No singleton completion step is reached.

The scope is any relabeling of a polynomial of degree at most two into
either abelian palette. Arbitrary colorings need not satisfy this hypothesis.
