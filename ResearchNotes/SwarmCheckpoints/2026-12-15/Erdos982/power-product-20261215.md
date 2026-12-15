# Quantitative product selection using the linear span in one block

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research proof, 15 December 2026. This replaces the repeated degree squaring in effective-20261215.md, §2. It addresses the polynomial systems arising in a proposed proof about pinned distances. No claim of priority or external review.

## 1. Degree of the real Zariski closure

Let a real algebraic set in \(r\ge1\) real variables be given by equations of degrees at most \(D\ge1\). Its complex Zariski closure has sum of degrees of its irreducible components at most \(2(2D)^r\). Each component is conjugation-invariant with Zariski dense smooth real points.

Here are details to account for real loci which are singular in the original equations. Use finitely many equations, since the space of polynomials of bounded degree is finite-dimensional. Let \(F\) be their sum of squares, of degree at most \(\Delta=2D\). Omit the trivial cases of an empty or full real set. Denote by \(Z\) the complex Zariski closure of the real set. On the relatively open part of each irreducible component away from the others, the original real points are Zariski dense by the definition of \(Z\). They remain dense after excluding the singular locus, so every component is invariant under conjugation.

Fix a dimension \(0\le k<r\). Choose generic real linear coordinates. On each \(k\)-dimensional component projection to the first \(k\) coordinates is generically of full rank. At a dense set of smooth real points of that component off all others, the real fibre in the affine slice fixing these \(k\) coordinates is therefore locally isolated.

In these same generic coordinates the locus
\[
 F\ne0,\quad \nabla F\ne0,\qquad
 \partial_{k+1}F=\cdots=\partial_{r-1}F=0
\]
has dimension at most \(k+1\) over the complex numbers. Indeed over the noncritical points the choice of the \(r-k-1\) derivative directions in a variable basis is subject to that many independent linear conditions. The incidence has dimension at most the dimension of the space of bases plus \(k+1\). The generic fibre dimension bound applies, and the generic rank conditions for the components can be imposed at the same time. The closure of this locus has degree sum at most \((\Delta-1)^{r-1-k}\) by successive hypersurface cuts, discarding whole components outside the indicated open set. On each retained component \(F\) is not identically zero. Intersecting with \(F=0\) gives dimension at most \(k\) and degree sum at most \(\Delta(\Delta-1)^{r-1-k}\).

This last intersection contains every \(k\)-dimensional component of \(Z\). To see it at one of the real points selected above, take a small closed ball in its slice with this point the only zero of \(F\). On the boundary the minimum is positive. For positive \(t\) tending to zero, the level \(F=t\) in the ball is nonempty, and a maximizer of the last coordinate there lies in the interior. At it the displayed partial derivatives vanish, by the multiplier condition or by vanishing of the whole gradient in the slice. Choose \(t\) to avoid the finitely many critical values of \(F\), so the full gradient is nonzero. Finiteness follows also by constancy of \(F\) on each irreducible component of its critical locus in characteristic zero. These maximizers tend to the indicated real point. Density finishes the assertion. Each \(k\)-dimensional component must itself be an irreducible component of this intersection by dimension. Summing the bounds over \(k\) proves the degree estimate, since \(\sum_{j=0}^{r-1}\Delta(\Delta-1)^j\le 2\Delta^r\).

## 2. Dense bilinear evaluation

Suppose two finite lists of real tuples, of ambient dimensions \(r,s\), each have at most \(n\) entries. At least \(\alpha n^2\) pairs are marked, \(0<\alpha\le1\). On marked pairs a list of polynomial equations \(F_j(x,y)=0\) holds. One-variable-side restrictions on \(x\) or \(y\) may also be imposed on all incident tuples. Suppose all equations have degree at most \(D\) in each side separately. For all two-side equations suppose \(F_j(x,y)\), as polynomials of \(y\) at any fixed \(x\), lie in a common space of dimension at most \(U\). One-sided restrictions do not count in \(U\).

**Lemma.** There are irreducible complex varieties \(S,T\), defined over the reals with Zariski dense real smooth points, of degrees at most \(2(2D)^r,2(2D)^s\) respectively, such that all equations hold identically on \(S\times T\) and the product carries at least
\[
 \frac{(\alpha/4)^{U+2}}{4(2D)^{r+s}}\,n^2                         \tag{1}
\]
original marked pairs. The marked pairs may have further conditions which are not required to hold identically.

**Proof.** At least \(\alpha n/2\) left tuples have at least \(\alpha n/2\) right neighbours. Draw \(U\) independent right tuples uniformly with replacement. For a fixed such left tuple, with probability at least \((\alpha/2)^U\) the samples all lie among its neighbours. Conditionally the samples are then uniform independent neighbours. Map right tuples to feature vectors of length \(U\) by a fixed basis of the polynomial space, padding with zero if needed. Until the span of the sampled feature vectors includes at least half of that left tuple's neighbours by count, the next sample increases the dimension with probability at least \(1/2\). Thus with conditional probability at least \(2^{-U}\) it includes at least half the neighbours after the \(U\) samples.

Fix a choice working for at least \((\alpha/2)(\alpha/4)^U n\) left tuples. Keep those left tuples. On the right keep all incident tuples whose features are in the resulting common span. Every two-side equation holds on the full Cartesian product of the kept sets, by linearity of evaluation on the features. In addition, each retained left tuple still has at least \(\alpha n/4\) **marked** neighbours there. Thus this product carries at least \((\alpha/4)^{U+2}n^2\) marked pairs.

On the left take the real set cut out by its one-side conditions and the equations evaluated at each retained right tuple. On the right take the real set cut out by its own conditions and by evaluations at every member of that left real set. These real sets contain the retained lists, and their product satisfies all equations. They are given by equations of degrees at most \(D\) on each side, using finite bases if necessary. The product of their complex Zariski closures still satisfies the equations, by density separately in each variable. Apply §1 on each side and pigeonhole a pair of components by the number of original marked pairs it carries. This proves (1).

## 3. The two relevant ranks

For the repeated-target construction in free_targets.md, three noncollinear pins \(p_i(x)\) and their respective targets \(q_i(y)\), \(1\le i\le3\), determine the repeated target by two subtracted distance equations. Its denominator is a polynomial in \(x\) only, and the two numerators are linear combinations over functions of \(x\) of the six first coordinates of the \(q_i\) and their three squared norms. The constant function may be included. Substituting into the distance equations and clearing denominators gives degree at most 12 on either side. The space on the right has dimension at most
\[
 1+9+\binom{10}{2}+3m=55+3m
\]
using products of the nine functions up to degree two, and the two coordinates and squared norm of every individual \(q_i\). This bound is valid with repeated positions. There are at most \(2m\) real variables on each side.

For the construction with four directions in four-directions-20261215.md, the equations use the intersection of two bisectors \(|w-x_i|^2=|w-y_i|^2\). The denominator has degree at most two and the numerator degree at most three by the linear equations in \(w\). After multiplication by the denominator, each bisector identity has degree at most four. Thus \(r=s=8,\ U\le\binom{8+4}4=495\). The prescribed components of the individual targets are one-side conditions. Their degrees may enter \(D\) but do not enter \(U\).

These bounds only concern extracting an independent product. They make no assertion about whether a particular polygon supplies the needed initial density.
