# Affine slices and effective dimension for the four-group split

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the additive index-four hypothesis, notation and proof dependencies
of Cylinders.md. Here p=53, R is spanned by internal differences of
the three full rows, and V=R/pR. On any R-coset a fixed residual symbol
gives a set D in V of density 1/p, tiling with all three rows up to
reflection. Translate each row by a member to obtain S_i containing
zero. Every nonzero difference within any S_i is an undetermined
direction of D, meaning that every affine line of that direction
meets D once. This follows, as in Interpolation.md, from prime-size
character cancellation. The three rows have a common such direction d.

Pass to the quotient W of V by the full subgroup of periods of D,
retaining the names D,d,S_i for the images. All rows remain injective,
span W together, and tile with D. The set D has no nonzero period in W.
Its effective dimension means dim W. In dimension one it is a single
point and the original symbol in V is a hyperplane.

**Consequences.** If the effective dimension exceeds one, then

1. Every two-dimensional subspace of W contains at most 26 undetermined
   directions of D.
2. Each full row in W either lies on the common line or spans a space
   of dimension at least four.
3. The effective dimension itself is at least four. In particular
   the codimension bound two in the necessary condition of Cylinders.md
   can be replaced by three.

The result uses the three-dimensional factorization theorem of Deng,
Li and Zhang, https://arxiv.org/html/2611.11414v1#S7, in addition to
the classical planar direction bound. It does not require the conjecture
in higher dimension.

## Propagation of affine restrictions

Let U be any subspace of dimension at least two containing an
undetermined direction d0 of D. Take coordinates W=X × Fp with d0
vertical and write D as the graph of g on X. Then U=Y × Fp for a
nonzero subspace Y in X. Suppose every parallel slice of D on U is
an affine hyperplane of the slice. Thus for each fixed representative
z modulo Y we have

    g(z+y)=L_z(y)+c_z   for y in Y

with L_z linear. Any difference (u,v) within a full row gives

    g(z+y+u)−g(z+y)≠v   for all y.

If L_(z+u) differs from L_z, the left side is surjective on Fp,
a contradiction. Since all row differences span W, these projections
connect all representatives. Thus L_z is a single L independent of
the slice. Every (y,L(y)) is a period of D, which is impossible in W.

For assertion 1, if 27 undetermined directions lie in a plane, every
parallel slice consists of p points. A nonlinear slice determines
at least (p+3)/2=28 directions by Rédei–Megyesi. Since there are
only 54 directions in a plane, all slices are lines. This contradicts
the preceding propagation.

For assertion 2, let U be the span of one full row of dimension
two or three. Each U-slice gives a factorization of U by that row
and the slice up to negation, since all row translations stay in U.
In dimension two, if neither factor is a line they together determine
at least 56 directions counted separately. Their direction sets are
disjoint by the prime-size tiling property, which is impossible.
In dimension three use Theorem 1.2 of the cited paper, translating
the factors to contain zero. Since the row spans U, the other factor
must lie in a plane, and its size p² makes it the whole plane. Thus
in both cases all slices are affine, again impossible.

If dim W is two or three, every full row must now lie on a line.
They share direction d, so cannot span W. This proves assertion 3.
To apply it in Cylinders.md, dependence on at most three linear
coordinates gives effective dimension at most three, hence a single
hyperplane in every R-coset under that hypothesis. The final common
normal and offset argument of that note is unchanged.

## Dual statement

Choose any undetermined direction as vertical. Normalize the
nontrivial Fourier support of D by rescaling each character to have
vertical coefficient one. Write Γ for the resulting slopes, so
the normalized functionals have the form z−h·x. This scaling keeps
the character in the support by Galois conjugation. No nonconstant
support character has vertical coefficient zero. For every nonzero
u in X, the projection {h·u : h in Γ} has at least 28 elements.
Indeed a missing value v means that (u,v) is undetermined, by Fourier
inversion summed along that line. Include the vertical direction
and use assertion 1 in their plane.

In the other direction, each affine line of slopes contains at most
26 points of Γ. If it contains any, write the functionals along it
as l+t m with l in the normalized support. The two functionals l,m
are independent. Project all S_i by (l,m). Each has p distinct
points since l is injective on the row. If each projected row is
collinear then, as they contain zero and share a direction with
nonzero l, their union cannot span the plane. Thus some row
determines at least 28 directions there. Every t giving an injective
l+t m must avoid all those directions in its kernel, leaving at
most 26 possibilities. This proves the bound.
