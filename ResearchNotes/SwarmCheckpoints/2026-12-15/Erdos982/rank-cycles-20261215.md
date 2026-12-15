# Cycles of ties and the best distance rank of a target

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This concerns [Erdős problem 982](https://www.erdosproblems.com/982) at every order. The estimates below are insufficient for arbitrary polygons. They hold without arithmetic or symmetry assumptions.

## 1. A rank criterion

Let \(P\) have \(n\ge3\) points in strictly convex position and \(K=\operatorname{conv}(P)\). Write \(D_p\) for the number of distinct positive distances at \(p\in P\), \(T=\sum_pD_p,\ E=\binom n2\). For each target \(x\in P\) define
\[
 h_x=\min_{t\in K}\#\{y\in P:|ty|>|tx|\},\qquad H=\sum_x h_x.
\]
This allows observation from any point of the closed polygon. Ties at that point have the best rank in their class. Thus \(h_x=0\) means that some point of \(K\) sees \(x\) among its farthest vertices.

A pair \(y,z\) of distinct other vertices will be called an obstruction for \(x\) if at every \(t\in K\) at least one of them is strictly farther than \(x\).

**Theorem.**

* \(h_x\) equals the maximum number of pairwise disjoint obstructions for \(x\). Each obstruction is exactly a triangle \(yxz\) with obtuse angle at \(x\) and circumcenter outside \(K\).
* For every polygon,
\[
                       2(E-T)\le H.                                 \tag{1}
\]
More precise bounds are given in (4) and (5) below.
* In particular, if \(H<(1+(n\bmod2))n\), some vertex has at least \(\lfloor n/2\rfloor\) different distances. This holds if every target can be seen among the two farthest vertices from some point of \(K\), with the point allowed to depend on the target. Indeed at least the endpoints of a diameter have \(h_x=0\).
* If all vertices are deficient then at every oriented boundary edge \(p\to q\) there must be a target \(x\) and a cyclic order
\[
                    p,\ q,\ y,\ x,\ z,\qquad |px|=|pz|,\quad |qx|=|qy|. \tag{2}
\]
Here \(y,z\) are an obstruction for \(x\). Their perpendicular bisector crosses the open edge \(pq\). One can select the certificates for all the edges so that every \(x\) is used at most \(h_x\) times, even with the multiplicities in (4).

This last statement is a simultaneous constraint. In a polygon where many vertices have large \(h_x\), (1) alone may give little information. The directed version (5) also works for arbitrary pairs of pins.

## 2. Calculating the geometric quantity

Fix \(x\) and cut the boundary circle at \(x\), increasing the parameter in the positive direction. For each \(y\ne x\), the boundary points satisfying
\[
                          |ty|\le |tx|
\]
form a closed interval \(I_y\) containing \(y\) in its interior. In fact the inequality is a half-plane condition whose boundary goes through the midpoint of \(xy\), and \(x,y\) are strictly on opposite sides. A point of \(K\) satisfying any number of these conditions can be replaced by a boundary point. Extend the ray from \(x\) through the point, since \(x\) lies in none of the half-planes. The point \(x\) itself need not be considered. In particular \(h_x\) is \(n-1\) minus the maximum number of intervals containing a common point.

Two intervals are disjoint exactly for an obstruction. If \(\angle yxz\le\pi/2\), the midpoint of \(yz\) already satisfies both conditions. If the angle is obtuse, that midpoint satisfies neither. The circumcenter, if in \(K\), satisfies both. Conversely suppose \(t\in K\) satisfies both and \(|tz|\ge|ty|\), interchanging \(y,z\) if necessary. Move along \(tz\) to its first intersection with the perpendicular bisector of \(yz\). Until then the half-plane for \(z\) is retained because both endpoints satisfy it. The intersection therefore satisfies both conditions. Its segment to the midpoint of \(yz\) contains the circumcenter, proving the criterion.

The graph joining disjoint interval pairs is bipartite. At \(x\) the rays to all other vertices are ordered in a sector of width strictly less than \(\pi\), and every obstruction has its rays separated by more than \(\pi/2\). The two halves of the sector separate the endpoints of every edge. Deleting a vertex cover is equivalent to retaining pairwise intersecting intervals, which have a common point by the interval property. Thus the minimum vertex cover has size \(h_x\). By the bipartite matching theorem this is also the maximum number of disjoint edges. For an elementary verification, start from a maximum matching and follow alternating paths from all unmatched left vertices, traversing nonmatching edges to the right and matching edges to the left. No unmatched right vertex is reached, since that would augment the matching. The unreached left vertices and the reached right vertices then form a cover with exactly one endpoint per matched edge.

## 3. A cycle in two rows

Take any distinct pins \(p,q\) and the set \(S\) of vertices on the open arc **from \(q\) to \(p\)**. Write them in the order \(p,q,S\). The strict diagonal inequality in a convex quadrilateral implies
\[
 x<z\text{ in }S\quad\Longrightarrow\quad
             |qx|-|px|<|qz|-|pz|.                                \tag{3}
\]
Indeed \(|px|+|qz|>|pz|+|qx|\), by triangle inequalities at the intersection.

Form the bipartite incidence graph of the two distance lists on \(S\). Its vertices on each side are the values that occur on that list. A target \(x\in S\) joins its two distance values by an edge. Write \(t=|S|,\ d_p,d_q\) for the list sizes in distinct values, \(c\) for the number of connected components, and \(r_{pq}=t-d_p-d_q+c\) for the number of edges in excess of a spanning forest. Take \(c=0\) for an empty graph.

Say \(x\) is marked when it has a later equal target at \(p\) and an earlier equal target at \(q\), as in (2). Every cycle contains a marked edge. In fact choose an edge on the cycle with least sum of its two distance values. Each of its neighbors on the cycle has the same value in one row and strictly larger value in the other. Equality in both rows is impossible by (3). The two neighbors are therefore later at the equal \(p\)-value and earlier at the equal \(q\)-value by (3). This proves the assertion. Equivalently, the graph after deleting all marked edges is a forest, so there are at least \(r_{pq}\) marks.

A complementary fact uses a greatest sum instead and finds a target with an earlier equal at \(p\) and a later equal at \(q\). One needs the least-sum choice for the following obstruction.

## 4. Disjointness at a common target

For a marked \(x\) let \(Z\) be all later companions at \(p\) and \(Y\) all earlier companions at \(q\), restricted to \(S\). In the boundary order cut at \(x\) the order is \(x,Z,p,q,Y\). For \(z\in Z\), \(p\) is the **right** endpoint of \(I_z\), since \(z\) precedes \(p\) and \(|pz|=|px|\). Likewise \(q\) is the **left** endpoint of every \(I_y\) for \(y\in Y\). Every cross pair \(z,y\) is an obstruction. In particular \(h_x>0\).

Suppose a list of directed pairs \(p\to q\) has no repeated starting pin and no repeated ending pin. For every pair marking \(x\), match \(\min(|Y|,|Z|)\) vertices of its \(Y\) to different vertices of its \(Z\). At this same \(x\), all the matchings are disjoint. Indeed a vertex \(z\) cannot serve twice in \(Z\), since its interval right endpoint would force the same starting pin. The left endpoint treats \(Y\). Also \(Z\) must always be in the early half of the angular sector at \(x\), and \(Y\) in the late half by obtuseness. Therefore they can never exchange roles. The total number of matched pairs for \(x\) is at most \(h_x\).

For a single pin pair define \(s_{pq}\) to be the number of marked targets. Let
\[
 b_{pq}=\sum_{\text{marked }x}\min(|Y|,|Z|),\qquad
 g_{pq}=\sum_{\text{marked }x}|Y||Z|.
\]
In particular \(r_{pq}\le s_{pq}\le b_{pq}\le g_{pq}\).

Take the positive oriented boundary edges as the list. For \(pq\) an edge put \(e_{pq}=1\) if the boundary length \(|pq|\) occurs only once at \(p\), and \(0\) otherwise. Define \(e_{qp}\) analogously, and \(c_{pq}\) as in §3 on the other \(n-2\) targets. Summing gives
\[
 \boxed{\quad 2(E-T)+\sum_{pq\in\partial K}(c_{pq}-1+e_{pq}+e_{qp})
          =\sum_{pq\in\partial K}r_{pq}
          \le\sum_{pq\in\partial K}s_{pq}
          \le\sum_{pq\in\partial K}b_{pq}\le H .\quad}              \tag{4}
\]
Here \(d_p=D_p-e_{pq},\ d_q=D_q-e_{qp}\). Since \(c_{pq}\ge1\), (1) follows. If every vertex has \(D_p\le\lfloor n/2\rfloor-1\), the left term \(2(E-T)\) alone is at least \((1+(n\bmod2))n\). Moreover \(r_{pq}\ge c_{pq}+e_{pq}+e_{qp}+(n\bmod 2)\) on each edge, giving the claimed marks individually. No failure of the average bound needs to be assumed for (4).

A fractional version works for **all directed pairs**. If \(\mu_{pq}\ge0\) has each row and column sum at most 1 and zero diagonal, then
\[
               \sum_{p\ne q}\mu_{pq}r_{pq}
                  \ \le\ \sum_{p\ne q}\mu_{pq}b_{pq}\ \le H.       \tag{5}
\]
Indeed use the same individual matchings with weight \(\mu_{pq}\) per pair. Every vertex of the obstruction graph at a fixed \(x\) has total weight at most one because its role and relevant endpoint are fixed. Its minimum cover of size \(h_x\) bounds the total matching weight. One may also restrict (4) or (5) to a selection of directed pairs and use only the obstruction edges they actually supply, or just the \(h_x\) of targets they can mark.

## 5. Additional tests at the boundary

For every adjacent \(p,q\), (2) and (3) give
\[
                         |py|>|pz|,\qquad |qy|<|qz|.
\]
Thus the perpendicular bisector of \(yz\) passes through the open edge \(pq\). For a fixed \(p,q,y,z\) the point \(x\) is determined uniquely, since its distances to \(p,q\) and its side of their line are specified. Let \(I\) count the isosceles triples by apex, including an equilateral triple three times. Each pair \(y,z\) has two bisector crossings on the polygon boundary. The \(I\) crossings at vertices cannot be used as above, and the \(n\) midpoints of polygon sides cannot be used for their own pairs. Consequently
\[
                       \sum_{pq\in\partial K}g_{pq}\le 2E-I-n .     \tag{6}
\]
For arbitrary directed pin pairs the sum \(\sum_{p\ne q}g_{pq}\) counts each obstructing triangle with both indicated interval endpoints at vertices exactly once. Indeed the vertices \(p,q\) are then its unique right and left endpoints as in §4, in the required order. Each triangle can be obtuse at only one vertex.

Here is a separate geometric check for a long pin pair. If all targets in a subset of \(S\) project onto the closed segment \(pq\) under orthogonal projection onto its line, their incidence graph is a forest. Put \(p=(0,0),q=(d,0)\) with the targets above the axis. The abscissae of these targets are strictly between 0 and \(d\) when the pins are diameter endpoints, but the statement allows equality. The upper chain of the polygon on these targets and \(p,q\) has strictly ordered target abscissae and strictly concave heights between them. This follows by convexity and the absence of three collinear points, allowing a vertical first or last edge. In any nonempty subset a target of least height is therefore leftmost or rightmost. In the former case its distance to \(p\) is strictly least, in the latter its distance to \(q\) is strictly least. This gives a degree-one endpoint for an edge in every nonempty subgraph, proving the forest assertion. In particular any cycle of two diameter-pin rows on the other vertices must use both sides of the diameter.

## 6. Sharp examples for individual steps

One target can account for arbitrarily many consecutive edges. Take \(x=0\) and \(k\ge2\) distinct points \(p_i\) on the unit circle with angles \(\theta_1<\cdots<\theta_k\) spanning less than \(\pi/6\). Include also the two rotated copies \(z_i,y_i\) at angles \(\theta_i-\pi/3,\theta_i+\pi/3\), respectively. These \(3k\) points are on an open semicircle and together with \(x\) are strictly convex. For each \(i<k\) the edge \(p_i p_{i+1}\) has the mark \(x\) with companions \(z_i,y_{i+1}\), since both ties have length 1. These supply \(k-1\) disjoint obstructions. At any \(p_j\) only the \(j-1\) earlier \(z\)'s and \(k-j\) later \(y\)'s are strictly farther than \(x\). Hence \(h_x=k-1\). All other targets have rank parameter zero, being farthest from \(x\). Thus \(\sum s_{pq}=\sum b_{pq}=H=k-1\) on this family. The example does not claim that the marked edges all lie on incidence cycles.

For two adjacent pins, \(s_{pq}=r_{pq}\) is possible even with arbitrarily large cycle rank. Use the construction of crossing-ties-20261215.md, §4 with a complete \(k\)-by-\(l\) grid of radii. For clarity take \(p=(0,0),q=(e,0)\), and on the upper side distances \(1+eA_i,1+eB_j\) with \(A_i=i/(2kl), B_j=j/(2l)\) for \(0\le i<k,\ 0\le j<l\). Their differences are distinct. As \(e\) decreases to zero, the upper intersections converge to distinct points of the open upper unit semicircle, with first coordinates \(A_i-B_j\), so the polygon is strictly convex for all sufficiently small \(e>0\). Triples with both pins have positive area by the choice of the upper side. The marked edges in the incidence graph are exactly those pairs with neither radius maximal. This gives \(s_{pq}=(k-1)(l-1)=r_{pq}\).

## 7. Scope

The criterion uses the best ranks on the continuous polygon. A polygon with many points very close to straight sides can have many targets of high best rank. The argument gives no general estimate \(H<n\). Discarding obstructions unless their endpoints occur at suitable vertices is often much sharper, but there is no proof here that the restricted matching count in (4) always falls below the required lower bound for a failure.

The script check_rank_cycles.py computes the best ranks by exact boundary intersections, independently builds the incompatibility graphs by triangle circumcenters, and checks the matching, cycle and bisector assertions on finite inputs. The theorem itself uses no computation.
