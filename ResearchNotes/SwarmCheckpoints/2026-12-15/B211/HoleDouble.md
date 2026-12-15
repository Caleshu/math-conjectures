# Minimum two forces one complete row and duplicate blocks

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Take the full missing-color quotient of order 212 as in HoleSign.md
and assume c=2, so dn=105 with d,n odd at least three. We obtain
the following necessary pattern for the actual additive quotient h
on the labels, and constraints on the ordinary colors in a translation
limit. The next notes exclude the pattern.

* Of the four K-values, two form a coset of a subgroup K_0 of order
  two. Write S for the labels in that pair of K-values. Their h values
  are the 106 distinct points of C53 times that pair.
* The remaining labels E are in the other two K-values, with exactly
  n distinct h values, each repeated d times. Write B for any one
  such d-element block of labels.
* There is a set D of d possible offsets for C(x)−h(x), all in the
  same coset of K_0 in the K coordinate. The multiset of their first
  coordinates is M. Every translate of every B uses all d offsets.
  On every translate of S, adding each offset to that label's h value
  permutes a whole coset of C53 × K_0 onto a whole coset.

## A distinguished sign

Call a nontrivial character η of K fixed if it is constant on the
offsets with positive conditional probability u. By HoleSign.md
it is fixed if any W_j at a low column (a_j=2) is nonzero. For a
fixed character with constant value ε we always have (4) there.
At a low column, both of its labels must therefore have η value
−ε^(−1). Two fixed characters cannot have a nontrivial product,
since this would force the positive value for their product at a
low column, contradicting (4) for that product. In particular no
character of order four is fixed. Some nontrivial character is
fixed as a two-entry multiset on K cannot have all nonconstant
Fourier coefficients zero. Thus exactly one sign θ is fixed.

Translate the K coordinates of the histogram A and of u oppositely
so the sign on u is one. This does not change the convolution.
Write K_0=ker θ. At every j, by (4) the two positions outside K_0
have total multiplicity two in A, leaving d N_j within K_0.
They have multiplicity one each. In fact for η nontrivial on K_0
the functions q of η and ηθ agree. Equation (1) of HoleSign.md
makes q invertible, so the W vectors also agree. This forces the
two positions outside K_0 to have equal multiplicities, since
their η values are opposite. This proves the assertion on S
after undoing the translation.

## Dividing the remaining counts by d

Use a character η nontrivial on K_0 and write W,q as in HoleSign.md
after the translation. Both vectors are real since the two exterior
contributions cancel and the interior uses only signs. W_j is
zero in every low column. Consequently its difference gcd w is the
positive ordinary gcd of all W_j. By (3) in that note

    p=W/w,     r=w q

are integer vectors with p*r=−δ_0. In particular no divisibility is
lost by translating by a K value, since character values are units.
We have |W_j|≤d N_j, W_j≡d N_j modulo two, and |q_j|≤M_j/d.

There is a unique pair j,−j with N_j M_(−j)>0, and both entries
there are one, by N*M=2J−δ_0. Then W_j is odd and nonzero, giving
w≤d. In the convolution p*r at zero only this pair can contribute.
Thus |r_(−j)|≥1, forcing w≥d. We obtain w=d and

    |p|≤N,     p≡N mod 2,     |r|≤M,     r≡M mod 2.

The last congruence follows by reducing p*r=−δ_0 and N*M=2J−δ_0
modulo two, since N has inverse M modulo two.

In each column the two K_0 multiplicities of A are therefore d
times the integers (N_j±p_j)/2. The probabilities of the offsets
in K_0 are the integers (M_j±r_j)/2 divided by d. On the subgroup
C53 × K_0 the convolution A*u is exactly J−δ_0 there, using these
interior entries alone. Thus the two integer vectors obtained by
dividing A by d and multiplying u by d have unique sums outside
zero, missing zero. All their entries are zero or one. This proves
the stated description of E and the offset set D. Undo the two
opposite translations.

Finally take a translation limit in which every ordinary color uses
one of the d allowed offsets, by the conditional-frequency argument
of HoleTwo.md. The d labels in a given B have distinct colors at
every translate, so use every offset. The labels in S must have
distinct corrected values as well, and they fill the indicated coset
by size. No periodicity of these offset choices is assumed.
