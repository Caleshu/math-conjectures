# Extreme angular values on two concentric circles

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This is an all-order restriction for [Erdős 982](https://www.erdosproblems.com/982). It does not settle the arbitrary two-circle case or the full conjecture. Most of the argument is elementary and independent of the larger asymptotic draft. Section 1 identifies the single dependency on rational-rings-20261215.md.

## 1. Statement

Suppose a strictly convex polygon of order \(n=2m\) fails the conjecture. That means each vertex sees at most \(m-1\) distinct positive distances. Suppose its vertices lie on two concentric circles, scaled to radii \(R>1\) and \(1\). Write \(A,B\) for the outer and inner sets, \(a,b\) for their sizes, \(\delta=b-a\).

**Restriction.** Necessarily
\[
 a\le b\le 2a-6.
\]
More precisely consider real labels \(c_v\) satisfying
\[
 2c_p=c_x+c_y\qquad (x\ne y,\ |p-x|=|p-y|,\quad x,y\ \text{on the same layer}).
\]
Each extreme value of any nonconstant solution is attained at at least \(\delta+3\) points of \(B\). If \(d\) is the real dimension of this linear system's kernel including constants, then
\[
 2\le d\le \left\lfloor\frac b{\delta+3}\right\rfloor.
\]
The same restrictions apply after any one deletion from an odd-order failure, since the floor threshold is unchanged.

Both layers must be used because multiplicity on a single circle is at most two. The common centre \(O\) is interior, as otherwise an angular endpoint of the closed semicircle containing the rays sees all targets on each layer at distinct distances and the longer list has at least \(m\) terms. Hence rays are distinct, in polygonal order.

For two outer endpoints \(p,X\), the angular arc of length at most \(\pi\) between them has fewer than \(m\) steps. Indeed each intermediate vertex \(Y\) lies on the side of their chord away from \(O\) (when antipodal the dot product below vanishes). Thus
\[
 (Y-p)\cdot(Y-X)=(|Y|^2-R^2)-(p+X)\cdot(Y-(p+X)/2)\le0 .
\]
Distances from \(p\) strictly increase all the way to \(X\). To see this, replacing \(X\) by any later vertex of the arc can only enlarge the angle at \(Y\) by convexity, so the distance to the later vertex exceeds \(|Y-p|\). Hence there are no antipodal outer points, and no opposite-index pair can both be outer. In particular \(a\le b\) and \(\delta\) is even.

Angular coordinates in turns solve the displayed equations modulo \(1\), by reflection on each layer. If the real kernel consists only of constants, subtracting a common angle gives a rational solution in actual turns because the lifted integer equations then have unique solution after one normalisation. This contradicts the all-orders result in rational-rings-20261215.md. **This exclusion of \(d=1\) is the only step using that draft and its finite verification.** All subsequent conclusions about nonconstant labels hold unconditionally.

Let \(K\subset B\) consist of the points with an extreme label, and \(k=|K|\). At any pin with that label, a pair of equal-distance targets on a common layer must both have the label. A pin in \(A\) needs at least \(b-m+1=\delta/2+1\) disjoint pairs in \(B\), one in \(B\) needs at least \(\delta/2\). So \(k\ge\delta+1\). For \(\delta=0\) and \(k\le2\), there can be at most one outer pin with this label, because a specified pair determines a reflection axis and there are no outer antipodes. Each pin in \(K\) would then see \(a=m\) distinct outer distances. This proves the extreme-value assertion for \(\delta=0\).

Suppose now \(\delta\ge2\) and \(k=\delta+1\) or \(\delta+2\). Each \(p\in K\) uses exactly \(\lfloor(k-1)/2\rfloor=\delta/2\) inner pairs. Thus each sees \(m-1\) inner distances, and **every outer distance at each such pin must match an inner distance**. If \(k\) is odd, all of \(K\setminus\{p\}\) is paired by reflection in \(Op\), hence \(K\) is regular (the adjacent gaps agree at every vertex). There can be no outer pin with this label. If \(k\) is even, exactly one inner target in \(K\setminus\{p\}\) remains single there, and any outer pin with this label must reflect \(K\) onto itself without fixed points.

## 2. Classifying a single unpaired target

For even \(k\ge4\), suppose that each \(p\in K\) sees exactly one unpaired \(q_p\) among \(K\setminus\{p\}\). Then \(K\) is regular, a regular \((k-1)\)-gon plus the antipode of one member, or a regular \((k+1)\)-gon with one vertex removed.

Use complex unit coordinates and put \(W=\sum_{z\in K}z,\ V=\sum_{z\in K}z^2\). Reflected pairs give
\[
 \Im(W/p)=\Im(q_p/p),\qquad \Im(V/p^2)=\Im((q_p/p)^2).
\]
If \(W=0\), every singleton is antipodal and every vertex gives a symmetry, proving regularity. Otherwise rotate so \(W=w>0\). An antipodal pair must be axial since its singleton is fixed. At \(p=e^{it}\),
\[
 [\Im(Ve^{-2it})]^2+4w^4\sin^4t-4w^2\sin^2t=0.
\]
For \(k\ge6\) this trigonometric polynomial of degree two in \(2t\) vanishes in at least five distinct directions modulo \(\pi\), so is identically zero. Its \(\cos2t\) coefficient gives \(w=1\) and then \(V=\pm1\).

For \(V=1\) the two imaginary parts force \(q_p=1\) for every nonaxial \(p\). Since \(1\in K\), the first equation at \(1\) gives \(-1\in K\). Removing \(1\) leaves all remaining vertex reflections as symmetries, giving the second type. For \(V=-1\) one gets \(q_p=-p^2\) for nonaxial \(p\). Its reflected partner \(-1\) is missing, so \(1\) too is absent by the first equation at \(1\). Adding \(-1\) makes every reflection at \(p\in K\) a symmetry. A nonidentity rotation obtained by composing two such reflections sends \(-1\) to an old point. Conjugation thus gives symmetry at \(-1\) as well.

For \(k=4\), with antipodes we can write \(K=\{1,-1,z,z^{-1}\}\). Some two of \(1,-1,z^{-1}\) have product \(z^2\), giving \(z^2=-1\) or \(z^3=\pm1\). Without antipodes write \(K=\{1,z,z^{-1},u\}\) using the pair reflected at \(1\). If \(z^3=1\), then \(u^2\) is a third root, forcing repetition or an antipode. Otherwise the pairs at \(z,z^{-1}\) require \(u=z^i=z^{-j}\), \(i,j\in\{2,3\}\). The order divides \(i+j\). Orders four or six force an antipode, leaving order five and the deleted-vertex type.

## 3. An averaging inequality on a regular set of pins

Suppose there is a regular set of \(N\) pins in \(B\), each seeing all \(A\) distances distinct and matched to \(B\). For each odd \(3\le q=2l+1\le N\) one has
\[
 b-a>q.
\]
The same inequality holds for exterior targets of varying radii \(R_x>1\), provided the matches are injective at each pin.

Write \(T_j(\cos t)=\cos jt\) for the Chebyshev polynomials and
\(P(z)=1+2\sum_{j=1}^l T_j(z)\). Weight a squared distance \(u\) by \(P(1-u/2)^2\). Averaging over the regular pins equals averaging over the unit circle for each target because the trigonometric degree is \(2l<N\). Each inner target contributes \(q\) by orthogonality, before subtracting the self-weight \(q^2\) once from the sum for each pin.

For an outer point of radius \(R\), averaging gives the squared norm of
\(G(z)=P(Rz-(R^2-1)/2)\) in the measure of \(z=\cos t\) for uniform \(t\). This is strictly greater than \(q\). Indeed \(P\) represents evaluation at \(1\) on polynomials of degree at most \(l\) and evaluation at \(-1\) has norm \(\sqrt q\). Hence
\[
 \|G\|^2-q=\|G-P\|^2-2(q-G(1)).
\]
At \(-1\) the argument shifts left by \((R-1)(R+3)/2\ge2(R-1)\). All roots of \(P\) are in \((-1,1)\) by the Dirichlet kernel formula, and \(|P'(-1)|=l(l+1)\). The product over roots gives
\[
 |G(-1)-P(-1)|\ge2l(l+1)(R-1).
\]
Also \(R\le3\) by any match. At \(1\) the argument is \(1-(R-1)^2/2\), so \(1-\cos jt\le j^2(1-\cos t)\) gives \(q-G(1)\le (R-1)^2\sum_{j=1}^l j^2\). The lower bound for \((\|G\|^2-q)/(R-1)^2\) is therefore
\(4l^2(l+1)^2/q-2\sum_{j=1}^l j^2>0\).
By nonnegativity of the weights and injection at each pin,
\(a q < b q-q^2\), proving the inequality.

This handles odd \(k=\delta+1\) immediately, with \(N=q=\delta+1\). It also handles a regular \((k-1)\)-gon plus an antipode in the even case. Its only possible symmetry axis passes through that antipodal pair by the nonzero first moment. This cannot give a fixed-point-free reflection. Hence there is no outer vertex with the extreme label and all outer distances are distinct at the regular pins. Again take \(N=q=\delta+1\).

## 4. A local convexity constraint

Put \(D=R^2-1\). With the inner pin at \(1\), suppose \(x=R e^{i\beta}\) has the same distance from \(1\) as an inner point at unsigned angle \(\alpha\). We choose the orientation so \(0<\beta<\alpha\le\pi\), since moving a target out from the unit circle strictly increases its distance. If \(y=e^{i\alpha},z=e^{i\tau}\) are both present on this same side with \(\alpha<\tau\le\pi\), then
\[
 D>4\sin((\alpha+\tau)/2)\,[\sin((\alpha+\tau)/2)-\sin((\tau-\alpha)/2)] . \tag{1}
\]
Write \(x=1+2\sin(\alpha/2)e^{i\lambda}\). The ray to \(y\) has heading \(\lambda_y=\pi/2+\alpha/2\) and \(0<\lambda<\lambda_y\) by \(D>0\). The headings from \(x\) to \(y\) and \(y\) to \(z\) are respectively \((\lambda+\lambda_y)/2+\pi/2\) and \((\alpha+\tau)/2+\pi/2\). Strict convexity forces \(\lambda<\alpha+\tau-\lambda_y<\pi\). Substitution in \(D=4\sin(\alpha/2)(\sin(\alpha/2)+\cos\lambda)\) gives (1).

Suppose now \(K\) is regular of even order \(k=\delta+2\), and write \(s=\pi/k\). For every outer point the nearest pin of \(K\) to its opposite direction lies within \(s\), and the distance is at most two. Thus \(D\le2-2R\cos s<4\sin^2(s/2)\). Any outer pair tied at a pin in \(K\) has the same extreme label, so both outer rays must be odd multiples of \(s\) from the pin's ray, by fixed-point-free reflection. This pair ties at the opposite pin too. Choose the nearer of the two pins so \(\beta\le\pi/2\), and choose one of the pair so a matching inner target is on its side. Its unsigned angle satisfies
\[
 \beta<\alpha<\beta+s,
 \quad
 \cos\beta-\cos\alpha=(D-2(R-1)\cos\beta)/2<1-\cos s,
\]
since \(\cos\beta-\cos(\beta+s)\ge\cos s-\cos 2s>1-\cos s\). The point at \(\tau=\beta+s\) is in \(K\), and \(\tau\le\pi-2s\) (for \(k=4\), \(\beta=s\)). Now (1) gives
\[
 D>4\sin(3s/2)(\sin(3s/2)-\sin(s/2))>4\sin^2(s/2).
\]
This contradiction excludes outer pairs at these pins. Apply Section 3 with \(N=k,q=k-1\) to finish the regular even case.

## 5. An odd regular polygon with a missing vertex

Write \(K\) as the regular \(N=k+1=2h+1\) roots of unity with \(1\) omitted, \(s=\pi/N\), \(h\ge2\). By the centroid, at most one outer point can carry the extreme label. In particular all outer distances at each \(p\in K\) are distinct. Since \(B'=B\setminus K\) has \(a-2\) targets, at least two of the inner levels
\[
 f_j=2-2\cos(2js),\qquad 1\le j\le h
\]
must match outer distances at each pin. Now \(D<4\sin^2s\) by the previous opposite-direction argument with angular covering radius \(2s\).

Fix the sign of a putative outer match to \(f_j\) with \(j<h\), and measure signed steps from \(p\) towards that target. If steps \(j,j+1\) are both in \(K\), (1) gives
\[
 D>4\sin((2j+1)s)[\sin((2j+1)s)-\sin s]\ge4\sin^2s ,
\]
as \(\sin((2j+1)s)\ge\sin2s\) and \(2\cos s\ge(1+\sqrt5)/2\).
If \(j+1\) is missing but \(j+2\le h\), the two available steps \(j,j+2\) instead give the lower bound
\[
 4\sin((2j+2)s)[\sin((2j+2)s)-\sin 2s]\ge4\sin^2s.
\]
Indeed \(\sin((2j+2)s)\ge\sin3s\), and with \(c=\cos s\ge\cos(\pi/7)\),
\((4c^2-1)(4c^2-1-2c)-1=2c(8c^3-4c^2-4c+1)\ge0\), with equality at \(\cos(\pi/7)\).

Thus if \(t\) is the unsigned distance in steps from \(p\) to the missing vertex, the only possible levels are \(j=t,h\) for \(t<h\), and \(j=h-1,h\) for \(t=h\). Both must be used, as must all \(a-2\) remaining target distances in \(B'\), with no duplication. Consequently for \(Z=\sum_A x-\sum_{B'}y\),
\[
 F(p)=\sum_A |p-x|^2-\sum_{B'} |p-y|^2
     =4+aD-2\Re(\bar p Z)
     =\begin{cases}
       4+2\cos s-2\Re p,& t<h,\\
       f_{h-1}+f_h,& t=h .
       \end{cases}
\]
For \(h\ge3\) equality of the two affine expressions at at least four distinct points of the circle forces identity, which would give \(2f_h\) at \(t=h\), impossible.

For \(N=5\), \(f_1+f_2=5\), \(f_1^2+f_2^2=15\). Thus \(Z=0,\ aD=1\). On the whole unit circle the trigonometric polynomial
\[
 H(p)=\sum_A |p-x|^4-\sum_{B'} |p-y|^4-15
\]
has degree at most two and constant coefficient \(12+a(6D+D^2)-15=3+D\). It vanishes at the four nontrivial fifth roots, so after multiplying by \(p^2\) it must be proportional to \(1+p+p^2+p^3+p^4\). Its first harmonic amplitude would be \(2(3+D)>6\). But since \(Z=0\), direct expansion gives amplitude \(4D|\sum_A x|\le4R\le4\sqrt{3/2}<6\). This finishes the last exceptional case.

## 6. Consequences

The two extremes now give \(b\ge2(\delta+3)\), or \(b\le2a-6\). To see the dimension bound, take a basis of the real solution space beginning with the constant one, and plot the evaluation vectors at all vertices, dropping the first coordinate. They span affinely in dimension \(d-1\) by linear independence. Each vertex of their convex hull can be exposed as the unique maximizing vector by a linear functional, so has at least \(\delta+3\) inner points in its fibre. There are at least \(d\) such vectors.

The companion check_angular_extremes.py checks the delicate polynomial identities and endpoint estimates using exact arithmetic, and enumerates small circular sets to test the classification. The proof for general order is given above.
