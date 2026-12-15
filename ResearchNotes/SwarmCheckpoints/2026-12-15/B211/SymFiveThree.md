# Symmetric real levels and the involution at order 1058

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G be abelian of order 1058. Let U and W consist of five
and three distinct group elements respectively. Give them
additional rational coordinates whose lists are symmetric and
not both constant. Suppose their sum with multiplicities in
R × G is symmetric under reflection. Suppose U generates G by
differences, and a set of 211 translates of U is disjoint.

**Claim.** At least one of U,W is centrally symmetric in G.

Scale and translate the rational coordinates so both lists
are centered at zero with integer entries. If U has constant
real coordinate, comparing extremes makes U symmetric in G.
If W has constant real coordinate, U has a real level with just
one element. Indeed either the extremes are simple or they are
doubled and the middle one is simple. Comparison with the
opposite level makes W symmetric in G.

So W has coordinates −z,0,z with z>0. Write w_−,w_0,w_+
for its group entries and K for the group-coordinate sum of
opposite terms in the symmetry of U+W. The element K has even
parity since the combined list has odd length and thus at least
one fixed term. Here G=C2 × G_o with |G_o|=529. Set

    c=K−w_−−w_+,       g=2w_0−w_−−w_+.

Write n_j for the multiplicity of U at level j and r_j for the
sum of its group entries there. Thus n_(−j)=n_j. Put
h_j=r_j+r_(−j)−n_j c. Summing group coordinates at opposite
levels of the product gives the Laurent polynomial identity

    (x^(−z)+1+x^z) h(x) + g n(x) = 0,                         (1)

where h,n have coefficients h_j,n_j. In fact each of the
three W terms contributes its translated h, and the only
surplus is g for each occurrence of w_0. Integer polynomials
act here on lists with group coefficients by convolution.

The odd-order component of g is zero. To see this expand the
reciprocal of the first factor at zero as

    x^z (1−x^z) Σ_(k≥0) x^(3kz).

Every partial sum of its coefficients, read in increasing
degree, is zero or one. Summing the coefficients of h up to
any level beyond its support gives −b g for some integer b
between zero and five. Evaluating (1) at one gives
(5−3b)g=0. This coefficient is nonzero of magnitude at most
ten, hence prime to 23. If g=0, W is symmetric, so assume g
has nonzero parity.

## Signed projected lists

Project the lifted elements onto the integer level and the
odd-order group. Translate W so its middle term is at zero.
Its projected entries are 0,±a with a of level z. The signs
(−1)^parity at the two ends are opposite. Translate U in the
odd group so that its projected sum with W is centered at
zero, possible since the odd group admits division by two.
The projected U multiset is itself symmetric. Indeed convolution
by 1+[a]+[−a] is injective on finite lists since the top-level
term translates the greatest occupied level bijectively.

Retain signs on the projected terms and call the resulting
signed list for U the polynomial P. Normalize the middle sign
of W to +1, so its signed list has form 1+e([a]−[−a]), e=±1.
The total signed product remains symmetric since K has even
parity. On each coset of ⟨a⟩ choose an origin and identify [a]
with the shift x. Writing P* for reflection of P, we have

    P(x)(1+e(x−x^−1)) = P*(x)(1−e(x−x^−1))

on this coset, with the reflected coefficients coming from the
opposite coset. The two binomial-difference factors are coprime
over Q, since their sum is two. Therefore each nonzero P list
on a coset has a factor 1−e(x−x^−1). It needs at least three
nonzero coefficients. Indeed a root of this factor is not a
root of unity, and every nonzero coefficient of P is ±1.
The last fact follows because at most two original elements
can have a common projection and in that case they cancel.

There can be just one nonzero coset since U has five elements
and P is nonzero. No cancellation can occur. By projected
symmetry a doubled position away from zero requires its opposite
also doubled, leaving at most one nonzero coefficient. A doubled
position at zero is impossible because the total size is odd,
zero is the only fixed position and no multiplicity exceeds two.
Thus all five projected positions are distinct. By symmetry
they include zero, so all belong to ⟨a⟩. Write their integer
indices along a as 0,±m,±n with 0<m<n.

## The last signs

Normalize the central coefficient to +1 by translating the parity
of U if needed. Write S=(P+P*)/2 and D=(P−P*)/2 in this single
coset. The identity is D=−e(x−x^−1)S. At each occupied position
one of S,D is zero and the other ±1. The degree n+1 equation
gives S_n=0, hence D_n=±1 and S_(n−1)≠0. Thus m=n−1 and D_m=0.
If m=1 this contradicts the degree-one equation since S_0=1
and S_2=0. If m>2 it also contradicts that equation since
D_1=S_2=0. Hence m=2 and n=3, and S_2=S_0=1.

The group elements at 0,±2 have the same parity while the two at
±3 have opposite parities. The odd component of a generates G_o
by the generation hypothesis. Use the lift t of this component
with odd parity, a generator of G, and choose its sign so that
U contains 0,±2t,3t after translation. Its differences forbid
each distance 1 through 5 along this generator. Thus 211 disjoint
translates require at least 6·211 positions, impossible. This
proves the claim.
