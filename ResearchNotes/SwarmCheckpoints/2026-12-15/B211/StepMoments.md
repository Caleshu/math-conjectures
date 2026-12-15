# A uniform bound on the period of the remaining step sequence

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Assume a proper 212-coloring has a partition into 53 sets of four
colors, with the group index in F53 a sum of separate functions of
the prime exponents. Use Separable.md through FewSteps.md. Only the
prime 2 can be nonlinear. Its step sequence a_i=Y_(i+1)−Y_i then has
least period n satisfying

    8 ≤ n ≤ 4320.

If the periodic word is not a cyclic shift of its reversal, the
upper bound improves to 2160. There is also an explicit short
quadratic recurrence. The proof below uses the scalar group
occupancies alone after reduction to this prime. It does not
require a model for the four residual colors.

## Seven moment equations

Use the eight cofactor multisets B_j from StepWords.md. Their sizes
are 106,53,26,13,7,3,2,1 in order from j=0 to j=7. The entries of
B_j are the fixed weights of the odd numbers ≤211/2^j. Normalize a
window by y_j=Y_(i+j)−Y_i, in particular y_0=0. Use y_1,...,y_7 as
seven variables. Write

    C = Σ_j Σ_(b∈B_j) b,       L(X)=Σ_j |B_j| X^j   over F53.

In every forward window the list of b+y_j over all j and b in
B_j becomes four copies of the field on adding a single value
h=−C−Σ_j |B_j|y_j. In the reverse window the corresponding entries
are −b+y_(7−j) with extra value h'=C−Σ_j |B_j|y_(7−j).
Consequently the following seven polynomials vanish.

    Σ_j Σ_(b∈B_j) (b+y_j)^k + h^k,          2≤k≤6,
    Σ_j Σ_(b∈B_j) (−b+y_(7−j))^k + h'^k,    2≤k≤3.

Indeed the indicated powers sum to zero over the field. The
coefficients in the equations are the same for every window.

The highest homogeneous parts have no common nonzero zero over
an algebraic closure. For the first five equations they are the
corresponding weighted power sums of the seven values

    y_2, y_3, y_4, y_5, y_6, y_7, −Σ_j |B_j| y_j

with weights 26,13,7,3,2,1,1. The exponents 0 and 1 also have
vanishing sums, by the total weight 53 and the last value's
definition. Grouping coincident values and using the Vandermonde
matrix on the distinct ones shows every combined weight is zero
in F53. No nonempty proper subset of the weights sums to 53 or
to zero as integers. Thus all seven values coincide, say at u.

In the two reverse equations, the highest parts now give power
sums of u,y_1,0,4u−2y_1 with weights 49,2,1,1. The zeroth and
first moments are again zero identically. The same Vandermonde
argument forces u=y_1=0. This proves the claim.

By the affine Bézout bound, there are at most

    2·3·4·5·6·2·3 = 4320

solutions. To justify finiteness before applying the bound one
may homogenize the equations at the displayed degrees. There is
no common point at infinity by the calculation above, whereas
any positive-dimensional projective component would meet the
hyperplane at infinity. Ordinary projective Bézout now bounds
the number of distinct points even with multiplicities omitted.

By StepWords.md each six-letter word occurs only once in a least
period. Thus its n seven-letter windows are distinct and give n
different points here. The reversed seven-letter words satisfy the
same two lists of equations, since a reversal negates the y values
in reverse order up to translation and interchanges forward and
reverse lists up to sign. They contribute n further points unless
the cyclic words agree up to shift. Indeed if one seven-letter
window of the reversed sequence occurs in the original sequence,
the unique successor and predecessor of every six-letter state
from StepWords.md apply to both sequences and propagate equality.

## A symmetric quadratic recurrence

Write T for forward shift on sequences, and let

    M(X)=Σ_j (Σ_(b∈B_j) b) X^j,        B(X)=M(X)+C L(X).
    Q(X)=X^4+(5/2)X³+(17/4)X²+(5/2)X+1.

There are polynomial identities over F53

    L(X)=X²(X−1/2)Q(X),
    X^9 L(1/X)=X²(1−X/2)Q(X).

Define R(X) by

    (1−X)² R(X)=(1−X/2)B(X)+(X−1/2)X^9 B(1/X).

This is a polynomial of degree at most eight with X^8 R(1/X)=R(X).
In fact B(1)=C+C(−1)=0. The numerator is reciprocal with respect
to degree ten, so its derivative at 1 is also zero.

Then some constant c in F53 satisfies

    (T² Q(T) a)² = (8/3) R(T) a + c.                         (1)

The square on the left is pointwise. To check this use unnormalized
Y_i and set L'=X^9 L(1/X), B'=X^9 B(1/X). The two missing values,
taking the reverse list at i+9 instead of i+7, are the sequences

    h=−C−L(T)Y,          v=C−L'(T)Y.

They satisfy (1−T/2)h−(T−1/2)v=−C. The two second moments are

    L(T)(Y²)+(L(T)Y)² + 2 B(T)Y + D = 0,
    L'(T)(Y²)+(L'(T)Y)² − 2 B'(T)Y + D = 0,

where D=C²+Σ_j Σ_(b∈B_j) b². Apply 1−T/2 to the first and subtract
T−1/2 applied to the second. The Y² and D terms cancel. For
U=T² Q(T)Y the two remaining squared terms combine to

    (1−T/2)((T−1/2)U)² − (T−1/2)((1−T/2)U)²
        = (3/4)(1−T)((T−1)U)²,

by expansion. The linear term is 2(1−T)² R(T)Y=−2(1−T)R(T)a.
Thus the difference of the two nonconstant terms in (1) is
annihilated by 1−T, proving (1).

These restrictions do not exclude every period in the stated
range. They apply only to the separable group-index assumption.
