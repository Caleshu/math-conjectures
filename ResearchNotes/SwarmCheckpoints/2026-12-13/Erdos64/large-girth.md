# Power-of-two cycles at sufficiently large girth

Private mathematical draft, 13 December 2026. This is a proposed theorem for a restricted class in Erdős problem 64. It is not a resolution of the unrestricted question. No priority or formal verification is claimed.

**Theorem.** There is an absolute integer \(g_0\) such that every nonempty finite simple graph of minimum degree at least three and girth at least \(g_0\) contains a simple cycle whose length is a power of two.

The threshold obtained here is very large. The argument below relies on just one external graph-theoretic theorem, the high-average-degree case of Erdős–Gyárfás from [Liu and Montgomery, Theorem 1.1](https://arxiv.org/pdf/2010.15802). The expansion and path adjustment method is inspired by their work. We give the expansion estimates used below, including how to begin the expansion at vertices of degree three.

## 1. Outline

Pass to a graph with bounded maximum degree. The difficulty is that deleting vertices of high degree may create many vertices of degree two. We control their arrangement using paths of length two or four between the removed vertices. A dense graph represented by such disjoint paths would already give the required cycle.

Extract an expanding induced subgraph with few vertices that violate the resulting degree conditions. By averaging nonbacktracking walks it has many places to start five disjoint tree branches of adequate size. Large girth is used only to guarantee the order of this subgraph and to justify a fixed initial radius of tree growth.

At a suitable edge \(xy\), find a short alternative path from \(x\) to \(y\). Near \(x\) it passes through a third branching vertex \(z\). We can connect to \(x\) or to \(y\) and use \(z\) as the other endpoint. The two choices give detours whose extra lengths differ by two. Repeated occurrences of the same extra length can be paired to give independent adjustments by two. Finally, three paths between two disjoint trees supply an even cycle without assuming the graph is bipartite.

All lengths count edges. All paths and cycles used for the construction are simple. All logarithms except \(\log_2\) are natural.

## 2. Removing vertices of high degree

Fix an absolute \(C\ge10\) such that every simple graph of average degree at least \(C\) has a power-of-two cycle. Such a \(C\) follows from the theorem cited above. Assume \(G\) is a counterexample of girth at least \(g_0\). Discard edges as long as the minimum degree stays at least three. Every remaining edge has an end of degree three, so on \(n\) vertices the degree sum is at most \(6n\). We keep the name \(G\).

Choose a sufficiently large absolute starting value \(D_0\), and only consider dyadic integers \(D\ge D_0\). Let \(H_D=\{v:d_G(v)>D\}\). Summing the geometric series separately at each vertex gives \(\sum_D D|H_D|\le12n\). Since the sum of \(1/\log D\) over these dyadic integers diverges, we can fix an absolute \(D_1\) so that some \(D\in[D_0,D_1]\) satisfies
\[
 D\log D\, |H_D|\le \frac{10^{-10}}{8C}n .
\]
In particular these choices do not depend on a later choice of \(g_0\). Put
\[
 H=H_D,\qquad L=G-H,\qquad \eta=\frac{10^{-10}}{D\log D}.
\]
We have \(|V(L)|\ge n/2\).

Let \(F_1\) be the vertices of \(L\) adjacent in \(G\) to at least two vertices of \(H\). Each supplies a length-two path between two arbitrarily chosen such neighbors. Two paths cannot supply the same pair, as that would give a 4-cycle. Thus these paths represent distinct edges of a simple graph on \(H\), with disjoint internal vertices. A power-of-two cycle there would lift to one of twice the length. Consequently \(|F_1|\le C|H|/2\), also when \(H\) is empty.

Let \(M\) consist of vertices of degree three in \(G\) with exactly one neighbor in \(H\). They have degree two in \(L\). Let \(F_2\) consist of vertices of \(L\) with at least two neighbors in \(M\). For each \(v\in F_2\), select two such neighbors \(a,b\). Together with their neighbors in \(H\) they give a length-four path with internal vertices \(a,v,b\). The two ends are distinct since \(G\) has no 4-cycle. Every vertex of \(L\) is in at most three selected triples, once as center and at most twice as a vertex of \(M\) next to a center. A greedy disjoint selection therefore retains at least \(|F_2|/7\) triples. The associated paths have distinct unordered pairs of ends since there is no 8-cycle. As before, these paths represent a simple graph on \(H\), this time scaling cycle lengths by four. Hence \(|F_2|\le 7C|H|/2\).

Writing \(F=F_1\cup F_2\), we have
\[
 |F|\le4C|H|\le \eta |V(L)|.
\]
Each vertex of \(L\) outside \(F\) has degree at least three in \(L\) or is in \(M\), and has at most one neighbor in \(M\).

## 3. An expanding subgraph with controlled losses

For nonempty \(S\subseteq V(L)\), put
\[
 \mu(S)=|F\cap S|+|\{v\in S:d_{L[S]}(v)<d_L(v)\}|.
\]
Choose \(S\) minimizing
\[
 \frac{\mu(S)}{|S|}+\eta\left(1-\frac{1}{\log(e|S|)}\right).
\]
Put \(K=L[S]\), \(N=|S|\), and let \(B\) be the union of the two sets counted in \(\mu(S)\). Comparison with \(V(L)\) gives \(|B|\le2\eta N\).

For \(X\subseteq S\), \(1\le s=|X|\le N/2\), put \(Y=S\setminus X\). Using minimality for \(X\) and \(Y\) gives
\[
 \begin{aligned}
 2e_K(X,Y)&\ge\mu(X)+\mu(Y)-\mu(S)\\
 &\ge\eta s\left(\frac{1}{\log(es)}-\frac{1}{\log(eN)}\right)
 \ge\frac{\eta s}{3\log^2(es)}.
 \end{aligned}
\]
The first inequality counts the endpoints of deleted edges. Since \(\Delta(K)\le D\), the external neighborhood in \(K\) satisfies
\[
 |N_K(X)\setminus X|\ge h(s),\quad
 h(s)=\frac{\alpha s}{\log^2(es)},\qquad \alpha=\frac{\eta}{8D}. \tag{1}
\]

Partition \(S\setminus B\) into \(T\) of degree two and \(W\) of degree at least three in \(K\). We have \(T\subseteq M\), and every vertex outside \(B\) has at most one neighbor in \(T\). Thus \(2|T|\le N+D|B|\), so \(|W|\ge0.49N\) for sufficiently large \(D_0\). The degree sum of \(K\) is at least \(2(N-|B|)+|W|>2N\). In particular \(K\) contains a cycle, so \(N\ge g_0\).

In what follows \(D\) is fixed. We can require \(N\) to be sufficiently large in terms of \(D\). Indeed there are only finitely many eligible \(D\), and we finally choose a single \(g_0\) larger than the associated thresholds and all the fixed girth requirements below.

## 4. Finding many suitable edges

Set \(R=\lceil300\log_2 D\rceil\). Require \(g_0>4R+20\). Call a directed edge \(uv\) usable for growth if a uniformly random nonbacktracking walk starting with \(uv\) avoids \(B\) at all of its first \(R\) arrivals with probability at least \(1/2\). Stop a walk upon entering \(B\).

At most \(2RD|B|\) directed edges fail this test. To see this, put unit mass on each directed edge, and discard mass on arrival in \(B\) at each step. Before discarding, mass on an edge never exceeds one, since at a surviving vertex of degree \(d\) each outgoing edge averages the mass on the other \(d-1\) incoming edges. At most \(D|B|\) mass is discarded per step. This proves the bound.

From a usable edge the number of distinct surviving endpoints at length \(R\) is at least
\[
 2^{\lfloor(R-1)/3\rfloor-1}. \tag{2}
\]
There cannot be three consecutive vertices of \(T\) along a surviving nonbacktracking walk. Thus every three successive choices include at least one choice of probability at most \(1/2\). Girth makes the walks simple and their endpoints distinct with the first directed edge fixed.

Let \(W_0\) consist of vertices of \(W\) at which fewer than a quarter of the outgoing directed edges fail the test. We have
\[
 \sum_{v\in W\setminus W_0}d_K(v)\le 8RD|B|.
\]
For \(v\in W\) follow each outgoing edge through any consecutive vertices of \(T\) to its first end in \(W\cup B\). This uses at most three edges. Call this direction suitable if the first edge is usable for growth and the end lies in \(W_0\). At most \((10R+1)D|B|\) directions in total are unsuitable. Indeed, count failures of the first edge as above, and count ends outside \(W_0\) by their incident edges, since reversing through degree-two vertices is deterministic.

In particular at least \(0.4N\) vertices \(x\in W\) have three suitable directions. At most one of the three starts in \(T\), so choose one going directly to \(y\in W_0\). Denote the first edges in two other suitable directions by \(e_1,e_2\). In the constructions at this location, delete all edges at \(x\) except \(e_1,e_2\), temporarily including \(xy\) among the deleted edges. Write \(K_x\) for this auxiliary graph. The edge \(xy\) will be used only as a choice in the final cycle. At \(y\) there are at least two usable outgoing edges other than \(yx\). At a vertex of \(W_0\) there are always at least three usable outgoing edges.

## 5. Expansion estimates

For convenience put
\[
 t=\lceil(\log\log N)^5\rceil,\quad U=\lceil\log^4(eN)\rceil,\quad
 V=\lceil\log^{30} N\rceil,\quad J=\lceil\log^{60} N\rceil.
\]
We use the following consequences of (1), with \(N\) sufficiently large in terms of \(D\).

1. Starting at a vertex, suppose the surviving ball of radius \(R\) has size at least (2). Up to radius \(t\), suppose that at step \(i\) the ball of radius \(i\) loses at most \(D+10(i+1)\) of its potential external neighbors from (1), for \(R\le i<t\). The ball of radius \(t\) then has size at least \(\log^{100} N\). If the total number of forbidden vertices is at most \(\log^{80}N\) and at most \(D\) edges are omitted, it subsequently reaches size greater than \(N/2\) by radius \(U/30\).
2. From a set of size at least \(V\), deleting at most \(\log^{16} N\) vertices outside it and at most \(D\) edges still allows growth beyond \(N/2\) by radius \(U/30\). A further set of at most \(2V\) forbidden vertices can be tolerated if it has distance at least \(5t\) from the starting set. Starting with size at least \(J\), one may delete up to \(3V+\log^{16}N\) outside vertices without a distance condition.
3. In \(K\), a ball about any single vertex has size at least \(J\) within radius \(t\).

Here are details of the estimates. Once the ball size \(s\) is above a fixed constant and at most \(N/2\), \(h(s)\) is increasing. In part 1 an inductive lower bound, while \(s\le N/2\), is \((i+D^5)^2\) at step \(i\). It starts by (2), and
\[
 h((i+D^5)^2)\ge 50(i+D^5)
\]
for all \(i\ge R\) by the formula for \(\alpha\) and sufficiently large \(D_0\). This pays both for the lost neighbors and for increasing the lower bound by one step, leaving growth by at least \(h(s)/2\). In all three parts, growth by \(h(s)/2\) suffices to double the size within \(O(\alpha^{-1}\log^2(es))\) steps for \(s\) the initial size of that doubling stage. Thus growth from any positive size to \(\log^{100}N\) takes at most \(O(\alpha^{-1}(\log\log N)^3)\) steps, and growth to over \(N/2\) takes \(O(\alpha^{-1}\log^3 N)\) steps. In part 2 the displayed deletion budgets are smaller than \(h(s)/2\) at the relevant initial sizes, except for the distant forbidden set, which is encountered only after the size exceeds \(\log^{100}N\). These estimates give the stated radii.

Whenever we need a connected tree of a specified smaller size in a ball, we take an initial segment of a breadth-first tree. Its radius about the start is no larger than that of the ball.

## 6. One adjustable segment

Here is the local construction used repeatedly. Let \(A\subseteq V(K)\) be a set of at most \(\log^{80}N\) reserved vertices. A designated target \(Z\subseteq A\) will be used for connection. In each application, \(Z\) satisfies part 2 of Section 5 for growth in \(K_x\) while avoiding \(A\setminus Z\) and an additional path of at most \(U\) vertices. For the first segment \(Z\) will be a tree of size \(V\) with the only other large reserved set another such tree at distance at least \(5t\). Later it will be a tree of size \(J\), with all remaining reserved sets together of size at most \(2V+\log^{15}N\).

Choose \(x\) as in Section 4 at distance at least \(10t\) in \(K\) from \(A\). This is possible since \(|A|D^{10t+2}=N^{o(1)}\). Use the chosen \(y,e_1,e_2\) there. In \(K_x-A\) choose a shortest path \(P\) from \(x\) to \(y\). It exists and has length at most \(U/10\) by growing from \(x,y\) and intersecting balls of size greater than \(N/2\). Indeed, the growth in each of their usable directions retained at the start is unaffected for \(R\) steps. A short nonbacktracking path starting at \(x\) cannot revisit \(x\), and one starting at \(y\) away from \(x\) cannot encounter \(x\) by another short route, by girth. Part 1 of Section 5 now applies since \(A\) is distant.

Write \(z\) for the first vertex of \(P\) after \(x\) not in \(T\). The first step uses \(e_1\) or \(e_2\), and degree-two vertices force continuation, so \(z\in W_0\) and \(a=d_P(x,z)\) belongs to \(\{1,2,3\}\). The cycle \(C_P=P+xy\) has length \(m=|E(P)|+1\ge g_0\). In particular \(z\ne y\).

There is a choice of \(p=x\) or \(p=y\). Between \(p\) and \(z\) one short arc in \(C_P\) has length \(a\) or \(a+1\), respectively. Taking the other arc instead adds
\[
 d=m-2a\quad\text{or}\quad d-2=m-2a-2, \tag{3}
\]
respectively. In particular \(d\) can be read off before choosing \(p\), and \(3\le d\le U\).

For either choice of \(p\) we next attach one of \(p,z\) to \(Z\) and keep a tree of size \(J\) available at the other one. The following detail ensures that both choices really are available.

Each of \(x,y,z\) has a usable outgoing edge in \(K_x\) outside \(P\). At \(x\) use the other one of \(e_1,e_2\). At \(y\) exclude \(yx\) and the end edge of \(P\), and at \(z\) exclude both path edges. The usable edge at \(z\) is retained since an edge back to \(x\), if present, is on \(P\) by girth. For any start \(w\in\{p,z\}\), grow from \(w\) in \(K_x-A\) with the other vertices of \(P\) removed. The first \(R\) steps through that usable edge still give (2). In fact a return to \(P\) at distance \(j\le R\) would give, by shortestness of \(P\), a cycle of length at most \(2j\). If a path from \(z\) or \(y\) could reach \(x\) by an edge deleted at \(x\) within \(R\) steps, use the path from \(z\) to \(x\) of length at most three or the edge \(yx\) in \(K\) to contradict girth. This covers the temporary edge deletions.

For a ball of radius \(i\) in this growth, its neighbors on \(P\) in \(K_x\) must be within path distance \(i+1\) of \(w\) along \(P\), by shortestness in \(K_x-A\). Thus at most \(2i+3\) such vertices are lost. Part 1 of Section 5 applies. Growth from \(Z\) avoiding \(A\setminus Z\) and all of \(P\) is covered by part 2. Intersecting the large balls therefore gives a path of length at most \(U/10\) from \(\{p,z\}\) to \(Z\) in
\[
 K_x-(A\setminus Z)-(V(P)\setminus\{p,z\}).
\]
Choose \(Q\) shortest in this graph from the **set** \(\{p,z\}\) to \(Z\). It meets \(P\) only at its starting vertex \(w\) and \(Z\) only at its last vertex. Write \(u\) for the unused member of \(\{p,z\}\).

Grow from \(u\) in \(K_x\) avoiding \(A\), the other vertices of \(P\), and \(Q\). The same bound on contact with \(P\) holds. A neighbor on \(Q\) of the ball of radius \(i\) must be at index at most \(i+1\) from \(w\) along \(Q\), since otherwise going from \(u\) to this neighbor and following the rest of \(Q\) contradicts the minimality of \(Q\) from the set. This loses at most \(i+2\) more vertices. In the first \(R\) steps even one encounter with \(Q\) from a usable direction disjoint from \(P\) is impossible. At the first encounter, the path from \(u\) and the initial part of \(Q\), each of length at most \(R\), together with the short arc from \(w\) to \(u\) in \(C_P\) would give a simple cycle of length at most \(2R+4\). Its simplicity follows because the interiors of the two paths avoid \(P\) and one another up to the first encounter. The short arc lies in \(P+xy\).

Part 1 of Section 5 now supplies a tree of size \(J\), radius at most \(t\) about \(u\), disjoint from \(A\), \(Q\), and \(P\) except for its own root on \(P\). Both choices of arc in (3) remain available. The order in which the two endpoints are traversed is immaterial.

## 7. Three paths and parity

Choose two disjoint trees \(L_0,L_1\) of size \(V\) and radius at most \(t\), with distance at least \(5t\) between the two vertex sets. This is possible by Section 5 and the maximum degree bound, since \(D^{10t+2}=N^{o(1)}\). Fix a power of two \(P_*\) in \([100U^2,200U^2]\).

We build three paths from \(L_0\) to \(L_1\), each meeting the trees only at its own endpoints. We reserve the interiors of both alternatives at every adjustable segment. The three path interiors, including all these alternatives, will be pairwise disjoint.

For one such path take \(Z=V(L_0)\) for the first segment of Section 6. Reserve both trees and the interiors used by any earlier paths. After the attachment we have a partial path from \(L_0\) to the unused endpoint \(u\) and a tree of size \(J\) rooted at \(u\). For the next step reserve also the partial path with all alternatives and this last tree. Use the latter tree as \(Z\). After connecting to \(Z\), join the old \(u\) to the attachment point by the tree path of length at most \(t\). This old tree was disjoint from all the reserved paths except at \(u\). Only its used path needs to remain reserved for later steps. This gives a longer partial path with an available tree at the new endpoint. Each step adds a positive length of at most \(U\), whatever the arc choices. The two arcs of each segment have the same ends, so the choices remain independent.

For the first \(10U\) segments of the path, on successive occurrences of each value \(d\) in (3), alternate the choices \(p=x\) and \(p=y\). Pair the first two occurrences of each value, the next two, and so on. There are at most \(U\) unpaired occurrences, hence at least \(4U\) pairs. On each pair use the long arc on the \(y\)-choice and the short arc on the \(x\)-choice as the baseline. Interchanging the two choices increases the combined length by exactly two by (3). On unpaired segments use the short arc. Thus every even increase between zero and \(8U\) from the baseline is available.

The baseline length after these first steps is at most \(10U^2\). Continue adding segments with the short arc until the baseline first reaches \(P_*/2-3U\). As increments are positive and at most \(U\), the baseline is then below \(P_*/2-2U\). Finally connect the last available tree to \(L_1\) by a shortest path between the two sets avoiding \(L_0\) and all reserved path vertices outside the two sets. Section 5, part 2, applies to both sets. The large tree has size \(J\) and \(L_1\) is distant from the forbidden \(L_0\). Use the appropriate tree path of length at most \(t\) from the last endpoint. This connection adds at most \(U\) and the resulting baseline length lies in
\[
 [P_*/2-3U,\ P_*/2-U]. \tag{4}
\]
The reserved sizes used above are valid throughout. At most \(100U^2+1\) segments per path are needed because increments are positive integers. Each reserves \(O(U)\) vertices including the whole cycle and its connecting paths. For all three paths this is \(O(U^3)<\log^{15}N\) for sufficiently large \(N\), apart from \(L_0,L_1\) and the one currently available tree. The intersection of a currently available tree with a reserved path is just its root. On the final connection the shortest path between sets meets each set only at its chosen end. The endpoint in \(L_0\) or \(L_1\) may coincide with an earlier path endpoint, which does not affect disjointness of interiors.

For each pair of the three baseline paths join their two left ends inside \(L_0\) and their two right ends inside \(L_1\), using the unique paths in the trees, possibly of length zero. Each result is a simple cycle by the disjointness just established. The sum of the three cycle lengths is even. Each baseline path is counted twice, and in each tree the sum of three pairwise distances is even, for instance by its bipartition. Thus at least one cycle has even length.

By (4) and the bound \(4t\le U\) for the combined lengths inside the two trees, this even length lies between \(P_*-6U\) and \(P_*-U\). Apply as many independent increases by two as necessary on just one of its two paths to reach \(P_*\). All the alternative arcs were reserved, so this is a simple cycle. This contradiction proves the stated large-girth theorem.

## 8. Scope and checks

The argument uses no reduction of an arbitrary graph to a cubic graph. The degree cutoff and the two subdivision arguments in Section 2 are essential for unbounded degrees. The numerical constants are intentionally loose. No claim is made that the threshold is within reach of finite enumeration.

Large girth enters at (2), at the initial growth after reserving the paths, and when deducing that the extracted subgraph is large. The argument does not show that an unrestricted smallest counterexample must have large girth. A graph with many short cycles could fail all three uses. In particular the result cannot be iterated just by contracting short cycles, as that changes lengths.

## 9. A packing consequence

In fact there are absolute constants \(\epsilon>0\) and \(g_0\) such that any counterexample to the unrestricted conjecture must contain at least \(\epsilon n\) **vertex-disjoint** cycles of length less than \(g_0\).

To see this, keep the constants above and first make the same edge deletions and choice of \(D,H,L,F\) as in Section 2. Take \(D_0\) large enough that \(|V(L)|\ge 3n/4\). The original estimate before rounding gave \(|F|\le\eta n/2\). Put
\[
 \rho=\frac{10^{-10}}{16D_1^2\log D_1}.
\]
Suppose a set \(Z\) of at most \(\rho n\) vertices meets every cycle shorter than \(g_0\). In place of \(L\) use \(L'=L-Z\), and enlarge \(F\) on the remaining vertices by the neighbors in \(L\) of \(Z\cap V(L)\). This adds at most \(D\rho n\le\eta n/16\) vertices, so the enlarged exceptional set is still of size at most \(\eta |V(L')|\). Outside that set the same degree and marked-neighbor conditions hold. The argument of Sections 3–7 now applies to \(L'\), whose girth is at least \(g_0\) or which is acyclic. The acyclic case is already impossible by the degree count in Section 3. This proves that every such hitting set has size greater than \(\rho n\).

The vertices of any maximal packing of disjoint cycles of length less than \(g_0\) form such a hitting set. Taking \(\epsilon=\rho/g_0\) proves the consequence.
