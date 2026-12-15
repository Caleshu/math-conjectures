# A nearest diagonal in a polygon with two repeated short distances

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This is a local geometric lemma for the work on [Erdős #982](https://www.erdosproblems.com/982). It does not assume equal sides. The sequel short-classification-20261215.md uses it to classify polygons of order at least 18 satisfying the two local multiplicity conditions.

At each vertex of a strictly convex polygon assume its nearest distance occurs at least twice, and the next distinct distance, if present, also occurs at least twice. A **nearest diagonal** \(uv\) means just that \(u,v\) are not adjacent and at least one of them has the other as a nearest vertex. The relation need not be assumed mutual.

**Proposition.** Every nearest diagonal has span two. More precisely, on either of its boundary paths having sum of interior exterior turns less than \(\pi\), there is exactly one internal vertex \(W\). It has \(Wu=Wv\ge uv\), has no further nearest neighbours, and its turn is at least \(2\pi/3\). Here and below \(ab\) denotes Euclidean distance between points \(a,b\). The span counts steps on the shorter path.

The two path sums exclude the turns at \(u,v\). At least one sum is less than \(\pi\), since all turns are positive and their full sum is \(2\pi\). Neither the proof nor the statement needs a lower bound on the order beyond the existence of a diagonal.

## 1. A chain and a central vertex

Fix such a path. An exterior vertex means a polygon vertex on the other open path. If \(v\) is nearest at \(u\), every interior vertex \(x\) of our path and every exterior vertex \(y\) satisfy
\[
                   xy+uv>xv+uy\ge xv+uv.                         \tag{1}
\]
The strict inequality follows by summing two strict triangle inequalities at the crossing of the diagonals. Interchange \(u,v\) if necessary. Thus exterior vertices are strictly farther from any \(x\) than at least one specified endpoint. In particular they cannot affect its nearest class.

There is an internal vertex \(W\) for which the sums of the internal turns strictly to either side are both less than \(\pi/2\). For instance choose the first vertex where the cumulative sum reaches half the total. Write the two arms as
\[
 W,A_1,\ldots,A_m,\qquad W,B_1,\ldots,B_l,\qquad
                           \{A_m,B_l\}=\{u,v\}.
\]
On either arm, from any member, distances to the subsequent vertices increase strictly, and likewise in reverse. This follows since all edge headings along the arm lie within an interval of width less than \(\pi/2\), so all their pairwise dot products are positive. At \(W\) repetition of the nearest class therefore gives
\[
                         WA_1=WB_1=r.
\]
It also shows these are its only nearest targets, including in the polygon by (1).

Let \(2\theta\) be the turn at \(W\), with \(0<\theta<\pi/2\). Use
\[
 d=A_1B_1=2r\cos\theta,\qquad h=\min(r,d),\qquad
 A_1=(0,0),\quad B_1=(d,0),\quad W=(d/2,-r\sin\theta).
\]
The path runs from \(A_m\) to \(W\) to \(B_l\) with increasing headings, allowing reflection of the picture. Let \(L,R\) be the sums of turns before and after \(W\) on this path, excluding its two ends. The headings of edges along the path before \(A_1\) are \(-a\) with \(\theta<a\le\alpha=\theta+L\). Those after \(B_1\) are \(b\) with \(\theta<b\le\beta=\theta+R\). Any chord within one of these groups of edges has heading in the same range. We have
\[
                  L,R<\pi/2,\qquad \alpha+\beta<\pi.
\]
After interchanging arms and reflecting if necessary, assume \(\beta<\pi/2\).

If \(m=l=1\), the nearest-diagonal condition implies \(d\le r\), hence \(2\theta\ge2\pi/3\). This proves the desired conclusion in this case. In the rest of the proof assume there is at least one further vertex on an arm.

## 2. Forward propagation

We give details because inequality (1) is one-sided and the two arm lengths can differ.

First suppose \(\theta\le\pi/4\). Then every cross distance \(A_iB_j\), \(i,j\ge1\), is greater than \(r\). Indeed the horizontal component alone is at least \(d>r\) unless the chord \(A_i A_1\) has heading \(-a\) with \(a>\pi/2\). In that case project on the unit direction with heading \(\pi/2-a\). The first part of the chord has projection zero, the middle part \(A_1 B_1\) gives \(d\sin a\), and the remaining part has nonnegative projection by \(a+\beta<\pi\). Since \(a<\pi/2+\theta\), this gives
\[
                     A_iB_j\ge d\sin a>d\cos\theta\ge r.
\]
From \(A_1\) outward, each next arm edge must then have length \(r\), by repeated nearest distances. In detail, the preceding arm vertex is at distance \(r\), any earlier one is farther, all cross distances exceed \(r\), and along the outward arm distances strictly increase. An outward length below or above \(r\) would make the nearest class unique. This applies at every internal arm vertex by (1), and on both arms. So each endpoint has a neighbour at distance \(r\), closer than the other endpoint. This is impossible for our diagonal.

Now suppose \(\theta>\pi/4\). The following elementary inequality will control the cross distances. For \(D\ge d,\ t\ge h\) and an angle \(\omega\) with \(|\omega|<\pi-\theta\),
\[
                      D^2+t^2+2Dt\cos\omega>h^2.                   \tag{2}
\]
Indeed with \(c=\cos\theta\) the expression exceeds \(D^2+t^2-2Dtc\). This positive definite quadratic form is minimized on the given quadrant at \((d,h)\), since \(d\ge hc,\ h\ge dc\). The last inequality uses \(2c^2<1\). Its value there is at least \(h^2\) since \(d=2rc\ge2hc\).

If \(\theta\ne\pi/3\), then \(r\ne d\). Whenever \(A_2\) exists, the edge \(A_1A_2\) has to have length \(h\). At \(A_1\) the candidates \(W,B_1\) have different distances \(r,d\), and all later \(B\)'s are farther than \(d\) by their positive horizontal displacement. On the outward arm only the first step can be nearest. Similarly the edge \(B_1B_2\) if present has length \(h\). Here the cross distances \(B_1 A_i\) for \(i\ge2\) exceed \(h\) by (2), as \(A_i A_1\ge h\) and \(\alpha<\pi-\theta\).

When \(\theta=\pi/3\) and **both** \(A_2,B_2\) exist, the same initial conclusion is proved in §3, now using the second-class condition. When \(\theta=\pi/3\) and only **one** arm continues use §4 instead.

To justify the rest of the propagation, suppose the first additional edge on each existing continuation has length \(h\). We show successively for \(j\ge2\) that each further edge out of \(A_j,B_j\), if present, must have this length, and that every cross distance except \(A_1B_1\) is strictly larger than \(h\).

Assume all such edge lengths have been obtained through index \(j\), stopping at the end of a shorter arm. When \(A_j,B_j\) both exist the vector \(A_j\) to \(B_j\) is the sum of the horizontal vector of length \(d\) and pairs of vectors of length \(h\), one with heading \(-a\) and one with heading \(b\) in the ranges above. Each pair has positive horizontal projection and heading \((b-a)/2\). Hence \(D=A_jB_j>d\), and the heading \(\gamma\) of the sum lies between \((\theta-\alpha)/2\) and \((\beta-\theta)/2\).

At \(A_j\), the distances to \(B_i\) for \(i<j\) already exceed \(h\) from the earlier stages. The assertion for \(B_1\) was just proved by (2). For \(i\ge j\) the horizontal projection exceeds \(d\) since every extra edge on the \(B\) arm has positive horizontal projection. Thus if \(A_{j+1}\) exists, repetition forces \(A_jA_{j+1}=h\), using the same arm monotonicity and (1).

At \(B_j\), cross distances to available \(A_i\) for \(i\le j\) have already been treated. For \(i>j\) the vector \(A_i\) to \(A_j\) has length at least \(h\) by the step just proved, and heading \(-a\) in the specified range. The difference of heading from \(A_j B_j\) is positive and bounded above by
\[
               a+\gamma\le\alpha+(\beta-\theta)/2<\pi-\theta .
\]
Apply (2) with \(D=A_jB_j\). All these distances exceed \(h\). Thus the next edge \(B_jB_{j+1}\) if present also has length \(h\). If one arm has ended, only comparisons with already treated indices of that arm are needed at each later stage of the other.

At the two endpoints the resulting distance \(A_mB_l>h\) is strictly larger than an available distance at each endpoint. If an arm has just one edge, its endpoint has the two targets \(W\) and the first member of the other arm, one of them at distance \(h\). This proves impossibility in all the propagated cases.

## 3. The equilateral triangle and two continuing arms

Here \(\theta=\pi/3,\ d=h=r\). For this section assume \(m,l\ge2\). Write \(a=A_1A_2,\ b=B_1B_2\), and let \(x,y\) be the turns at \(A_1,B_1\), respectively. We have \(x+y<\pi/3\).

At \(A_1\) both \(W,B_1\) are at distance \(r\) and all later \(B\)'s farther. Thus \(a\ge r\) by the nearest-class condition. By (2) all \(A_i,\ i\ge2\), have distance greater than \(r\) to \(B_1\). Hence \(b\ge r\) as well. At \(W\) the second-class requirement gives \(WA_2=WB_2\), since those are the first remaining entries on the two arms, and all exterior vertices are farther than at least one arm endpoint. In particular
\[
                      a^2+2ra\cos x=b^2+2rb\cos y.                 \tag{3}
\]

We claim that \(B_1 A_2>b\). First \(a-b<r/2\). This is immediate if \(a\le b\). If \(a>b\), then \(\cos x<\cos y\) and completing squares in (3) gives \(a+r\cos x\le b+r\cos y\), so \(a-b\le r(\cos y-\cos x)<r/2\). Thus
\[
\begin{split}
 b^2-B_1A_2^2
 &= -r^2+2ra\cos(\pi/3-x)-2rb\cos y\\
 &< -r^2+2r(a-b)\cos y<0 .
\end{split}
\]
The strict middle step uses \(x+y<\pi/3\). Moreover \(B_1 A_i\) strictly increases from \(i=2\) onward. In the vector from \(A_i\) to \(B_1\), the initial additional edge of length \(a\) and all subsequent edges on this arm have directions differing by less than \(L<\pi/3\). On the direction of the next additional edge the first of these edges projects to more than \(a/2\), while \(A_1 B_1\) projects to more than \(-r/2\). The other projections are positive. This proves the strict increase by squaring.

If \(b>r\), vertex \(B_1\) has a unique second distance \(b\). Even exterior vertices are farther, by (1) since **both** arm endpoints are at least this far. Hence \(b=r\). Now if \(a>r\), the second distance at \(A_1\) would have to be tied at \(A_2,B_2\). Indeed \(A_1B_i\) increases strictly with \(i\) by the acute heading range from the horizontal on that arm, and the two endpoint distances again exclude all exterior vertices from this minimum. But \(A_1B_2>\sqrt2 r\) by \(\beta<\pi/2\), while (3) gives
\[
                         a^2+ra<3r^2,\qquad a<\sqrt2 r.
\]
Consequently \(a=b=r\), completing the initial step of §2.

## 4. The equilateral triangle and one continuing arm

Rename the arms so \(m\ge2,\ l=1\). Drop the choice \(\beta<\pi/2\) if needed, and use the same coordinates. Again \(d=h=r,\ \theta=\pi/3\). We have \(L<\pi/3\) since the total turn of the path is less than \(\pi\). At \(A_1\) the nearest condition forces \(a=A_1A_2\ge r\). As in §3, (2) gives \(B_1 A_i>r\) for \(i\ge2\). Thus our diagonal can only be nearest at \(A_m\). If \(m\ge3\), the vector \(A_{m-1}B_1\) has positive projection on the direction \(A_m\) to \(A_{m-1}\), by the same \(a/2\) versus \(-r/2\) calculation. Thus \(A_mB_1>A_m A_{m-1}\), impossible.

It remains to consider \(m=2\) with \(A_2B_1\le a\). Write \(A_2=(s,t)\). In the chosen coordinates \(W=(r/2,-\sqrt3r/2),\ A_1=(0,0),\ B_1=(r,0)\), and \(s\ge r/2\) by the last distance comparison. Also \(t>\sqrt3r/2\) by \(a\ge r\) and the heading range \(\pi/3<\arg(A_1\to A_2)<2\pi/3\). Therefore the heading of \(B_1\) to \(A_2\) is strictly less than \(2\pi/3\). Each exterior vertex \(z\) has heading from \(B_1\) strictly between \(\pi/3\) and that heading, by convexity and the incoming edge \(WB_1\).

Since \(A_2z\ge A_2B_1\), the cosine rule gives
\[
               B_1z\ge2 B_1 A_2\cos\angle zB_1 A_2>B_1 A_2.
\]
In the sum of vectors from \(W\) via \(B_1\) to \(z\), the second vector is therefore longer, and makes a smaller acute angle with the first, than for the sum ending at \(A_2\). It follows that \(Wz>WA_2\). Thus the unique second distance at \(W\) is \(WA_2\), a contradiction.

This proves the proposition.

## 5. Scope

The local hypothesis cannot just be imposed on a hypothetical counterexample. Its vertices may have unique short distances together with large classes at other radii. The result does not claim that every convex polygon has a nearest diagonal. It gives a restriction on them if they exist. See the separate short-classification-20261215.md for the use of both the proposition and the absence of nearest diagonals.
