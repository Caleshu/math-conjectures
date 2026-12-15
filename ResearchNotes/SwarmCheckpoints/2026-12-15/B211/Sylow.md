# Cyclic Sylow factor, with arbitrary complementary factor

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Let p be prime, 1≤m<p, and G=D × C_(p^k) with k≥1 and
p coprime to |D|. If A and U tile G with unique sums and |A|=mp,
there is a level b∈{1,...,k} with the following property. Project
A onto the cyclic coordinate modulo p^b. For each lower remainder
r modulo p^(b−1), the p digits over r have identical multiplicities
m_r, with Σ m_r=m. At each r choose an arbitrary permutation of the
p digits. Combining the equal-numbered digits after these permutations
gives p multisets A_j of size m in D. They are sets and have a common
tiling complement in D.

Throughout, slice indicators in D and their convolutions are counted
with multiplicity when appropriate. Write A_D for the sum of all slices
and U_y for the indicator at cyclic location y.

**1. Choice of level.** On the cyclic axis a mask vanishing at a
primitive p^a-th root vanishes at all of them. Such a zero forces the
factor Φ_(p^a) and hence one factor p in the cardinality by evaluation
at 1. Tiling requires at least one of A and U to vanish at each of the
k levels. As |A| and |U| have p-adic valuations 1 and k−1, respectively,
A vanishes at exactly one level b. The coefficient equality in the
statement follows from

    Φ_(p^b)(X)=Σ_(0≤j<p) X^(j p^(b−1)).

Indeed a polynomial of degree less than p^b divisible by this factor
has quotient of degree less than p^(b−1). This argument also applies
over the field of roots of unity of order |D|, since the minimal
polynomial of the primitive p^b-th root is unchanged by coprimality.

**2. Other frequencies.** Write η for a character of D and χ for
one of the cyclic factor of exact order p^a, with a>0. If the
transform of U is nonzero at (η,χ), that of A vanishes there. Thus
the η-sums on A, sorted by residues modulo p^a, are identical across
all p digits over each lower remainder at this level.

* For a<b, the entire list of cyclic residues modulo p^a meets at
  most m<p positions, by the structure at b. Thus over each remainder
  at least one digit is empty. All the η-sums are zero, in particular
  the transform of A_D at η is zero.
* For a>b, each lower remainder at level a contains at most m<p labels
  since it specifies the whole residue at level b. Again a digit is
  empty and all the η-sums are zero. This time every A_j has zero
  η-sum as well.
* For a=b, all A_j have identical η-sums for any permutations as
  in the statement.

**3. An integral average.** Define on D × C_(p^k)

    L(d,y)=(A_D * U_y)(d) / p,

using convolution in D. These values are nonnegative integers.
In the group ring modulo p, from AU=J (all coefficients one) one
has A^(p^k) U=0 since |A| is divisible by p. By Frobenius the first
factor is supported at cyclic coordinate zero and is A_D^(p^k)
there. Hence A_D^(p^k) U_y=0 in the group ring of D modulo p.
Multiplying by U_y^(p^k−1) gives (A_D U_y)^(p^k)=0. Multiplication
of positions by p^k permutes D, so another use of Frobenius gives
A_D U_y=0 modulo p, as required.

The Fourier support of L has only cyclic frequencies at level b and
the constant term. Indeed levels a≠b are killed by part 2, and on the
trivial cyclic character the tiling identity gives A_D * Σ_y U_y
equal to p^k at every point of D. The average of L over y is 1/p.
Thus L(d,y) depends on y only modulo p^b, and for every lower
remainder r its values on y=r+i p^(b−1), 0≤i<p, sum to one.
Exactly one of these p integers is one and the others vanish.

**4. A common tiling complement.** For any j,j' the difference

    ((A_j−A_j') * U_y)(d)

depends on y only modulo p^(b−1), by the last two cases of part 2.
For fixed d,r choose one of the p y values above r at which L=0.
Since Σ_j A_j=A_D, nonnegativity makes every A_j * U_y vanish there.
The displayed difference is therefore zero everywhere. Each
A_j * U_y equals L. Summing over the p lifts of any fixed lower
remainder now gives

    A_j * (Σ_(0≤i<p) U_(r+i p^(b−1))) = 1

on D for every j. All multiplicities must be zero or one and this
proves the theorem.

**Application.** No finite abelian quotient with cyclic Sylow
53-subgroup admits a 211-label additive injection completable by one
point to a translational tile. Apply the theorem for p=53, m=4.
The lower remainders on T take at most four values. The integer lifting
argument in CyclicCompletion.md changes the high digit into an additive
coordinate Y' modulo 53 by shifting the digits over each lower remainder.
Any remainder used only by the added point can use an arbitrary shift.
The theorem gives a common tiling complement in D for the resulting
four-sets. Its four translates by the members of any one four-set
give a partition of D that separates every translate of every four-set.
Together with Y' it contradicts SpectralComplete.md.

This includes every cyclic quotient and every abelian quotient with
only one factor of 53. Matrix.md is a different proof for k=1.
The proof here does not require a Coven–Meyerowitz theorem. It still
requires a fixed extra point making an exact tiling, and leaves
noncyclic Sylow 53-subgroups open.
