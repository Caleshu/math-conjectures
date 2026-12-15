# An exact necessary test for arbitrary four-color choices

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This continues Fourier.md. Assume the 212 colors are in 53 equal groups
with the group of a vertex given by a homomorphism Y to C53. Let r be
the arbitrary four-valued residual coloring. Write S for any of the
52 full parts of T and E for the one three-point part.

## Choosing the three characters

Take an invariant probability measure on the orbit closure of r, for
instance a limit of averages over growing boxes. All the translated
constraints persist since violations are open. For one fixed symbol take
u=4·1_{symbol}−1 at the origin. Its translates sum to zero at each S.
It has mean zero and second moment three by invariance. The sum at E is
minus the centered missing indicator and also has second moment three.

Let μ be the positive spectral measure of u, of mass three, on the dual
torus of the prime lattice. Equivalently, write
C(d)=E[u(x)u(x+d)]. The positive definite sequence C has Fourier measure
μ, which can be obtained by a weak limit of the nonnegative densities
|Σ_{x in Q} u(x) χ(x)|²/|Q| averaged over configurations for growing
boxes Q. Write Z=supp μ. Each sum P_S(χ)=Σ_{t in S} χ(t) vanishes on Z
by its zero mean square. Thus zero frequency is absent. Also
∫ |P_E|² dμ=3.

Every α in Z belongs to a triple α,β,γ in Z with α+β+γ=0. To see this,
the distribution with coefficients u(x) for almost every configuration
is supported in Z. For a smooth test function ψ, its pairing has mean
square ∫|ψ|² dμ by absolute Fourier convergence and the correlation
formula. The measure is symmetric. Use countably many smooth cutoffs
supported off Z, each equal to one on a smaller open set, whose smaller
sets cover the complement. Multiply each cutoff by all torus characters.
All these pairings vanish almost surely, so the distributions multiplied
by those cutoffs vanish. The support assertion follows. Now u²=2u+3,
hence for each such distribution the convolution identity of Fourier.md
puts its support inside (Z+Z) union {0}. Testing off this compact set
in the mean square formula gives Z inside the same set. Reality and the
absence of zero yield the triple claim.

If some α in Z has |P_E(α)|<1, choose a triple containing that α.
No two of its values on E coincide or are antipodal, since either event
would make the modulus at least one. Otherwise |P_E|=1 throughout Z
by the second moment. Three unit vectors summing to a unit vector contain
an antipodal pair, by adjoining the negative of their sum and pairing the
four vectors. The argument in Fourier.md then shows that on every pair
in E at least one of the three characters has difference 1/2. Thus a
necessary alternative on E is

* each pair is antipodal on at least one of the three characters, or
* some one character has no coincident or antipodal pair on E.

This is a relaxation of the original condition.

## Equations on each full part

Use additive phase notation in R/Z. Write X=α, Y'=β, and the third
coordinate −X−Y'. The sign can be dropped when testing equality to zero
or to 1/2. On a full part every pair has a difference with at least one
coordinate equal to 1/2 by Fourier.md. Every scalar coordinate admits
a pairing into antipodes. Translate the first point to (0,0). If there is a nonbinary point,
permute the three phase coordinates to call it (1/2,t) with t neither
0 nor 1/2. The scalar X already has the antipodal
pair 0,1/2 at the first two points, so its other two values must be
antipodal. The scalar Y' has the first two values 0,t, so its other
two are 1/2,t+1/2. The scalar X+Y' has the first two values 0,t+1/2,
so its remaining values are 1/2,t. Label the point of second coordinate
1/2 as the third. If X+Y' there equals 1/2, the full quartet is
(0,0),(1/2,t),(0,1/2),(1/2,t+1/2). If it equals t, the remaining X
coordinates are t−1/2 and −t. Being antipodal forces 2t=0, impossible.
When all differences are binary the four points are the full binary square.

Consequently there is an axis s and a pairing in which both paired
differences vanish on s and are half on either other axis. The two
pairs are separated by a half on s. Any existing nonzero binary pair
can serve as one of these paired differences. In the nonbinary case the
only binary pairs are the two just described, and in the binary square
all three pairings work with their corresponding axes.

## Solver

The program parag.cpp uses real circle parameters, with no rationality
restriction. Normalize the original group coordinate Y(2)=1 and process
labels by largest prime. Differences use the basis of ker Y described
in Circle.md. For a two-point partial column require an antipodal axis.
For a triple choose one binary pair with a zero axis, requiring a half
on that axis to the third. For a quartet use the pairing rule above.
There are at most nine alternatives. An already imposed alternative
suffices. If a binary pair is forced use its pairing. Unused axes may
be permuted until distinguished by a choice, since the zero axis in
a binary pair determines both other values. The symmetry is dropped
after any separate grid choice. When an alternative is not already
imposed, a column of size below four may instead be marked exceptional.
Delay this until needed, as in Circle.md. Check the necessary alternative
on the exceptional column using only differences that are already fixed.
After 13, blocks of equal size may be sorted by Y value, allowing ties.

A state describes all solutions to the selected equations by affine
forms b/m + Σ a_i t_i with integer coefficients and free real circle
parameters t_i. A new prime contributes two free parameters. For each
equation unimodular column operations reduce its coefficients in the
free parameters to a single gcd d. This is implemented by row operations
on the transposed matrix. Branch over all d roots for that parameter
and substitute. If all coefficients vanish test the constant. The common
denominator stays even. Integer caps of 10^8 are checked and an overflow,
a GCD guard, a timeout, or a candidate is never an exhaustion result.

An optional filter applies when all current values are fourth roots of
unity. Extend them from ker Y to all current axes on this grid, possible
since 53=1 modulo four. The grid test uses only exponent-one labels with
the new prime. For each new Y value keep all grid weights whose individual
labels could extend the previous column to a quartet. If E is unmarked,
one previously occupied column of size at most two may fail, tested
at most once per such column. These are necessary grid tests only.
For any continuous solution, take a successful quartet alternative for
each of these individual labels with its old column. Each imposed
equation on the new weight fixes one of the three scalar axes to a
fourth root, or does not involve this weight. Two different axes fixed
force a grid weight by a determinant-one system. If fewer are fixed
there are at least four possible grid weights satisfying the same tests.
Thus an empty grid mask can prune, and a mask with fewer than four points
forces enumeration only of those grid points. All actual extension and
exception tests are then run separately. This does not assume the
unknown weights of a solution are on any fixed grid.

The solver tests through prime 103, discarding the singleton primes
above 105. An actual solution would pass the necessary tests at that
prefix. A surviving assignment need not extend to a coloring.

## Initial test and later completion

See SpectralComplete.md for the completed test of all 53 prefixes.
The following details record the earlier partial test only. Compile with clang++ -std=c++17 -O3 parag.cpp -o parag.
Run ./parag lo hi 27 seconds 0 with half-open Y(3) range in [0,53).
Only [0,3) is logged DONE in gsieve.log. The [3,9) pilot in gsieve3.log
hit its time cap at 4. The solver and analytic reduction do not establish
a final theorem about all Y.
