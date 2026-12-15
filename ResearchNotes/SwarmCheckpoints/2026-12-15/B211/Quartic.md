# Quartic replacement over F53, including a deficient row

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Given any family of subsets S of a finite-dimensional vector
space V over F53, each of size 52 or 53, suppose a polynomial Q of
total degree at most four separates the points of every translate of
every S. A single linear form separates all the sets S.

For the coloring problem, if the palette has a coordinate over F53 of
the form Q(x mod 53) and a four-valued coordinate periodic by an integer
coprime to 53, no proper 212-coloring is possible with deg Q ≤ 4.
As in Cubic.md, fix each base phase of the four-valued coordinate
separately. Its partition of the 211 labels has three 53-sets and one
52-set. All mod-53 bases remain available, by the Chinese remainder
theorem. Apply the theorem to all these partitions simultaneously, then
use SpectralComplete.md. This conclusion does not address arbitrary
dependencies between the two coordinates.

## Zero-free cubics

Let f on V be a polynomial of degree three, nonzero at every point.
Write H for its homogeneous cubic part. Its zeros form a linear space
K. The polynomial f factors through V/K, of dimension at most two.
For any d with H(d) nonzero, the quadratic form D_d H, using the
ordinary directional derivative, has radical exactly K.

To see this, first take a two-dimensional affine plane restriction of
degree three. The projective cubic obtained by homogenizing has no
linear factor over F53. The line at infinity cannot be a factor by
the degree assumption. An absolutely irreducible cubic has too many
rational points. If smooth, use the Hasse–Weil bound
54−2√53 for a smooth genus-one curve, and remove at most three
points at infinity. If singular, its singular point is unique by
intersection with the line through any two singular points, hence
rational. A line through that point outside its at most two tangent
directions yields a second rational point. There are more than enough
such lines to avoid infinity. Therefore the cubic factors into three
conjugate lines over F_(53³). If a rational direction is a zero
of its leading homogeneous part, all three linear parts vanish on the
direction. Hence the polynomial on the plane is invariant along it.

In general, for each nonzero v with H(v)=0, choose u with H(u)≠0.
Apply the plane result on every translate of span(v,u). This gives
invariance of f under v and therefore under the span of all such v.
The homogeneous part H is invariant under the same directions since
the degree is less than 53. This proves the assertion about K.
If V/K had dimension at least three, homogenize the descended f
in one extra variable. By Chevalley–Warning there is a nonzero
rational zero, and none at infinity since the descended H has no
nonzero zero. This contradicts the assumption on f.

In dimension one the derivative claim is immediate. In dimension two
use d as the first coordinate and make a shear to write

    H(t,u) = a t³ + b t u² + c u³.

Here b≠0 since every element of F53 has a cube root and the binary
form has no nonzero zero. Thus 3a t²+b u² is nondegenerate. This
proves the claim also on lifting back through V/K.

## No fourth-degree term on any internal direction

Let Q4 denote the homogeneous degree-four part. For a nonzero
difference e of elements of any one S, let

    f_e(x)=Q(x+e)−Q(x),       H_e=D_e Q4.

Each f_e has no zeros. If H_e is nonzero it is the cubic part of f_e
and the preceding result applies, with space K_e. Suppose that for
some S and d in its differences we have Q4(d)≠0. Thus H_d(d)≠0.
Write K=K_d. For any difference e of this same S outside K,

    D_d H_e = D_e H_d

has radical K. In particular H_e is nonzero and d does not belong to
K_e, for otherwise the left side would vanish. Applying the derivative
claim to H_e gives K_e=K. Thus f_e depends only on x modulo K.
The same dependence holds for a difference e inside K. Indeed, for
its two endpoints in S, take a third point whose image modulo K
differs from their common image. Such a point exists because of d.
Subtract two translated differences already known to depend only
on that quotient.

Let U be the span of S−S and translate S into U. The polynomial Q
restricted to U has all its finite differences along U dependent
only on U/(K∩U), by composing differences along generators.
For w in K∩U this implies Q(x+w)−Q(x) is constant on U, by
commuting that difference with every difference along U. Those
constants are additive in w. In coordinates U=F53^r ⊕ (K∩U) write

    Q(t,w)=q(t)+ℓ(w),             r=1 or 2,

where ℓ is linear. The polynomial q has degree four, since d projects
to a direction where its top part q4 is nonzero. If r=2 the two
partials of q4 are linearly independent as polynomials. Otherwise
q4 would be a power of one linear form up to scalar, contradicting
that H_d has no nonzero zero on the two-dimensional quotient.
Consequently the projective directions of the gradient of q4 over
the algebraic closure are infinite in number, since the ratio of
its two components is a nonconstant rational function. In dimension
one its single partial derivative is nonzero.

The labels in S now give pairs (b_i,c_i) so that

    q(t+b_i)+c_i

are distinct for every t. If |S|=52, translate the b_i to have sum
zero. Adjoin the missing function F_0(t)=−Σ_i(q(t+b_i)+c_i),
and write b_0=0. After subtracting q(t) from every entry, the
original entries have degree at most three and the extra one has
degree at most two. For k=2,3 the power sums of the resulting 53
values vanish identically, since they vanish pointwise and their
degrees are at most nine. The homogeneous term of degree 3k gives

    Σ_i (∇q4(t) · b_i)^k = 0.

The homogeneous polynomial Σ_i (X·b_i)^k must vanish identically
by the gradient observation, also immediate for r=1. Hence every
coordinate moment of the b_i of degree two or three vanishes, since
the multinomial coefficients are units in the field. The degree-one
moments already vanish. Expanding q(t+b_i) by powers of b_i shows

    F_0(t)=q(t)+c_0

for some constant c_0. Thus whether |S| was 52 or 53 we have a list
of 53 pairs (b_i,c_i) giving the whole field once at every t.

In the additive group F53^(r+1) the graph of q and the set of pairs
(−b_i,c_i) tile by unique sums. Every nonzero scalar dilation of the
latter set also tiles with the graph. In fact the two character sums
have product zero at every nontrivial frequency, and a zero of the
second sum is preserved by the cyclotomic automorphism raising
53rd roots to that scalar power. It follows that for the original
difference d we have Q(x+a d)≠Q(x) for every x∈U and a≠0.
For this last assertion use the two pairs giving d, and vary t
arbitrarily, with ℓ supplying the scalar shift in the second
coordinate.

The polynomial t↦Q(td) must then permute F53. It has degree four
and nonzero leading coefficient. Its thirteenth power has degree 52
and nonzero sum over the field, impossible for the thirteenth power
of a permutation. We conclude Q4(d)=0 for every internal difference
of every S in the family.

## Replacement

For a difference e with H_e nonzero, we now have H_e(e)=0.
Thus f_e is invariant along e by the zero-free cubic result.
The restriction of Q to each line parallel to e is affine with
nonzero slope, since its first difference is a nonzero constant.
For H_e=0 the quartic part is independent of that direction.
If also Q3(e)=0 for the homogeneous cubic part Q3 then the restriction
has degree at most two. A nonconstant linear first difference has
a zero, so once again the restriction is affine with nonzero slope.

If these cases cover all differences, the linear part of Q at zero
already works. Otherwise take d with H_d=0 and Q3(d)≠0. Use exactly
the cubic replacement of Cubic.md. Its proof applies without change.
Indeed the additional quartic part is independent of t in the
coordinates td+y. It merely adds a term to P(y) there. No degree
bound on that term is used. The replacement by (1+c)t+P(y) separates
all the same translates. It leaves Q4 unchanged and increases the
dimension of the radical of the cubic tensor by at least one.
To check the latter point, the translation made to depress the
cubic is along d only, so does not affect Q4 or its contribution
to lower parts. The old radical is contained in the complement
chosen in Cubic.md, and the new cubic comes from restriction to
that complement. Repeat until the linear part suffices. This proves
the theorem.
