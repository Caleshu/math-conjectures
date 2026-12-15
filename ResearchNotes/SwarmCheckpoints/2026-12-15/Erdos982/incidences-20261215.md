# Two additional incidence estimates for the average-distance problem

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This supplements asymptotic.md, algebraic_arcs.md, free_targets.md and audit-composition-20261215.md in this folder. The intended application is average-20261215.md. All density estimates here are asymptotic and uniform in changing curve coefficients when degrees are fixed.

Let \(P\) consist of the \(n\) vertices of a strictly convex polygon along a sequence with \(n\to\infty\). Let \(A\subset P\) have
\[
 \max_{G\ne0,\ \deg G\le D}|A\cap Z(G)|=o(n) \tag{1}
\]
for every fixed \(D\). Let \(B_0,B_1\) be subsets of \(P\setminus A\) on absolutely irreducible real plane curves \(\Gamma,\Lambda\) of bounded degrees, carrying smooth real arcs and not lines. The curves need not be distinct. Only triples of pairwise distinct points count.

## 1. A free target and a target on a curve

**Lemma 1.** The number of triples
\[
 p\in B_0,\quad y\in B_1,\quad x\in A,\qquad |p-y|=|p-x|
\]
is \(o(n^2)\).

**Proof.** Use real local parameters \(s,t\) from generic linear projections on \(\Gamma,\Lambda\), chosen injective on the respective finite samples. Write \(p=p(s)\) and \(y=y(t)\). The parameter \(x\) is the unrestricted plane point. For fixed \(x\ne y\), there are boundedly many pins \(p\) for each \(y\), by intersection with a perpendicular bisector. Thus all \(x\) on either curve can be discarded using (1). For any remaining \(x\) and fixed \(p\), the circle with centre \(p\) through \(x\) meets \(\Lambda\) in boundedly many points, since \(x\notin\Lambda\). These bounds hold also on the complex curves at the sampled real \(x\). Removing the boundedly many singular or critical projection points on either curve costs \(O(n)\) incidences.

Write
\[
 F(x,s,t)=|p(s)-x|^2-|p(s)-y(t)|^2.
\]
The total incidence on these smooth arcs is smooth, since \(F_x=2(x-p)\ne0\). The critical values of projection to \(x\) have dimension at most one by Sard's theorem and semialgebraicity. Their complexity is uniformly bounded by elimination. They contain only \(o(n)\) points of \(A\), by (1) applied to a nonzero bounded-degree polynomial vanishing on that lower-dimensional semialgebraic set. Discard them. At every remaining fixed \(x\) the fibre is a smooth curve, and neither individual parameter projection is constant on any subarc, by the finite fibre bounds above. The projections have boundedly many critical points in total, by real analytic semialgebraicity with bounded complexity. This justifies working at noncritical points where \(s=f_x(t)\) is a local analytic diffeomorphism.

Assume there are \(\gg n^2\) remaining triples. Apply the composition and rank argument of asymptotic.md, §§1.1–1.2, with the following roles.

* The parameter set is \(A\) in the plane.
* The input of the local function is the target parameter \(t\) on \(\Lambda\).
* Its **output** is the pin parameter \(s\) on \(\Gamma\).

Here are the exact counting and selection steps being used. A positive quadratic number of distinct parameter pairs \(x,x'\) share a positive linear number of output samples, by the bounded multiplicities and Cauchy–Schwarz. Their composed relations \(f_x(t)=f_{x'}(t')\) give bounded-degree irreducible plane curves in \(t,t'\), with a rich component on a genuine composition arc for each pair. The affine composition has dimension at most one by the two finite fibre bounds. There are only \(O(n)\) available rich irreducible curves, by the monotone grid-window count in audit-composition-20261215.md. The semialgebraic relation of normalised components admitting a noncritical composition arc has bounded finite fibres over \(x,x'\). A constant-rank piece projecting to dimension less than four over the parameter pair accounts for \(o(n^2)\) pairs by (1) on successive fibres. A four-dimensional piece of rank at least three over the component parameter has at most one-dimensional fibres there, hence \(o(n)\) actual pairs per component, again by (1). What remains gives a local smooth choice of the composition component of differential rank at most two over an open product of parameter boxes. The noncritical branches can be fixed on a smaller product with one common output interval, using the same selection as in the cited audit.

At fixed \(t\) implicit differentiation at \(x\) gives a vector field
\[
 V_x(s)=\nabla_x f_x(t)\big|_{t=f_x^{-1}(s)}
       =\frac{p(s)-x}{p'(s)\cdot (y(t)-x)}
       \quad\text{at }t=f_x^{-1}(s).
\]
For two parameters in their boxes, the four scalar functions in \(V_x,V_{x'}\) span a space of dimension at most two. Indeed each parameter variation in the kernel of the polynomial selection fixes the input-to-input composition to first order, giving \(V_x\cdot dx=V_{x'}\cdot dx'\) throughout the interval. There are at least two independent such variations. For each individual parameter the scalar span has dimension two, since the arc \(p(s)\) is not on a line through \(x\). Fixing the second parameter gives a single two-dimensional space of functions for all first parameters.

Choose four values of \(s\) on that arc giving four points \(p_1,\ldots,p_4\) with no three collinear, possible by irreducibility. The projective cross ratio of the four directions \(V_x(s_j)\) must be independent of \(x\) in an open set. Indeed each pair of scalar functions is an invertible linear change of one common basis. The directions are those of \(p_j-x\). Their cross ratio is, up to the choice of ordering,
\[
 \frac{\det(p_1-x,p_3-x)\det(p_2-x,p_4-x)}
      {\det(p_1-x,p_4-x)\det(p_2-x,p_3-x)}.
\]
It cannot be constant. The four affine linear factors have distinct zero lines. This proves the lemma. \(\square\)

## 2. A pin on a curve and two free targets

Choose a counterclockwise supporting unit tangent \(\tau_x\) at every vertex. For any fixed \(\epsilon>0\) call an ordered pair \((p,x)\) nonnormal if
\[
 |(x-p)\cdot\tau_x|\ge\epsilon |x-p|.
\]

**Lemma 2.** The number of nonnormal ordered pairs \(p\in B_0,x\in A\) such that \(|p-x|=|p-y|\) for some \(y\in A\setminus\{x\}\) is \(o(n^2)\).

**Proof.** Suppose the count is \(\gg n^2\). The rank and block argument of free_targets.md, §3 applies with the cyclic list of \(B_0\) for pins, the cyclic list of \(A\) for first targets, and all sorted ranks taken just in \(A\) for a fixed pin. Explicitly, select disjoint adjacent pairs within tied classes using the two parities, orienting towards a nonnormal first target. A positive fraction of incidences is retained. Over the cyclic list of pins, total absolute target-rank changes are \(O(n^2)\) by the two intersections with a bisector and the inversion bound. In disjoint blocks of \(L\) pins, replacing the pin by its block's first pin changes each of the relevant ranks by \(O(L)\) outside an arbitrarily small fixed fraction of incidences. For each first target only \(O_\epsilon(1)\) pin blocks have large angular variation or cross the cut at that target. After discarding them, nonnormality persists with \(\epsilon/2\) at the reference pin. These eligible first targets lie on \(O_\epsilon(1)\) monotone lists of distances from the reference pin, by the tangent and radial angle subdivision in §3. Thus the sum of their rank spans in disjoint first-target blocks of \(L\) is \(O_\epsilon(n)\) per reference pin. Removing the block pairs with unusually large span leaves \(\gg n^2/L^2\) block pairs with \(\gg L^2\) selected matches and all the second targets in one interval of \(O(L)\) reference ranks. Some second target is used at \(\gg L\) pins in each such pair.

Fix \(m>\max(2\deg\Gamma,3)\) and take \(L\) sufficiently large but fixed. Pigeonhole the positions of \(m\) distinct pins and their first targets. As in free_targets.md, §4, subtract the squared-distance equations at the first three pins to recover the common second target \(w(s,t)\) rationally from a pin tuple \(s\) and a first-target tuple \(t\). Clear denominators, which are nonzero on actual tuples by strict convexity. The product selection by dimension drop in that section gives irreducible varieties \(S,T\) of bounded degree supporting \(\gg n^2\) actual block pairs, with rational identities on \(S\times T\)
\[
 |w(s,t)-p_i(s)|^2=|q_i(t)-p_i(s)|^2,\qquad 1\le i\le m. \tag{2}
\]
Take just the used coordinates in the tuples. Start the selection inside \(\Gamma^m\) on the pin side, so all \(p_i(s)\) lie on \(\Gamma\). The \(q_i\) are dominant onto the plane by (1). The identities hold for the complexified squared norm on algebraic opens. Real points are Zariski dense as in the cited selection, or one may perform the following differential argument over the complex numbers.

**Dominance in the pin tuple.** Fix an actual first-target tuple \(t\) with \(\gg n\) neighbours in the selected pairs. Their points \(w(s,t)\) give \(\gg n\) distinct members of \(A\). Indeed for any fixed output the first pin lies on the bisector of that point and the fixed \(q_1(t)\), which are distinct at the actual matches. There are at most two such vertices, and the pin blocks are disjoint. If the rational map \(w(\cdot,t)\) on \(S\) were not dominant its image closure would lie in a plane curve of bounded degree by elimination, contrary to (1). Its denominator is nonzero at actual pin tuples, so the specialisation is defined. By characteristic zero this dominance gives
\[
 \operatorname{rank}D_s w(s,t)=2
\]
generically, first on that slice and hence on the product by a nonzero minor. Also \(w(s,\cdot)\) is nonconstant for generic \(s\) by (2) and dominance of \(q_1\).

**Differential comparison.** Take generic \(s,t,t'\) in the smooth domains and put \(W=w(s,t), W'=w(s,t')\). They differ. Let \(J=D_s w(s,t)\) and \(J'=D_s w(s,t')\) on the same tangent space of \(S\). Differentiating (2) in \(s\) gives
\[
 J^{T}(W-p_i)=(D_s p_i)^{T}(W-q_i(t))
\]
or in differential notation
\( (W-p_i)\cdot dW=(W-q_i(t))\cdot dp_i\).
The left covector is nonzero because \(J\) has rank two and \(W\ne p_i\). Since each pin moves on a curve, it spans the one-dimensional image of \((D_s p_i)^T\), independent of \(t\). The corresponding covector at \(t'\) spans the same line. For \(i=1,2\) the two resulting lines are independent, because \(W,p_1,p_2\) are not collinear generically. The determinant is nonzero on the actual tuples by convexity. Consequently the injective linear maps \(J^T,(J')^T\) have the same two-dimensional image. Write \((J')^T=J^T M\) with \(M\) invertible. We obtain
\[
 \det(W-p_i,M(W'-p_i))=0
 \quad(1\le i\le m). \tag{3}
\]
This says the pins lie on a conic, allowing degeneracies. The polynomial in the variable \(P\) given by \(\det(W-P,M(W'-P))\) is not zero identically. Its quadratic part could vanish identically only for a scalar matrix \(M\), in which case the linear part is nonzero since \(W\ne W'\). As the generic pins are distinct and \(m>2\deg\Gamma\), Bézout forces this conic to contain \(\Gamma\). The pin curve is nonlinear and irreducible, so it must itself be the conic. But the conic contains \(W\), forcing \(w(s,t)\in\Gamma\) generically, contrary to dominance in \(s\). \(\square\)

## 3. A useful frequency observation and combined consequences

In the local additive alternative of algebraic_arcs.md, suppose the pin arc is nonlinear and at least one target arc lies on a circle. The argument giving exponential polynomials with imaginary exponents in §§1.1–1.2 there uses only nonlinearity of the pin, and is valid even for a circular pin. A complex exponential polynomial of constant modulus on a real interval, of that form, has only one frequency with a constant coefficient. Indeed extend the squared norm identity by analyticity. The zero-frequency sum of squared polynomial moduli forces all coefficient polynomials to be constant, and two or more frequencies would give a nonzero largest difference frequency. After subtracting its centre the circular target thus has just one frequency \(H\ne0\).

The squared-distance expansion on that side as a function of the target parameter has only frequencies \(0,\pm H\) with constant coefficients in the target parameter. The same must hold before translation on the other side, since a translation preserves the degree at each frequency and the zero polynomial condition. Independence of \(1,p_1(t),p_2(t)\) for the pin then requires both coordinates and the squared norm of the other target to have only these same three frequencies with constant coefficients. The two signed nonzero frequencies cannot both occur in its complex coordinate, or the norm would have frequency \(2|H|\). It too parametrises a circle. Comparing the constant terms of the two squared distances gives
\[
 |C_1|^2+R_1^2-2p\cdot C_1
  = |C_2|^2+R_2^2-2p\cdot C_2.
\]
Nonlinearity forces equal centres and radii. In particular the incidence bound in algebraic_arcs.md, §2 applies to any nonlinear algebraic pin curve when one target curve is a circle and the other target curve is different.

For the decomposition \(P=A\sqcup B\) of asymptotic.md, §2, let \(B\) denote its union of positive-density bounded-degree layers, separated by a diagonal subsequence as in that note. The following consequences are used in average-20261215.md.

1. At pins \(p\in B\), the number of classes mixing \(A\) and \(B\) targets is \(o(n^2)\) in total by Lemma 1.
2. At pins anywhere in \(P\), the number of nonnormal incidences of repeated targets \(x\in A\) is \(o(n^2)\) for each fixed angular threshold. At \(A\) pins this is the result in free_targets.md. At \(B\) pins, for an \(A\) companion use Lemma 2. For a \(B\) companion one may count mixed triples by Lemma 1 on fixed layers. To control the tail without counting all triples, a class mixed with a tail target can be charged once to that target at that pin if it contains only one \(A\) target. If it contains at least two, it is already handled by Lemma 2. The number of possible incidences at tail pins is at most \(n\) times their number.
3. At pins of \(A\), all losses from merging \(B\)-target lists except within the same circular layer total \(o(n^2)\), by asymptotic.md, §1. At pins of \(B\), losses from any such merger involving a circular target layer and a different layer are \(o(n^2)\) by the frequency observation above and the incidence theorem. At noncircular algebraic pins the same conclusion holds for all mergers except within one circle, by algebraic_arcs.md.

In each use of layers keep a fixed initial segment first. Membership of a pin at the centre of a fixed circular layer may cost an entire row, which is negligible. For counting classes or distance losses a tail of arbitrarily small limiting mass costs at most that mass times \(n^2\) in each relevant role, up to a fixed factor. Then let the initial segment grow. The nonnormal conclusion also holds for some angular threshold \(\epsilon_n\downarrow0\) by a diagonal choice. None of these results provides an effective finite cutoff.
