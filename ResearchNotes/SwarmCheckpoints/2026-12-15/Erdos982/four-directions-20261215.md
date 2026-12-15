# Four bisector directions and two simpler incidence proofs

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This replaces the composition-curve selection in §1 of asymptotic.md **for pins belonging to a strictly convex polygon**, which suffices for the applications. It also gives another proof of Lemma 1 of incidences-20261215.md. Both use the elementary dominant-product reduction in §4 of free_targets.md, reviewed in audit-20261215.md.

Throughout \(P\) is a sequence of strictly convex \(n\)-gons with \(n\to\infty\), and \(A\subset P\) is free in the sense that for every fixed \(D\), uniformly over all nonzero real plane polynomials of degree at most \(D\), their zero sets contain \(o(n)\) points of \(A\). Let \(X,Y\subset P\) lie on absolutely irreducible real plane curves \(\Gamma,\Lambda\) of bounded degrees, neither a line and each carrying a smooth real arc. Coefficients may vary along the sequence. We count only triples of distinct points.

## 1. The first incidence statement

The number of triples \(p\in A,\ x\in X,\ y\in Y\) with \(|p-x|=|p-y|\) is \(o(n^2)\) unless the two curves are the same circle. Remove pins at the centres of circular target curves first. In the applications we count lost distance values and can drop an entire row per such pin. For the stated triple estimate a centre on just one circular target curve gives only \(O(n)\) triples by the bounded intersection on the other curve. The same bound holds for two distinct circles, even if concentric.

### 1.1 Selecting four pairs

Write \(d,e\) for the two degrees. There are only boundedly many reflection lines carrying \(\Gamma\) to \(\Lambda\), unless they are the same circle. In the case of a circle mapping to a different circle its centre prescribes the only possible line. Otherwise composing with one fixed such reflection gives direct self-isometries of \(\Gamma\). No nonidentity translation is possible, by iterating on any real point and intersecting a line. Therefore all these isometries commute since each commutator is a translation. If any is nontrivial they are rotations about one centre, and a real point off that centre has orbit of size at most \(2d\), by intersecting a circle. This bounds the number of reflections.

Remove pins on the indicated lines. This costs \(O(n)\) triples since there are at most two pins per line and each remaining pin has \(O(n)\) matches by the circle-intersection bound. At any remaining pin at most \(de\) matches use one common bisector line. Indeed each would reflect \(x\) into \(y\) across that line, and Bézout applies.

Choose generic real linear projection parameters on \(X,Y\), each injective on its sample. Order both lists by those parameters. Discard pairs using singularities or critical points of the projection or of squared distance along a curve at the particular pin. This costs \(O(n)\) incidences in total. There are boundedly many exceptional points per pin by Bézout, since constant squared distance on a curve would require a circle centred at that pin. Each such target allows only boundedly many partners.

For each fixed remaining \(p\), the matches split into boundedly many monotone lists in the two projection coordinates. Indeed each of the two curves splits into boundedly many arcs where both projection and squared distance are strictly monotone. This follows by cutting at the stated exceptions and the finitely many critical or asymptotic projection values, or directly by real algebraic cell decomposition in fixed degree. On a given pair of arcs the matching is monotone.

Suppose there are \(\gg n^2\) triples. Divide both ordered lists into blocks of a large fixed size \(L\), discarding incomplete end blocks at cost \(O(Ln)\). A monotone list meets \(O(n/L)\) pairs of blocks, so over all pins the total number of incidences of a pin with an occupied block pair is \(O(n^2/L)\). For \(L\) large enough the pin and block pairs with at most \(3de\) matches contribute only a small fixed fraction of the triples. A block pair has at most \(2L^2\) triples over **all pins**, by the perpendicular-bisector bound. Consequently \(\gg n^2\) block pairs admit one common pin for four matches having distinct bisector directions. The implied constant here can depend on \(L\). Select such a pin and four matches, then pigeonhole the positions within the two blocks.

Write \(s=(x_1,\ldots,x_4)\) for the indicated positions on the first side and \(t=(y_1,\ldots,y_4)\) for those on the second. The selected pin \(w(s,t)\) is a rational function of the two tuples, obtained by intersecting the first two bisectors. Its denominator is nonzero at every selected pair. We have
\[
 |w(s,t)-x_i(s)|^2=|w(s,t)-y_i(t)|^2,\qquad i=1,\ldots,4. \tag{1}
\]
All tuples and products here are over the underlying real coordinates before complexifying.

### 1.2 The independent product

Apply the dimension-drop argument from §4 of free_targets.md to the four equations after substitution and clearing denominators. This gives bounded-degree irreducible varieties \(S,T\) defined over the reals with dense real smooth loci, carrying \(\gg n^2\) actual pairs, with (1) an identity on the independent product \(S\times T\). Intersect with the prescribed target curves in forming the initial varieties. The arguments need only the four selected positions, allowing repetitions within a tuple. Since distinct blocks have disjoint positions, there are no repetitions of an entire tuple on a given side.

The map \(w\) is dominant onto the plane in each variable separately for generic values of the other. To see this, fix an actual \(t\) with \(\gg n\) neighbours. For a fixed actual pin \(p\), its target \(y_1(t)\) allows \(O(1)\) choices of \(x_1(s)\), since the centre of any circular target curve was excluded as a pin. These choices determine their blocks. Thus the rational map \(w(\cdot,t)\) takes \(\gg n\) distinct values in \(A\). If not dominant its image closure would lie in a plane curve of bounded degree by elimination, impossible by freeness. By characteristic zero its differential has rank two generically on that slice, hence generically on the product by a nonzero minor. The same proof applies fixing \(s\).

The four directions of \(x_i-y_i\) are distinct at all selected samples, so their pairwise determinants are nonzero generically. The noncritical conditions persist generically for the same reason after clearing denominators. Work henceforth on real smooth analytic neighbourhoods where these conditions and the two differential ranks hold. The existence of simultaneous real neighbourhoods follows from real Zariski density.

### 1.3 Four directions suffice

Fix \(t\) at a generic real point of the preceding neighbourhoods. Abbreviate \(J_s=D_t w(s,t)\). Differentiation of (1) in \(t\) gives
\[
 J_s^T(x_i-y_i)=(D_t y_i)^T(w-y_i). \tag{2}
\]
The left covector is nonzero since \(J_s\) is onto and the points are distinct. The right side belongs to a fixed line in the cotangent space of \(T\), independent of \(s\), since \(y_i\) moves on a curve. These four lines are distinct. In particular the image of \(J_s^T\) is the fixed two-plane spanned by the first two, and the projective directions of the four vectors \(x_i-y_i\) are obtained from fixed directions by one common invertible linear map depending analytically on \(s\).

As \(D_s w\) is also onto, take a local analytic section \(s=s(p)\) with \(w(s(p),t)=p\) for \(p\) in an open plane disk. Rotate the normal vectors above by a right angle. We now have a common analytic matrix \(B(p)\in {\rm GL}_2(\mathbb R)\) and four fixed vectors \(d_i\) with distinct directions such that the bisector lines at \(p\) have directions \(B(p)d_i\). For instance use the inverse of \(J_s^T\) on its fixed image in a chosen basis, followed by the right angle rotation.

Each such direction field is constant as a direction along its own local lines. At a point \(p\), if \(p'\) moves a little along the indicated bisector, then the same \(x_i(s(p))\) solves the distance equation with fixed \(y_i(t)\) at \(p'\). It is the unique local answer on \(\Gamma\) by the noncritical target condition. Therefore the direction is unchanged. At any fixed \(p\) the homogeneous cubic in \(d\)
\[
  \det\big(B(p)d,\ (D_{B(p)d} B)(p)d\big)
\]
vanishes in four distinct projective directions and hence identically. Thus **every** direction field \(B(p)d\) is straight along its own integral curves. Indeed for constant \(d\ne0\), normalise the field to unit length. Its derivative along itself vanishes by the cubic identity, so its local integral curves are straight lines of constant unit velocity.

### 1.4 Pencils of bisectors

Choose slope coordinates on the two projective direction lines so the first direction and its image have finite coordinates locally. Let \(H(p,m)\) be the slope of \(B(p)^{-1}(1,m)^T\). For fixed \(p\) this is invertible fractional linear in \(m\). By the preceding straightness, moving \(p\) along a short line of slope \(m\) keeps \(H(p,m)\) constant, since the entire family of directions is available. Locally, in coordinates \(p=(p_1,p_2)\),
\[
 H(p,m)=F(m,p_2-mp_1)
\]
for an analytic function with nonvanishing gradient. On the dual line \(b=p_2-p_1m\), the function \(F(m,b)\) is fractional linear in \(m\). Consequently at any nearby \((m,b)\),
\[
 2(\partial_\xi F)(\partial_\xi^3 F)-3(\partial_\xi^2 F)^2=0
\]
for \(\xi=(1,-p_1)\) in an open range of \(p_1\), by differentiating the fractional linear expression. It holds for every direction by homogeneity and polynomiality. For tangent vectors to a level this gives \(\partial_\xi^2 F=0\), so the regular levels have zero curvature and are locally straight lines.

In particular the bisectors for the first pair, as \(p\) varies, belong to a pencil or are parallel. There are infinitely many of them because \(p\) varies over an open disk. The target \(y_1(t)\) is fixed. In the parallel case its reflections \(x_1(s(p))\) lie on a line, and in the pencil case on a circle through \(y_1(t)\) centred at the pencil centre. There are infinitely many different such \(x_1\) because a distinct pair has just one bisector. Irreducibility rules out the line and forces \(\Gamma\) to be the circle. Now vary \(t\) in the original open set. Equation (2) implies \(D_t y_1\ne0\), so \(\Lambda\) shares infinitely many points with that same circle and must equal it. This contradicts the stated exclusion and proves the first incidence statement.

## 2. A curve of pins and a curve of targets

We prove that the number of triples
\[
 p\in X,\quad y\in Y,\quad x\in A,\qquad |p-y|=|p-x|
\]
is \(o(n^2)\), without the same-circle exclusion. This gives another route to Lemma 1 in incidences-20261215.md.

Discard \(x\in A\cap\Lambda\), a set of size \(o(n)\). Each costs at most \(2n\) triples by fixing \(y\) and using the perpendicular bisector. Otherwise for fixed \(x,p\) there are boundedly many \(y\), by intersection with a circle. For fixed \(x,y\) there are boundedly many \(p\), by intersection of \(\Gamma\) with a line.

Order \(X,Y\) by generic linear projections. For fixed remaining \(x\) the correspondence between \(p,y\) is algebraic of bounded complexity, and splits into boundedly many monotone branches in the two projection coordinates and boundedly many isolated points. Indeed both coordinate projections have bounded finite fibres, including over singular points, by the two bounds just proved and finiteness of the projections of the plane curves. Ordinary plane algebraic elimination and monotone decomposition give the stated splitting. As in §1.1 each \(x\) therefore occupies \(O(n/L)\) pairs of blocks.

There is one difference in this application. Fixing \(p,y\) could allow many \(x\) on their circle. It is necessary to bound the number of triples **per pair of positions** before using the block argument. If a positive quadratic number of triples exists, at each pin partition the targets of \(A\) by their distance and retain only classes of size at most a sufficiently large fixed \(K\). Over all pins the discarded incidences are at most \(2n^2/(K-1)\) by the pair quota. The number of \(Y\) partners of each retained or discarded \(x\) at the pin is bounded by the degree estimate. Thus a positive quadratic number of triples remains, with at most \(K\) of them per fixed \(p,y\). This addresses the possible multiplicities.

Suppose this positive count holds. By taking \(L\) large, select among \(\gg n^2\) block pairs a common \(x\) on as many matches as any required constant, all with distinct pins (a bounded multiplicity per pin was just proved). Take \(m>\max(2d,3)\) such matches and pigeonhole the positions as before. Solve for \(x=w(s,t)\) from the first three pins \(p_i(s)\) and their distances to \(y_i(t)\), using noncollinearity. The product selection gives the rational identities
\[
 |w(s,t)-p_i(s)|^2=|y_i(t)-p_i(s)|^2
\]
on an independent product. The map \(w\) is dominant separately in \(s,t\). For fixed actual \(t\), a given \(x\) corresponds to at most two choices of the first pin by its bisector with \(y_1(t)\). For fixed actual \(s\), the first pin and \(x\) allow boundedly many choices of \(y_1(t)\). Use a rich slice on each side and the argument of §1.2. In fact the rank in \(s\) and nonconstancy in \(t\) suffice.

The differential argument of §2 in incidences-20261215.md now applies unchanged, with \(y_i\) in the place of \(q_i\). For clarity, at generic \(s,t,t'\), write \(W=w(s,t)\ne W'=w(s,t')\), \(J=D_s w(s,t),J'=D_s w(s,t')\). The lines of covectors \(J^T(W-p_i)\) are the nonzero images of \((D_s p_i)^T\), hence are unchanged with \(t\). The first two are independent, since \(W,p_1,p_2\) are noncollinear on the selected samples. Thus \((J')^T=J^T M\) for a suitable invertible \(M\), and
\[
 \det(W-p_i,M(W'-p_i))=0
\]
for all \(i\). As a polynomial in the pin variable this defines a nonzero conic or line. Vanishing of the quadratic part forces \(M\) scalar, in which case the linear part is nonzero since \(W\ne W'\). By the number of distinct pins, Bézout forces \(\Gamma\) to be the conic. But the conic contains \(W\), contradicting dominance in \(s\). This proves the second assertion.

One can keep the tuple size bounded independently of \(d\) here. For \(d=2\) use five distinct pins. For \(d>2\) among more than \(2d\) pin matches, take five distinct pins and then a sixth off their unique conic. Five points with no three collinear determine a conic, and Bézout bounds its intersection with \(\Gamma\) by \(2d\). The nonzero determinant for six pins not on a conic persists generically on the selected product. The same observation applies to Lemma 2 of incidences-20261215.md.

## 3. Scope and checks

The first proof uses the perpendicular-bisector bound on **the actual pin set** to bound triples in a block pair. It is sufficient for the convex-polygon problem. It is not being asserted here for arbitrary unconstrained pin sets. The second proof needs the large-class truncation in §2. Both proofs use the earlier product-selection argument, bounded-degree algebraic geometry and exact analytic differentiation. They avoid the semialgebraic parameter-stratum argument for the family of composed curves.
