# A proposed asymptotic half bound for convex polygons

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research draft, 13 December 2026. This is a proposed proof for sufficiently large \(n\), with no usable numerical cutoff. It is **not** a proof of the all-\(n\) conjecture and is not a counterexample. The argument uses substantial external theorems and has not been independently reviewed. No priority claim is intended.

**Claim.** All sufficiently large strictly convex plane polygons have a vertex with at least \(\lfloor n/2\rfloor\) distinct distances to the other vertices.

The precise question is [Erdős problem 982](https://www.erdosproblems.com/982). The proof below is conditional on the detailed arguments in three companion notes, all in the same folder.

* `circles.md` proves the exact half bound when almost all vertices can be covered by few circles. The weaker exponent \(1/7\) there suffices.
* `algebraic_arcs.md` proves the half bound when an algebraic curve of degree \(o(n^{1/117})\) covers \(n-o(n)\) vertices. The curve may be reducible and change with \(n\). This uses the preceding note.
* `free_targets.md` proves that for \(A\) containing \(o(n)\) points on every curve of each fixed degree, almost every pair in \(A\) for which the target chord makes an angle bounded away from a right angle with its supporting tangent is a singleton distance at its pin in the full polygon. It also gives the normal-direction estimate used below.

All the small-order terms in what follows are along sequences, with any degree stated to be bounded held fixed first. Curve coefficients may vary freely.

## 1. Two algebraic arcs as targets and unconstrained pins

We need an auxiliary fact. Let \(A\) be a sequence of sets of at most \(n\) plane points satisfying
\[
 \sup_{\deg G\le D,\ G\ne0}|A\cap Z(G)|=o(n)
 \quad\hbox{for each fixed }D. \tag{1}
\]
Let \(X,Y\) each be sets of at most \(n\) points on irreducible real plane curves \(\Gamma_X,\Gamma_Y\) of bounded degrees, with one-dimensional real smooth loci, neither a line. Use absolutely irreducible defining curves. Exclude from \(A\) the centres of the curves in case either is a circle. Then the number of triples
\[
 p\in A,\quad x\in X,\quad y\in Y,\qquad x\ne y,\qquad |p-x|=|p-y| \tag{2}
\]
is \(o(n^2)\), unless the two curves are the same circle. We do not require convexity for this auxiliary fact.

### 1.1 Composing the distance correspondences

Use generic linear coordinate projections giving real local parameters \(u,v\) on the two curves. We may choose projections injective on the samples. Remove singular points and points at which the projection is not locally invertible, at a cost \(O(n)\) triples. Indeed there are boundedly many exceptional sample points, and for each pin the other target has boundedly many choices by intersection with a circle. Also remove triples where the squared distance along either target curve is critical. There are \(O(1)\) critical points per pin by Bézout and the exclusion of centres. Each allows boundedly many other targets. All constants in this section depend at most on the degree bound.

At remaining triples the relation defines a local analytic diffeomorphism \(v=f_p(u)\) between the target arcs. Use \(x=x(u)\), \(y=y(v)\) for the actual points, choosing local branches as needed. Each \(u\) occurs with \(O(1)\) partners \(v\) at a fixed pin, and conversely. The implicit equation is algebraic of bounded complexity.

Suppose there are \(\gg n^2\) triples. By counting pairs of triples sharing their second target \(y\), there are \(\gg n^2\) pairs \(p,q\in A\) with \(\gg n\) common second targets. In detail, the number of distinct \((p,y)\) is \(\gg n^2\) by bounded multiplicity, so Cauchy–Schwarz over \(y\) gives \(\gg n^3\) pairs counted with common targets. Each pair contributes at most \(n\). For each rich pair, consider the algebraic correspondence in the first-target parameter plane \((u,u')\) obtained by composing
\[
 v=f_p(u)=f_q(u').
\]
It has bounded degree, allowing finitely many branches, and contains \(\gg n\) grid points. This follows by intersecting the three curve equations with the two distance equations and projecting. For each \(y\) both first targets have boundedly many choices, even over the complex numbers away from exceptional values, so the relevant components have dimension one. At the retained triples the local composition is a smooth graph with nonzero slope. The image points coming from a fixed \((u,u')\) have bounded multiplicity. We may choose a real irreducible plane curve \(h(u,u')=0\) of bounded degree containing \(\gg n\) of these points with genuine composition arcs. Finitely many singularities and component intersections per pair are harmless. Normalise the polynomial coefficients by setting the first nonzero coefficient to 1 in a fixed order.

Only \(O(n)\) different such rich curves \(h\) can occur. Here is a direct count. For a fixed degree bound \(b\), a nonvertical, nonhorizontal irreducible plane curve splits into boundedly many strictly monotone arcs, up to boundedly many exceptional points. Cut at singularities and critical points of both projections and use the degree bound on fibres. On a rich arc use windows of \(b^2+1\) consecutive matched points along the arc. Of \(\gg n\) windows a positive fraction have both coordinate spans bounded by a constant in the sorted grid indices. Indeed the sums of both spans over the windows are \(O_b(n)\). There are \(O(n^2)\) such windows in all, since the first point and boundedly many index offsets specify the window. No two distinct irreducible curves of degree at most \(b\) contain the same window, by Bézout. This proves the count.

### 1.2 Passing to a differentiable family

We spell out how to use the parameter dimension of these composition curves, since the pins in (1) are not assumed to lie on any common one-dimensional arc.

Use the semialgebraic relation on \((p,q,h)\) saying that a smooth real open arc of the normalised irreducible curve \(h=0\) is realised by the local composition above, with all the stated noncritical conditions and with distinct first and second targets at each pin. This relation has bounded complexity uniformly in the coefficients of \(\Gamma_X,\Gamma_Y\). Indeed irreducibility is testable by quantifying the coefficients of possible lower-degree factors. Arc membership can be tested by projecting the polynomial equations and the regularity inequalities onto \((u,u')\), intersecting with \(h=0\) and requiring the result to have dimension one. Real and imaginary coefficients of complex polynomials can be separated if needed. Real quantifier elimination and semialgebraic cell decomposition give uniform bounds for fixed degrees and fixed numbers of variables. Each fibre above \(p,q\) is finite of bounded size by the bounded-degree composition.

Stratify this relation into boundedly many smooth semialgebraic pieces on which the projections to \((p,q)\) and to \(h\) have constant rank. This uses the ordinary smooth semialgebraic decomposition applied also to rank conditions. All pieces have dimension at most four by the finite fibres. Any piece projecting to a set of dimension at most three in \((p,q)\) accounts for \(o(n^2)\) pairs, since that projection is contained in the zero set of a nonzero polynomial of bounded degree in four variables. The last assertion follows, for example, from a quantifier-free description by taking the product of the nonzero polynomials occurring in it. Fixing \(p\), the polynomial in \(q\) is nonzero except for \(p\) in a bounded-degree plane curve. Apply (1) twice. The same reasoning in two variables bounds the number of points of \(A\) in any semialgebraic set of dimension at most one and bounded complexity.

On a four-dimensional piece where the map to \(h\) has rank at least three, each fibre over \(h\) has dimension at most one. Its projection onto either pin plane thus has dimension at most one. More precisely, a bounded-complexity set of dimension at most one in the pair space contains \(o(n)\) points of \(A\times A\). Over its first-coordinate projection only boundedly many first pins can have a positive-dimensional fibre. The finite fibres have bounded size and the exceptional fibres each meet \(A\) in \(o(n)\) points. Since there are \(O(n)\) rich curves \(h\), these pieces account for \(o(n^2)\) pairs as well.

Thus if the original triple count were \(\gg n^2\), there would be a four-dimensional piece on which the projection to \((p,q)\) has rank four and the projection to \(h\) has rank at most two. We can work locally on open sets of \(p,q\), with a differentiable choice \(h=h(p,q)\) of rank at most two. We can also choose the same local composition branches on a small open box of \(p,q,u\). For detail, the admissible values of \(u\) in every fibre contain an interval. Semialgebraic decomposition of the graph with the witnesses \(x,x',y\) therefore gives a piece projecting onto an open set in the five variables \(p,q,u\), with smooth choices there after shrinking. Equivalently the noncritical equations supply local analytic branches, and one such branch must agree with \(h\) on an open set. We may shrink to have \(h_{u'}\ne0\).

### 1.3 The direction of a bisector

On these local branches put
\[
 V_p(v)=\nabla_p f_p(u)\big|_{u=f_p^{-1}(v)}
       =\frac{y(v)-x(f_p^{-1}(v))}{(y(v)-p)\cdot y'(v)}. \tag{3}
\]
The sign in (3) follows by differentiating the equality of squared distances at fixed \(u\). Use the analogous formula for the branch at \(q\).

The four scalar functions given by the two coordinates of \(V_p,V_q\), as functions of \(v\), together span a space of dimension at most two. Indeed a variation of \(p,q\) in the kernel of the derivative of \(h\) keeps the composition \(u'=f_q^{-1}(f_p(u))\) stationary to first order at every \(u\) in the interval, by \(h_{u'}\ne0\). Differentiating the composition shows that \(V_p(v)\cdot\dot p-V_q(v)\cdot\dot q=0\) throughout. The kernel has dimension at least two. All intervals can be made common by shrinking the product box.

If on some open set the coordinates of \(V_p\) span only a one-dimensional space, the vectors \(y-x\) are parallel as \(v\) varies at each \(p\). Hence all the paired points correspond by a single reflection through a line containing \(p\). This reflection carries the whole algebraic curve \(\Gamma_X\) to \(\Gamma_Y\), by coincidence on an arc and irreducibility. An open set of pins requires infinitely many such reflection lines. Composing with one fixed reflection gives infinitely many direct self-isometries of \(\Gamma_X\). A nonzero translation would supply infinitely many collinear points and force a line component. Otherwise every commutator is trivial since it is a translation, so all rotations have a common centre. The orbit of a point off that centre forces a circular component by Bézout. Irreducibility then gives a circle, and infinitely many reflection lines carrying one circle to another require their centres to agree. This is exactly the excluded case. The same discussion applies at \(q\).

In the remaining case shrink to a product box where each of the two spans has dimension two. Independence persists where the determinant at some two parameter values is nonzero. Fixing \(q\) now shows that the two scalar functions at \(p\) span the same two-dimensional space for all \(p\) in an open set. Thus
\[
 V_p(v)=M(p)\binom{F(v)}{G(v)}
\]
for analytic \(F,G\) and invertible real matrices \(M(p)\). Choose a subinterval where \(G\ne0\) and \((F/G)'\ne0\).

For every matched pair let \(\ell\) be the perpendicular bisector of the segment joining its two points. Choose ordinary coordinates so that locally these lines have finite slope \(m\) and intercept \(b\). They pass through \(p\), so \(b=p_2-mp_1\). Their normal direction is the direction of \(V_p(v)\). Hence for fixed \(p\), \(m\) is an invertible fractional linear function of \(F(v)/G(v)\). In particular it varies with nonzero derivative. The map \((p,v)\mapsto (m,b)\) has rank two, since we can first use local coordinates \((p,m)\) and then take \(b=p_2-mp_1\). It factors through \((u,v)\), so the map \((u,v)\mapsto(m,b)\) itself has rank two and is locally invertible.

Let \(H(m,b)=F(v)/G(v)\) via this inverse. Its gradient is nonzero. On each pencil \(b=p_2-mp_1\) from the open set of pins, \(H\) is fractional linear in \(m\). At each nearby \((m,b)\) the permitted \(p_1\)'s range over an interval, corresponding to pins \(p=(p_1,b+mp_1)\) near the original pin and the same pair \((u,v)\). Therefore
\[
 2(\partial_\xi H)(\partial_\xi^3 H)
       -3(\partial_\xi^2 H)^2=0 \tag{4}
\]
holds for all directions \(\xi\). Indeed it holds by differentiation of a fractional linear function for \(\xi=(1,-p_1)\) in an open range and it is a homogeneous polynomial identity in \(\xi\). Taking \(\xi\) tangent to a level set gives \(\partial_\xi^2 H=0\). Hence each such regular level has zero curvature and is locally a straight line.

For fixed \(v\), the bisectors as \(u\) varies thus lie on a straight line in the \((m,b)\) plane. They are either parallel or concurrent in the original plane. If parallel, the first targets lie on a line through the fixed second target, impossible. If concurrent, the first targets lie on a circle through the fixed second target, with the concurrence point as centre. Irreducibility forces the first curve to be that circle. Varying \(v\) forces the second curve to be the same circle. This proves the auxiliary fact.

## 2. Separating the algebraic part of a sequence

Suppose for contradiction that \(n\to\infty\) through strictly convex polygons for which every vertex \(p\) has \(D(p)<\lfloor n/2\rfloor\).

After passing to a subsequence, partition the vertices into \(A\) satisfying (1) and layers \(B_1,B_2,\ldots\), each on a curve of some fixed bounded degree depending only on the layer number. The number of nonempty layers in an individual polygon is finite. The curves are distinct and absolutely irreducible, and each fixed layer has size \(b_j n+o(n)\) with \(b_j>0\). We have
\[
 |A|=\alpha n+o(n),\qquad \sum_j b_j=1-\alpha,
\]
and the limiting mass of the tail after \(J\) layers tends to zero as \(J\to\infty\). Each layer's curve is either always a circle or always noncircular along this subsequence.

For clarity, obtain this decomposition by maximising \(|Q\cap\Gamma|/(n\deg\Gamma)\) in the current remainder \(Q\), over irreducible plane curves carrying real arcs. A positive limiting supremum can be attained along a subsequence with fixed bounded degree. Take all the remaining vertices on a maximising curve and pass to a subsequence where their normalised number converges and the circular type is constant. Lines have negligible mass by strict convexity, and irreducible real polynomials without absolutely irreducible real components carrying smooth arcs contribute at most \(O_d(1)\) real points for bounded degree by singular or conjugate intersections. Hence they do not affect the selection or (1). Repeat until the supremum tends to zero, or indefinitely. The successive limiting suprema tend to zero in the latter case since each is bounded by the corresponding \(b_j\) and \(\sum b_j\le1\). Take a diagonal subsequence on which the first \(r\) selected proportions at stage \(r\) are within \(1/r^2\) of their limits and the next maximum is within \(1/r\) of its limiting value. The residual sets then satisfy (1) by factorisation, and the asserted tail control follows by summing the errors.

If \(\alpha=0\), we may take an increasing number of initial layers slowly enough that their total degree is \(o(n^{1/117})\) and their union covers \(n-o(n)\) vertices. For finitely many layers use all of them. The product of the defining polynomials contradicts the conclusion of `algebraic_arcs.md`. Thus it remains to exclude \(\alpha>0\).

## 3. Counting at the remaining pins

Put \(B=P\setminus A\), and write \(S_A\) for the number of ordered pairs \(p,x\in A\), \(p\ne x\), for which \(|p-x|\) occurs just once among **all** targets in \(P\setminus\{p\}\). Section 8 of `free_targets.md` gives
\[
 S_A\ge |A|^2/2-o(n^2). \tag{5}
\]
Write \(T(A,B)\) for the sum over pins in \(A\) of their distinct distance counts to \(B\). These values are disjoint from the singletons counted in (5). Thus
\[
 S_A+T(A,B)\ \le\ \sum_{p\in A}D(p)\ \le\ |A|n/2. \tag{6}
\]

For any fixed finite initial segment of layers, Section 1 bounds by \(o(n^2)\) the total losses when merging distance lists to different layers at these pins, and also the losses within any noncircular layer. Centres of circular layers can be skipped as pins at cost \(O_J(n)\) in the counts. At a pin \(p\) different from the centre \(O_j\) of a circular layer, distances in that layer have multiplicity at most two. Let \(m_j(p)\) count points of \(B_j\) whose image under reflection in the line \(pO_j\) is not in \(B_j\). These points are singleton in that layer, giving at least \((|B_j|+m_j(p))/2\) distinct values from it. Set \(m_j(O_j)=0\).

Consequently, for each fixed \(J\),
\[
 T(A,B)\ge
 \frac{|A|}{2}\sum_{j\le J}|B_j|
 +\frac{|A|}{2}\sum_{\substack{j\le J\\\text{noncircular}}}|B_j|
 +\frac12\sum_{\substack{j\le J\\\text{circular}}}\sum_{p\in A}m_j(p)
 -o_J(n^2).
\]
First let \(n\to\infty\) and then \(J\to\infty\). The lower bounds (5) and the first term here exhaust the right side of (6). Every noncircular layer is impossible, and for every fixed circular layer
\[
 \sum_{p\in A}m_j(p)=o(n^2). \tag{7}
\]
We also have \(S_A=|A|^2/2+o(n^2)\).

If there are no layers, \(\alpha=1\). Then \(S_A=n^2/2+o(n^2)\). The remaining \((1/2+o(1))n^2\) incidences with pins in \(A\) would fit into \(o(n^2)\) other distance classes by (6). This is impossible by Cauchy–Schwarz. Indeed over all pins in \(P\), if \(k\) ranges over the sizes of all their positive-distance classes, then
\[
 \sum k^2=\sum k+2\sum\binom k2\le3n(n-1)
\]
because every target pair has at most two equidistant pins by its perpendicular bisector. The same bound applies to the remaining classes.

## 4. A nearly full circle forces more singleton distances

Take the first circular layer \(C=B_1\), of size \(b n+o(n)\), \(b>0\). Normalise it to the unit circle. By (7) all but \(o(n)\) pins of \(A\) are away from its centre and have \(m_1(p)=o(n)\) uniformly. Write \(A'\) for these pins. Let \(T\) be their doubled phases about the centre, measured in turns modulo 1. At most two pins lie on any line, hence \(|T|\ge\alpha n/2-o(n)\). Let \(D=T-T\), and let \(kD\) be the sum of \(k\) copies of \(D\).

Every shift in \(kD\), for any fixed \(k\), preserves \(bn-o(n)\) elements of \(C\) by composing \(2k\) of the approximate reflections. The sum of overlaps over all shifts equals \(|C|^2\), counting ordered pairs. Thus \(|kD|\le b n+o(n)\) for each fixed \(k\).

In fact the group \(H\) generated by \(D\) equals \(kD\) for some bounded \(k\). Otherwise one can find elements of any fixed large word length \(k\) in the generators \(D\) along a subsequence, since \(D\) contains 0 and is symmetric. On a shortest path \(w_0=0,\ldots,w_k\), the sets \(w_{3i}+D\), \(0\le3i\le k\), are disjoint, as each intersection would shorten the path. They lie in \((k+1)D\), contradicting the last two size bounds for any fixed sufficiently large \(k\). Therefore \(H\) is the finite group of shifts by multiples of \(1/d\) for an integer \(d\) with \(\alpha n/2-o(n)\le d\le bn+o(n)\). The good pins \(A'\) lie on a grid of \(2d\) equally spaced rays, since their doubled phases lie in one coset of \(H\).

If \(s_i\) count points of \(C\) by coset of \(H\), the average overlap over \(H\) gives
\[
 \sum_i s_i^2\ge d(|C|-o(n)).
\]
As \(\sum s_i=|C|\), some coset has \(d-o(n)\) points of \(C\). In particular the largest angular gap of these retained unit points is \(o(1)\). Their convex hull contains a centred disk of radius \(1-o(1)\). Every outward supporting normal at a retained unit vertex consequently differs by \(o(1)\) in angle from its radial direction. These supporting half-planes also enclose the entire polygon in a disk of radius \(1+o(1)\), by choosing in each direction a retained point at angle \(o(1)\). Hence every vertex has radius \(1+o(1)\) and every chosen supporting normal differs uniformly by \(o(1)\) from the radial unit vector. There is at most one vertex per ray since the centre is interior.

Fix \(\delta>0\) small. Of ordered pairs in \(A'\) at most \(O(\delta n^2+n)\) have unsigned angular separation less than \(\delta\) or greater than \(\pi-\delta\), by the grid of \(2d=O(n)\) rays. For the other pairs the absolute tangential component of their unit chord at the target is at least \(\frac12\sin(\delta/2)\) for large \(n\). On the unit circle it is the cosine of half the separation, and the chord length here is bounded away from zero. By the estimate in `free_targets.md` all but \(o_\delta(n^2)\) of these pairs yield singletons in the full polygon. Letting \(\delta\to0\) gives \(S_A\ge |A|^2-o(n^2)\), contradicting \(S_A=|A|^2/2+o(n^2)\) and \(\alpha>0\).

This would exclude every unbounded sequence of counterexamples, completing the proposed asymptotic argument.

## Remaining scope and verification

The dimensional reductions above use bounded-complexity real semialgebraic geometry. The estimates and the arguments in the companion notes require expert checking. In particular, the moving-decomposition argument in `free_targets.md` and the local additive analysis in `algebraic_arcs.md` are important independent points to audit. Arithmetic checks of identities are separate from proof verification. No explicit threshold has been derived, and no reduction from a single finite counterexample to unbounded orders is being assumed. The unrestricted question still requires a further step.
