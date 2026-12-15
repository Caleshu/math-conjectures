# Small character sums of a 212-phase missing-color rule

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use Hole53.md and HoleTwo.md. Write the group G of phases as
C53 × K, with K of order four. The full histogram A and the
conditional probabilities u satisfy

    A * u = J − δ_0,        Σ u=1,

where sums for individual ordinary colors are normalized as in
HoleTwo.md. On projecting to C53 we have a=c J+d N and M/d
respectively. Put n=Σ N, so dn=53(4−c)−1. For a nontrivial
character η of K write

    W_j=Σ_v A(j,v)η(v),    q_j=Σ_v u(j,v)η(v),     w_0=Σ_j W_j.

These are Gaussian integer or Gaussian rational numbers. In
particular |q_j|≤M_j/d. Use W(X),q(X) for the polynomials with
those coefficients in the group ring of C53. Then

    W * q = −δ_0.                                            (1)

By the reflection in HoleReverse.md, w_0 is a Gaussian unit times
an odd integer. Indeed translate A by a center to make its histogram
invariant under negation. The sum then becomes real, and a sum
of an odd number of fourth roots of unity cannot have both real
and imaginary parts even. Undoing the translation changes the sum
by a unit.

## Nonvanishing modulo 53

In either of the following cases w_0 is a unit modulo 53.

* c=2 and any d in Hole53.md.
* c=3 and d=4 or 52.

To prove this use the translation limit in Hole53.md to ensure that
only offsets in the support of M occur in the projected group.
For a fixed x count the 211 ordinary colors C(x+53 t)−h(x) as
t varies over the labels. Let V_j be the number with first coordinate
j, and V_j(η) the sum of η on the second coordinates of those entries.
Here h is the full quotient map. The first coordinates of the
label phases disappear after multiplication by 53, so any j with
M_j=0 has V_j=0. Such a j exists as d<53.

Using Frobenius modulo 53, we have the congruences of vectors

    V ≡ 4 J − a^(*52) ≡ n M,          V(η) ≡ −W^(*52).          (2)

The powers here are convolution powers. Indeed for the indicator f_z
of an ordinary color z,

    P^53 f_z = P^52 (1 − 1_(h=z)),

which counts the colors at the dilated labels modulo 53. The first
term is 211^52≡1 and the last contributes the corresponding
coefficient of A^(*52). After projection the first term is 4 or 0
respectively. To verify the second expression for V, note that
a^(*53)=−δ_0 modulo 53. Thus −a^(*52) is the inverse of a. Since
a*(M/d)=4J−δ_0, this inverse is −4J−M/d modulo 53. Use n≡−1/d.

In the cases under consideration, n is odd, n M_j<53 for every j
and there are more than c entries of M equal to one. For c=3 this
is immediate. For c=2 we have d,n odd, between 3 and 35, and N,M
have entries at most two. If n=35, M cannot have a double entry.
Indeed N would have to be a set of 35 points and the translate
corresponding to that double entry would already have multiplicity
two everywhere on the translate. A second translate of size 35
cannot avoid it. Otherwise n≤21 gives the bound directly. Finally
a single odd entry in M would give N modulo two equal to a point
by N*M=2J−δ_0. If M has only that one odd entry then it also has
a double entry by its size. This forces N to be a set of n>1 points,
a contradiction.

Thus V_j=n M_j+53 r_j with nonnegative integers r_j summing to c.
Some j with M_j=1 has V_j=n, odd and less than 53. If w_0 is
not a unit modulo 53 it is zero modulo 53 by its description
above. Then W(X) is divisible by X−1 modulo 53. As

    (X−1)^52=1+X+...+X^52,    (X−1)^53=0

in this group ring, W^(*52) is constant modulo 53. The empty
column makes the constant zero. But at the column with V_j=n we
cannot have V_j(η) congruent to zero, since an odd number less
than 53 of Gaussian units cannot sum to zero modulo 53. This
proves nonvanishing.

## Divisibility in the unramified case

Whenever w_0 is a unit modulo 53, let w be a Gaussian gcd of all
differences W_i−W_j. These are not all zero by (1). Then

    w q_j is a Gaussian integer for every j,
    w_0 divides w, and w_0 divides every W_j.                   (3)

Let ζ be a primitive 53rd root. Each W(ζ^k)/W(ζ), k≠0 modulo 53,
lies in Z[i,ζ]. Indeed the dilation argument of Hole53.md applies
on G to the difference of an ordinary indicator and its rational
phase projection. Choose a dilation congruent to k modulo 53 and
one modulo four. Hence W(ζ^k) q(ζ) is in that ring, giving the
asserted divisibility by (1). Fourier inversion without division
now gives that W(ζ) divides 53w in Z[i,ζ]. The ring modulo 53 is
(Z[i]/53)[X]/(X−1)^52 by cyclotomic coprimality. As w_0 is a unit
there, W(ζ) divides w itself. Conversely w divides W(ζ), so that
w q(ζ)=−w/W(ζ) belongs to Z[i,ζ]. By the power basis all differences
w(q_i−q_j) are Gaussian integers. A zero column M_j gives q_j=0,
so all w q_i are Gaussian integers. Summing (1) gives w_0 | w.
Thus w_0 divides 53 W_j for every j by reducing the total sum
modulo w_0. Coprimality proves (3).

In particular, if any W_j is nonzero in a column with a_j=2,
then |w_0|=1. This follows from the odd integer description and
|W_j|≤2. In that case η on the offsets in the support of u is
constant, say ε, since |Σ q_j|=1. Then q=ε M/d, and (1) gives

    ε W = a−4 J.                                              (4)

Indeed M/d has invertible convolution by (2) of Hole53.md and
(a−4J)*(M/d)=−δ_0.
