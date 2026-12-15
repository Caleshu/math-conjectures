# Minimum count three fixes all coordinates of order four

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue HoleSign.md in the c=3 case, so d=2,4,13,26 or 52 and
dn=52. The case d=2 is separately excluded in HoleTwo.md. In
this note assume d≥4. Then the K coordinate of the offset in
the support of u is constant. In particular a translation limit
of the ordinary coloring has its K coordinate equal to the
additive projection of h up to a constant.

We give an additional argument that all the totals w_0 of
HoleSign.md are units modulo 53, including d=13,26. Then
we use the divisibility in that note. Here N and M are sets
of sizes n and d by Hole53.md. A column is low if it has three
labels, high if it has d+3. There are n high columns.

## The totals modulo 53

Fix any nontrivial character η of K. Recall from HoleSign.md that
W*q=−δ_0, w_0=Σ W_j is a fourth root times an odd integer, and
w is a Gaussian gcd of the differences W_j−W_i. The dilation and
inversion argument there gives W(ζ) dividing 53w in Z[i,ζ],
without needing any condition on w_0 to this point. Thus

    D=53w q

has Gaussian integer entries. Indeed D(ζ)=−53w/W(ζ) belongs to
that ring, so the differences of the coefficients are Gaussian
integers, and q vanishes outside M.

Suppose w_0 is not a unit modulo 53. Then it is a unit times
53 or 159 in the usual Gaussian integers, by its form and the
bound |w_0|≤211. Reduce modulo either Gaussian prime dividing 53.
If W is nonconstant modulo that prime, then w is nonzero there.
But Σ D=−53w/w_0 would then also be nonzero modulo that prime,
since 3 is a unit. Consequently D(X) would be invertible in
F53[X]/(X−1)^53. The equation W*D=−53w δ_0 would force W to be
identically zero in the same ring, a contradiction.

Thus all the W_j are congruent to each other modulo 53 in Z[i],
using both primes. Each low value has sum of absolute real and
imaginary parts at most three, and each high one at most d+3.
For d≤26 this forces equality of every value to a low value.
For d=52, every row has odd size, so a difference from a low
value has even sum of absolute components. Such a nonzero
multiple of 53 would require at least 106, whereas the bound
is 58. Again W would be constant, contradicting W*q=−δ_0.
This proves the assertion for all d.

## Fixed characters

By (3) of HoleSign.md, w_0 divides every W_j, and w q_j is
Gaussian integral. Each low W_j is a sum of three fourth roots,
nonzero. Thus |w_0| is one or three. If one, then |Σ q_j|=1
and η is constant on the offsets of positive u, called fixed.
For any fixed character, ε W=a−4J by the inverse argument after
(4) of HoleSign.md, where ε is the constant. In particular its
low W_j have absolute value one.

Suppose a character is not fixed. Then |w_0|=3, so each low
W_j is three times a fourth root. All three labels of a low
column have identical η values. Also |w|≥d since some w q_j is
nonzero and |q_j|≤1/d. For d≥13 the low W_j must all agree since
any two differ by at most six. The triangle inequality now gives

    |w_0| ≥ 3(53−n) − n(d+3) = 107−6n > 3,

as n≤4. Hence all characters are fixed for d≥13.

For d=4, either all characters are fixed or all three nontrivial
ones are not fixed. For the cyclic K a fixed order-four character
fixes everything. If it is not fixed, all three labels in every
low column have the same K position, contradicting a fixed sign.
For the Klein group two fixed signs fix the third, and two
nonfixed signs would make every low column constant in K and
again contradict a fixed sign.

In the wholly nonfixed case all W_j are divisible by three.
The high W_j are also three times a fourth root, since they
are sums of seven such roots and the sum of absolute components
must be odd. Thus w divides 6 in Z[i], by taking two distinct
W_j. In particular 6q_j is Gaussian integral for each nontrivial
character. Choose any j∈M. The four numbers u(j,v) sum to 1/4,
and at least one is zero. Indeed the column of A at −j has
three labels, and opposite offset values are forbidden by the
zero coefficient in A*u=J−δ_0. Fourier inversion at such a zero
would express −1/4 as a sum of three Gaussian integers divided
by six, impossible.

All characters are therefore fixed. They separate points of K,
so the K coordinate is constant on the offset support as claimed.
