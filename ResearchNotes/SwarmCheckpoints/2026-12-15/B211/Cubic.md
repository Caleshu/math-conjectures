# Cubic replacement over F53 with a missing symbol

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This is a further exclusion without an additive assumption on the
four-valued part of the rule.

**Lemma.** Let V be a finite-dimensional vector space over F53 and let
a family of subsets S of V have sizes 53 or 52. Suppose Q:V→F53 is a
polynomial function of total degree at most three such that every
translate of every S has distinct Q values. There is one linear form
injective on each S.

**Proof.** For every nonzero difference d of two elements within a set
of the family, Q(x+d) differs from Q(x) for all x. If the homogeneous
cubic part Q3 vanishes at all those d, each restriction t↦Q(x+td)
has degree at most two. A quadratic with nonzero quadratic term has
a zero of its first difference in the field. Thus the restrictions are
linear with nonzero slope, and the linear part of Q at zero separates
all the required pairs.

Otherwise take such a d with a=Q3(d)≠0. Write Q3(x)=C(x,x,x) for
a symmetric trilinear form C. Split off the d coordinate by writing
x=td+y for y in the kernel of C(d,d,·). The quadratic coefficient of
Q(td+y) in t is constant. Translate the base t to remove this coefficient.
The polynomial is now

    a t³ + t P2(y) + P(y).

The first difference in t is 3a(t+1/2)²+a/4+P2(y). It never vanishes.
If P2 of degree at most two were nonconstant, its restriction to some
line would be nonconstant, with at least 27 values. The quadratic in t
also has 27 values, so one set must intersect the negative of the other.
Consequently P2 is a constant c.

Write each member of a fixed S in these coordinates as (b_i,u_i).
For a 52-set translate the b_i so that they sum to zero, possible
because 52 is invertible. Translating this set does not change our
hypotheses or the conclusion for this set. Fix y arbitrarily. Then

    F_i(t)=a(t+b_i)³+c(t+b_i)+P(y+u_i)

are all distinct at every t. For a 52-set adjoin the missing value,
which is F_0(t)=−Σ_i F_i(t) since all field elements sum to zero.
Use b_0=0 for this extra element. This polynomial has cubic coefficient
a and quadratic coefficient 0. Thus all 53 polynomials, after subtracting
a t³+c t, have degree at most two with leading quadratic coefficients
3a b_i. Their values are again the whole field at every t. For k from
1 to 26 their k-th power sum vanishes pointwise, hence identically as its
degree is at most 52. Comparing coefficients of t^(2k) gives

    Σ_i b_i^k = 0   (1≤k≤26).

Newton's identities give ∏_i(X−b_i)=X^53+h(X) with deg h≤26. If h is
constant then all b_i agree. Otherwise its derivative, also the
derivative of the product, has degree at most 25 and is nonzero. There
are at least 53−25=28 distinct roots, counting the excess multiplicities
against the degree of the derivative. These are all roots of X+h(X),
so h=−X and the b_i are all distinct.

When the b_i agree the common t-dependent term is irrelevant to
separation. When they are all distinct, the power sum of the b_i² is
zero. In the 52-set case this shows that the extra polynomial also has
linear coefficient c. Thus in both cases, writing G(s)=a s³+c s,
the complete list has the form

    G(t+b)+D_b   (b in F53).

It takes every value once for every t. Consequently the two sets
{(s,G(s))} and {(−b,D_b)} tile the affine plane with unique sums.
By the planar Rédei theorem one set is a line. For a short proof,
every direction determined by one set is absent from the other: the
product of their character sums vanishes at every nontrivial character,
and a sum of 53 roots of order 53 vanishes only when each occurs once.
A character normal to a determined direction fails that latter condition.
Two noncollinear sets of size 53 each determine at least 28 directions
by Rédei–Megyesi, whereas there are only 54. See
https://arxiv.org/html/2611.11414v1#S1 for these classical facts.

The cubic graph is not a line, so D_b=αb+β. The polynomial
a b³+(c+α)b must permute the field, by taking t=0 and removing β.
Sum its eighteenth power over b. It has degree 54 and the coefficient
of b^52 is 18 a^17 (c+α), the only term that can have nonzero sum.
This sum must vanish, so α=−c. In particular, among the original
elements P(y+u_i)=−c b_i+β for every y, with β allowed to depend on y.

It now follows for every member S of the family that the polynomial

    (1+c)t + P(y)

still separates every translate. When the b_i agree the differences are
unchanged. When they differ the new differences are exactly the
differences between the b_i. The radical of the symmetric cubic tensor
has grown in dimension. Indeed its previous radical was contained in
the chosen complement of d, where the tensor was merely restricted, and
d is now in the radical. Undoing translations and repeating terminates
with the first case of the proof.

**Application to B211.** Suppose a proposed rule is
(Q(x mod 53),r(x)) with Q of degree at most three and r an arbitrary
four-valued function periodic modulo some integer coprime to 53.
For any fixed residue base of the latter rule, partition T by its
translated r values. The Chinese remainder theorem permits all mod-53
base points with this same partition. Therefore each of the four
sets has size at most 53 and precisely one has size 52. Apply the lemma
to all such partitions simultaneously. The rule with Q replaced by a
single linear form is still proper, which contradicts SpectralComplete.md.

The same argument applies if, for each occurring partition, the mod-53
base points realizing it cover the whole space. In particular, the
ordinary coprime-period hypothesis on r is sufficient. An arbitrary
correlated pair of components need not have this property.
