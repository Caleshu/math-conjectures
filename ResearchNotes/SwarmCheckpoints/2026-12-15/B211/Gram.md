# The joint 210 and 213 residue graphs have chromatic number 213

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This is a restricted theorem about real candidates for an upper-bound
construction. It does not settle the original lattice. It rules out
arbitrary functions of the two standard residue maps, including nonlinear
ways of combining them, for all 210 choices of the first map at prime 211.

Let G = C210 × C213 of order N = 44730. Take the base-2 discrete logarithm
modulo 211 on n≤210, and an arbitrary residue at 211. Take for the other
coordinate either the paper's 213 map as in vector.py or the variation
in Saturation.md that changes only prime 109. Both coordinates are
additive in the exponent vectors. The images of 2 and 3 are (1,1) and
(43,122). They generate G since the diagonal has index three and 122−43
is a unit modulo three. Write A for the image of T, of size q=211.
The projected graph on G forbids differences in (A−A) minus zero.

The largest independent set in this graph has size exactly 210.
A fiber of the second coordinate gives that size. To prove the upper
bound, suppose U has q=211 elements and A+U has unique representations.
This is equivalent to U being independent. A larger independent set would
contain one of size q. The graph then needs at least 44730/210=213 colors
and the second projection attains the bound.

## A matrix bound

Index the characters of G additively by the same two cyclic coordinates.
Put b_k = q^(-1) Σ_{x in U} k(x) and S_k = |Σ_{a in A} k(a)|².
Parseval and unique representation give

    Σ |b_k|² = N/q,      Σ S_k |b_k|² = N.

Set w_k=max(0,1−S_k/3). The trivial character has b_0=1, S_0=q².
Consequently

    Σ_{k≠0} w_k |b_k|² ≥ N/q − 1 − (N−q²)/3 > 141.              (1)

We bound the contributions on the two coordinate axes. Let r_i and s_j
be counts in U projected to the first and second coordinates.
The first projection of A uses every residue once, and one residue twice.
Every fiber of A+U over that coordinate has size at most 213, so
q+r_i≤213. Thus Σr_i²≤422. By Parseval the nontrivial characters
on the first axis contribute at most 210·422/q²−1<1 to (1).

The second projection of A omits just two residues with difference d,
which is 101 or 71. Counting A+U over this coordinate gives
q−s_j−s_(j+d)≤210. Thus the support of s meets each edge of the step-d
cycles and has size at least 107. The most concentrated possible counts
have one count 105 and 106 counts one, so Σs_j²≤105²+106. For a nontrivial
second-axis character k, S_k = 2+2 Re k(d), and
w_k≤1−S_k/4=(1−Re k(d))/2. This last upper bound is also zero at k=0.
Use Parseval on the second axis and the nonnegative correlation
Σ_j s_j s_(j+d) to bound that axis's contribution by

    213(105²+106)/(2q²) < 27.

The mixed characters, those with both coordinates nonzero, must therefore
give a contribution greater than 113.

For each mixed k, take the vector v_k of evaluations on U divided by √q.
These are unit vectors. Let M be the matrix with columns √w_k v_k.
The mixed contribution is the squared norm of M* applied to the constant
unit vector, hence at most the largest eigenvalue of M*M. Its diagonal
is bounded by one. The squared Frobenius norm of the off-diagonal part is

    Σ_{d≠0} |b_d|² R_d,   R_d = Σ_{k mixed, k+d mixed} w_k w_(k+d).

The finite check below gives R_d<50 uniformly. Thus the mixed contribution
is at most 1+√(50(N/q−1))<104, a contradiction. In fact the calculated
bounds on R_d are smaller than 32.

## Integer verification

Run python3 vector.py and python3 gramroot.py. Then compile with
clang++ -O3 -std=c++17 gram.cpp -o gram and run ./gram. Require DONE.
Keep assertions enabled. The two variants and every value at 211 are
checked with the same arithmetic. See gram.log.

The complex phases are powers of exp(2πi/14910). Scale the real and
imaginary parts by D=10^14 and start with (D,0). The two constants
for the root itself have component error <1 in scaled units, certified
by gramroot.py using Machin's formula, alternating Taylor bounds,
and the Lipschitz bounds for sine and cosine. Each recurrence multiplies
by the approximate root and truncates both components after division
by D. Euclidean error after k steps is at most 5k scaled units by
induction. The approximate vector has norm ≤D+100000, multiplication
error from the root is <2(1+100000/D) units and truncation costs <2.
Thus for a sum on A subtract 211·100000 from each component magnitude,
clipped at zero. The sum of their squares divided by D² is a lower
bound on S_k. Round the resulting upper bound on w_k upward in units
of 1/128. All products for the trigonometry, squares and weight ceilings
use signed 128-bit integers. The final nonnegative correlation sum
uses each ordered pair of distinct mixed characters and takes differences
separately modulo 210 and 213. The checked support size below 5000
ensures even a fixed difference accumulates fewer than 5000·128² units.

Every 212-coloring would need some color with at least 211 points of G.
The contradiction here applies if the coloring is determined by these
two residues. An unrestricted coloring on the exponent lattice need
not be determined by them.
