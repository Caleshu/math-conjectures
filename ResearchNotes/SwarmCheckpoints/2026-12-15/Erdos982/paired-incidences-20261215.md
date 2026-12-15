# Paired equalities on algebraic curves, with explicit degree dependence

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This supplies a quantitative replacement for the incidence theorem used in §2 of algebraic_arcs.md when the vertices are in strictly convex position. It uses the elementary crossing argument, Bézout and the local functional equation in §1 of that note. The differential invariant below permits a direct exclusion of shared components. No external review or optimality claim is intended.

## 1. Estimate

Let \(P\) consist of \(n\) points in strictly convex position. Let \(\mathcal C\) be a union of distinct absolutely irreducible real plane curves with smooth real arcs, all nonlinear, of total degree \(d\ge 2\). Use only vertices smooth on the union and on just one component, and exclude as pins the centres of all circular components. Call these samples admissible.

Count ordered triples of pairwise distinct admissible vertices \(p,x,y\), with \(|p-x|=|p-y|\). Only count the component triples satisfying these two conditions.

1. The two target components are not the same circle.
2. Either the pin component is noncircular or at least one target component is circular.

For \(n\ge d^2\) the count \(T\) satisfies
\[
 T \le 10^5\left(d^{45/7} n^{12/7}+d^{95/7} n^{9/7}\right). \tag{1}
\]
More generally the argument works on any collection of component triples excluding a local identity
\[
 |X(s)-P(t)|^2=|Y(s+t)-P(t)|^2                         \tag{2}
\]
between regular analytic real arcs on the three specified components. In this more general statement we still exclude the same circle as both targets. For the hypotheses above the impossibility of (2) follows from algebraic_arcs.md, §1 and the elementary circular-target argument of incidences-20261215.md, §3. Those arguments require no incidence theorem. Their only inputs are the local identity and the nonlinear arcs.

## 2. A scalar invariant

Write \(\Pi\) for the squarefree degree \(d\) polynomial defining the union. In each of the three plane factors take the tangent vector field \((-\Pi_2,\Pi_1)\), using the partial derivatives. Write \(D_u,D_v,D_w\) for the respective derivatives on \(x,y,p\). Near each regular point these are coordinate derivatives in analytic arc parameters \(u,v,w\), chosen by integrating the nonzero tangent vector field. They commute across factors. Set
\[
 F=|p-x|^2-|p-y|^2.
\]
At a triple with \(F=0\) and \(F_u F_v F_w\ne0\), write \(w=f(u,v)\). The two first partials of \(f\) are nonzero. Implicit differentiation, using \(F_{uv}=0\), gives
\[
 J=\frac{f_{uv}}{f_u f_v}
   =\frac{F_{uw}}{F_u}+\frac{F_{vw}}{F_v}-\frac{F_{ww}}{F_w}
   = C/E,\qquad E=F_u F_v F_w.                              \tag{3}
\]
This quotient is unchanged by independent regular changes of \(u,v\). We always take the same choice of \(w\) at a shared pin. The degrees of \(C,E\) are at most \(4d,3d\), respectively.

Put \(V=F_u D_v-F_v D_u\), \(L=E\,VC-C\,VE\), of degree at most \(10d\). If \(L\) vanishes identically on a neighbourhood of such a triple on the surface \(F=0\), then \(J\) is locally a function \(j(f)\) only. Indeed \(V\) spans the tangent to a fixed \(w\)-level. Choose an analytic function \(g\) with nonzero derivative solving \(g''/g'=-j\) on a smaller interval. Then \((g\circ f)_{uv}=0\), so
\[
 g(w)=\alpha(u)+\beta(v)
\]
with both derivatives nonzero. Take \(s=-\alpha(u), t=g(w)\), so that \(\beta(v)=s+t\). This yields (2), which is excluded.

Consequently at all regular triples being counted the surface component through the point cannot be contained in \(L=0\). Indeed the surface is smooth there by the nonzero partials, and the real analytic patch would inherit the identity. The product of the three plane curves in disjoint coordinates has total degree at most \(d^3\), by the three defining equations. Cutting by \(F=0\) gives surface components of total degree at most \(2d^3\). There is no product component on which \(F\) vanishes identically, since varying the pin while fixing distinct targets would put the pin curve on a line. On the indicated surface components the cut \(L=0\) therefore has total degree at most \(20d^4\) and dimension at most one. On each resulting curve at least one scalar coordinate is nonconstant. Intersecting with at most \(n\) levels of that coordinate bounds the total exceptional triples by \(20d^4 n\).

At a fixed admissible pin, the number of pairs \(x,y\) with prescribed \(J\) and \(L\ne0\), \(E\ne0\) is at most \(8d^3\). They are isolated simple intersections of the target surfaces \(\Pi(x)=\Pi(y)=0\) with \(F=0,\ C-J E=0\). This is exactly what \(L\ne0\) ensures by differentiation in the \(V\) direction. Bézout bounds isolated solutions even if other components are positive-dimensional.

## 3. Other exceptional triples

At a fixed admissible pin the target at a specified distance has at most \(2d\) choices by circle intersection. The points \(x\) with \(F_u=0\) number at most \(d^2\) by the degree bound and Bézout, since identically constant squared distance on any component requires a circle centred at \(p\). Likewise for \(y\). At most \(4d^3 n\) triples therefore have \(F_u F_v=0\).

For a pair of target components of degrees \(b,c\) covered by the hypotheses, at most \(2b\) reflection lines carry the first to the second. For circles with different centres at most one is possible, and for concentric different circles none. In the noncircular case compose with a fixed such reflection to reduce to direct self-isometries of the first component. A nonzero translation would give infinitely many points on one line, impossible. The commutator of two direct plane motions is a translation, so the group is abelian. If nontrivial its members are rotations about a common centre. The orbit of any real point off that centre has size at most \(2b\) by circle intersection. This proves the bound.

For each ordered component pair discard matches at pins on any of those axes. There are at most \(4b\) such pins by strict convexity, each with at most \(2cn\) matches for this pair of components. Summing gives at most \(8d^2 n\) discarded triples. At any pin among the remaining triples there are at most \(d^2\) matches with a given direction of the bisector, since the line through the pin is then fixed and the two reflected components intersect in at most \(bc\) points. Now \(F_w=0\) requires the bisector to be the tangent line at the pin, costing at most \(d^2 n\) triples in all.

Discard also the exceptional triples with \(L=0\) in §2. All omissions so far cost at most \(40 d^4 n\) triples.

## 4. Nearby pairs of matches

Order the admissible targets by a generic real linear projection injective on the finite sample. At each fixed pin the remaining matches split into at most \(16d^4\) lists monotone in both target indices. Here and below one can partition rather than count overlaps.

To verify the list bound, the real smooth pieces of the union can be split into at most \(4d^2\) arcs on which projection and squared distance are strictly monotone, omitting critical and singular points. Choose a generic projection with no sample critical, so that in the projected coordinates the union equation is monic in the second coordinate after scaling. There are at most \(d\) branches arriving from minus infinity. At an exceptional fibre a root of multiplicity \(m\ge2\) starts at most \(m\) new branches to its right. The sum of \(m-1\) over all such roots and fibres is at most \(d(d-1)\). For example the resultant with the derivative in the second coordinate has degree at most \(d(d-1)\) in the projection coordinate by the usual discriminant formula for a monic polynomial of total degree \(d\). Its order at a fibre is at least the nullity of the Sylvester matrix there, equal to the sum of \(m-1\). Simple branches continue through exceptional fibres at their simple points. No branch escapes to infinity over a finite coordinate because the polynomial is monic. Finally cutting at the at most \(d^2\) critical points of the distance on the smooth arcs gives the claimed bound. A pair of arcs gives a monotone correspondence by strict monotonicity of the distances.

Split the ordered targets into blocks of \(h\) consecutive points, \(1\le h\le n\), with a possible last short block. Each monotone list occupies at most \(2\lceil n/h\rceil\) block pairs. Within each occupied block pair greedily pair matches at the pin, requiring different \(J\) values and different bisector directions. When one match remains with no allowable partner, all remaining matches have its \(J\) or its bisector direction, so at most \(8d^3+d^2\) are left. Discarding such remainders costs at most \(600d^7 n^2/h\) triples. The two first targets within a pair are distinct, as are the two second targets, because pairing occurs within a single monotone list.

Each surviving pair of matches is encoded by a left vertex \(a=(x,x')\) and a right vertex \(b=(y,y')\), using a fixed order of the two matches. There are at most \(N=2nh\) possible vertices per side. The two bisectors have independent normals, so their intersection recovers the common pin uniquely, and no edge occurs twice. In particular with \(\mathcal E\) the number of these edges,
\[
 T\le 40d^4 n+600d^7 n^2/h+2\mathcal E.                   \tag{4}
\]

## 5. The incidence graph has bounded active multiplicities

Over \(\mathbb C\) the two spaces of paired targets are copies of the surface \(U=\{\Pi(x)=\Pi(x')=0\}\) of degree at most \(d^2\). Write \(W=W(a,b)\) for the pin obtained by intersecting the two bisectors. Its coordinates have numerators of degree at most 3 and common denominator of degree at most 2 by Cramer's rule. Clearing this denominator to power \(d\) in \(\Pi(W)\) gives one polynomial \(\Phi(a,b)\) of degree at most \(3d\).

Call each actual edge active. At such an edge the denominator is nonzero and both \(D_a W,D_b W\) have rank two on the real smooth target surfaces. Indeed, in differentiating the two bisector equations with respect to the two first-target parameters, the matrix in the pin coordinates has independent rows by the direction condition and the right-hand diagonal entries are nonzero by the two \(F_u\) conditions. Likewise for the other two parameters. As \(\nabla\Pi(W)\ne0\), the fibres \(\Phi(a,\cdot)=0,\Phi(\cdot,b)=0\) on the respective surfaces are smooth of dimension one at this edge. In particular for each fixed \(a\), at most \(M=3d^3\) total degree of irreducible curves occurs through active \(b\)'s. A whole surface component in the fibre elsewhere is irrelevant. The same holds on interchanging the sides. Each active incidence lies on a unique such component of its fibre, defined over the reals by uniqueness and conjugation.

**No product at an active incidence.** There are no complex algebraic curves in the two surfaces through an active \(a,b\) whose product satisfies \(\Phi=0\). Indeed any such local curve germs must be the two smooth fibre germs just found. Take real analytic parameters \(s,t\) on them near the edge. On the product \(W\) moves on the pin component. Its arc coordinate \(w=w(s,t)\) has both first partials nonzero by the derivative ranks of \(W\). Let \(u(s),u'(s)\) denote the two first-target coordinates on their respective arcs, and \(v(t),v'(t)\) the second-target coordinates, with primes here denoting the second match. They are regular changes of parameters because
\[
 w(s,t)= f(u(s),v(t)) = \widetilde f(u'(s),v'(t))
\]
and the pin and the partial derivatives of both branch functions are regular. Taking the mixed derivative divided by the product of first derivatives gives identical \(J\) at the two matches, contrary to the pairing rule.

**Multiplicity of one component.** Any one irreducible curve \(B\) on the right arises as an active fibre component for at most \(\mu=9d^4\) left vertices \(a\). Such an \(a\) lies in the algebraic set
\[
 \{a\in U:\Phi(a,\cdot)|_B\equiv0\}.
\]
These are polynomial conditions of degree at most \(3d\) on \(a\), by expanding the bounded-degree coefficient functions on \(B\) in a basis of their span. Any \(a\) with a corresponding active edge on \(B\) is isolated in this set by the no-product argument. The isolated-point bound is \(d^2(3d)^2\) by Bézout. For clarity, one may take two generic linear combinations of the equations, first cutting every surface component relevant to such a point properly, then cutting every resulting curve through any such point properly. Neither step loses one of the specified isolated solutions. The same bound holds for an active left component in the other direction.

**Pairs with many common neighbours.** Join two different right vertices in an auxiliary graph if some left component is active for both of them. The maximum degree is at most \(M\mu\) by the preceding bounds. Colour that graph with \(q\le M\mu+1\le28d^7\) colours by the greedy algorithm. Right vertices of the same colour have at most \(\mu\) common active left neighbours. At each such neighbour the two left fibre germs are smooth with no shared component. Thus all these neighbours are isolated intersections of the two equations on the left surface, and the same Bézout bound \(d^2(3d)^2\) applies.

## 6. Drawing the coloured graph

Project all the distinct right curves generically to the real plane by one real linear projection from four-space. It can be injective on the finite sample, nonconstant on every curve and give pairwise distinct complex image closures of degree no larger than the original degrees. For the distinctness, pairs of distinct points on two fixed curves have dimension at most two, and identifying such a pair imposes two independent linear conditions on the projection. The incidence variety of pairs and projections has dimension at most that of all projections. Hence a generic projection identifies at most finitely many such pairs. The common points of two distinct irreducible curves before projection are already finite. The same argument on one curve also gives generic injectivity there, though we do not need that assertion.

For each left vertex \(a\), each active component \(B\) of its fibre and each colour, draw arcs between consecutive active right neighbours of that colour on the projected curve, along smooth pieces split at singularities and critical points of a generic plane linear projection. Use just the incidences corresponding to \(a,B\) in this ordering. For degree \(k\) we lose at most \(6k^2\) incidences relative to the number of arcs. Indeed step 4 without the squared-distance cuts gives at most \(k+2k(k-1)\) smooth pieces, and at most \(k(k-1)\) omitted points by Bézout with the vertical derivative. This also covers \(k=1\). Thus, with \(E_0\) the number of drawn arcs with multiplicities,
\[
 \mathcal E\le E_0+6qM^2 N.                              \tag{5}
\]

Choose each left vertex independently with probability \(\rho=1/(4\mu)\). Keep a drawn arc exactly when its own left vertex was chosen and no other chosen left vertex uses either that same active component or a drawn arc with the same unordered endpoints. For each arc there are at most \(2\mu\) competing left vertices by §5. Two arcs at one left vertex cannot compete for the endpoints, since an active edge belongs to just one component and the arcs on each component are between consecutive distinct points of one colour. Hence the expected number \(e\) of kept arcs satisfies
\[
 \mathbb E e\ge \rho E_0/2.                               \tag{6}
\]
For each colour this gives a simple graph. All arcs along the same projected curve in that colour now come from one left vertex and have disjoint interiors. Distinct projected curves intersect in at most the product of their degrees. The total crossing number summed over the colour graphs has expectation at most
\[
 4q \rho^2 M^2 N^2 + 4q\rho M^2 N
\]
by bounding intersections for components from distinct and equal left vertices separately. At a fixed left vertex, different fibre components can meet, and the projection can create additional crossings. This is why the second term is included. The factor four suffices even allowing arcs passing through an unrelated vertex and tangencies. At a contact point each smooth piece uses at most two arc ends or one passing arc on each of the involved curves. In disjoint small disks around the finitely many contacts, draw the local chords and spokes in general position. They have at most four crossings per pair of curves per contact. Shared endpoints themselves need not be counted, and nonincident vertices on a sole arc can simply be avoided. Terms from distinct left vertices require both selected, while the same left vertex requires only one selection.

Write \(k_j,e_j,C_j\) for the vertex count, edge count and crossing number of a colour graph. The elementary crossing lemma gives
\[
 e_j\le 6 k_j+(72 k_j^2 C_j)^{1/3}.
\]
For example a minimum-crossing drawing has no adjacent edges crossing, by switching their paths up to a crossing and removing loops. Removing one edge per crossing leaves at most \(3 k_j\) edges. Apply this fact to random induced subgraphs of a minimum-crossing drawing with vertex probability \(9 k_j/(2 e_j)\) when \(e_j>6k_j\). A crossing survives with fourth power of the probability and each edge with its square, giving the displayed inequality. Summing by Hölder and taking expectations by concavity gives
\[
 \mathbb E e\le 6N+
 (288qM^2 N^2(\rho^2 N^2+\rho N))^{1/3}.                \tag{7}
\]
When \(N\ge4\mu\), (5)–(7) yield
\[
 \mathcal E\le
 6qM^2 N+48\mu N+2(2304 q\mu M^2)^{1/3}N^{4/3}
 \le 2000d^{13}N+500d^{17/3}N^{4/3}.                    \tag{8}
\]
When \(N<4\mu\), use \(\mathcal E\le N^2\le4\mu N\) instead. In fact for the second inequality in (8) the first coefficient is at most \(6\cdot28\cdot9+48\cdot9=1944\), and the second is at most \(2(2304\cdot28\cdot9\cdot9)^{1/3}<350\).

Choose \(h=\lceil n^{2/7}d^{4/7}\rceil\), at most \(n\) for \(n\ge d^2\), giving \(N\le4n^{9/7}d^{4/7}\). Substitution of (8) in (4) gives (1).

## 7. Application

If \(d=o(n^{2/45})\), both terms in (1) are \(o(n^2)\), since \(d^{45}=o(n^2)\) and \(d^{95}=o(n^5)\). Remove line components, nonreal components, singularities, intersections and vertices at centres of circular components at cost \(O(d^2)\) vertices from a degree-\(d\) cover. The real points on a nonreal component occur among its intersections with the conjugate. The estimate (1) applies directly to the remaining union.

In particular, for a cover of \(n-o(n)\) vertices, §3 of algebraic_arcs.md now applies with \(d=o(n^{2/45})\). At the noncircular pins the simultaneous bound on the other losses leaves the half-count only if \(o(n)\) points lie on the noncircular components. Thus the circle-cover argument suffices to finish that restricted asymptotic result. The same estimate also handles the losses at circular pins involving a circular target layer and a different layer in the average version.

This note gives a bound for algebraic components. By itself it places no bound on the degree needed to cover a hypothetical exceptional polygon. It leaves the all-orders problem open.
