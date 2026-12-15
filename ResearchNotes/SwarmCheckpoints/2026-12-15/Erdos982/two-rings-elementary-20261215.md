# Pinned distances on two concentric circles

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This is a proposed elementary all-order result for a restricted family in [Erdős #982](https://www.erdosproblems.com/982). No arithmetic restrictions on radii or angles, finite search, or asymptotic results are used. External mathematical review is still needed. This does not settle arbitrary convex polygons.

**Theorem.** For any strictly convex polygon of order \(n\) whose vertices lie on two concentric circles, there is a vertex determining at least \(\lfloor n/2\rfloor\) distinct positive distances to the other vertices.

It suffices to treat even orders. Deleting one vertex at an odd order greater than three preserves strict convexity and the numerical threshold. Triangles are immediate.

## 1. Setup

Let the vertices of a strictly convex \(2m\)-gon lie on two circles centred at \(O\), of radii \(R>1\) and 1. Write \(A\) for the outer points, \(B\) for the inner points, \(a=|A|,\ b=|B|\). We prove that at least one vertex has \(m\) distinct positive distances.

Suppose every vertex has at most \(m-1\). A single circle is impossible since each positive distance occurs at most twice at any pin. The centre \(O\) is interior. Otherwise the rays lie in a closed semicircle. At any angular endpoint both separate lists contain only distinct distances, and their sizes sum to \(2m-1\). This last observation also handles a repeated ray or a repeated angular endpoint, since the rays in one layer are always distinct. Thus rays are now distinct even between layers, and the polygonal order is the angular order. Each angular step is strictly less than \(\pi\).

Use cyclic indices modulo \(2m\). A vertex \(p\) has opposite index \(z=p+m\), with this notation referring to labels, not to a vector sum. A half-window between them is one of the two arcs of \(m\) steps. Either choice of direction has \(m\) targets from its initial pin, including the final endpoint. Each such list has a repeated distance.

For two outer endpoints of an angular arc of length at most \(\pi\), distances strictly increase from the first through the other, even with intermediate inner vertices. Indeed for outer \(p,x\) and an intervening vertex \(y\), the point \(y\) is on the side of the chord \(px\) away from \(O\) when the arc is shorter than a semicircle. Thus
\[
 (y-p)\cdot(y-x)=|y|^2-R^2-(p+x)\cdot(y-(p+x)/2)\le0.
\]
When the endpoints are antipodal the last dot product is zero. At \(y\) the angle subtended by \(p,x\) is therefore at least a right angle, and replacing \(x\) by a point strictly between \(y\) and \(x\) on this arc only increases that angle, by the ordering of rays at \(y\). The claimed strict increase follows by the cosine rule.

Consequently no two outer rays are antipodal, and for every outer pin \(p\) its opposite-index point \(z\) is inner. In fact \(z\) and the angular antipode of \(p\) lie in the **same open gap between consecutive outer rays**. Otherwise an outer vertex would occur at step at least \(m\) on an arc of length at most \(\pi\) from \(p\).

An outer gap in this proof refers to the open angular interval from one outer vertex to the next outer vertex, with its angular length. It can contain inner points. The existence of two distinct outer points follows already from the tie at an outer pin in its chosen window, as detailed in §2. If there were only one outer point, its forward and backward windows would each consist entirely of inner points and the angularly shorter one would have distinct distances. Write
\[
 \psi=\arccos(1/R).
\]
If two outer vertices on an arc with separation at most \(\pi\) enclose an inner vertex, their angular separation is strictly greater than \(2\psi\). The chord's distance from \(O\) is \(R\cos(\Delta/2)\) for separation \(\Delta\), and the inner point must be strictly beyond the chord. The same lower bound for the length of any gap containing an inner vertex holds trivially if the gap exceeds \(\pi\).

## 2. Two ties force a short step and a large gap

For an outer pin \(p\), choose the half-window to \(z\) with angular length at most \(\pi\). Either choice is allowed in case of equality. Use the chosen direction as positive for this section, reflecting coordinates if necessary. Put \(p\) at angle 0.

In the window at \(p\) a repeated distance has targets \(x,y\), in this order, with \(x\) outer and \(y\) inner. The later target cannot be outer by the monotonicity just proved. Two inner targets on the arc have strictly increasing distances. Moreover \(y\) is beyond **all** outer points in this window by the same monotonicity. Write \(\alpha,\beta\) for the angles of \(x,y\) and \(s=1/R\). Then
\[
 \cos\alpha=(1-s^2)/2+s\cos\beta,\qquad
 0<\beta-\alpha<2\psi .
\]
Indeed for \(F(t)=\arccos((1-s^2)/2+s\cos t)\) one has \(0\le F'(t)<1\) on \([0,\pi]\), since
\[
 \sin^2 F(t)-s^2\sin^2t=(1-s^2)(1-s\cos t-(1-s^2)/4)>0.
\]
Thus \(\beta-\alpha\le\pi-F(\pi)<2\psi\), the latter by \(s-(1-s^2)/2>2s^2-1\).

In the reverse list from \(z\) to \(p\), any repeat has an outer target \(u\) followed by an inner target \(v\), since at an inner pin increasing either angular separation up to \(\pi\), or the target radius from 1 to \(R\), strictly increases distance. In the original direction the order is \(p,v,u,y,z\), allowing \(y=z\). We also have \(v\) before \(x\). Otherwise \(x,u\) enclose \(v\) on an interval of length less than \(2\psi\), an impossibility. In particular \(\alpha>2\psi\), so
\[
 2R\sin\psi<|p-x|=|p-y|\le R+1,\qquad R<5/3.                   \tag{1}
\]

For the reverse tie define
\[
 c=\frac{R-1}{R+1},\quad h(d)=2\arctan(c\cot(d/2)),\quad
 \xi=\arccos((R-1)/2),\quad h_0=\pi-2\xi=2\arcsin((R-1)/2).
\]
For outer endpoints and an intervening inner point at angular distances \(\ell,d\) from them on an arc of length at most \(\pi\), convexity implies
\[
 \tan(\ell/2)\tan(d/2)>c,\quad\text{equivalently}\quad \ell>h(d). \tag{2}
\]
This is the condition that its projection on the midpoint ray, \(\cos((\ell-d)/2)\), be greater than \(R\cos((\ell+d)/2)\).

Let \(g\) be the angular distance from \(v\) to \(u\), and \(t\) that from \(v\) to \(z\). Apply (2) to \(p,v,u\). The window length gives
\[
 g<t<\pi-h(g).
\]
In coordinates with \(v=1,\ u=R e^{ig},\ z=e^{it}\), the heading of \(u-v\) is
\[
 \omega=(\pi+g-h(g))/2.
\]
The interval just displayed is symmetric around \(\omega\). The scalar product of the unit ray at \(t\) with \(u-v\) is strictly greater than at its endpoint \(g\). By the reverse tie,
\[
 (R^2-1)/2=R\cos(t-g)-\cos t>R-\cos g.
\]
Therefore \(2\sin(g/2)<R-1\), giving \(0<g<h_0\).

By (1), \(R<2\), so \(h_0<\psi\) and \(h(h_0)=\xi\). The function \(h\) is decreasing, and \(d+h(d)\) is decreasing for \(0<d<\psi\). Indeed the derivative of the latter is \(1-c/(\sin^2(d/2)+c^2\cos^2(d/2))<0\) there. It follows that \(u\) is at angle greater than \(g+h(g)>\pi-\xi\) from \(p\). The same is true for \(x\), since either \(x\) is no earlier than \(u\) or we can apply (2) to \(p,v,x\) with an even smaller gap. Now
\[
 2R\cos(\xi/2)<|p-x|\le R+1
 \quad\Longrightarrow\quad R^2<R+1
 \quad\Longrightarrow\quad \xi>2\pi/5 .
\]
Here \(2\cos(\xi/2)=\sqrt{R+1}\). In particular
\[
 h_0<3\xi-\pi,\qquad \pi-\xi=\xi+h_0>\pi/2.                    \tag{3}
\]

Call a gap between consecutive outer vertices **large** when its length exceeds \(\pi-\xi\). The gap containing \(v\) is large and lies entirely in the chosen half-window. Indeed if its right endpoint has gap \(d\) after \(v\), then \(0<d\le g<h_0\) and its left endpoint has gap greater than \(h(d)\) before \(v\) by (2). Their sum exceeds \(\pi-\xi\). The angular distance from \(u\) to \(z\) is less than \(\xi\), since \(u\) is more than \(\pi-\xi\) from \(p\).

Two further inequalities will be useful. For a same-side mixed tie at an outer pin with the outer target at angle \(\alpha\), define the angular displacement
\[
 J(\alpha)=\arccos\bigl(R\cos\alpha-(R^2-1)/(2R)\bigr)-\alpha
\]
on the interval where this is defined, for \(0\le\alpha\le\pi\). It is strictly increasing there, by the strict contraction of \(F\) above, since \(J(\alpha)=F^{-1}(\alpha)-\alpha\). In our window,
\[
 \beta-\alpha=J(\alpha)>h_0.                                     \tag{4}
\]
Indeed at \(\alpha_0=\pi-\xi<\alpha\) the argument of the arccosine is negative and greater than \(-1\), and
\[
 \cos(\alpha_0+h_0)-\bigl(R\cos\alpha_0-(R^2-1)/(2R)\bigr)
     =(R-1)^3(R+1)/(2R)>0,
\]
with \(\alpha_0+h_0<\pi\). Also every large gap crossed as above has length at most
\[
 \alpha\le 2\arcsin((R+1)/(2R))<2\xi .                            \tag{5}
\]
To see that the gap ends by \(x\), recall \(x\) follows \(v\) and is outer. The last strict inequality follows from
\(4\sin^2\xi-(R+1)^2/R^2=(R+1)(R-1)(1+2R-R^2)/R^2>0\).

## 3. Consequences of the marked gap

Mark the gap just found in the direction of travel from \(p\) to \(z\), and mark the vertex \(v\) in it. Each outer source \(p\) makes one assignment to \(u\), with its chosen direction, opposite-index vertex \(z\) and mark \(v\). A priori several assignments can use a gap.

The marked \(v\) is the last inner vertex before the right endpoint \(X\) of this gap. Indeed its distance \(d\) in angle to \(X\) is less than \(\psi\). The chord \(vX\) lies strictly outside the unit disk except at \(v\), because \(v\cdot X=R\cos d>1\). An intervening inner vertex would be inside the triangle \(OvX\), impossible. Furthermore the angular step \(L\) immediately before \(v\) satisfies
\[
 L>h(d)-d>\xi-h_0=3\xi-\pi>h_0 .                                 \tag{6}
\]
With \(v=1\), the incoming edge has heading at least \(\pi/2-L/2\), since the preceding vertex has radius at least 1. The outgoing edge toward \(X\) has heading \((\pi+d-h(d))/2\). Strict positive turn gives (6). Thus within angular distance \(\xi\) of the right endpoint, on the gap side, the **only** inner vertex is \(v\). The corresponding assertion at the left endpoint holds for the reverse mark.

If a gap is marked in both directions, it contains **exactly two inner vertices**, one adjacent to each endpoint. They must differ since the gap is longer than \(2h_0\). Any further vertex in the gap would have to be farther than \(\xi\) from each endpoint, contradicting (5).

At the reverse pin \(z\) the chosen half-window of \(m\) targets has exactly one pair tied, namely \(u,v\). For any such pair §2 requires a large gap entirely in that window, and there is room for only one by (3). Its marked vertex for that direction is unique. With \(v,z\) fixed there is at most one \(u\) since outer distances strictly increase on this side from \(z\). Thus those \(m\) targets already give \(m-1\) distances. All distances at \(z\) are represented there. In particular the initial point \(p\) is a farthest vertex from \(z\), since in the window it has greatest angular distance and greatest radius.

For a given outer \(u\) and direction, at most one source \(p\) assigns to \(u\). Indeed \(v\) precedes \(u\) by less than \(h_0\). The large gap ending between \(v\) and \(u\), possibly ending at \(u\), is unique since two such ends would be separated by a large gap. The marked \(v\) is therefore fixed. Two opposite-index witnesses \(z\) for \(u,v\) on the same open arc after \(u\) and before returning to \(v\) would both lie on their perpendicular bisector. This is impossible by strict convexity. To see it, the line passes through the midpoint of \(uv\), so two other vertices on it would have to lie on opposite sides of \(uv\). Each \(z\) determines its \(p\).

Delete the open large gaps from the angular circle. Call each remaining closed interval a region and count only its outer vertices when speaking of its size. It can consist of a single outer point. Every assignment leaves its source region and reaches the next one in its chosen direction, as it crosses exactly one full large gap. The assigned \(u\) lies within \(h_0\) of the first outer point of that next region, in its first consecutive run of outer vertices, since \(u\) is within \(h_0<2\psi\) of the marked vertex. Here a run uses adjacency in the whole polygon. Two different outer runs are separated by an intervening gap containing an inner point.

There are at most three large gaps by (3), and at least two. Indeed if there were only one, it would be crossed by every chosen window and have length less than \(\pi\). No angular antipode of an outer vertex could be inside it, since crossing the entire gap happens before reaching that antipode. Thus its translate by \(\pi\) would be free of outer rays and contained in another gap of at least its length, a contradiction.

## 4. Three large gaps, the possible directions

Write the regions \(R_1,R_2,R_3\) in order, with cyclic subscripts. For every outer vertex of \(R_1\) the angular antipode is in the gap from \(R_2\) to \(R_3\). Indeed the arc from the start of \(R_1\) through the end of \(R_2\) has length less than \(2\xi<\pi\), by subtracting the other two large gaps. The reverse argument applies to \(R_3\). Thus all the opposite-index vertices for \(R_1\) are in that same gap, by §1.

Each direction of assignment between two regions can occur at most once. To see this, consider \(R_1\to R_2\). Its opposite-index vertex \(z\) is in the gap from \(R_2\) to \(R_3\) within \(\xi\) of the end of \(R_2\), since \(z\) follows \(u\in R_2\) by less than \(\xi\).

* If \(R_3\to R_2\) occurs, that gap is marked toward \(R_2\), and §3 permits only one such \(z\).
* If \(R_2\to R_3\) occurs, the mark is at the other end. It is within \(h_0\) of the start of \(R_3\), hence farther than \(\xi\) from the end of \(R_2\). Thus \(z\) must be more than \(\xi\) before the start of \(R_3\). Measure angles from the start of \(R_1\). The start of \(R_3\) is strictly before \(2\pi-(\pi-\xi)\) by the length of the last gap. Therefore \(z\) has angle less than \(\pi\). Among the outer points of \(R_1\) the one farthest from \(z\) can then only be its first one. This forces \(p\) to be that point.
* If neither occurs, both \(R_2,R_3\) send all their assignments to \(R_1\). By the first bullet with the regions renamed or reflected, each of those regions has size one. In particular \(R_2\) has just one possible \(u\), and the fixed-direction uniqueness of §3 applies.


The same conclusion holds in every direction. Thus each region has size one or two, by its number of outgoing assignments. A region receiving both ways must contain two outer points and these must be consecutive vertices. In fact, from either side the opposite-index point \(z\) in the incoming assignment is the mark just beyond the receiving region, by the first bullet. It is adjacent to the last outer vertex on that side. So \(y=z\) in the outer tie at its source, since \(y\) follows all outer targets in the window. The gap from that last outer vertex to \(z\) is below \(h_0\). By (4) the associated \(x\) must precede that last outer vertex, and the interval \(x\) to \(z\) is shorter than \(2\psi\). The two outer points must therefore be consecutive. Also \(x\) belongs to the receiving region since it follows the forward mark \(v\).

Thus the incoming count at any region is at most its size. The total incoming and total outgoing counts agree, so each region has incoming count equal to its size. Moreover the assigned \(u\) for any incoming assignment is the first vertex of the receiving region in that direction. This is automatic at a singleton. For two vertices, \(v\) precedes the region and \(z\) follows it. In the assignment in the other direction, the outer tie spans from the other direction's first outer point to \(v\), an angular distance greater than \(h_0\) by (4). Thus the last point in the present direction cannot be \(u\), since \(u\) follows \(v\) by less than \(h_0\).

The directed graph on three regions has no repeated arrows, is balanced at each vertex and has no unused vertex. It either contains a directed three-cycle or consists of two pairs of mutually opposite arrows with a common middle region. Indeed if there is no directed three-cycle, successively extracting directed cycles in this balanced graph leaves only pairs of opposite arrows, with two pairs needed to cover the regions and all three pairs excluded.

## 5. A directed three-cycle is impossible

Take an orientation in which the three-cycle goes forward. For the assignment ending in region \(i\), let \(v_i,u_i,z_i\) have the roles in §§2–3. Write \(g_i\) for the angle from \(v_i\) to \(u_i\), and \(k_i\) for the angle from \(u_i\) to \(z_i\). In each case \(u_i=x\), the first outer point of the receiving region. This follows from §4 in the two-point case, and in the singleton case because \(x\) follows \(v_i\). Thus
\[
 k_i>h_0,\qquad g_i+k_i<\pi-h(g_i).
\]
The first inequality uses (4) and the fact that \(y\) is no later than \(z_i\). The second uses §2. The vertex \(z_{i-1}\) lies in the large gap preceding region \(i\), within \(\xi\) of the left end, so precedes \(v_i\). Thus by (6) the angle from \(z_{i-1}\) to \(u_i\) exceeds \(h(g_i)\). The three forward arc lengths from one \(z\) to the next would consequently sum to more than \(2\pi\) if we show
\[
 h(g_i)+k_i>2\pi/3.                                               \tag{7}
\]

Here are details of that bound. Suppress the index, put \(e=R-1\), and let \(k'=\pi-g-h(g)-k>0\). The equation
\[
 (R-\cos g)\cos k+\sin g\sin k=(R^2-1)/2
\]
from the reverse tie has the two roots \(k,k'\) in the interval \(0<k<\pi-g-h(g)\), counting a tangent root twice. This is the symmetry about \(\omega\) from §2, applied to \(t=g+k\). In the tangent half-angle variable it is a quadratic, so
\[
 \tan(k/2)\tan(k'/2)=
 \frac{e^2-4\sin^2(g/2)}{e(R+3)+4\sin^2(g/2)} .
\]
Write \(r=2\sin(g/2)/e\in(0,1)\). Since \(\tan(k/2)>\tan(h_0/2)=e/\sqrt{4-e^2}\), we obtain
\(k'<4(1-r^2)/(4+e)\).
Also \(g=2\arcsin(er/2)\le \pi e r/3\), by the convexity of arcsine up to \(1/2\). Completing a square gives
\[
 g+k'<\frac4{4+e}+\frac{\pi^2 e^2(4+e)}{144}\le 1.
\]
The right side before the last comparison is convex for \(0\le e\le2/3\). Its endpoint values are \(1\) and \(6/7+7\pi^2/486<1\), using \(\pi<22/7\). This proves (7) since \(1<\pi/3\). Only the two pairs of opposite arrows remain. They will lead to the configuration in §8.

## 6. Two large gaps

Name the regions \(P,Q\) in that order and the gaps \(G\) from \(P\) to \(Q\) and \(H\) from \(Q\) to \(P\). Each region sends all its assignments to the other. We claim the incoming count of a region is at most its size. If it receives from one direction only, this follows from §3. If it receives both ways and has at least two outer runs, its first and last runs are disjoint, and each receives at most its size. If it receives both ways and has a single outer run, an entering assignment's \(z\) lies in the large gap on the other side of that run. Indeed it follows \(u\), the region has no inner points, and the window cannot cross a second large gap. That next gap is marked toward the run by the other direction. Within \(\xi\) of the end there is just one such \(z\). Thus there are at most two incoming assignments. The single run must have at least two outer vertices. As in §4, \(y=z\) lies within \(h_0\) of the last outer point, so by (4) the corresponding \(x\) must be earlier in the run. This proves the count.

Hence the two regions have equal sizes, and every region receives as many assignments as its size. Each is of one of the following forms.

1. A single outer run, receiving from one direction only. All its vertices are used as targets \(u\), and they are within \(h_0\) of the same mark.
2. A single run of size two receiving both ways. As in §4 the incoming target \(u\) is the first outer vertex in its direction.
3. Two outer runs, each receiving from its adjacent large gap. All their vertices are used once as \(u\), since the two end runs must account for every assignment and there is fixed-direction uniqueness.

If either gap has length at least \(\pi\), there can be no assignment crossing it. Then both regions have form 1, and we treat them in §7.

Suppose both gaps are shorter than \(\pi\). Compare the full angular interval of \(Q\) with the one of \(P\) translated by \(\pi\), on the real line with \(P\) before \(Q\) in the original order. The two intervals overlap, since the translated end of \(P\) is strictly beyond the start of \(Q\), and the translated start of \(P\) strictly before the end of \(Q\). No individual outer run intervals of different types overlap or touch. Otherwise some outer ray has its angular antipode on or between the extreme outer rays of another run, impossible by §1.

Suppose both regions have two runs. Write \(A_1,A_2\) for the shifted runs of \(P\) and \(C_1,C_2\) for those of \(Q\) in their original positions. Interchange the two regions if needed so that the leftmost run is \(A_1\). Every run strictly exterior to the other region's interval is a singleton. For instance for \(A_1\) left of \(C_1\), the angular antipodes of its original vertices are in \(G\), and hence their \(z\)'s are in \(G\) too. Their assignments enter \(Q\) via \(H\), since any outer vertex of \(Q\) is more than \(\pi\) ahead of the original vertices of \(A_1\) in the forward direction. The gap \(G\) is marked toward \(Q\), so there is only one possible \(z\), within \(\xi\) of the start of \(Q\). Reversing or exchanging gives the other cases.

If the order is \(A_1,C_1,C_2,A_2\), both regions have size two since \(P\) consists of two exterior singletons. The assignment from the first of these enters \(Q\) via \(H\) and ends its window at the mark in \(G\) adjacent to \(C_1\). Thus \(y=z\) lies just after the last outer point in that window, at angular distance below \(h_0\). The corresponding \(x\) must be earlier than that last point by (4), yet in the same outer run since \(x\) to \(y\) is shorter than \(2\psi\). This is impossible for the singleton \(C_1\).

The order \(A_1,A_2,C_1,C_2\) contradicts the strict overlap of region intervals. In the remaining order \(A_1,C_1,A_2,C_2\), the two exterior singletons have their \(z\)'s in \(G\), one adjacent to each end. But \(G\) is marked both ways, so those are the only two inner vertices in \(G\) and are consecutive. Their opposite-index vertices are then consecutive as well. This is impossible, as the two exterior singletons are separated by \(H\), also marked both ways and containing two inner vertices.

It remains that one region has just one run. The two regions cannot both have a single run by overlap. Thus the single run lies strictly between the two runs of the other region in the translated comparison. Every vertex in the latter two runs sends to the single run, from one direction for each run. Indeed whether a source and its assigned target are less than a half-turn apart going forward is fixed by which of their two intervals lies first after translating the \(P\)-interval by \(\pi\). Consequently the single run receives both ways, has size two and the other region consists of two singletons. This is the configuration of §8.

## 7. Two runs facing one another across one gap

In this case each outer run has the same number \(r\) of vertices, and the two runs exchange all assignments bijectively over one gap \(G\). Denote its two marks by \(v\) and its counterpart at the other end. For a fixed direction, all outer points in the receiving run occur as \(u\) with the same \(v\), and lie within \(h_0\) of it in angle. In particular each run has angular width less than \(h_0\).

Suppose \(r\ge3\). List the first run in forward order \(p_1,\ldots,p_r\), then the gap \(G\), then the other run. Let \(z\) be opposite \(p_r\) in index. In the chosen forward window \(z\) comes after the receiving run, since there are no inner vertices in that run. Measure angles from \(p_r\) at 0 and let \(d\) be the last step \(p_{r-1}\) to \(p_r\). Since \(p_r\) is farthest at \(z\), comparing it with \(p_{r-1}\) gives \(\theta_z\ge\pi-d/2\), by the cosine comparison with \(0<\theta_z\le\pi\). Thus the angular antipode of \(z\) lies between the midpoint of that step and \(p_r\). All \(p_1,\ldots,p_{r-1}\) have distinct angular distances less than \(h_0\) from this antipode, so they have distinct distances from \(z\), all greater than 2 by
\[
 1+R^2+2R\cos h_0=4+4(R-1)-(R-1)^3>4 .
\]
But all distances at \(z\) are represented in the window from \(p_r\) to \(z\). No other outer point there except \(p_r\) can match these distances. All others are at angles at least \(\pi-\xi>h_0\) ahead of \(p_r\) and no later than \(z\), hence farther from the angular antipode of \(z\) than \(h_0\). Inner targets have distance at most two. At least two distinct distances would need to equal \(|z-p_r|\), impossible.

Suppose \(r=2\). The two outer points in each run are closer to each other than \(R-1\). To check this, for each receiving \(u\) the angle \(g\) from \(v\) satisfies
\[
 |u-v|\ge (R^2-1)/2,\qquad
 2\sin(g/2)\ge e q,\quad e=R-1,\quad q=\sqrt{\frac{e(R+3)}{4R}},
\]
by \(z\cdot(u-v)=(R^2-1)/2\) and \(|u-v|^2=e^2+4R\sin^2(g/2)\). Therefore the run width \(w\) is at most \(h_0-2\arcsin(e q/2)\). It follows that
\[
 2\sin(w/2)\le e\bigl(1-q\sqrt{1-e^2/4}\bigr)<e/R .
\]
For the last step, \(R(R+3)(1-e^2/4)>4e\) since \(0<e<2/3\). The same width also satisfies
\[
 2w\le 2e\bigl(\pi/3-\sqrt{2e/3}\bigr)\le 4\pi^3/243<\pi/5 .
\]
Use \(q\ge\sqrt{2e/3}\), \(h_0\le\pi e/3\) and maximise the middle expression by differentiation.

At every outer pin the other member of its run now gives a distance shorter than any inner distance. The \(b=2m-4\) inner targets must therefore have at most \(m-2=b/2\) distinct distances. They must pair completely under reflection across that pin's radial line. Composing the reflections associated to one run shows that \(B\) is invariant under rotation by \(2w\). This puts an inner point \(2w<\pi/5\) before any given mark \(v\), contrary to (6) and \(3\xi-\pi>\pi/5\).

Finally suppose \(r=1\). At each outer pin the \(b=2m-2\) inner targets must pair completely. Thus \(B\) is invariant under the two distinct radial reflections and their nontrivial rotational product. Its vector sum is zero. At each inner pin the \(b-1\) other inner targets have at most \(b/2\) distances, so all but one are paired by reflection about its radial line. The zero vector sum forces the last one to be antipodal, by projection perpendicular to that line. Therefore \(B\) is invariant under reflection about every one of its rays and is regular, since successive angular gaps agree. The two outer rays are halfway between successive inner rays by complete pairing. As \(G\) contains exactly two inner vertices its length is \(4d\), with \(d=\pi/b\) the gap from either endpoint to the nearest inner point. We have \(d<h_0<\pi/5\) and \(4d>h(d)+d>\xi+d\). Thus \(2\pi/15<d<\pi/5\) and the even number \(b\) must be 6. Now \(G\) has length \(2\pi/3\), forcing \(\sqrt3 R\le R+1\) by the outer tie from an endpoint with the other endpoint as its outer target. This gives \(R\le(\sqrt3+1)/2<1+2\sin(\pi/12)\), contradicting \(d<h_0\).

## 8. The ten-vertex configuration

We spell out why the last cases give the same ordered configuration. In §5 without a directed three-cycle, the two opposite-arrow pairs have a common middle region of size two and two singleton neighbours. In §6 the remaining case has one two-vertex run between the adjacent large gaps, and beyond those gaps the two singletons of the other region. In both cases, call the middle pair \(A_1,A_2\) in positive order, and the singletons \(L,N\) on the two sides. The two large gaps on either side of the pair are each marked both ways. Thus each contains exactly two inner points. The singleton \(L\) sends to the pair going forward, and \(N\) sends to it going backward. This is forced by which gap is crossed, and in §6 also by the translated interval order.

The opposite-index point of \(L\) is the inner mark immediately after \(A_2\), and that of \(N\) the inner mark immediately before \(A_1\), by §3. In particular the number of steps between \(L\) and its opposite is five. Hence \(m=5\) and the cyclic order is
\[
 L,\ l,\ V,\ A_1,\ A_2,\ Z,\ r,\ N,\ T,\ W.
\]
Here \(L,N,A_1,A_2\) are outer and the other six are inner. The index opposites of \(A_1,A_2\) are \(T,W\) respectively. The assignments beginning at \(L,N\) have \(x=u=A_1,A_2\) respectively by §§4,6. For those two assignments \(y=z\), since \(Z,V\) are adjacent to the pair.

Measure angles from \(L=0\). Write \(g\) for the angle from \(V\) to \(A_1\), and \(k\) from \(A_1\) to \(Z\). The ties
\[
 |Z-A_1|=|Z-V|=|V-A_2|
\]
give angle \(k\) from \(V\) to \(A_2\), hence \(g\) from \(A_2\) to \(Z\), since both corresponding arcs have length less than \(\pi\). Write \(s=k-g>0\) for the angular width of the middle pair. By the forward tie at \(L\) and its reverse analogue at \(N\), the arcs from \(L\) to \(A_1\) and from \(A_2\) to \(N\) both have the same length \(\alpha\), since \(J(\alpha)=k\) determines \(\alpha\) uniquely. We have
\[
 0<g<h_0< k<\xi,\qquad k+g<\pi-\xi,\qquad
 \alpha>\pi-\xi,\qquad \alpha+k\le\pi.
\]
The arc from \(N\) forward to \(L\) has length \(H=2\pi-2\alpha-s\). Let \(x\) be the angular step from \(N\) to \(T\), and \(y\) that from \(W\) to \(L\), so \(x+y<H\). In this section \(x,y\) denote angular steps, not the earlier targets. Let \(d_L,d_N\) be the steps from \(L\) to \(l\) and from \(r\) to \(N\). Both are less than \(h_0\) since these vertices are the other two marks.

At \(Z\) the four distinct distance levels in increasing order are
\[
 D_1=|Z-A_2|,\quad D_2=|Z-A_1|=|Z-V|,\quad
 D_3=|Z-l|,\quad D_4=|Z-L|.
\]
This follows from the saturated window of §3, from \(g<k\), and by comparing the two inner targets and the end target at the greatest angle. The angle \(N-Z=\alpha-g\) lies strictly between \(k\) and \(\alpha+k\), since \(\alpha>\pi-\xi=\xi+h_0\). Thus \(D_2<|Z-N|<D_4\), giving \(|Z-N|=D_3\). The corresponding equality at \(V\) gives \(|V-L|=|V-r|\). The two outer distances have equal angular separation and thus agree. Comparing the angles \(\alpha+k-d_L,\ \alpha+k-d_N\) at the inner targets gives \(d_L=d_N=d\).

The middle pair sends once to each singleton. In any such assignment let \(K_0\) be the angular distance from the receiving singleton to the corresponding opposite-index witness along its window. The mark just before the singleton has gap \(d\). The reverse tie at the witness gives
\[
 K_0+d=\arccos\bigl(R\cos K_0-(R^2-1)/2\bigr).                   \tag{8}
\]
Here \(K_0+d<\pi\) by the half-window. In particular \(K_0+d\) is strictly increasing as a function of the input \(K_0\) on the right, and at input \(k\) that right side equals \(k+g\) by the tie at \(Z\).

**First ordering.** If \(A_1\) sends forward to \(N\) and \(A_2\) backward to \(L\), the outer ties use those singletons and the first inner vertices beyond them, namely \(T,W\). Indeed the receiving singleton is the only possible \(x\) of §2, since the outer target must follow the mark in that window. Thus \(x=y=J(\alpha+s)>k\). In particular (8) gives \(x+d>k+g\). The angular separation from \(Z\) to \(T\) is \(\alpha-g+x<\pi\), since \(\alpha+s+x\le\pi\). This exceeds \(\alpha+k-d\), the separation from \(Z\) to \(l\). Both arcs from \(Z\) to \(W\) are longer than \(\alpha-g+x\), since the backward one has length \(\alpha+k+y\). Hence \(T,W\) give two different distances at \(Z\), both greater than \(D_3\), impossible.

**Second ordering.** Suppose \(A_1\) sends backward to \(L\) and \(A_2\) forward to \(N\). Their outer ties have displacement \(J(\alpha)=k\) and can use either inner vertex after the corresponding singleton, up to and including the witness. Therefore
\[
 y\le k\le H-x,\qquad x\le k\le H-y .
\]
The two values of \(K_0\) in (8) are now \(H-x,H-y\).

At \(Z\), the distance to \(W\) cannot equal \(D_4\). In fact the angular distance of \(L\) from \(Z\) is \(\lambda=\alpha+k\), and to have that same distance to an inner target at unsigned angle \(\gamma\le\pi\) would require
\[
 \cos\gamma=R\cos\lambda-(R^2-1)/2
     <R\cos\lambda-(R^2-1)/(2R).
\]
If the equality were possible, the final expression would be in \([-1,1]\), since \(\lambda>\alpha\) and \(J(\alpha)\) is defined. It follows that \(\gamma>\lambda+J(\lambda)>\lambda+k\). But one arc from \(Z\) to \(W\) has length \(\lambda+y\le\lambda+k\).

On the other hand the forward arc from \(Z\) to \(W\) has length \(\alpha-g+H-y\ge\alpha+k-d\) by (8), with equality only if \(H-y=k\). The backward arc has length \(\lambda+y>\alpha+k-d\). Hence \(|Z-W|\ge D_3\), and it must equal \(D_3\). We conclude \(H-y=k\) and \(d=g\). The reversed argument at \(V\) gives \(H-x=k\). Consequently \(x=y<k\), since \(x+y<H\).

At \(Z\) the angular distances to \(r,T\) are now \(\alpha-g-d,\ \alpha-g+x\), both less than \(\alpha+k-d\), and the former strictly smaller than the latter. These two inner targets must give \(D_1,D_2\) respectively. Comparing the two inner targets \(T,V\) that give \(D_2\), we have \(\alpha-g+x=k+g\). Using \(H=k+x,\ s=k-g\), we obtain
\[
 2\pi=2\alpha+s+H=\alpha+3k+g .
\]
But \(\alpha+k\le\pi\) and \(2k+g<\xi+(\pi-\xi)=\pi\). This is the final contradiction.

All cases have been excluded. The proof uses the two fixed radii and their common centre throughout. A reduction of the unrestricted conjecture to this family has not been found.
