# Vertices covered by circles and the exact half bound

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research draft, 13 December 2026. The assertions below concern [Erdős problem 982](https://www.erdosproblems.com/982). These are restricted results. The unrestricted conjecture remains open in this draft. The arguments have not been independently reviewed. No claim of priority is intended.

Write \(D(p)=|\{|p-q|:q\in P,\ q\ne p\}|\) for \(n\) vertices \(P\) of a strictly convex polygon. Call a vertex good when \(D(p)\ge\lfloor n/2\rfloor\).

**Theorem 1.** Suppose \(a\) vertices lie on one circle and \(b=n-a\) lie off it. There is a good vertex if
\[
 a\ge 2b-1,\qquad
 a(b+1+(n\bmod 2))> 2b^2+42b.
\]
In particular \(a\ge 2b+40\) suffices.

**Theorem 2.** There are absolute constants \(\epsilon>0\) and \(n_0\) with the following property. If \(n\ge n_0\) and at least \((1-\epsilon)n\) vertices can be covered by at most \(\epsilon n^{2/9}\) circles, there is a good vertex. The radii and centres are arbitrary and can depend on \(n\).

The proof of Theorem 2 uses an incidence estimate only to find a rigid structure with relatively few missing or additional points. Exact counting on this structure removes the error at the half threshold. A version with exponent \(1/7\) uses just the earlier unbalanced incidence theorem of Raz, Sharir and de Zeeuw.

## 1. A cyclotomic bound

We use [Beukers and Smyth, *Cyclotomic points on curves*, §4.1](https://webhomes.maths.ed.ac.uk/~chris/preprints/beukers_smyth.pdf). For a nonzero complex Laurent polynomial in two variables with Newton polygon of area \(V\), the number of zeros with both coordinates roots of unity is at most \(22V\), unless the zero set contains a one-dimensional torsion coset. For checking the exception one can substitute \(u=\alpha t^i,\ v=\beta t^j\), with \(\alpha,\beta\) roots of unity, \(i,j\) integers not both zero, and test for identical vanishing.

Let pins \(p=R u\) and ordinary targets \(q=S u v\) lie on two possibly equal concentric circles, where \(u,v\) are roots of unity and \(R,S>0\). An extra point \(x\ne0\) with \(|x|\ne S\) gives
\[
  |p-x|=|p-q|\quad\Longrightarrow\quad
  R(\bar x u + x/u)-RS(v+v^{-1})+S^2-|x|^2=0. \tag{1}
\]
The Newton polygon has area 2. If exactly one of \(i,j\) is zero, the nonconstant terms cannot cancel. If both are nonzero the constant term cannot cancel. Thus (1) gives at most 44 pairs \((u,v)\). In particular there are at most 44 pins. If \(v\ne\pm1\), the two roots \(v,v^{-1}\) count separately even when just one of the corresponding targets is present.

## 2. One large circle

Normalise the circle to the unit circle. Write \(A\) for the \(a\) vertices on the circle and \(B\) for the remaining \(b\). Assume no pin is good. We can suppose \(b\ge1\), since distances on a circle have multiplicity at most two. If the origin belongs to \(B\), a line strictly supporting the polygon there puts \(A\) in an open semicircle. Its first vertex along that semicircle sees \(a-1\) distinct distances in \(A\), sufficient since the hypotheses imply \(a\ge b+2\). We may therefore assume the origin is absent.

At \(p\in A\) let \(s_p\) be the number of distances occurring just once to the other points of \(A\). The number \(D_A(p)\) of distances seen in \(A\) satisfies \(2D_A(p)=a-1+s_p\). Hence \(s_p\le b-1-(n\bmod2)<a/2\).

All angles in \(A\) differ by rational multiples of a full turn. To see this, take their classes in the rational vector space \(\mathbb R/\mathbb Q\), measuring angles in turns. If these are not all equal, choose a rational linear functional on their finite-dimensional span distinguishing two classes. Of the two nonempty extremal level sets, choose one of size at most \(a/2\). For \(p\) there, a pair \(x,y\in A\) at equal distance from \(p\) has angles summing to twice the angle of \(p\) modulo one turn. Both must be at the same extreme as \(p\). Every point outside this level set is singleton, a contradiction. Rotate so all points of \(A\) are roots of unity.

Let \(U_p\) count distance values shared by the lists from \(p\) to \(A\setminus\{p\}\) and to \(B\). Let \(I_p\) count unordered pairs from \(B\) equidistant from \(p\). The full list gives
\[
 D(p)\ge (a-1+s_p)/2+b-I_p-U_p,
 \qquad 2I_p+2U_p-s_p\ge b+1+(n\bmod2).
\]
Each pair in \(B\) has at most two pins on the circle, so \(\sum I_p\le b(b-1)\). For each shared value choose one point of \(B\) witnessing it. With \(R=S=1\), (1) gives two cyclotomic solutions for each chosen witness unless the corresponding target is antipodal, when there is just one. The antipodal target is itself singleton, and \(v=1\) would give zero distance. Thus \(\sum(2U_p-s_p)\le44b\). Summing the last inequality for \(D(p)\) now contradicts the hypothesis of Theorem 1.

## 3. A stable two-ring configuration

Consider a regular grid of \(2d\) slots about the origin with angular increment \(\gamma=\pi/d\). Use radius \(U\) on one parity and radius \(V\) on the other, with \(U\ge V>0\). Let \(Q\) denote the resulting \(2d\) points. Suppose
\[
 \delta=|Q\setminus P|,\qquad e=|P\setminus Q|,\qquad
 d\longrightarrow\infty,\quad \delta+e=o(d).
\]
Then for all sufficiently large \(d\), \(P\) contains a good vertex.

Indeed, some three consecutive slots with the middle of radius \(V\) are occupied by their points of \(Q\), since at most \(3\delta\) of the \(d\) triples fail. The origin lies inside the convex hull of the retained points of radius \(U\), whose largest angular gap is \(o(1)\). Extremality of the middle vertex then gives \(V>U\cos\gamma\).

Choose as pins the retained vertices of radius \(U\) on its designated parity if \(d\) is even, and of radius \(V\) on its parity if \(d\) is odd. There are at least \(d-\delta\) such pins. For each, the exact angular antipode in the full grid has radius \(U\), and therefore is uniquely farthest in \(Q\). For any pin of radius \(r\), an equality with two different target radii \(U,V\) at unsigned angles \(\alpha,\beta\in[\gamma,\pi-\gamma]\) would imply, with \(c=\cos\gamma\),
\[
 |\cos\alpha-\cos\beta|
 =\frac{U-V}{U}\left|\frac{U+V}{2r}-\cos\beta\right|
 \le (1-c)(1+1/c).
\]
But these angles are distinct grid multiples of opposite parities. Their cosine gap is at least \(\cos\gamma-\cos(2\gamma)=(1-c)(1+2c)\), greater for \(d\ge5\). Equal radii cause no difficulty. Thus every selected pin sees precisely \(d\) values in the full grid, grouped into reflected pairs and one antipode.

Count losses over the selected pins. Removing \(\delta\) grid points loses at most \(\delta\) antipodes and at most \(2\binom\delta2\) reflected pairs in total, by the two possible intersections of a bisector with the pin circle. Each added point \(x\) can tie a grid value at at most 88 pins. For a target radius different from \(|x|\) use (1), after rotation to a root-of-unity grid. If \(|x|\) equals a target radius, equality to a grid target on that radius would put \(x\) at that target or its reflection, both in \(Q\). The origin is interior and cannot be an added vertex. Duplicate distances among added points cost at most \(2\binom e2\) in total over the selected pins. Hence some selected pin satisfies
\[
 D(p)\ \ge\ d+e-\frac{\delta^2+88e+e(e-1)}{d-\delta}. \tag{2}
\]
The target is \(\lfloor(2d-\delta+e)/2\rfloor\). For \(\delta+e>0\) the fraction in (2) is \(o(\delta+e)\) uniformly, and the margin before the subtraction is at least \((\delta+e)/2\). With zero changes the result already follows. This proves the stability assertion.

## 4. Triples on distinct target circles

Take any three positive-radius circles \(C_0,C_1,C_2\), where \(C_1\ne C_2\) and \(C_0\) is allowed to equal either one. For finite sets of points \(Z,X,Y\) on them respectively, put \(l\le m\le h\) for their sizes in increasing order. The number of triples \(p\in Z,x\in X,y\in Y\) with
\[
 |p-x|^2=|p-y|^2
\]
is
\[
 O\big((lmh)^{4/7}+m h^{1/2}+h\big), \tag{3}
\]
with an absolute constant. We include the \(h\) term to cover special fibres.

We use the unbalanced real incidence bound of [Solymosi and Zahl, Theorem 1.4](https://arxiv.org/pdf/2211.13294), with the exceptional local additive condition as in [Raz, Sharir and de Zeeuw, Theorem 1.1(ii)](https://arxiv.org/pdf/1504.05012). The needed form and a justification via their incidence argument are given in the appendix. The following verification of nondegeneracy is important when radii and centres vary.

Give the circles rational parameters, avoiding poles on the given finite sets. One can use \(((1-t^2)/(1+t^2),2t/(1+t^2))\) on the unit circle with shifts, rotations and dilations. Use lowercase \(z,x,y\) also for the corresponding parameters. The equation becomes
\[
 F=A(z,x)-B(z,y)=0,
\]
where \(A,B\) are rational squared distances over the complex numbers, using the bilinear extension of the real squared norm. After clearing denominators the degree is bounded by an absolute constant. In the verification one may change each parameter independently by a complex fractional linear map. In particular on a circle one may use the complex phase variable \(w\ne0\), with unit direction
\(((w+w^{-1})/2,(w-w^{-1})/(2i))\).

For generic \(z\), both \(A(z,\cdot)\) and \(B(z,\cdot)\) have the form \(c_0+c_1 w+c_2/w\) with \(c_1c_2\ne0\). These degree-two rational functions have two simple critical points and two distinct finite critical values. For a real pin \(p=p(z)\) away from the centres these values are
\[
 (|p-O_i|\pm r_i)^2,\qquad i=1,2,
\]
where \(O_i,r_i\) are the corresponding centres and radii. The two unordered pairs of critical values cannot agree generically. Equality of their means would say
\[
 |p-O_1|^2+r_1^2=|p-O_2|^2+r_2^2
\]
identically on \(C_0\), forcing \(O_1=O_2\) and \(r_1=r_2\).

Choose a generic unmatched critical value \(b(z)\) of \(B\). The quadratic equation in \(y\) after multiplication by \(y\) has discriminant proportional to the product of \(A(z,x)\) minus each critical value of \(B\). The factor \(A(z,x)-b(z)\) has simple zeros, shared with no other factor. Consequently the discriminant is not a square in \(\overline{\mathbb C(z)}(x)\). This proves irreducibility over the generic pin. The leading and constant coefficients in the phase variable \(y\) are nonzero and independent of \(x\). Thus clearing denominators leaves a single irreducible component on the parameter domain apart from possible exceptional pin fibres. At any real pin the two squared distances cannot both be identical constants with the same value, since the two target circles are distinct. There is no such real vertical component. Coordinate poles from the choice of parametrisation can be discarded. All three variables occur, as is also clear from the derivative test below.

At a generic critical point \(y=y(z)\) of \(B\) with value \(b(z)\), take a root \(x=x(z)\) of \(A(z,x)=b(z)\). Then
\[
 F_y=0,\qquad F_{yy}\ne0,\qquad F_x\ne0,\qquad F_{zy}\ne0.
\]
For the last assertion, the critical direction runs along the line from \(O_2\) to \(p(z)\). This line varies nontrivially with \(z\) on a circle. Differentiate \(B_y(z,y(z))=0\) and use \(B_{yy}\ne0\). We can also arrange \(F_z\ne0\). Of the two distinct local branches \(x(z)\), at least one is nonconstant. Otherwise two fixed distinct points would be equidistant from all pins on \(C_0\), which would put the circle on a line. The same argument works for complex points, by nondegeneracy of the bilinear form. Differentiate \(F(z,x(z),y(z))=0\) on the nonconstant branch to get \(F_z=-F_x x'(z)\ne0\) generically.

A local additive representation in three separate analytic parameters on a generic patch would force \(F_x/F_z\) on the surface to be a function of \(x\) divided by a function of \(z\). On a graph \(y=y(z,x)\), writing \(L=\log(F_x/F_z)\), this implies the rational identity
\[
 D_zD_x L=0,\qquad D_i=\partial_i-(F_i/F_y)\partial_y.
\]
The identity would extend to the irreducible surface after clearing denominators. Near our critical point take a local analytic logarithm. There \(L_y=-F_{zy}/F_z\ne0\), because \(F_{xy}=0\). But
\[
 F_y^3 D_zD_x L\big|_{F_y=0}=-F_xF_zF_{yy}L_y\ne0.
\]
This is the product-rule term obtained by differentiating \(1/F_y\) in \(D_xL\) along \(-F_z\partial_y/F_y\). All other terms vanish after multiplication and restriction. The contradiction excludes the additive exception. Multiplication of \(F\) by a denominator does not affect the ratio \(F_x/F_z\) on the surface, and separate parameter changes preserve the additive condition. This proves (3).

## 5. Almost all pins give approximate reflections

Suppose Theorem 2 false. By taking \(\epsilon\) tending to zero and \(n_0\) tending to infinity there would be a sequence of counterexamples with \(n\to\infty\) in which \(k=o(n^{2/9})\) distinct circles cover \(n-o(n)\) vertices. Assign each covered vertex to just one of its circles. Write \(A_i\) for the resulting nonempty layers of sizes \(a_i\), \(N=\sum a_i=n-o(n)\). Use as pins the covered vertices other than the at most \(k\) circle centres.

For a pin \(p\), let \(J_p\) count equidistant pairs of covered targets assigned to different circles, excluding \(p\) itself. Sum (3) over the pin layer and the two distinct target layers. Hölder's inequality gives
\[
 \sum_p J_p
 \ll k^{9/7} n^{12/7} + k^{3/2}n^{3/2} + k^2 n
 =o(n^2). \tag{4}
\]
Indeed the first term follows by cubing \(\sum a_i^{4/7}\), and the second follows by bounding the sum of \(m\sqrt h\) by a constant times \(k(\sum a_i)(\sum\sqrt{a_i})\), considering all permutations. Alternatively the unbalanced Theorem 1.2 of Raz, Sharir and de Zeeuw gives \(O(k^{7/6}n^{11/6}+k^{3/2}n^{3/2}+k^2n)\), sufficient for \(k=o(n^{1/7})\).

Let \(m_i(p)\) count elements of \(A_i\) whose reflections across the line \(pO_i\) are absent from \(A_i\). Distances to a single layer have multiplicity at most two and every such missing reflection contributes a singleton. A pin in the layer reflects to itself and is omitted from its distance list. Merging all lists loses at most \(J_p\) distinct values. Thus
\[
 2D(p)\ge N-1+\sum_i m_i(p)-2J_p.
\]
Since all pins fail, (4) implies \(\sum_{p,i}m_i(p)=o(n^2)\).

Choose \(\eta\to0\) slowly enough that \(\sum_{p,i}m_i(p)\le\eta^3 n^2\). Discard layers with \(\sum_p m_i(p)>\eta^2 n a_i\). They have total size at most \(\eta n\). For each remaining layer all but at most \(\eta n\) pins satisfy \(m_i(p)\le\eta a_i\).

For one such layer of size \(a\), measure phases in turns about its centre. Let \(T\) consist of the doubled phases of these pins in \(\mathbb R/\mathbb Z\). Each doubled phase describes one line, containing at most two vertices by strict convexity. Hence \(|T|\ge n/2-o(n)\). Composing two corresponding reflections gives a shift \(u\in T-T\) preserving at least \((1-2\eta)a\) elements of the layer. The sum of the overlap counts over all shifts is \(a^2\), by counting ordered pairs. It follows that
\[
 a\ge(1-2\eta)|T-T|\ge n/2-o(n).
\]
These estimates hold uniformly. There are one or two remaining layers. A single one has \(n-o(n)\) vertices, impossible by Theorem 1.

## 6. Two large layers

Both remaining layers have size \(n/2+o(n)\). Choose the common set of \(n-o(n)\) pins satisfying both reflection estimates. For each layer form \(T\) as before using just these pins. The same overlap bound shows
\[
 n/2-o(n)\le |T|\le |T-T|\le n/2+o(n).
\]
Consequently \(H=T-T\) is a finite subgroup. Indeed, for a finite set with \(|T-T|<3|T|/2\), every difference \(u\in T-T\) gives \(|T\cap(T+u)|>|T|/2\) by intersecting two translates \(T-t,T-t'\subset T-T\). Two such intersections in \(T\) must meet, showing that all differences of differences again belong to \(T-T\).

Write \(d=|H|=n/2+o(n)\), so \(H\) is the group of shifts by integer multiples of \(1/d\). About the given centre, all common pins have doubled phases in a coset of \(H\). Almost all points of this layer lie in a single coset of \(H\) in their original phases. In fact if \(s_j\) denote the counts by coset, the overlap estimates give
\[
 a\max_j s_j\ge \sum_j s_j^2\ge d(1-2\eta)a=(1-o(1))a^2.
\]
Thus the layer contains all but \(o(n)\) slots of a regular \(d\)-gon, and has just \(o(n)\) other points.

The two centres must coincide. Otherwise normalise the first layer to radius 1 and rotate its large coset to roots of unity \(u\). Write \(b\ne0\) for the second centre. At \(n/2-o(n)\) common pins of this first coset, the doubled phase around \(b\) belongs to a fixed unit multiple \(\lambda\) of the roots of unity. Hence
\[
  u-b-\lambda v(u^{-1}-\bar b)=0
\]
for roots of unity \(u,v\). Its Newton polygon has area 1. When \(|b|\ne1\) the torsion coset exception of Section 1 is impossible. Indeed if \(u\) is constant and \(v\) varies it would require \(u=b\). If \(u=\alpha t^i\) with \(i\ne0\) and \(v=\beta t^j\), then matching the exponents \(\{i,0\}\) to \(\{j-i,j\}\) requires \(j=i\), and matching the coefficients gives \(|b|=1\). So there would be at most 22 such pins unless the second centre is on the first circle. Interchange the roles to see that each centre must be on the other circle. The radii then equal the separation of the centres. The near-full regular polygon on the second circle contains the disk of half its radius about its centre for large \(n\), while a retained point of the first regular polygon is at distance \(o(1)\) times this radius from that centre. This violates extremality.

With a common centre the two sets \(T\) coincide, so the subgroup \(H\) and its order \(d\) are shared. The common pins are on a grid of \(2d\) rays, since their doubled phases are in one coset of \(H\). Each of the large original phase cosets coincides with one parity of these rays, since both have common pins. They must be different parities. The origin is interior by either near-full polygon, so at most one vertex lies on any ray. The two circles are distinct. We have reached the configuration of Section 3 with \(\delta+e=o(d)\). Equation (2) gives a good pin, the final contradiction.

## Appendix. Incidence estimate used in Section 4

Here are details of the proximity argument for (3), to specify precisely the exceptional condition and the treatment of special fibres. This is the method of [Solymosi and Zahl](https://doi.org/10.1016/j.jcta.2023.105813) with the structural input from [Raz, Sharir and de Zeeuw](https://arxiv.org/pdf/1504.05012) (RSZ).

Let \(G(a,b,c)\) be the irreducible bounded-degree polynomial after parametrisation, permuting the sets to sizes \(l\le m\le h\) in this order. The polynomial depends on all three variables and fails the additive condition RSZ Theorem 1.1(ii). Use real choices of the circle parameters. Clearing real denominators gives a real defining polynomial up to a scalar, by uniqueness of the irreducible component on the parameter domain. Write \(M\) for its triple count.

Remove any triples in a fibre where fixing two parameters makes the polynomial identically zero in the third. There are \(O(1)\) exceptional ordered pairs in each of the three coordinate planes. Indeed the coefficients as a polynomial in the omitted variable have no common nonconstant divisor, so their common zero set in the other two variables is finite of bounded size by Bézout. This removes \(O(h)\) triples. Now each pair determines \(O(1)\) choices of the third parameter.

For a pair \((a,a')\) consider the curve of pairs \((b,b')\) obtained by eliminating the common \(c\) from \(G(a,b,c)=G(a',b',c)=0\), using the Zariski closure of the projection. The dual construction interchanges \(a\) and \(b\). By RSZ Lemma 2.3 and Proposition 2.5, there are exceptional algebraic sets of bounded degree in each pair plane. Outside them these curves and dual curves have bounded degree, and no component occurs in more than a bounded number of the curves, or dually of the dual curves. The latter statement is the exclusion of popular components in that proposition. Remove from each individual parameter set any coordinates giving a whole vertical or horizontal line in its exceptional pair set. There are \(O(1)\) such coordinates, costing \(O(h)\) further triples. Each remaining coordinate has just \(O(1)\) forbidden partners in either order, by intersection with a line. Forbid equal partners as well.

If \(M=O(h)\) the estimate follows. Otherwise a fixed positive fraction of the triples remain. For each \(c\) the real curve \(G(a,b,c)=0\) splits into boundedly many monotone pieces and isolated points, with vertical and horizontal components already removed from consideration. This follows by using square-free factors and cutting at singularities, critical points of the projections, and intersections with other factors, all bounded in terms of the degree. Select a longest monotone piece in terms of the retained triples, or a single isolated point if necessary. On that piece take a positive fraction with no two coordinates forming a forbidden pair in either plane. This is possible by the bounded degree of the graph of forbidden partners and strict monotonicity. Order the selected points along this piece. Over all \(c\), the consecutive pairs number \(\gg M\), since at most \(h\) end effects are lost, taking the implicit cutoff for \(M/h\) sufficiently large.

The sum of gaps in the ordered-set indices of the \(a\)'s is at most \(lh\), and likewise it is at most \(mh\) for \(b\)'s. Thus \(\gg M\) pairs have both gaps bounded by constant multiples of \(lh/M,mh/M\) respectively. They give incidences between
\(O(l^2h/M)\) indexed curves and \(O(m^2h/M)\) points. Each incidence accounts for \(O(1)\) values of \(c\) by the fibre removal.

For clarity, use just incidences with an actual common \(c\). For any curve index, only \(O(1)\) other indices can share a component by the preceding RSZ assertion. All other pairs meet in \(O(1)\) points. For any point only \(O(1)\) other points can share more than \(O(1)\) actual incident indices, by the dual assertion and Bézout. Colour each of these two bounded-degree conflict graphs with \(O(1)\) colours, as in the proof of RSZ Theorem 4.3. On each pair of colour classes the ordinary real plane incidence estimate applies to the specified incidences. Equivalently, split each curve into boundedly many simple arcs, join consecutive specified points on each arc, and apply the crossing lemma. The graph has bounded edge multiplicity by the dual condition, \(O(1)\) lost endpoints per curve, and at most a constant times the square of the number of curves in crossings by Bézout. A nonspecified point on an arc can be bypassed by local perturbation, charging any new intersection to that pair of curves at the point. Isolated points and singularities cost \(O(1)\) per curve. This gives
\[
 M\ll (lmh/M)^{4/3}+m^2h/M,
\]
which proves (3) with the discarded \(O(h)\) term.

## Limitations

Theorems 1 and 2 do not imply that a putative counterexample has a sparse cover by circles. In particular, these results alone give no conclusion about unrestricted polygons on no prescribed curves. Neither theorem asserts that every vertex is good. The external algebraic and incidence theorems are used as published results and are not computer-verified here.
