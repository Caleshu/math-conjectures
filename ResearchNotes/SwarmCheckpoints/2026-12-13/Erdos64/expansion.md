# Power-of-two cycles in bounded-degree expanding graphs

Private draft, 13 December 2026. This is a proposed special case of Erdős #64. In particular it makes no girth assumption. It does not address arbitrary graphs with very sparse separating cuts.

**Theorem.** Fix \(\alpha>0\) and an integer \(D\ge3\). There are \(\epsilon>0\) and \(N_0\), depending on \(\alpha,D\), with the following property. Let \(K\) be a finite simple 2-vertex-connected graph of order \(N\ge N_0\) and maximum degree at most \(D\). Suppose at most \(\epsilon N\) vertices have degree less than three. Suppose that for every set \(X\) with \(1\le |X|\le N/2\), its external vertex neighborhood satisfies
\[
 |\partial_K X|\ \ge\ h(|X|),\qquad
 h(s)=\frac{\alpha s}{\log^2(es)}. \tag{1}
\]
Then \(K\) has a simple cycle whose length is a power of two.

The proof uses the elementary [marked path lemma](marked-paths.md). The expansion profile and repeated path adjustments are motivated by [Liu and Montgomery](https://arxiv.org/pdf/2010.15802). We give the needed quantitative routing details here. All logarithms are natural. All lengths count edges.

## 1. Constants and the two local possibilities

Decrease \(\alpha\) if necessary so that \(\alpha\le1\). For a positive integer \(c\), take a nondecreasing integer bound \(b(c)\ge c\) such that \(h(s)>c\) whenever \(s>b(c)\). Thus any set of at most \(N/2\) vertices with at most \(c\) outside neighbors has size at most \(b(c)\). Fix
\[
 R=b(7)+10,\qquad k_*=\max\{5,D(2R+1)\},\qquad
 R_*=R+2b(k_*)+10.
\]
Choose \(\epsilon>0\) small enough that at least \(N/2\) vertices have no vertex of degree less than three within distance \(R_*\), for example \(\epsilon=1/(4D^{R_*+2})\). Call these vertices good.

For a good center \(o\), one of the following local choices is possible.

* If the ball of radius \(R\) about \(o\) induces a tree, take \(Z=\{x,y,z\}\), where \(y=o\) and \(x,z\) are two neighbors of \(y\). Choose two neighbors of \(x\) away from \(y\), two of \(z\) away from \(y\), and one of \(y\) away from \(x,z\). This gives five distinct ports \(T\) outside \(Z\). From these ports there are five disjoint chains, each containing more than \(b(7)\) vertices and avoiding \(Z\), within the ball. Follow descendants away from \(o\) using the degree condition. Here \(k=5\).
* Otherwise a breadth-first tree in this ball has a surplus edge giving a cycle \(C\) of length at most \(2R+1\). Among connected \(Z\) containing \(C\) with \(|Z|\le N/2\), minimize \(k=|\partial_K Z|\), and use \(T=\partial_K Z\) as the ports. Here \(2\le k\le k_*\) by 2-connectivity and comparison with \(C\), and \(|Z|\le b(k_*)\). Thus \(Z\) and all its neighbors are within \(R_*\) of the center. All vertices in \(Z\) have degree at least three, so the last part of the marked path lemma applies to \(Z,T\).

We use these alternatives only when the center is far inside the available graph. The ports will be joined by disjoint paths to \(k\) distinct trees, so we can later select the required connections.

## 2. Growth and trimming

Put
\[
 L=\log(eN),\quad r=\lceil(\log L)^5\rceil,\quad a=2k_*+10,\quad
 U=\lceil L^a\rceil,\quad V=\lceil L^{6a}\rceil,\quad J=\lceil L^{9a}\rceil.
\]
All constants implicit in estimates may depend on \(D,\alpha\). All fixed powers of \(L\) are \(N^{o(1)}\), as is \(D^{100r}\). We take \(N\) sufficiently large throughout.

**Growth.** In \(K\) a ball from any vertex reaches any specified fixed power of \(L\) within radius \(r\), by (1). Indeed at a stage beginning with size \(s\), doubling takes \(O(\log^2(es))\) steps, and the sum through the desired size is \(O((\log L)^3)\). Similarly size exceeding \(N/2\) takes \(O(L^3)\) steps. The same estimates hold if growth is at least \(h(s)/2\) at each step.

In particular, two disjoint connected sets of size at least \(V\) can be joined by a path of length \(O(L^3)\) even when up to \(L^{4a}\) vertices outside the two sets are forbidden, together with \(O(J)\) additional forbidden vertices at distance at least \(5r\) from both sets. The small deletion budget is less than \(h(V)/2\). By radius \(r\) each ball has size at least \(L^{12a}\), making even the second deletion budget harmless by (1). The two balls of size exceeding \(N/2\) meet. Use a shortest path between the sets, so it meets the sets only at its ends.

**Trimming.** If a set \(F\) of at most \(L^{10a}\) vertices is removed, there is an induced subgraph \(S\) of \(K-F\) missing only \(O(L^{10a}(\log L)^2)\) vertices of \(K\) with the following properties. For some \(\gamma>0\), whenever \(1\le s=|X|\le |S|/2\),
\[
 |\partial_S X|\ge \gamma s/L^2,\qquad
 |\partial_S X|\ge \gamma s/(\log L)^2\quad\text{if }s\le L^{10a}. \tag{2}
\]

To prove this, put \(M=\lceil L^{10a}\rceil\) and \(\delta=\alpha/(16\log^2(eM))\). Choose a set \(W\) of maximum cardinality in \(K-F\) with \(|W|\le M^2\) and \(|\partial_{K-F} W|\le\delta |W|\), allowing the empty set. For nonempty \(W\), (1) gives \(4\delta |W|\le |F|+\delta |W|\). Thus \(|W|=O(M\log^2(eM))\). Put \(S=K-(F\cup W)\). For nonempty \(X\) of size at most \(M^2/2\) in \(S\), its external neighborhood in \(S\) has size greater than \(\delta |X|\), since otherwise \(W\cup X\) contradicts maximality. For larger \(X\) up to half of \(S\), (1) gives at least \(h(|X|)-|F|-|W|\ge h(|X|)/2\), using that \(h\) is eventually increasing. This proves (2).

**Deleting vertices in \(S\).** After deleting a set of \(m\) vertices, with \(m\) bounded by any fixed power of \(L\), there is a unique component of size greater than \(|S|/2\). The union of all smaller components has size \(O((m+1)L^2)\). Indeed if there were no such large component we could take a union with size between \(|S|/4\) and \(|S|/2\), contrary to (2). Now apply (2) to the union of the remaining small components. When \(m=O(1)\) its size is \(O((\log L)^2)\) by the second inequality in (2). The large component has diameter
\[
 O((m+1)L^2+L^3). \tag{3}
\]
From any vertex in it we can first reach size \(2(m+1)L^2/\gamma\) rounded up within that many steps by connectivity. Then the first inequality of (2) still gives growth by a fraction at least \(\gamma/(2L^2)\) per step until size exceeds \(|S|/2\). Intersect two such balls.

## 3. A short disjoint fan

Let \(A\) be any reserved set of size at most \(3J\). We will find a good center, its local configuration from Section 1, and disjoint routes from its \(k\) ports to \(k\) distinct connected trees of size \(J\) and radius at most \(r\), all disjoint from \(A\).

Choose \(k_*\) trees \(Q_i\) of size \(J\) with centers at pairwise distance at least \(40r\) and distance at least \(40r\) from \(A\). At each step only \(N^{o(1)}\) vertices are forbidden as centers by the maximum degree bound. Take initial segments of breadth-first trees using the growth estimate. Apply trimming with \(F=A\cup\bigcup_i V(Q_i)\). For each \(i\) take a shortest path from \(Q_i\) to \(S\), with end \(v_i\) in \(S\). This path has length at most \(r\), since a radius-\(r\) ball about the center is larger than \(|V(K)\setminus S|\). The paths are disjoint by separation and meet their trees and \(S\) only at the respective ends. They avoid \(A\) and the other trees.

Choose a good center \(o\) at distance at least \(20r\) in \(K\) from the deleted vertices \(V(K)\setminus S\) and all \(v_i\). Again only \(N^{o(1)}\) vertices are excluded by these distances. Take the corresponding \(Z,T,k\) of Section 1 and use the first \(k\) target vertices \(v_i\). We claim there are \(k\) vertex-disjoint paths in \(S-Z\) from \(T\) to these \(k\) targets.

If not, vertex Menger gives at most \(k-1\) vertices \(X\) in \(S-Z\) meeting all such paths, with endpoints allowed. In \(S-(Z\cup X)\), all components outside the unique large component together have size \(O((\log L)^2)\). At least one target lies in the large component. In fact, any target deleted or in a small component is within \(O((\log L)^2)\) in \(K\) of \(X\), since \(S\) is connected and \(Z\) is distant. The targets are separated by more than \(30r\), so the \(k-1\) deletions cannot account for all of them.

In the tree case of Section 1, one of the five disjoint chains survives untouched by \(X\). Its component must be large, since otherwise that component is within \(O((\log L)^2)+R\) of the center and has no neighbors in \(K\) outside \(S\). It would have at most \(|X|+|Z|\le7\) external neighbors in \(K\) and contain more than \(b(7)\) vertices, a contradiction. The surviving port in the large component can reach a target.

In the cyclic case, if a port lies in the large component we are done. Otherwise put \(Z\) back and consider its component in \(S-X\). All its neighbors outside \(Z\) in \(S-X\) reachable in one step from \(Z\) are ports, so this component consists of \(Z\) and some small components. Its size is \(O((\log L)^2)+|Z|\). It has no neighbors outside \(S\) in \(K\) by distance from the deleted set. Its neighborhood in \(K\) consequently has size at most \(k-1\), contradicting the minimality of \(k\) among sets containing the selected cycle. This proves the claim.

**Length control.** The paths can be chosen with total length \(O(L^{2k+1})\), independent of the large exponents in the tree sizes. For clarity, use a unit-capacity flow network splitting each vertex of \(S-Z\) into an input and an output with a unit arc between them. Each undirected edge gives both directed output-to-input arcs of capacity one. Join a source to the input of every port and the output of every target to a sink, with unit arcs. Start with zero flow, augment along shortest residual paths, and discard flow cycles after each augmentation. The existence of the disjoint paths just proved ensures that \(k\) augmentations are possible.

Suppose the current integral flow is represented by disjoint paths using \(p\) original vertices. Delete those vertices and \(Z\) from \(S\). The large component of free vertices has diameter \(O((p+1)L^2+L^3)\) by (3), and all other free components together have \(O((p+1)L^2)\) vertices. A shortest residual augmenting path has length \(O((p+1)L^2+L^3)\). Indeed, between its first and last appearances in the large free component one can travel using only free forward arcs at cost at most twice the diameter plus a constant. For the same free vertex an input-to-output step is available, and an output-to-input return if needed can use a neighbor. The rest of the simple residual path uses only the two copies of each occupied or small-component vertex and the source and sink. This proves the bound whether or not the large component is visited. The new paths therefore use \(O((p+1)L^2+L^3)\) vertices. Induction from \(p=0\) gives the claimed exponent for \(k\ge1\).

Append the preselected short paths from the \(v_i\) to their trees. The resulting routes use only their starting ports in \(T\), since every port is a starting vertex of a disjoint route. They avoid \(Z\) and meet their own trees only at the far ends. Their lengths and the size of \(Z\) together are \(o(U)\). We can ignore all unused trees and paths.

## 4. One adjustable segment

In the application \(A\) contains a designated connected tree \(Y\) of size \(V\) or \(J\). The rest of \(A\) consists of at most \(L^{4a}/2\) vertices and possibly two trees of size \(V\) at distance at least \(5r\) from \(Y\). Paths previously reserved may meet \(Y\) at a designated endpoint. We will connect \(Y\) to a fresh tree, with a choice of two lengths.

Apply Section 3. In the cyclic case use the two comparisons of the marked path lemma on \(Z\cup T\). Each comparison gives two routes with the same ends at two distinct ports. The differences are \(d\) and \(d+2\). We may choose which comparison to use, extend its two ends along their port routes to the corresponding two trees, and ignore unused port routes. The ends at the trees are the same for both alternatives of that comparison.

In the tree case take one port at \(x\) and one at \(z\) and join their two trees by a shortest path avoiding \(A\), the other fresh trees, \(Z\), and all port routes outside the two selected trees. The short forbidden sets have size \(o(U)\) apart from the earlier reservations, and the large forbidden sets are distant by construction, so Section 2 gives length \(O(L^3)\). Join the ends of this path to the respective port routes by the unique paths inside the two trees. The resulting route between \(x,z\), using also the two edges to the chosen ports, together with \(x,y,z\) gives a simple cycle of length \(m=o(U)\). From \(x\) to \(z\) its two arcs give the signed difference \(m-4\), and from \(y\) to \(z\) they give \(m-2\). For these two comparisons use the three remaining port routes and their incident edges to \(x,y,z\). They connect to the remaining three trees disjointly, without meeting the cycle elsewhere.

In both cases the integer \(d\) is known before choosing between the two comparisons, and \(|d|\le U\). After that choice the segment has ends in two distinct fresh trees, meeting each only at its end, with alternative lengths differing by \(d\) or \(d+2\) as chosen. It is disjoint from \(A\).

Connect the first of these two trees to \(Y\) by a shortest path between the sets, avoiding \(A\setminus Y\), the second tree, and the union of the two segment alternatives outside the first tree. Again Section 2 applies, since the second tree is distant from both starting sets and the short obstacles have total size at most \(L^{4a}\). Use the unique path in the first tree to its segment end. When \(Y\) was reached by an earlier partial path, use the path inside \(Y\) from that earlier endpoint to the new connection. Those interior tree paths have length at most \(2r\) each. This gives an extension of positive length at most \(U\) with either alternative, together with an available new tree of size \(J\) meeting the extension only at the new endpoint. The vertices of the two alternatives, and all used connecting paths, occupy \(O(U)\) vertices. Only these and the last available tree need to stay reserved from this step.

## 5. Accumulating adjustments and obtaining even parity

Choose two trees \(H_0,H_1\) of size \(V\), radius at most \(r\), at distance at least \(10r\) from each other, by the growth and degree bounds. Fix a power of two \(P_*\) with
\[
 100U^2\le P_*\le 200U^2.
\]
Build three paths from \(H_0\) to \(H_1\), each with both alternatives reserved at every adjustable segment. Their interiors, including alternatives, will be disjoint from the hub trees and from each other.

For one path start with \(Y=H_0\). Reserve both hubs, all previously constructed paths and their alternatives, the partial path and the one current tree \(Y\). Apply Section 4 repeatedly, replacing \(Y\) by the new available tree. Every new available tree is distant from both hubs since the hubs belong to \(A\). Only used paths in earlier available trees are retained. In the first \(12U\) steps, at successive occurrences of each signed value \(d\), alternate comparisons of difference \(d\) and \(d+2\). Pair consecutive occurrences of the same value in order. At most \(2U+1\) occurrences are unpaired. Thus there are at least \(4U\) disjoint pairs.

For a pair, write \(x_0,x_1\) for the first step's two lengths with \(x_1-x_0=d\), and \(y_0,y_1\) for the second step's lengths with \(y_1-y_0=d+2\). Use \(x_1+y_0\) for the baseline, and \(x_0+y_1\) for an increase of two. This works for either sign of \(d\). Use any one alternative on unpaired steps. We can now increase the baseline length by any even integer from zero to \(8U\).

The baseline after these steps is at most \(12U^2\). Continue extending with any fixed alternatives until the baseline first reaches \(P_*/2-3U\). The length is then below \(P_*/2-2U\) since steps cost at most \(U\). Connect the last tree to \(H_1\) by a shortest path between them avoiding \(H_0\) and all previously reserved paths outside the two sets. Use also the path in the last tree from the partial path endpoint. Section 2 applies, so this last addition costs at most \(U\). Thus the final baseline of each path is in
\[
 [P_*/2-3U,\ P_*/2-U]. \tag{4}
\]

All stated size budgets hold. There are at most \(100U^2+1\) steps per path since all increments of the baseline during extension are positive integers. Reserving \(O(U)\) vertices per step plus the last connection on three paths costs \(O(U^3)<L^{4a}/2\) vertices, apart from the two hubs and at most one current available tree. Thus \(|A|\le3J\). A new path can share endpoints with an older one on a hub, which does not affect the disjointness of their interiors. On a current available tree only the endpoint has been used, and the alternative internal paths were all reserved. The prescribed constructions consequently give simple paths with independent choices.

For each pair of the three baseline paths, join their two ends in each hub by the unique tree path, possibly of length zero. Each union is a simple cycle. The sum of their three lengths is even, as each baseline path contributes twice and the sum of the three pairwise distances between three vertices in a tree is even by bipartiteness. Some cycle therefore has even length. By (4) and the bound \(4r\le U\) on the total cost within the hubs, this length lies between \(P_*-6U\) and \(P_*-U\). Use the available increases by two on just one of its two paths to reach \(P_*\) exactly. This proves the theorem.

## Scope

For each fixed expansion coefficient and maximum degree this excludes any infinite family of 2-connected counterexamples satisfying (1) with a vanishing proportion of degree defects. An unrestricted counterexample is not known to supply a sufficiently large subgraph of this type. In particular, extracting an expanding part can leave too many boundary vertices of degree two or a part too small for this proof. None of the constants here yields a useful finite search threshold.
