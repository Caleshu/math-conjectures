# Two repeated shortest classes force alternating turns

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This concerns [Erdős #982](https://www.erdosproblems.com/982). There is no initial hypothesis of equal sides, equal angles, closeness to a circle, rationality or symmetry. The assumption about the two local classes is essential to the argument. The full conjecture remains unresolved here.

**Theorem.** Suppose a strictly convex polygon with \(n\ge18\) vertices has at each vertex at least two occurrences of its nearest distance and at least two of its second smallest distinct positive distance whenever that distance exists. Then it is equilateral and its exterior angles have period dividing two. In particular it has a vertex with at least \(\lfloor n/2\rfloor\) distinct distances. When \(n\) is odd the polygon is regular.

The proof uses nearest-arcs-20261215.md and the elementary short-levels-20261215.md. No large-order incidence estimates or external finite computations are used. We write \(xy\) for distance, a turn for the positive exterior angle, and span for the smaller number of steps between two vertices in the boundary order.

## 1. At most two omitted vertices

A nearest diagonal has one endpoint nearest at the other. By the proposition of nearest-arcs, each has span two with a unique intervening vertex \(W\), say between \(x,y\), such that
\[
                    Wx=Wy=r\ge s=xy .
\]
The turn at \(W\) is at least \(2\pi/3\), and its only nearest vertices are \(x,y\). Call all vertices \(W\) arising in this way marked in this section. There are at most two. All other vertices except the immediate neighbours of marked vertices have no possible nearest targets except their two neighbours, so both incident side lengths there are equal.

Marked vertices cannot be adjacent. If they were, their equal incident side lengths would agree, and a chord across one of them of length at most that side length would reach the other from a non-neighbour. This contradicts its two specified nearest targets. Nor can they be two steps apart. Indeed suppose the order were \(x,W,y,W',z\). After deleting \(W,W'\) the new turn at \(y\) is its old turn plus half of each of the two removed turns, since each shortcut replaces two equal sides. Thus \(\angle xyz<\pi/3\), whence \(xz<\max(xy,yz)\). If the larger distance is \(xy\) (allow equality), at \(x\) neither \(W\) nor \(y\) can be nearest. The only candidate left is the other boundary neighbour, since a nearest diagonal must go across a marked vertex. This contradicts repetition. The other order of the two lengths is symmetric.

Delete the marked vertices to get \(Q\), a strictly convex polygon with at least 16 vertices. The edges replacing the two sides at each deleted \(W\) will be called bases. These bases have no common endpoint. Between bases, each chain of ordinary edges is equilateral by the nearest condition. At an endpoint \(x\) of a base \(xy\), let \(L\) be its incident ordinary side length. Its only possible nearest distances are \(r,s,L\) to \(W,y\) and the ordinary neighbour. Thus
\[
            L\ge s,\qquad r>s\quad\Longrightarrow\quad L=s          \tag{1}
\]
at both endpoints. In particular, \(s\) is nearest at both. For any other vertex \(z\) different from \(W,x,y\), the two strict diagonal inequalities give
\[
                         Wz>\max(xz,yz,r).                         \tag{2}
\]
Indeed \(Wz+s>r+xz,\ Wz+s>r+yz\), and \(xz,yz\ge s\).

If there are no marked vertices the given polygon is already equilateral. With one deleted vertex let the ordinary chain have side length \(L\). If \(s<L\), then \(r=s\). At endpoint \(x\) every internal ordinary vertex has only the two ordinary neighbours as nearest targets, at length \(L\). Therefore only its immediate ordinary neighbour is at distance \(L\) from \(x\), all other ordinary internal vertices farther. This makes \(L\) a singleton second distance at \(x\), impossible. Thus with at most one deletion \(Q\) is equilateral.

## 2. Two disjoint bases also give an equilateral polygon

Use bases \(x_1 y_1,x_2 y_2\) with omitted vertices \(W_1,W_2\), lengths \(s_i\) and equal incident lengths \(r_i\) at \(W_i\). Let the path \(X\) from \(x_1\) to \(x_2\) consist of \(k\) steps of length \(L\), and \(Y\) from \(y_1\) to \(y_2\) of \(l\) steps of length \(M\). Choose the naming with \(L\ge M\). Write \(D_X=x_1x_2,\ D_Y=y_1y_2\). Then
\[
        k+l=n-4\ge14,\qquad
        s_i\le M,\qquad D_X>kL/2,\quad D_Y>lM/2 .
\]
The projection bounds follow since after excluding the turns at \(W_1,W_2\) the total left is at most \(2\pi/3\), and in each path the internal turns sum to strictly less. Moreover \(|D_X-D_Y|\le s_1+s_2\le2M\). Therefore \(l\ge3\), else \(D_X>6M\) while \(D_X\le4M\). Also \(D_X>2M\). This holds directly for \(k\ge4\). For \(k\le3\) use \(l\ge11\) and \(D_X\ge D_Y-2M\).

We claim \(s_1=s_2=M\). If \(s_i<M\), then \(r_i=s_i\). At \(y_i\) the next ordinary neighbour is at distance \(M\). All other ordinary interior vertices have greater distance, by their nearest lists. Also \(D_Y>M,\ y_i x_j\ge D_X-s_i>M\) for \(j\ne i\), and \(y_i W_j>M\) by (2). Hence \(M\) is a unique second distance, proving the claim.

Suppose \(L>M\). By (1) we have \(r_i=s_i=M\) for both bases, so each removed turn is \(2\pi/3\). Let \(u_i,v_i\) be the original turns at \(x_i,y_i\). Include in a sum \(S_i\) these turns and the turn at the first interior point of \(Y\) from \(y_i\). If \(k\ge3\) also include the turn at the first interior point of \(X\) from \(x_i\). These sums are disjoint, and there is at least one uncounted ordinary turn since \(k+l\ge14\). Choose \(i\) with \(S_i<\pi/3\).

Abbreviate \(x=x_i,y=y_i,W=W_i,u=u_i,v=v_i\), and number the subsequent vertices \(X_1,\ldots,X_k\) along \(X\) from \(x\), \(Y_1,\ldots,Y_l\) similarly. The second distance at \(W\) must occur at both \(X_1,Y_1\). To justify this, every \(Y_j\) with \(j\ge2\) is farther than \(Y_1\) from \(W\). For \(j=2\) use the acute range of headings given by \(S_i\), and for \(j\ge3\) projection onto the middle heading gives
\[
                         WY_j>(j+1)M/2\ge2M\ge WY_1.
\]
The corresponding comparisons on \(X\) use \(WX_j>(M+jL)/2\ge M+L\) for \(j\ge3\), and the same acute range for \(j=2\) if \(k\ge3\). When \(j=k=2\), \(D_X\ge D_Y-2M>4M\) by \(l\ge12\), so \(WX_2>3M\ge WY_1\). The other omitted vertex is excluded by (2). This proves the assertion.

Comparing the two squared distances now gives
\[
             L^2+2ML\cos u = M^2+2M^2\cos v .
\]
In particular \(u>v\) since \(L>M\) and both turns are acute. Thus \(v<\pi/6\). Since \(u<\pi/3\), also \((L/M)^2+L/M<3\), so \(L<\sqrt2 M\).

At \(x\), the two vertices \(W,y\) are at distance \(M\) and \(X_1\) is at distance \(L\). All later \(X\) vertices are farther by the projection bound along \(X\). The direction of the first edge along \(Y\) makes angle \(\pi/3+v<\pi/2\) with the vector from \(x\) to \(y\). Thus \(xY_1>\sqrt2 M>L\). The first two \(Y\)-edge headings are both at angles in \((\pi/3,2\pi/3)\) from \(xy\), in the same sense, by \(S_i<\pi/3\). All subsequent ones stay between 0 and \(\pi\) since \(v\) plus all interior \(Y\) turns is less than \(2\pi/3\). Projecting perpendicular to \(xy\) gives \(xY_j>\sqrt3 M\) for \(j\ge2\). Finally \(xW_{3-i}>x x_{3-i}=D_X\ge L\) by (2). The second distance \(L\) at \(x\) would be unique, a contradiction.

This proves \(L=M\) and \(Q\) is equilateral in every case.

## 3. The shortest diagonals in the remaining polygon

Suppose at least one vertex was deleted. Normalize \(Q\) to have side length 1. All its diagonals have length strictly greater than 1. Otherwise at some retained vertex there would be another nearest diagonal of the original polygon, although every such diagonal already appears as a base. Indeed by (1) and the ordinary chains the nearest distance in the original polygon at every retained vertex is 1.

Write \(N=|Q|\), \(d\) for its shortest diagonal length, \(G\) for the undirected graph of diagonals of this length. We first specify the only possible vertices of degree one, always taking degrees on the nonempty support. For any retained vertex not on a given base, the removed point over that base is at distance strictly greater than \(d\) from it, by (2) since at least one of the two base endpoints is a non-neighbour in \(Q\). Thus all degree-one vertices of \(G\) must be endpoints of bases with \(r=d\), where \(r\) again denotes the two original equal incident lengths at the removed point. Call such bases distinguished. Also **both** endpoints of every distinguished base must be incident to \(G\), since at each the removed vertex alone cannot supply the second distance \(d\). A removed vertex with \(1<r<d\) would already give a singleton second distance at each endpoint. When \(r=1\) it only repeats the first distance.

Let \(U\) be the maximum turn in \(Q\). The turns at the two endpoints of each base are strictly greater than half the omitted turn. Thus \(U>\pi/3\). Write a turn as large when it strictly exceeds \(\pi/3\). By the angle sum there are at most five large turns. Both endpoints of each base have large turns.

Here are the facts needed from short-levels-20261215.md §§1–3. We recall their proofs to keep track of the hypotheses.

* Each edge of \(G\) spans two or three steps. For a longer span one of the two paths between its endpoints has total internal turn less than \(\pi\). Removing its first and last unit edges gives a strictly shorter diagonal by the inward comparison. A two-step occurrence has middle turn \(U\), since the length \(2\cos(t/2)\) decreases with the internal turn \(t\). In a three-step occurrence the two internal turns \(a,b\) satisfy \(a+b<\pi\), as every three-step chord is longer than 1. Comparing
\[
           d^2=3+2(\cos a+\cos b+\cos(a+b))
\]
with both two-step squared lengths gives \(\cos a+\cos(a+b)\le-1/2\) and \(\cos b+\cos(a+b)\le-1/2\). Thus \(a,b>\pi/3\). Consequently every interior vertex of the short path of an edge of \(G\) has a large turn.
* There are no four consecutive large turns. Indeed among the five consecutive unit edge directions the four intervening angular gaps would exceed \(\pi/3\). If the wrap gap is less than \(\pi/3\), project the whole polygon on its middle direction. The \(N-5\) outside sides and the first and last of these five each contribute more than \(\cos(\pi/6)\), while the other three contribute at least \(-1\) each. This is impossible. Otherwise the arcs of angular length \(\pi/3\) centred at those five directions have disjoint interiors. The integral of the unit direction vector over each arc equals its central unit vector. The sum of the five vectors is minus the integral over the complement, which has angular measure \(\pi/3\). Its norm is at most 1 by projecting on the direction of the integral and comparing with the maximum integral of cosine over a set of angular measure \(\pi/3\). This contradicts the strict diagonal bound.

## 4. Paths between the exceptional endpoints

Cut the cyclic list between two vertices with turns not large. They exist since \(N\ge16\). No edge of \(G\) can use this cut in its short path. Each maximal run of \(t\) large turns, where \(1\le t\le3\), now defines a subgraph by taking the edges with their short path interiors in that run. Number locally with vertices \(1,\ldots,t\) the run and \(0,t+1\) its immediate neighbours. The possible edges are subsets of
\[
\begin{array}{c|l}
 t&\text{edges}\\\hline
 1 &02\\
 2 &02,\ 03,\ 13\\
 3 &02,\ 03,\ 13,\ 14,\ 24.
\end{array}
\]
These lists follow simply from the two allowed spans and the necessary large turns. Two successive subgraphs can meet only at one vertex, the intervening vertex when the two runs have just one ordinary turn between them.

The graph \(G\) is a forest. A simple cycle would have to lie inside a single such subgraph, since their ordering is linear with intersections of size at most one. Only the third row could contain one, and then all five edges must occur. All three turns would equal \(U\), with a three-step chord equal to a two-step one. This gives \(4\cos^2 U+2\cos U-1=0\) and \(2U<\pi\), hence \(U=2\pi/5\). But then the four sides from 0 to 4 would form consecutive sides of a regular pentagon, with closing chord of length 1, impossible.

Each component with an edge must now have at least two leaves, all of them endpoints of distinguished bases. In particular there is a distinguished base. Its two endpoints belong to a single run of large turns, and two different distinguished bases cannot be in the same run. We claim that there is a path **inside a single run subgraph** joining the endpoints of a distinguished base.

If there is just one distinguished base, its endpoints are the only possible leaves, and the claim follows by the intersections of the subgraphs. If there are two, one of their runs has size two because there are at most five large turns. Reflect the linear order if necessary so this run is the earlier of the two distinguished runs. Both its internal vertices 1 and 2 must have incident edges, so the second row of the table forces \(13,02\). Vertex 0 is not an allowed leaf, and no edge into an earlier subgraph can occur there. In fact such an edge would belong to a finite tree attached only at 0 and with no allowed leaf away from 0, since all distinguished endpoints are on the other side. Thus \(03\) must occur, proving the claim also in this case.

## 5. The base angle prevents any such path

Name the two endpoints of the base \(1,2\) in local indices, reversing the run numbering if needed. The base has length 1, and the omitted vertex has two incident lengths \(r=d\). Therefore if its turn is \(2\delta\), then
\[
            \cos\delta=\frac{1}{2d},\qquad
             u_1>\delta,\quad u_2>\delta,
\]
where \(u_i\) now denotes the turn at the retained vertex \(i\) in \(Q\).

From the table the path must be either
\[
                         1,3,0,2 \qquad\text{or}\qquad 1,4,2 .
\]
In the first case \(u_1=u_2=U\) and a three-step length equals the two-step length, giving \(U=2\pi/5\) as before. Then \(d=2\cos(\pi/5)\), so \(\delta=2\pi/5\), contrary to the strict turn bound.

For the second path \(u_3=U,\ d=2\cos(U/2)\). Comparing the chords \(14\) and \(24\) gives
\[
      1+4\cos(U/2)\cos(u_2+U/2)=0,\qquad
                         u_2+U/2=\pi-\delta .                      \tag{3}
\]
The second equality uses \(u_2+U<\pi\). We have \(U<2\pi/3\) by the strict lower bound 1 on two-step lengths. If \(U\le2\pi/5\), then \(d\ge2\cos(\pi/5)\), so \(\delta\ge2\pi/5\ge U\), impossible. For \(2\pi/5<U<2\pi/3\),
\[
                    4\cos(U/2)\sin(U/4)>1.
\]
Indeed for \(z=\sin(U/4)\) the left side is \(4z(1-2z^2)\), strictly concave on the interval from \(\sin(\pi/10)\) to \(1/2\), with endpoint values 1. Thus \(\cos\delta<\sin(U/4)\) and \(2\delta>\pi-U/2\). Equation (3) gives \(u_2<\delta\), again impossible.

The contradiction excludes every deletion. The polygon is equilateral. Applying §§4–5 of short-levels-20261215.md (using the lemma of its §3) yields the classification and the required pinned-distance conclusion.

## 6. What remains

In a counterexample at even order \(n\ge18\) this proof requires a singleton among the first two distance classes at some vertex. It gives no upper bound on the compensating triples or larger classes. The second-shortest assumption genuinely entered the geometric propagation. No conclusion for an arbitrary hypothetical failure can be obtained by simply dropping that assumption.

See check_nearest_arcs.py and check_short_levels.py for independent exact checks of parts of these arguments. They do not certify the full proof.
