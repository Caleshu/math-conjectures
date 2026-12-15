# Ten centres and a mixed collision estimate

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. Use moving-centres-20261215.md with the stated dependencies. This extends the estimates for sparse targets to ties witnessed by the other target. The conclusion concerns pairs of vertices, not triples with multiplicity. It gives no all-orders numerical threshold.

## 1. Ten centres suffice

In the first lemma of moving-centres-20261215.md, it suffices to have ten distinct first centres with no three collinear. The conclusion is again a similarity taking each first centre to the corresponding second one.

Indeed the proof gives a polynomial \(P_x(a)\) of degree at most three through all ten centres and vanishing to order at least two at \(a=x\). Suppose one of these polynomials \(P_0\) is nonzero. Every nonzero \(P_x\) must share with \(P_0\) a nonlinear irreducible factor over the complex numbers. Otherwise the common divisor consists of lines, say of total degree \(j\) including repetitions. Each line contains at most two of the ten points. After removing the common divisor the residual curves have at most \((3-j)^2\) common points by Bézout, and
\[
 2j+(3-j)^2<10 \qquad(0\le j\le3).
\]
A nonzero polynomial of degree at most three has at most one nonlinear irreducible factor. For \(x\) off that factor, a double zero at \(x\) cannot be provided by the remaining factor of degree at most one. Thus \(P_x=0\) identically for a dense open set of \(x\), and by continuity everywhere. The conformality and affine conclusion follow as in the cited proof.

## 2. Curved first targets when the shared target is free

In the notation of (1) of moving-centres-20261215.md suppose \(W\) is dominant in each variable separately, and every three of the pins are generically noncollinear. All \(p_i,q_i\) are nonconstant and \(W,p_i,p_j\) are generically noncollinear for distinct \(i,j\). Then fewer than ten of the \(q_i\) can have image in curves.

Suppose there are ten. Work in smooth real patches of full indicated ranks, and relabel the ten as \(1,\ldots,10\). For each such \(i\),
\[
 (D_t W)^T(W-p_i)=(D_t q_i)^T(q_i-p_i)
\]
spans the nonzero line which is the image of \((D_t q_i)^T\), independent of \(s\). Any two such lines are independent by noncollinearity and the rank of \(D_t W\). Thus the kernel of \(D_t W\) does not depend on \(s\) for fixed \(t\), and is annihilated by all \(D_t q_i\) in the ten.

Fix \(s_0\) on the patch. Use \(X=W(s_0,t)\) as two local coordinates of \(T\). The common kernel property gives \(W(s,t)=\phi_s(X)\), with \(\phi_s\) a local diffeomorphism, and \(q_i(t)\) also depends only on \(X\). Shrink to a common disk of \(X\)'s and open \(s\)-patch if necessary. The same derivative equations say that the gradients of
\[
 |X-p_i(s_0)|^2,\qquad|\phi_s(X)-p_i(s)|^2
\]
are parallel in \(X\). By §1 each \(\phi_s\) is a similarity with scale \(\lambda_s\), taking the ten pins at \(s_0\) to their respective positions at \(s\).

Fix one of the ten indices \(i\). Then
\[
 |q_i(t)-p_i(s)|^2=\lambda_s^2 |X-p_i(s_0)|^2.
\]
If \(p_i\) has image in no line, choose three values of \(s\) giving noncollinear centres. Subtraction reconstructs \(q_i(t)\) as a constant plus a constant vector times the last squared distance. The quadratic coefficient argument of moving-centres-20261215.md, §2 gives a contradiction. Even if the pin image is in a line, three distinct centres along that line suffice. Subtraction of two equations determines the longitudinal coordinate of \(q_i\) as an affine function of \(|X-p_i(s_0)|^2\). The constant term is the longitudinal coordinate of the midpoint of the two centres. Two different pairs with the same first centre give different constant terms, impossible on an interval. This proves the assertion.

## 3. Estimates for a mixed distance class

Keep \(P,A,L,D_0,n,\sigma,\epsilon\) of moving-centres-20261215.md, §4. Fix the indicated supporting tangents. The following sets of ordered pairs \(p,y\) satisfying
\[
 p,y\in P,\quad p\ne y,\quad
 |p-y|=|p-x|\text{ for some }x\in A\setminus\{p,y\}               \tag{1}
\]
each have size below \(\sigma n^2\).

1. Pairs with \(|(y-p)\cdot\tau_y|\ge\epsilon|y-p|\).
2. Pairs with \(y\) in the union of at most \(L^{100}\) circles, without the angular condition.

For the second assertion one can also allow \(p\) to be the centre of one of the circles.

**Proof.** At each pin discard all classes of more than \(L^{30}\) targets. This loses at most \(2n^2/L^{30}\) incidences by the two-pin pair bound. If the asserted estimate fails, choose one witnessed ordered pair and a corresponding \(x\) in each surviving contributing class. At least \(\sigma n^2/(2L^{30})\) triples remain, disjoint in the two target positions at each pin.

Use the repeated-target block selection of effective-20261215.md, §3 on the pins and the \(y\)'s, with \(m=83539,\ K=L^{400}, h=L^{800}\). In the first case these are the same angular and variation counts as in the cited proof. In the second case assign the \(y\)'s to disjoint circular layers. Discard pins at centres of these circles, costing at most \(L^{100}n\) pairs. Within each layer the cyclic order agrees with that of the polygon. Cut it once to give a linear order and divide into blocks of size \(h\), omitting final incomplete blocks. For each reference pin the ranks increase or decrease strictly along at most three sublists on that circle, using cuts at the nearest and farthest rays. Thus the rank spans at that reference pin of the \(y\)-blocks sum to at most \(6L^{100}n\). This replaces the previous bound \(220n/\epsilon\) without any angular discard. In both cases rank variation over the pin list is unchanged. In the second case the discards for incomplete blocks and rank spans are bounded by \(2L^{100}hn+6L^{100}n^2/K\) in addition to the centre cost and the rank variation \(4n^2/K\).

In either case all discards including block pairs lacking the required repetitions cost less than \(\sigma n^2/(4 L^{30})\) after the disjoint selection. The resulting density in the original \(n^2\) units after pigeonholing positions is at least \(\sigma/(4L^{30}h^{2m+2})>L^{-1.4\cdot10^8}\). Power-product-20261215.md applies just as before to these actual matches. The selected independent product \(S\times T\) of degrees at most \(L^{3000}\) in each side carries at least \(\beta n^2\) marked pairs, \(\beta=L^{-10^{14}}\). Each pin or first-target projection has more than two actual values by disjointness of blocks, and hence has image in no line. All generic noncollinearity conditions follow from the actual matches.

Here the repeated target is \(W=x\) and belongs to \(A\) at every marked pair. With a fixed actual \(t\) having at least \(\beta n\) marked neighbours, its output takes at least \(\beta n/2\) distinct values as before by the bisector bound. With a fixed actual \(s\) having at least \(\beta n\) marked neighbours, the output takes at least \(\beta n/L^{30}\) distinct values, since \(p_1\) and the output allow at most \(L^{30}\) different \(y_1\)'s by the truncation step. Each such \(y_1\) determines its block. Thus \(W\) is dominant separately in both variables by sparseness, using the same plane image degree bound \(3 L^{3000}\) as in moving-centres-20261215.md. A full rank minor on each slice gives the generic ranks on the product.

By §2 fewer than ten of the first-target projections are nondominant. Fewer than five pin projections are nondominant by the conic argument in moving-centres-20261215.md, §3. That argument only uses the two ranks of \(W\) once they are known. This leaves at least \(83539-9-4=83526\) indices of simultaneous dominance. Apply the last arguments of the first estimate of power-stability-20261215.md to them. In the isometry alternative use the **inverse** motions in rich-motions-20261215.md. At every rich pin block at least \(\beta n/2\) distinct first targets are taken by one isometry to their outputs in \(A\), which are thus also distinct. Its inverse maps those outputs to \(P\) and has the same fixed points. The rest of the translation or motion contradiction is unchanged.

In particular for a tie involving a sparse target, almost all repeated incidences at either target, in the sense of these two ordered-pair exceptions together with moving-centres-20261215.md, have chords almost normal at the target. Joint triple counts require care about multiplicity. A small number of incidences may participate in many triples.
