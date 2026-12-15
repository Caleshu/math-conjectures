# A moving centre lemma and a sparse-target estimate for arbitrary pins

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This note removes the restriction on the pin from the first estimate in power-stability-20261215.md. The smaller statement in that note remains sufficient there. The new version also treats the situation of the second incidence lemma of incidences-20261215.md without prescribing a curve for the pins. It is useful for the average problem. Mathematical review is still needed.

## 1. A map of pencils of concentric circles

Let \(\phi\) be a real analytic local diffeomorphism on a connected plane disk. Suppose for each pair of points \(a,b\) in a given family, the gradients in \(x\) of
\[
 |x-a|^2,\qquad|\phi(x)-b|^2
\]
are parallel everywhere on the disk. Suppose the complex Zariski closure of the set of first centres contains an irreducible nonlinear curve, or is the plane. Then \(\phi\) is the restriction of a similarity, and \(b=\phi(a)\) for all pairs, using its affine extension.

**Proof.** Write \(J=D\phi,\ B=J^{-T},\ M=J^TJ,\ u=a-x\). For \(u\ne0\) the hypothesis is
\[
 b=\phi(x)+\mu B u
\]
with \(\mu\) analytic in \(x\) locally. Differentiate in direction \(\xi\), multiply by \(J^T\) and take the determinant with \(u\). We obtain
\[
 \det(u,M\xi)=\mu\det(u,\xi-J^T(D_\xi B)u).
\]
Eliminate \(\mu\) using the two standard basis vectors as \(\xi\). At each fixed \(x\) the resulting polynomial in \(a\) has degree at most three. Its constant and linear parts at \(a=x\) vanish. With the first left hand expression times the second right hand determinant minus the reversed product, its quadratic part is precisely \(\det(u,Mu)\). The polynomial also vanishes at \(a=x\), hence on the closure of the first centres.

For a nonlinear irreducible curve in that closure and \(x\) outside the curve, this polynomial must be zero identically. Otherwise it is divisible by a defining polynomial of degree at least two and has the latter's nonzero value at \(x\) times a factor of degree at most one vanishing to order at least two, an impossibility. For a full-plane closure the conclusion is immediate. Consequently \(M\) is scalar throughout the disk by continuity. This uses the availability of an **open** disk of \(x\)'s.

Reflect the range if necessary. The map is holomorphic in the complex coordinate, by the Cauchy–Riemann equations for its orientation-preserving similarity derivative. For each pair the quotient
\[
 \frac{b-\phi(x)}{\phi'(x)(a-x)}
\]
is holomorphic away from \(a\) and real-valued, since \(B\) and \(J\) are proportional. It is a nonzero constant \(c_a\). Differentiation gives
\((a-x)\phi''(x)/\phi'(x)=1-1/c_a\). Applying this at two distinct centres gives \(\phi''=0\), first off the two centres and then throughout the disk. Thus \(\phi\) is a similarity and substitution gives \(c_a=1,\ b=\phi(a)\) for every pair.

## 2. The rank in the free tuple

Let \(S,T\) be irreducible complex varieties defined over the reals, with dense smooth real points. Work with real rational maps \(p_i(s),q_i(t),W(s,t)\) to the plane, \(1\le i\le m\), with \(m\ge3\). Assume that each \(p_i\) has image in no line, each \(q_i\) is dominant, the first three pins \(p_i(s)\) are generically noncollinear and
\[
 |W-p_i|^2=|q_i-p_i|^2.                                        \tag{1}
\]
Then \(D_t W\) has rank two generically.

Indeed suppose its rank is at most one. Work in small open real smooth patches with all \(D_t q_i\) of rank two. By differentiation,
\[
 (D_t W)^T(W-p_i)=(D_t q_i)^T(q_i-p_i).
\]
At a fixed \(t\) the right sides for the various \(i\) are collinear covectors for each \(s\). As \(s\) varies, each sweeps a spanning set of the two-plane \({\rm im}(D_t q_i)^T\) since the corresponding pin is in no line. Restricting to nonzero covectors leaves this unchanged, since it just omits proper algebraic subsets. Thus these two-planes are all identical. This reasoning works on open patches because a nonempty relatively open real smooth patch is Zariski dense in the given irreducible variety.

Use \(x=q_1(t)\) as the first two coordinates of \(T\) locally. Each \(q_i(t)\) is independent of the remaining local coordinates by equality of the derivative kernels. It thus has the form \(\phi_i(x)\) for a local diffeomorphism. The same collinearity says exactly that §1 applies to \(\phi_i\) and centres \(p_1(s),p_i(s)\). Consequently
\[
 |W-p_i(s)|^2=\lambda_i^2 |x-p_1(s)|^2
\]
for positive constants \(\lambda_i\), with \(\lambda_1=1\). Fix \(s\) with the three pins noncollinear. Subtracting the first equation from the next two yields \(W=W_0+d\,|x-p_1(s)|^2\) with real vectors \(W_0,d\). The first equation gives a polynomial identity in \(|x-p_1(s)|^2\) on an interval. Its quadratic coefficient is \(|d|^2\), forcing \(d=0\). The remaining linear term cannot vanish. This contradiction proves the claim.

## 3. Five pins moving on curves

In the setting of §2, suppose five of the \(p_i\)'s have nondominant image, with any three generically noncollinear. Assume also that \(W,p_i,p_j\) are generically noncollinear for the five indices and \(i\ne j\). Then \(D_sW\) has rank at most one generically.

Otherwise take generic \(s,t,t'\) and write \(W'=W(s,t')\), \(A=D_sW(s,t)\), \(A'=D_sW(s,t')\). Differentiation of (1) in \(s\) gives
\[
 A^T(W-p_i)=(D_sp_i)^T(W-q_i).
\]
This nonzero covector therefore spans a line independent of \(t\), since \(D_s p_i\) has rank one. Two such lines are independent, so \((A')^T=A^T M_0\) for an invertible matrix \(M_0\). Hence the polynomial
\[
 \det(W-P,M_0(W'-P))
\]
vanishes at the five pins. It is a nonzero polynomial of degree at most two. Vanishing of the quadratic part would force \(M_0\) scalar and then the linear part is nonzero since \(W\ne W'\) by §2. Five plane points with no three collinear determine a unique projective conic. Indeed their conic exists by dimension, cannot be reducible by the no-three condition, and is unique by Bézout. It depends only on \(s\) and contains \(W(s,t)\) for generic \(t\). This contradicts §2. This is the five-pin argument of incidences-20261215.md, §2 with §2 above replacing an output dominance assumption.

## 4. The uniform estimate

Take \(L=2^{300},\ \sigma=L^{-20}/256,\ \epsilon=\sigma/2,\ D_0=L^{10^{17}}\), \(n\ge D_0^{1000}\). Let \(P\) be a strictly convex \(n\)-gon with supporting unit tangents \(\tau_x\), and \(A\subseteq P\) have fewer than \(n/D_0\) points on every nonzero real plane polynomial of degree at most \(D_0\). Subject to the free-target and product arguments cited in power-stability-20261215.md, the number of ordered pairs
\[
 p\in P,\quad x\in A,\quad p\ne x,\qquad
 |(x-p)\cdot\tau_x|\ge\epsilon |x-p|,\quad
 |p-x|=|p-y|\text{ for some }y\in P\setminus\{p,x\}                \tag{2}
\]
is less than \(\sigma n^2\).

**Proof.** The geometric rank and angle argument of effective-20261215.md, §3 uses only the cyclic order of the pin list. Use \(P\) as that list. Increase the tuple length to \(m=83530\). The bounds in power-stability-20261215.md, §3 still give an independent product of varieties \(S,T\) as above with \(\beta n^2\) marked pairs for \(\beta=L^{-10^{14}}\), each degree at most \(L^{3000}\). The \(q_i\)'s, projections of \(T\), are all dominant by sparseness. Each pin projection on \(S\) is in no line, since there are more than two distinct actual values by disjointness of blocks. The recovered \(W\) in (1) has numerator degree at most three in \(s\) and two in \(t\), denominator degree at most two in \(s\) only. Every three pins and every two pins with \(W\) are noncollinear at every actual match. These suffice for all the generic noncollinearity statements in §§2–3.

If all but at most four of the pins are dominant, apply the concluding free-target arguments of power-stability-20261215.md to any 83526 dominant pins, keeping \(S,T\) as they stand. In particular all the retained marked pairs remain available for the isometry or translation contradictions. This rules out this case.

Otherwise §3 gives rank at most one in \(s\). For each actual \(t\) this persists on the smooth open part of \(S\) where the reconstructed \(W\) is defined. Indeed the denominator is independent of \(t\) and the vanishing derivative minors on the product restrict to that open part at every \(t\). For each of at least \(\beta n/2\) actual \(t\)'s with at least \(\beta n/2\) marked neighbours, the image of \(s\mapsto W(s,t)\) contains at least \(\beta n/4\) distinct vertices. A given vertex there determines the perpendicular bisector with the fixed \(q_1(t)\), and hence allows at most two first pins and two blocks. This image closure is therefore an irreducible curve of degree at most \(d=3L^{3000}\) by a generic line pullback. For detail, the pullback of a generic line on the open set has degree at most three as a hypersurface cut. Each point of intersection with the image curve is in the actual constructible image for a generic line, and its fibre contributes a distinct irreducible component to that cut. The image curve is defined over the reals.

There are fewer than \(\lceil 8/\beta\rceil\) such distinct curves. Otherwise take that many. Their union on \(P\) has size at least
\[
 \lceil 8/\beta\rceil\beta n/4-\binom{\lceil 8/\beta\rceil}2d^2>n
\]
by Bézout and the chosen \(n\). Thus one fixed equation \(F\) of degree at most \(d\) satisfies \(F(W(s,t))=0\) identically in \(s\) for at least \(\beta^2 n/18\) actual \(t\)'s.

Take the real set of all \(t\)-tuples for which (1) for every \(i\) and \(F(W)=0\) hold identically in \(s\). One can use evaluations at all real \(s\) where the denominator is nonzero. These equations in \(t\) have degrees at most \(2d\) and one may use finitely many by a basis. There is no need to impose the previous variety \(T\). By power-product-20261215.md, §1 the real set has complex closure of total degree at most \(2(4d)^{2m}<L^{10^9}\). Some real-defined irreducible component \(T'\) with dense real smooth points thus carries more than \(n/D_0\) of the indicated tuples. Every projection \(q_i\) of \(T'\) is dominant by the same sparseness argument as before, since the tuples are from disjoint blocks. All of (1) holds on \(S\times T'\), with the pin maps unchanged, while \(F(W)=0\) on the product. This contradicts §2 and proves (2).

The distinction between the two tuples matters. The new estimate allows arbitrary pins, but the first target in (2) must still be sparse and meet the angular threshold. It does not automatically remove collisions between a sparse target and a covered target when the chord is normal at the sparse target.
