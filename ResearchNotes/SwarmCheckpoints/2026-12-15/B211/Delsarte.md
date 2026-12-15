# A nonnegative pair-correlation certificate at 212

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let T be the prime exponent vectors of 1 through 211 and let L be
their lattice. There exists a real positive definite function r on L
with

    r(0)=1,   r(t−t')=0 on distinct members of T,
    r(x)≥0 for all x,   r−1/212 positive semidefinite.        (1)

Positive semidefiniteness refers to matrices on every finite list of
points with the function evaluated on differences. Thus (212r−1)/211
is a unit-vector Gram kernel with inner products −1/211 on edges and
at least −1/211 on all distinct pairs. In particular even the usual
nonnegativity strengthening of the strict vector bound cannot certify
a chromatic lower bound of 213 on any finite subgraph. This includes
any Delsarte test obtained by pairing (1) against a positive definite
trigonometric kernel with nonpositive entries away from the diagonal
and the edges. The new feature here compared with Vector.md is r≥0.

This certificate is not a coloring. CliquePairs.md shows that its
form on 27 prime axes cannot also satisfy the inequalities from the
missing color in every translated clique. Those additional inequalities
hold for actual colorings.

## The finite probability space

Remove the 20 primes above 105 from T and call the remaining 191
labels R. On the 27 other axes use both maps of Vector.md, the discrete
logarithm modulo 211 to base 2 into C210 and the logarithm into C213
from Appendix A of Wang–Wang. Their missed sets on R are

    M = {11,14,25,29,31,35,42,50,59,71,72,79,110,138,150,152,
         174,192,194},
    N = {20,30,44,61,75,91,96,100,101,111,132,147,150,157,160,
         170,174,197,198,202,208,210}.

The maps together are onto C210 × C213 by the images of 2 and 3.
The 20 singleton axes are separate coordinates modulo five.
Hence it is enough to give a probability distribution on characters
of this finite quotient. Its expectation is r.

Take the 210 or 213 branch with probabilities 210/636 and 426/636.
On that branch let n denote 210 or 213 and T0 denote M or N.
Choose t uniformly modulo n. The corresponding character on the base
axes is exp(2πit g/n) for that branch's residue g. At t=0 all 20 other
phases are one. At t≠0 assign fifth roots Z_j to the 20 axes in an
exchangeable distribution depending on t. Use conjugation for n−t, and
symmetrize by conjugation if t=n/2. The expectation is real. The mass
at the trivial character is 3/636=1/212, proving the positivity
properties in (1) except for the entrywise lower bound.

Write r_d(g,z) for n times the expectation in branch d, d=0,1,
where z is the vector of 20 exponents. The complete r is
(r_0(g,z)+2r_1(h,z))/636. We verify nonnegativity by bounding the two
branch minima over g,h separately.

## Exact small moments

For z=0 each r_d is n times the indicator at zero. Fix
u=19/20 or 41/40 respectively. For t≠0 the mean of each Z_j is

    m_t=(u/|T0|) Σ_(a∈T0) exp(2πit a/n).

Thus r_d(g,e_j)=1−u+(nu/|T0|) 1_(−T0)(g). The two constant parts
cancel since 19/20+2·41/40=3. This proves nonnegativity at one
singleton and all edge zeros involving one member of R.

For two different singletons take z=e_j−e_k. Set b=49/500 or
−49/1000 respectively. We prescribe the following list v(g) as
r_d(g,z). Write a=|T0| and c(g) for the multiplicities of T0−T0.
Let L0 be the number of nonzero g with c(g)=0. Define

    B = 20[19b−20(1−u²)−n(20u²/a−1)]/(n−1),
    G = 380(b+1/100)−400(1−u²)+B,
    v(g) = 1−(20u²−1+B/20)/19 + 20nu²c(g)/(19a²)
           + n(B/20−1)1_(g=0)/19 + G w(g)/380,

where w(0)=0, w(g)=1 when c(g)=0 and w(g)=−L0/(n−1−L0) otherwise.
The check in pentcheck.py uses rational arithmetic to confirm that
v(0)=b, v(g)≥b+1/100 elsewhere and Σv=n. Since the two b values
cancel with weights 1 and 2 this gives the remaining edge zeros and
nonnegativity for these z. Negative z in any of the preceding cases
follow by conjugation and reflection.

Let X=Σ_j Z_j. For t≠0 the prescribed first two moments for these
verifications are

    E X = 20m_t,
    E |X|² = 20 + (380/n) Σ_g v(g) exp(2πit g/n).             (2)

Indeed the second expression is real by symmetry. Exchangeability
gives E[Z_j conjugate(Z_k)]=(E|X|²−20)/380 for j≠k. The corresponding
coefficient at t=0 is one by Σv=n.

## Existence and all other moments

A state is a vector c of five counts summing to 20, specifying that
c_j of the phases have value ω^j, with ω=exp(2πi/5). Given c, take
a uniform permutation of the phases. There are 10626 states, ordered
lexicographically by (c_1,c_2,c_3,c_4). The file pent.in lists
nonnegative integer weights divided by 10^15, for 1≤t≤floor(n/2)
in each branch. They approximate the desired distribution.

First, four weights in each list can be corrected so that their new
total is one and (2) holds exactly. The total absolute change is
less than 10^−7 in each list. The correction is done separately for
each t. To verify this, pentcheck.py chooses four anchors with weights
at least 10^−5 each. The columns for the four equations are

    (1, Re X, Im X, |X|²),       X=Σ c_j ω^j.

The program computes rational approximations to this matrix A and
the residual y of the four equations. Call the approximations A0,y0.
It checks exactly that the maximum row sum norm of A0^−1 is below
10^8 and the maximum component magnitude of A0^−1 y0 below 10^−8.
Each entry of A and y is approximated within 10^−20, as detailed below.
Thus ‖A0^−1(A−A0)‖∞<4·10^−12. The Neumann series gives a correction
A^−1 y of maximum entry below 2·10^−8. This proves existence, positivity
and the asserted l1 bound. Anchor selection can use floating point
because every property needed of the resulting indices is verified
with integers or fractions.

For another z, let a=(a_0,...,a_4) count its exponents modulo five.
For state c the desired characteristic function is the coefficient
of Y^a in

    ∏_(j=0..4) (Σ_(l=0..4) ω^(jl) Y_l)^(c_j)

divided by the multinomial D_a=20!/∏a_j!. This follows by randomly
assigning the exponents to the 20 phase slots. Every coefficient is
a sum of D_a fifth roots and hence a change in the distribution of
l1 norm ε changes the normalized coefficient by at most ε.

For the uncorrected integer weights, pentmod.cpp computes the five
nonnegative counts giving each such coefficient, summed over states.
It uses the three primes 899999921,899999911,899999801 and one
primitive fifth root per prime, verified in the program. Evaluate
the polynomial transform at all five choices for the root, including
one, and apply the inverse five-term discrete Fourier transform in
the prime field. The value at one is D_a times the total weight.
The evaluations at inverse roots follow by negating the exponent
pattern, so only two full changes of variables are needed per prime.

For the change of variables, row reduction writes the 5 by 5 Fourier
matrix as a product of inverses of two-variable operations followed by
a diagonal. The program applies these substitutions to the degree-20
polynomial of weights. Each operation acts on homogeneous polynomials
in two variables of degree at most 20, with other exponents held fixed.
The substitution coefficients are obtained by repeated multiplication
of two-term polynomials. All modular sums of at most 21 products fit
unsigned 64 bits. Chinese remaindering fits signed 128 bits. The product
of primes exceeds D_a times the total input weight for every a.
Thus all five counts are recovered exactly. The program verifies their
sum in each case. Only one member of each pair a,−a is needed.

For most patterns the sum over nonzero t of the absolute values of
the normalized coefficients is less than 9/10, even using the sum
of the absolute real and imaginary parts as the complex magnitude
bound. Hence r_d≥1/10 before the correction. For this bound pentmod.cpp
uses fifth roots with each component within 2·10^−9, checked by
pentcheck.py, allowing six units of 10^−9 for rounding and error.
For every other pattern the exact five counts are written to pent.out.
The program pentcheck.py computes all corresponding r_d values by
a rigorous fixed-point approximation, including the real part for
t=n/2 if present. After excluding the already handled small moments
the sum of minima with weights 1 and 2 exceeds 1/200. Allowing
2·10^−7 per harmonic for correction and numerical error costs
at most (209+2·212)·2·10^−7, less than 1/200.

For the elementary numerical enclosures in pentcheck.py, Machin's
identity with 30 terms of each alternating arctangent gives π within
10^−40. The arguments of the three roots are at most 13/10.
A degree-39 Taylor approximation and fixed-point arithmetic with
scale 10^32 give initial component errors below 4·10^−32. Recurrence
for at most 213 powers adds at most 10·10^−32 in Euclidean norm per
step, so each root component is within 10^−26. The column X has at most
20 terms of modulus one. Hence its real and imaginary errors and the
error in |X|² are below 10^−22. The targets use at most 213 terms
with nonnegative weights as checked in the code and overall factors
at most 380. The input weights have total less than 2. The stated
10^−20 error allowance is therefore ample. For a normalized harmonic
in pent.out the five counts divided by 10^15 D_a sum to below 2.
Fixed-point multiplication by another root in the last transform
introduces error well below 10^−20 per harmonic, also covered above.

## Reproduction

Use the checked pent.in or regenerate it with the optional numerical
search pentgen.cpp. The checker does not assume the generator's
convergence or use its Fourier transform. In the draft directory run

    python3 vector.py
    python3 cliquecheck.py
    clang++ -O3 -std=c++17 pentmod.cpp -o pentmod
    ./pentmod
    python3 pentcheck.py

Keep assertions enabled. The run retained 13 lists in each branch,
verified 211 corrected distributions and returned DONE. The measured
lower bound before the correction for nonspecial patterns, scaled
by 636, was just above 0.00526124. This calculation makes no claim
of a proper 212-coloring.
