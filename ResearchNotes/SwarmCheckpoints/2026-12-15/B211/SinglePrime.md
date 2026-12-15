# A lone nonlinear prime in the 53-group index

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This continues Separable.md. The residual four-coloring is arbitrary.
**Conclusion.** If the index is a sum of univariate functions, the
only possible nonlinear prime is 2 or 3. In the case of 3 the steps
also cannot alternate between two values.

Let p be the lone nonlinear prime, let a_i be the steps of its weight,
and let Y be the additive part on the other primes. Write K=K_p and
B_j for the multiset of Y-values of cofactors m with p not dividing m
and p^j m≤211. The other prime axes in layer i have the same group
structure for every i, up to the constant p contribution.

For clarity, the steps can have no arbitrarily long constant runs.
Otherwise take a translated limit of the coloring and its group
coordinates centered in such runs, with fixed limiting step and
constant term, obtaining a forbidden all-affine index.

## The residual isometry

Use the four residual symbols numbered consistently within each group.
Write u_i for the vector with coordinates 4·1_{symbol=c}−1 in layer i.
Give R⁴ the scalar product divided by four. Each such vector has squared
norm 3, and any three distinct ones sum to the negative of the fourth.
A group column consists of the labels giving the same relative F53
index. In a full column the four corresponding vectors sum to zero.

Take an invariant probability measure on the joint orbit closure under
translations of the other prime axes, keeping all layer indices fixed.
The relative group coordinates do not change. Work in L² there with
translations T_t on these axes and the vector functions u_i evaluated
at the origin. All constraints hold at all translates.

Suppose across i→i+1 a full column contains three labels in the current
layer and just one in the next. Then
    u_(i+1)=F u_i,    F=−T_(−b) Σ_(t in triple) T_t,
where b is the cofactor vector for the next-layer label. The same
three labels from B_0 are distinct in residual color in every layer.
Thus ‖F u_j‖²=3 for every j. The translation polynomial F is normal,
so ‖F*F u_i‖²=‖F u_(i+1)‖²=3 and its inner product with u_i is 3.
This gives F*F u_i=u_i, where * here denotes the adjoint. In particular
for every translation polynomial P,
    ‖P u_(i+1)‖=‖P u_i‖.
When such a column exists across every step, the norms are common to all
layers. All transfer equations or relations among translation polynomials
may then be compared on the same u_0. Every such F is unitary on its
cyclic translation subspace, since both F*F and FF* are the identity
there by commutation. For any step value that occurs we may use one
fixed choice of this F throughout if the selected triple is always
present when that step occurs.

### The collapse argument

Here is a recurring contradiction for p=3,5,7,11,13. Compare two
situations in which a block of m labels with m<53 translates as a
whole by two distinct steps a,b. Assume all other labels have the same
relative group indices and residual translation operators in both
situations. This block consists of labels of positive p-exponent,
including all p n with p not dividing n and n≤floor(211/p). On the
common cyclic translation subspace their residual operators factor
as F_a or F_b times a common operator G_n for each block member. In
particular for the labels p n specified above G_n=T_(t(n)). For
higher powers it may also include other already determined unitary
factors. All operators here commute.

Removing the common other labels leaves a multiset of m+1 available
group indices, including the hole. Hence the block and its translate
by d=b−a differ by at most one member. In C53 a nonempty multiset
of size less than 53 with this property consists of m consecutive
distinct points of step d. Indeed the sum of the positive jumps of
the multiplicities around the 53-cycle is at most one. Both endpoints
of their union occur only once and every interior point belongs to
both blocks. Each shared column is full in both situations. Its vector
equations can be subtracted, cancelling every other label there.
Thus if the common block labels are ordered in the progression, their
operators satisfy G_(j+1) u_0=F_a* F_b G_j u_0. The adjoint here
inverts F_a. As before these relations extend to the cyclic translation
subspace.

Assign the cofactor 1 height zero and use signed indices relative to
it on the progression. For each p-free cofactor n through floor(211/p)
the translation by t(n) acts as the corresponding integer power of
F_a* F_b. Its Y-coordinate is d times the height. Therefore all labels
whose prime factors are among these cofactors must have distinct
integer heights, by multiplicative extension of the prime heights.
Equal heights would give identical Y values and identical residual
vectors in L² for two labels in the current layer, violating properness.
In estimating the height of a product of small cofactors one may use
the actual cofactor heights as long as an integer lift is justified.
In fact no such lift assumption is needed. For each product choose
any expression as at most k of the listed cofactors and sum *their*
signed indices. If two products have the same sum then their operators
and Y values agree, giving the same contradiction.

For b₀=floor(211/p), all products ≤211 of the allowed primes can be
split into at most k cofactors ≤b₀. Use a partition of minimal size.
Every two blocks have product >b₀. Four or more blocks are impossible
for b₀≥16 since b₀²>211, and three are impossible for b₀≥42 since
b₀³>211². Pad with the cofactor 1 as necessary. The following table
lists the count of such products and the largest m used below.
In each case the capacity k(m−1)+1 is too small.

| p | b₀ | products | k | largest m | capacity |
|---|---|---|---|---|---|
| 3 | 70 | 105 | 2 | 52 | 103 |
| 5 | 42 | 113 | 2 | 42 | 83 |
| 7 | 30 | 109 | 3 | 26 | 76 |
| 11 | 19 | 104 | 3 | 18 | 52 |
| 13 | 16 | 84 | 3 | 15 | 43 |

These small counts can be obtained by dividing each integer ≤211
by all primes ≤b₀ other than p and retaining it if 1 remains.

## Large primes

For p≥17 only B_1 appears after B_0. Two distinct shifts again
force B_1 to be a progression of distinct entries and the unfilled
columns of B_0 to have just one free position each. In particular
every step has a triple transfer as above.

Choose just one occurring step a and its F. One can iterate F forever
from u_0 to obtain a proper coloring in all nonnegative layers with
this same step. Indeed within-layer properness is preserved by the
isometry on the translation subspace, since the scalar product of
two distinct symbol vectors is −1, the minimum possible. The triple
used to define F is therefore always distinct in color, so the next
layer consists of actual symbol vectors. Every required cross-layer
scalar product holds by the same isometry, since it holds on one
actual transition with this step. All assertions hold simultaneously
almost surely by countability. Taking a translated limit gives an
all-affine index, impossible.

## Two powers, p in {7,11,13}

Write M=floor(211/p), J=floor(211/p²). The graph with directed
edges a_i→a_(i+1) contains a cycle of distinct vertices of length
at least two, by absence of arbitrarily long constant runs.
We exclude length ≥3 by the small test dyall.cpp.

For four successive vertices on such a cycle normalize differences
by the first nonzero difference, writing the resulting steps as
0,1,d,e after subtracting a common offset. Here d is different from
0 and 1, and e differs from 1 and d. The edges need only occur
individually. The scaled and shifted B_1,B_2 multisets, of sizes
M−J and J, can absorb the common offset and the constant in the
hole formula of Separable.md. Thus for every indicated edge (r,s)
    X^r B + X^(r+s) K + X^(−M r−J s)
is the same multiset in the group ring of C53. Use edges (0,1),
(1,d),(d,e), subtract the first expression from the other two,
and eliminate B,K by the determinant rule. The program solves the
two resulting convolution equations modulo 31. Their multipliers
have sum zero, so add the all-ones mask to each multiplier and the
known total size to each entry of the right side. Gaussian elimination
checks consistency and uniqueness. As all counts are smaller than
31, the least residues of any actual solution must have the specified
total. No cases survive. See dyall.log.

Thus a reciprocal pair a,b occurs, allowing the two edges a→b and
b→a to be compared. The B_2 positions agree. The m=M−J entries
of B_1 are therefore a progression as in the collapse argument.
Across *any* occurring step the shifted B_1 occupies m distinct
columns. In the fixed available multiset of size m+J+1 at most J
positions have multiplicity above one, since the reciprocal pair
already uses m+1 distinct positions. As m>J some such column has
a triple in B_0. Its transfer is valid for that step regardless of
the next step. The B_2 operators agree for the two compared edges
by F_a F_b=F_b F_a. The collapse argument with block B_1 applies.

## Three powers, p=5

Write the velocities at any five consecutive positions beginning with
a change as a+d(0,1,r,s,t), d nonzero. The test dy5a.cpp shows that
the initial four entries after normalization must be 0,1,0,1 or
0,1,1,1. Here are the equations and details of that check.

Scale by d, so in the following the common offset is again called a.
After removing B_0 the fixed multiset of size 43 is for each triple
(i,j,k) of consecutive normalized steps the expression
    X^i B + X^(i+j) K + X^(i+j+k+z) + X^(−42i−8j−k).
A global shift was applied to remove the constant term in the missing
index. With c the new shift of B_1, B is B_1 shifted by c,
K is B_2 shifted by c+a, and z=c+2a. Their sizes are 34 and 7,
and B_3 consists of the single cofactor 1.

Use the three consecutive triples. As for dyall.cpp subtract the
first equation, obtaining multipliers
    A=X−1, B'=X^(1+r)−X, C=X^r−1, D=X^(r+s)−X.
The right sides are R+X^z T and S+X^z W, with
    R=X^(−8−r)−X^(−42−8r−s),   T=X^(1+r)−X^(1+r+s),
    S=X^(−8−r)−X^(−42r−8s−t),  W=X^(1+r)−X^(r+s+t).
The code uses variable names d,e,f for r,s,t. For each r,s invert
the convolution by AD−B'C plus the all-ones mask modulo 61 if possible.
Use both determinant equations for the 53 choices each of t and z.
The right sides are zero-sum. Add size/53 modulo 61 to each solution
coefficient to restore the total. Nonnegative counts with these
totals are determined by their least residues. For each surviving pair
of masks, the occurrence of cofactor 1 in K gives k=c+a and hence
c=2k−z. Enumerate the weights of 2 and 3 using
K−k={0,w₂,w₃,2w₂,w₂+w₃,w₇,3w₂}, with multiplicities. This determines
w₇ from the unused occurrence. Require that B−c contain all cofactor
labels through 42 generated by these three primes. No nonsingular
case survives. The two singular r,s choices are exactly (0,1) and
(1,1). They are kept without needing the further necessary checks.
See dy5a.log.

If a change a→b is followed by a,b then the alternating steps continue
to the right by the same test at each change. Take a translated limit
to obtain full alternation. Compare its two starting parities. The odd
p-exponents translate together, since a+b is fixed, and the common
even-exponent block has the same group positions. The odd block
has size 35 and is therefore a progression of distinct entries.
At least 34−7 of the B_1 columns have only a triple from B_0 in
addition to their incoming member, since only seven B_2 entries occur.
Thus transfers exist across both steps. The even-exponent operators
agree by commutation. The higher odd operators have a common factor
F_a F_b after removing the initial F_a or F_b. Collapse applies.

Otherwise a change a→b is followed by b,b. Compare the two triples
(a,b,b) and (b,b,b). The entire positive-exponent block translates
together, with m=42. The available positions are all distinct, so
each step has a triple transfer. The common subsequent steps b,b
give common factors after removing the initial transfer, and collapse
again applies.

## Alternation for 3

Under alternating steps compare the two parities just as for 5.
The odd block has size 52, made up of 47 B_1 and five B_3 entries.
The even entries beyond B_0 total 18. Thus a triple transfer exists
on each step, and the collapse argument works also here.

## Reproduction

Compile dyall.cpp and dy5a.cpp separately with clang++ -O3 -std=c++17.
Run ./dyall and ./dy5a. Check that dyall.log has 2601 tests, no
singular survivors and no feasible K for each prime. Check dy5a.log
for the two singular pairs and EXT 0. These are necessary tests,
independent of any periodicity assumption on the original residual
coloring.
