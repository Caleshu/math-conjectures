# A degree cost for a fixed residue of all terminal paths

Private draft, 13 December 2026. This obstruction concerns one proposed construction for Erdős #64. It does not rule out graphs whose path lengths lie in several residue classes.

**Theorem.** Let \(H\) be a finite connected simple graph without a four-cycle. Let \(s,t\) be distinct vertices of degree two, and let every other vertex have degree two or three. Suppose adding a marked edge \(e=st\), even if this creates a parallel pair, makes the graph bridgeless. Write \(b\) for the number of vertices of degree three in \(H\) and \(p\) for the number of degree-two vertices *other than* \(s,t\). If every simple \(s,t\)-path has the same length \(r\) modulo an integer \(q\ge3\), then
\[
 p\ \ge\ \frac{b+2}{4}+2+\frac12\,{\bf1}_{r\ne1\pmod q}. \tag{1}
\]

In particular any two specified terminals of a biconnected four-terminal piece with four vertices of degree two and all others of degree three, without a 4-cycle, have path-length differences of greatest common divisor 1 or 2. Here a singleton spectrum would also be ruled out, since it is constant modulo every \(q\). Likewise, consider a cubic graph and a 2-connected region with two distinguished degree-two vertices. If very few other vertices have lost degree, a constant residue modulo an integer at least three cannot be imposed between these terminals.

For graphs with at most one additional exception the existence of two path lengths differing by one or two already follows from [Chiba, Ota and Yamashita, Theorem 3](https://arxiv.org/pdf/2008.09783). The point of (1) is that it allows a number of exceptions growing linearly with the order. The interior-edge argument below is related to [Ma et al., Theorem 3.2 and equations (7) and (9)](https://conferences.sigcomm.org/imc/2013/papers/imc084-maA.pdf) on recovering weights from path measurements. We give a proof over arbitrary moduli, without dividing a congruence by two.

## 1. A cycle through one edge and away from a vertex

We recall and prove the following standard fact about nonseparating induced cycles. See also [Cheriyan and Maheshwari](https://www.sciencedirect.com/science/article/pii/0196677488900156) for the corresponding algorithmic result.

Let \(J\) be a simple 3-vertex-connected graph. Given an edge \(uv\) and a vertex \(z\notin\{u,v\}\), there is an induced cycle \(C\) through \(uv\), avoiding \(z\), for which \(J-V(C)\) is connected.

Indeed \(J-z\) is 2-connected, so there is a cycle of the required incidence, and one can shorten along chords retaining \(uv\). Among induced such cycles take one maximizing the size of the component \(W\) of \(z\) in the complement. Order \(C-uv\) as a path from \(u\) to \(v\). Each component of the complement has at least three attachment vertices on \(C\) by 3-connectivity. No other component can have attachments strictly on both sides of an interior attachment of \(W\). Otherwise route the path between these two attachments through that other component. The resulting cycle avoids all of \(W\) and omits the intervening attachment of \(W\), so even after shortening along chords the component of \(z\) grows.

Consequently each other component has all its attachments in one closed interval between consecutive members of the ordered set consisting of \(u,v\) and the interior attachments of \(W\). It has an attachment in the open interval. Removing the two endpoints of this interval would separate its interior from \(W\), since the cycle is induced and no component crosses the interval boundary. This is a contradiction.

## 2. Recovering internal weights

Consider a 3-edge-connected loopless cubic multigraph \(J\) with distinguished edge \(e=st\), and at least four vertices. It is simple and 3-vertex-connected. Indeed a parallel pair would give a cut of size at most two, and a separating pair of vertices would have to send three edges to each of exactly two components and have no edge between the pair. The incidence counts \(1,2\) or \(0,3\) to one component then give a cut of size at most two by placing each vertex on its majority side. A cut vertex is excluded by the same degree count.

Assign arbitrary weights in \(\mathbb Z/q\mathbb Z\) to the edges other than \(e\), and assume all simple \(s,t\)-paths in \(J-e\) have the same weight. If no three-edge cut containing \(e\) separates two sides each with at least two vertices, we claim that
\[
 2w(f)=0\quad\text{for every edge } f \text{ disjoint from }e. \tag{2}
\]
For \(K_4\), add the weights of the two simple \(s,t\)-paths using \(f\) and subtract those of the two length-two \(s,t\)-paths. The result is \(2w(f)\).

Otherwise delete \(e\) and suppress \(s,t\), replacing the two incident edges at each by one, and call the resulting cubic graph \(J'\). It has at least four vertices. It has no loops, since \(J\) was simple, and it is 3-edge-connected. In fact a cut of size at most two in \(J'\) cannot have a singleton side and would lift to a cut in \(J\) of size at most three by putting \(s,t\) on suitable sides of the two subdivided edges. The number of crossing edges only increases if \(e\) crosses. Either 3-edge-connectivity or our assumption about cuts containing \(e\) would be violated.

Use Section 1 in \(J'\) to choose a nonseparating induced cycle through \(f\) that avoids one endpoint of the edge that replaced \(s\), chosen outside \(f\). Such an endpoint exists by simplicity of \(J'\). Lift the cycle to \(J-e\), obtaining \(C\). It avoids \(s\), is induced there, and its complement in \(J-e\) is connected. Indeed a subdivided edge outside the chosen cycle cannot have both ends on the cycle, since it was induced. Denote the complement by \(W\).

If \(t\) lies on \(C\), every vertex \(v\) of \(C-t\) has a neighbor in \(W\). Take an \(s,v\)-path meeting \(C\) only at \(v\), then use either arc to \(t\). Equality of weights gives \(2w(C[v,t])=w(C)\) for either arc. Subtraction for the two ends of \(f\), using arcs in the same direction, proves (2).

Now suppose that both \(s,t\) lie in \(W\). Form \(U\) from \(W\) by attaching each vertex of \(C\) as a leaf by its single edge to \(W\). Call two distinct leaves compatible if disjoint paths from \(s,t\) end at the two leaves in either order. Incompatibility, with equality included, is an equivalence relation. In fact if two leaves are compatible, a path from any third leaf to the union of the two witnessing paths, stopped on first contact, shows it is compatible with at least one of them.

There must be at least three classes. Otherwise one or two classes suffice. For each class, by vertex Menger, one vertex meets all paths in \(U\) from the set \(\{s,t\}\) to that class, with deletion of endpoints allowed. This is because two disjoint paths would exhibit compatible leaves. If either source survived the deletion of these at most two vertices, 3-connectivity of \(J\) would still connect a surviving source to a surviving vertex of \(C\). Stop on first hitting \(C\) and, if \(e\) was used, start at its last endpoint to obtain a contradiction. Hence the two separating vertices must be \(s,t\) themselves. But \(U\) contains an \(s,t\)-path with an internal vertex, since \(W\) is connected and \(e\) was deleted. From an internal vertex a path to \(C\) avoiding \(s,t\) exists by 3-connectivity. Stop on first hitting \(C\). Its last leaf can be reached from either source avoiding the other, contradicting the claimed separation by one source.

For every compatible pair, using either arc of \(C\) between the leaves gives
\[
 2w(\text{arc})=w(C).
\]
Choose three leaves from distinct classes. Comparing the two consecutive arcs and their concatenation gives \(w(C)=0\). Thus every arc joining compatible leaves has doubled weight zero. For incompatible ends of \(f\), compare their arcs to a common leaf from another class. This also gives \(2w(f)=0\), proving (2).

## 3. A charge bound for three-edge-connected graphs

Give unmarked edges nonnegative charges subject to these rules.

* Edges of charge zero have weight 1 and form a simple graph without a 4-cycle.
* Charges strictly between zero and two are at least 1, have weight 2 and form a simple graph.
* A positive charge with weight 1 is at least \(5/2\).

An edge of weight zero thus has charge at least 2. If two weights differ by a nonzero element annihilated by doubling, the sum of their charges is at least 2. Indeed, if both have positive charge this is automatic, and if one is free the other cannot have weight 1 or 2.

Consider a 3-edge-connected cubic graph with marked edge \(e=st\) and at least four vertices, of order \(m\). For a specified subset \(R\subseteq\{s,t\}\), count charges on edges disjoint from \(e\) and on the unmarked edges incident with vertices of \(R\). We claim the counted charge is at least
\[
 (m-2)/2+|R|. \tag{3}
\]

When Section 2 applies and \(m\ge6\), at least \(3m/2-5\ge (m-2)/2+2\) internal edges have doubled weight zero, so all have positive charge. For \(K_4\), let \(a,b\) be its other vertices, let \(w=w(ab)\) and write \(A,B,C,D\) for the weights of \(sa,sb,ta,tb\). Comparing the four paths gives
\[
 A+C=B+D=A+w+D=B+w+C,\qquad A-B=C-D=w,\qquad 2w=0.
\]
If \(w\ne0\), the inner charge is at least 1 and each pair of spokes at an endpoint has charge sum at least 2. If \(w=0\), the inner charge is at least 2 and at least one spoke must have positive charge to exclude a free 4-cycle. This proves (3). In fact for \(R=\{s,t\}\) the total charge of this \(K_4\) is at least 4, because in the case \(w=0\) a sole charged spoke would have weight 1, hence charge at least \(5/2\).

Otherwise split at a nontrivial three-edge cut containing \(e\), contracting the opposite side to a vertex in each of the two smaller graphs. Both are loopless cubic 3-edge-connected graphs of order at least four, since every cut lifts to a cut and a nontrivial shore of a three-edge cut has odd size at least three. Each original shore is connected by 3-edge-connectivity.

For each of the two other cut edges, choose a path in the opposite shore from its far end to the far end of \(e\), and add that weight to the cut edge in the contracted graph. Give these two edges charge 3 so all charge rules continue to hold. The marked-edge path condition holds in each smaller graph. Indeed, every path avoiding the marked edge between its ends in the contracted graph uses exactly one of the two other cut edges and can be extended by the chosen path.

In each smaller graph retain just the original members of \(R\) on that shore. The two new vertices are not counted. No other cut edge is incident with \(s\) or \(t\), since moving such a shared endpoint to the opposite shore would give a cut of size at most two. Thus the counted edges in the two smaller graphs are disjoint subsets of the original counted edges, with unchanged weights and charges. Their bounds add by induction, since the two new orders sum to \(m+2\). This proves (3).

## 4. Two-edge cuts

For any connected bridgeless loopless cubic multigraph \(J\) of order \(m\) with marked edge \(e=st\), suppose that all \(s,t\)-paths in \(J-e\) have the same weight \(r\) modulo \(q\), with charges as in Section 3. We claim the total charge is at least
\[
  m/4+\beta(r),\qquad
  \beta(r)=
  \begin{cases}
    2 & r=1 \pmod q,\\
    5/2 & r\ne1 \pmod q .
  \end{cases} \tag{4}
\]

Induct on the order. For two vertices there are two unmarked parallel edges of the same weight. If one has zero charge, the other is charged at least \(5/2\) and \(r=1\). If neither is free, at most one can cost less than 2 and the total is at least 3. For a 3-edge-connected graph of order \(m\ge6\), (3) with both endpoints counted gives a total of at least \(m/2+1\ge m/4+5/2\). For \(K_4\) use the stronger bound of 4 in Section 3.

Take a two-edge cut if one exists. Both shores are connected, and the cut ends are distinct on each shore, since a shared end would give a bridge. Closing each shore by one edge between the two cut ends gives a smaller bridgeless loopless cubic multigraph. For example, any cycle witnessing that an edge is not a bridge can have its passage outside the shore replaced by the new edge.

If the marked edge is in the cut, use the new edge as the mark on each side. Paths between the ends on each shore have constant weight because an arbitrary one can be combined with any one on the opposite shore using the other cut edge. The induction bounds add to at least \(m/4+4\), which suffices.

Otherwise \(e\) is in one shore \(A\) and the other shore is \(D\). Denote the cut edges by \(f,g\). In \(D\), use the new closing edge as the mark. The paths through \(D\) between its cut ends have a common weight \(r_D\). Indeed \(J\) is 2-vertex-connected since it is bridgeless and cubic, so some cycle contains both \(e\) and \(f\). This cycle crosses back at \(g\), and one may vary its entire portion in \(D\). This argument also covers parallel pairs by the usual convention of a cycle on two parallel edges.

In the graph closing \(A\), keep the original mark. Give its new edge weight \(w(f)+r_D+w(g)\) and charge
\[
 c(f)+c(g)+\sum_{h\in E(J[D])}c(h)-|D|/4.
\]
The path condition is inherited by substituting any fixed traversal of \(D\). Induction in \(D\) gives new charge at least \(c(f)+c(g)+\beta(r_D)\), hence at least 2. If this is below \(5/2\), both cut edges have zero charge and \(r_D=1\). The new weight is then 3, which is different from 1 modulo \(q\ge3\). Thus all charge rules hold. Apply induction on the graph closing \(A\), and add back \(|D|/4\), proving (4).

## 5. Application to paths

Add the marked edge to \(H\) and suppress all other degree-two vertices, retaining multiplicities. The resulting graph is a connected bridgeless cubic multigraph on \(b+2\) vertices. A loop is impossible since the third incidence at a loop vertex would be a bridge. Give each unmarked edge weight the length of its original chain modulo \(q\), and charge the number of internal vertices of that chain. The zero-charge edges occur in the original simple four-cycle-free graph. Edges with just one suppressed vertex cannot be parallel to one another, since the two length-two chains would form a 4-cycle. Any positive charge with weight 1 is at least \(q\). Suppression preserves the marked-edge path condition, and the sum of charges equals \(p\). Now (4) proves (1).

**Limitation.** This argument blocks exact one-residue constructions with sparse degree defects. A set of path lengths can miss every number just below a power of two without being contained in a single residue class. The distinction is essential.
