# An odd-order improvement for conics

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This all-orders argument concerns [Erdős 982](https://www.erdosproblems.com/982) for samples on conics. It is independent of the rational-angle and asymptotic arguments. No external verification or priority claim is intended.

## 1. Statements

Let \(P\) consist of \(n\) vertices in strictly convex position, with \(D(p)\) their number of distinct positive distances from vertex \(p\).

1. If \(P\) lies on the boundary of a centrally symmetric planar convex body, there is a pin with at least \(\lfloor n/2\rfloor\) distances. The sample need not be centrally symmetric.
2. If \(n=2m-1\ge5\) and \(P\) lies on a noncircular irreducible real conic, then **some pin sees at least \(m\) distances**. Thus among such odd samples on irreducible conics, only a regular polygon on a circle can attain maximum \((n-1)/2\).
3. Consequently for every \(n\ge3\) the floor bound holds when all but at most one of the vertices lie on a single irreducible real conic. The extra point is arbitrary subject to strict convexity.

### A virtual antipode

For 1 choose a farthest sampled point \(p\) from the symmetry centre \(O\). Its antipode \(p'=2O-p\) is on the boundary, and all samples are in the disk on \(pp'\) as diameter. Along either boundary arc from \(p\) to \(p'\) the distances from \(p\) to the sampled vertices strictly increase. Indeed if \(x,y\) are successive samples before \(p'\) in that direction, the angle \(pxy\) contains \(pxp'\) by convexity, allowing equality in the case of a flat portion. The latter angle is at least a right angle by disk containment. Thus \(py>px\), writing \(py\) for the distance. A sampled \(p'\) is itself strictly farthest. The two lists cover the other \(n-1\) vertices, proving 1. One can justify the angle containment first when the four points are strictly convex in that order. In the weak case all three samples \(p,x,y\) are noncollinear, and the boundary order gives the same closed angular inclusion. No smoothness is needed.

## 2. An elementary two-chain obstruction

We state the configuration used in the proof. Suppose \(m\ge3\) and the vertices are in the following cyclic order:
\[
 p=U_1,\ U_2,\ldots,U_m=r,\ L_{m-1},\ldots,L_1 .               \tag{1}
\]
Suppose \(p\) and \(r\) each see \(m-1\) different distances on their own \(U\)-list, strictly increasing from the nearer to the farther end. Put \(R=pr\). Assume also
\[
 pL_1=pU_2,\qquad rL_1=R .
\]
Since \(pU_2<R\), the isosceles triangle \(prL_1\) has angle at \(p\) greater than \(\pi/3\). By the boundary order \(\angle U_2pL_1>\angle rpL_1\). The two sides from \(p\) to \(U_2,L_1\) are equal, so
\[
 L_1U_2>L_1p.                                                    \tag{2}
\]
In particular if the distances from \(L_1\) to \(U_2,\ldots,U_m\) strictly increase we have the desired \(m\) distances.

Here is another useful conclusion. Suppose
\[
 pL_{m-1}=R,\qquad rL_{m-1}=rU_{m-1},\qquad L_1U_{m-1}=R .       \tag{3}
\]
Then reflection in the perpendicular bisector of \(pL_1\) fixes \(r\), exchanges \(p,L_1\), and exchanges \(U_{m-1},L_{m-1}\). For the last exchange use the two prescribed distances to \(r,p\) on the reflected side, together with the side of the line \(rp\). The ordered triples \(r,L_1,U_{m-1}\) and \(r,p,L_{m-1}\) have opposite orientations by (1), so the correct one of the two circle intersections is forced. Hence the set contains five different points invariant under this reflection. This also works for \(m=3\).

## 3. Parabolas and hyperbolas

First consider a sample on a graph with two arms
\[
 U(t)=(u(t),v(t)),\qquad L(t)=(u(t),-v(t)),\quad t\ge0,
\]
where \(u,v\) are strictly increasing and \(v(0)=0\), with the two arms in boundary order as in (1). The first coordinates need not be positive. This includes the parabola \((c t^2,\pm t)\) and one branch of a hyperbola \((a\sqrt{1+t^2/b^2},\pm t)\), with positive coefficients. The natural order for these samples follows from their being graphs of strictly convex functions of the second coordinate.

Suppose all pins see at most \(m-1\) values. On each arm distances from an endpoint of a sampled subchain strictly increase in the parameter order away from it. Thus each closed arm contains at most \(m\) points, counting a sampled common endpoint on both arms. By interchanging arms take \(m\) points \(U_i=U(\alpha_i)\), with increasing parameters. The remaining \(m-1\) are \(L_j=L(\beta_j)\), with increasing positive parameters. This gives (1). The two \(U\)-endpoints \(p,r\) have used their entire allowance of \(m-1\) values on the \(U\)-list.

When \(\alpha_1>0\) we have \(\alpha_1<\beta_j<\alpha_m\) for each \(j\). Indeed the distance from \(r\) to any opposite-arm point with parameter at most \(\alpha_1\) would exceed \(rp\) when \(\alpha_1>0\), and the argument for \(p\) excludes parameters at least \(\alpha_m\) when \(\alpha_1>0\). When \(\alpha_1=0\), the upper inequality may be non-strict, and matching at \(p\) gives \(\beta_j=\alpha_{j+1}\). More explicitly, for \(\alpha_1=0\) the distance from \(p\) depends strictly increasingly on the positive parameter irrespective of the arm. In all cases \(p\)-distances to the lower list strictly increase and hence
\[
 pL_j=pU_{j+1},\qquad \beta_j\le\alpha_{j+1}.
\]
Since \(\beta_1\le\alpha_2\), both coordinate separations show \(rL_1>rU_2\), strictly in the second coordinate. Thus \(rL_1=R\). Finally the distances from \(L_1\) to \(U_2,\ldots,U_m\) strictly increase by coordinate monotonicity. Equation (2) gives the contradiction.

A convex sample of at least five vertices on a hyperbola cannot use both branches. In the coordinates just given, every secant to the positive branch, written \(x=A+By\), has \(A>0,\ |B|<a/b\), so the whole negative branch is strictly on the other side from the outer parts of the positive branch. In particular any three positive-branch points in increasing \(y\)-order and one negative-branch point have their middle positive point inside the triangle of the other three. This follows by applying the secant-side test to each pair of the three, using strict convexity of the positive graph. The same holds on interchanging the branches. This leaves at most four points if both branches occur.

## 4. Ellipses

Apply a Euclidean similarity so that for a noncircular ellipse
\[
 U(t)=(a\cos t,\sin t),\qquad L(t)=(a\cos t,-\sin t),\qquad
 0\le t\le\pi,\quad a>1.
\]
Write \(E=a^2-1>0\). Upper-arm distances are strictly increasing on either side of a pin as one moves away on that arm. Indeed in the coordinate \(x=\cos t\) squared distance to an upper pin of coordinates \((ac,s)\), \(s\ge0\), has the form
\[
 E x^2-2a^2 c x-2s\sqrt{1-x^2}+\text{constant}.
\]
This is strictly convex and attains its minimum at \(x=c\), including a possible endpoint. The lower-arm assertion follows by reflection.

Suppose all pins see at most \(m-1\) distances. Each closed arm contains at most \(m\) sampled points. Thus at most one of the major-axis endpoints occurs. As in §3 take the order (1) with \(U_i=U(\alpha_i),L_j=L(\beta_j)\), parameters increasing on each list, and if a major-axis endpoint is present assign it to the \(U\)-list. By reflecting horizontally if necessary we may suppose
\[
 \alpha_1\le \pi-\alpha_m .
\]
In particular a sampled major-axis endpoint is \(p=U(0)\). As before the upper endpoints \(p,r\) have exhausted their allowance and all their distances to the lower list must occur among their upper distances.

If \(\alpha_1>0\), then \(\alpha_1<\beta_j<\alpha_m\) follows by comparing \(rL(\beta)\) with \(rU(\beta)\) for \(\beta\le\alpha_1\) and \(pL(\beta)\) with \(pU(\beta)\) for \(\beta\ge\alpha_m\). The opposite-arm distance is strictly larger at an interior parameter. If \(\alpha_1=0\), matching at \(p\) gives exactly \(\beta_j=\alpha_{j+1}\).

We record the derivative of half the squared opposite-arm distance from parameter \(c\) to parameter \(t\):
\[
 g_c(t)=(a^2\cos c-E\cos t)\sin t+\sin c\cos t .                 \tag{4}
\]
For \(c=\alpha_1>0,\ c<t<\pi-c\) this is positive. For \(t\le\pi/2\) use \(a^2\cos c-E\cos t\ge\cos c>0\). Beyond \(\pi/2\), write \(a^2\cos c-E\cos t=\cos c+E(\cos c-\cos t)\) and use \(\sin(c+t)\ge0\). Thus, in all cases,
\[
 pL_j=pU_{j+1},\qquad \beta_j\le\alpha_{j+1},                   \tag{5}
\]
strict in the parameter inequality when \(p\) is off the major axis. In particular \(pL_{m-1}=R\).

### 4.1 The other endpoint

If \(\alpha_m\le\pi/2\), then \(rL_1>rU_2\) by coordinate comparison, since \(\beta_1\le\alpha_2\) and \(\sin\alpha_m\ge\sin\alpha_2\). Hence \(rL_1=R\). The distances \(L_1U_j\) for \(j\ge2\) strictly increase by (4) for \(\beta_1\le\alpha_j\le\pi/2\). This contradicts (2).

Suppose therefore \(\alpha_m>\pi/2\). The function \(rL(t)\) on \([\alpha_1,\alpha_m]\) first increases and then decreases, allowing one of these parts to be absent. In fact below \(\pi/2\) the sign in (4) is the sign of
\[
 a^2\cos\alpha_m\tan t-E\sin t+\sin\alpha_m ,
\]
strictly decreasing there. For \(\pi/2\le t\le\alpha_m\) the coefficient \(a^2\cos\alpha_m-E\cos t\) is at most \(\cos\alpha_m<0\), and \(g_{\alpha_m}(t)<0\). Also \(rL(\alpha_1)\ge R\), with equality possible only for \(\alpha_1=0\). Each sampled \(\beta_j>\alpha_1\) has \(rL(\beta_j)\le R\). These parameters are therefore on the strictly decreasing part. Matching the \(m-1\) values in order gives
\[
 rL_j=rU_j,\qquad \beta_j>\alpha_j .                           \tag{6}
\]
For the last inequality use \(rL(\beta_j)>rU(\beta_j)\) and the strict decrease of \(rU(t)\) up to \(\alpha_m\). In particular \(rL_1=R\) and \(rL_{m-1}=rU_{m-1}\).

### 4.2 Choosing the short end

When both upper endpoints are off the major axis we may assume \(\beta_1\le\pi/2\). Otherwise reverse the two lists and reflect the first coordinate, making the new first lower parameter \(\pi-\beta_{m-1}<\pi/2\). The matches (5)–(6) and their strict interleaving are preserved. We will not need the earlier comparison between \(\alpha_1\) and \(\pi-\alpha_m\) again.

For the remaining case \(\alpha_1=0\) we show directly that \(\beta_1=\alpha_2\ge\pi/2\) is impossible. Put \(C=-\cos\alpha_m,\ D=-\cos\alpha_2,\ s=\sin\alpha_m,\ t=\sin\alpha_2\), so \(0\le D<C<1\). The equality \(rL_1=rp\) gives
\[
 a^2(1+D)(1+2C-D)=t(2s+t).
\]
Consequently \(a^2\le3\) and \(C(1+D)\le st\), whence \(C^2\le(1-D)/2\le1/2\). It follows that
\[
 rU_2^2=a^2(C-D)^2+(t-s)^2
 \le 3/2+(1-1/\sqrt2)^2<2\le4s^2=rL_{m-1}^2,
\]
since \(L_{m-1}=L(\alpha_m)\). This contradicts \(rL_{m-1}=rU_{m-1}\le rU_2\).

### 4.3 A forced reflection

We now have \(\beta_1\le\pi/2\) and \(\alpha_2\ge\beta_1\). The function \(L_1U(t)\) on \([\beta_1,\pi]\) has one peak, being strictly increasing up to the peak and strictly decreasing afterwards. For \(\beta_1<t\le\pi/2\) use (4) directly. For \(t>\pi/2\) divide (4) by \(-\cos t\), obtaining
\[
 -a^2\cos\beta_1\tan t+E\sin t-\sin\beta_1.
\]
It is strictly decreasing there. A peak at the first endpoint is allowed when \(\beta_1=\pi/2\).

At \(L_1\) the \(m-2\) distances to the other lower targets are distinct, and strictly less than \(R\). Indeed \(L_1L_j=U(\beta_1)U(\beta_j)\) and both parameters are in \([\alpha_1,\alpha_m]\) with \(\beta_1>\alpha_1\), so strict upper-arm monotonicity gives the assertion. Since \(L_1r=R\), no distance greater than \(R\) is available at \(L_1\). By the one-peak property with last sample equal to \(R\), the distances to \(U_2,\ldots,U_{m-1}\) are strictly increasing, and the only possible repetition in \(U_2,\ldots,U_m\) is at \(U_{m-1},r\). Indeed a sampled point before the last on the decreasing part would be strictly above the final value. By (2), \(p\) adds a strictly smaller distance. We conclude that \(L_1U_{m-1}=R\).

Equations (3) now hold, so the five-point reflection in §2 is forced. The ellipse and its reflected image have at least five different common points. Two distinct irreducible conics have at most four by Bézout. Hence this is a symmetry of the ellipse. Its only reflection axes are the coordinate axes since \(a>1\). The horizontal reflection cannot fix \(r\), which has positive second coordinate. The vertical reflection cannot carry \(p\), with nonnegative second coordinate, to \(L_1\), with negative second coordinate. This contradiction proves the odd-order ellipse assertion.

## 5. Consequences and scope

For an odd sample on a circle attaining maximum \((n-1)/2\), all distances at each pin must occur twice. Reflection through each pin and the centre preserves the sample. In particular the angular gap on either side of each pin is the same, so the sample is a regular polygon. This and §§3–4 prove statement 2.

For statement 3 at even order \(n\ge6\) apply the odd-order theorem to \(n-1\) points of a noncircular conic. At odd order \(n\ge7\) apply it to \(n-2\) points. If the conic is circular and there is an extra point, it sees at least \(\lceil(n-1)/2\rceil\) values on that circle unless it is the centre. For a centre use §2. With no extra point the circle bound is immediate. For \(n=3,4,5\), the desired bound follows from the impossibility of four equidistant points in the plane. These arguments use a Euclidean similarity to put the conic in standard form and never assume affine invariance of the distance problem.

For odd \(n\ge7\) the same deletion argument permits **two** arbitrary extras when the conic is noncircular. No comparable all-orders conclusion is derived for a polygon with an arbitrary number of vertices off a conic, nor for arbitrary convex vertex sets.
