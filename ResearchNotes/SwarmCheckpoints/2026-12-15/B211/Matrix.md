# Excluding fixed completions with exactly one factor of 53

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

The size restriction on the complement in Completion.md can be removed.
Here is a proof for any prime p and 1≤m<p.

**Lemma.** Suppose A and U tile G=D × C_p with unique sums,
|A|=mp and p not dividing |D|. For each j write A_j⊂D for the
slice at second coordinate j, and similarly U_i. Then |A_j|=m,
the U_i are pairwise disjoint in D, and their union is a common
tiling complement of all the A_j in D.

**Proof.** Since |U|=|D|/m is not divisible by p, U has no zero
Fourier coefficient on the nontrivial C_p axis. Hence |A_j|=m.
For a fixed character of D let a_j,u_i be the respective character
sums on A_j and U_i. They lie in the cyclotomic field of order |D|.
As in Completion.md the minimal polynomial of a primitive p-th
root over this field has degree p−1 and all its coefficients are one.
The tiling identity on that D character times a nontrivial C_p
character implies either all a_j are equal or all u_i are equal.

Use the same letters for sets and their indicators. By Fourier
inversion on D the matrix M_(ij)=A_j*U_i has zero mixed differences,
where * is convolution in D. At a fixed point x this is a zero-one
matrix, since a repeated representation would also collide in G.
Each cyclic antidiagonal sums to one by the tiling. A zero-one matrix
of zero mixed differences has identical rows or identical columns.
Indeed if two rows differ they differ by a nonzero constant and must
be the zero and one rows, forcing each row to be constant.
The antidiagonal counts therefore give exactly one full row or exactly
one full column. Write R_i and C_j for the disjoint subsets of D on
which it is row i or column j, and put R=Σ R_i, C=Σ C_j. Thus

    A_j*U_i=R_i+C_j,     R+C=J,

where J is the constant one. Commutativity gives

    (A_j−A_k)*R_i = A_k*C_j − A_j*C_k.

The right side is independent of i. Summing over i, the left side
becomes (A_j−A_k)*R with pointwise absolute value at most m, since R
is an indicator. It is also a multiple of p, hence zero. We obtain

    (A_j−A_k)*R=0,   (C_j−C_k)*R=(A_j−A_k)*U_i*R=0.

It follows that C*R=p C_j*R. Also |C| is a multiple of p because
|C_j| is constant by |A_j|=m and the first displayed equality.
Consequently C*C=C*(J−R) is zero modulo p. The abelian group ring
over F_p has no nonzero square-zero elements in this setting.
Directly, the p-th convolution power of C vanishes, but by Frobenius
it is C with the locations multiplied by p, a permutation of D.
Thus C is zero modulo p, and as an indicator C is identically zero.

Now A_j*Σ_i U_i=J for each j. Nonnegativity shows that the U_i
are disjoint and proves the lemma.

**Application.** In any finite abelian quotient of the exponent lattice
whose order is divisible by 53 only once, one cannot complete the 211
distinct projected labels by one extra point to a translational tile.
Indeed write the quotient as D × C53 and take m=4. The 53 four-sets of
first coordinates have a common tiling complement in D. The four
translates of that complement by any fixed four-set partition D and
give a residual coloring separating all 53 four-sets. Together with the
C53 projection this contradicts SpectralComplete.md. The argument does
not assume that a general color class leaves a translated copy of itself
as the set of holes.
