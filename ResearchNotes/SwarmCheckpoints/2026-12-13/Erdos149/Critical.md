# A size restriction on counterexamples of maximum degree four

Working draft, 13 December 2026. This note uses the palette argument in [Bicliques.md](Bicliques.md), two small exhaustive calculations and two classical critical-graph theorems. It does not settle [Erdős #149](https://www.erdosproblems.com/149).

**Proposed consequence.** A graph of maximum degree at most four requiring more than 20 strong colors must have at least 56 edges and at least 28 nonisolated vertices. In a vertex-minimal such graph, every induced vertex-critical 21-chromatic subgraph of its true conflict graph has at least 56 vertices.

Indeed take a vertex-minimal counterexample \(G\). The palette argument gives that \(G\) is \(K_{2,3}\)-free. Let \(H=L(G)^2\), in which every degree is at most 24. By [Huang, Santana and Yu](https://arxiv.org/abs/1806.07012), \(\chi(H)\le21\). Take an induced vertex-critical 21-chromatic subgraph \(F\). It has minimum degree at least 20. All subgraphs in the order calculation are induced subgraphs of \(H\), so they use every original joining edge even when its own conflict vertex has been discarded.

## Two local clique checks

For any \(K_{2,3}\)-free host of maximum degree at most four, [check_core.py](check_core.py) verifies these two assertions.

1. Every induced subgraph of \(H\) with minimum degree at least 20 has clique number at most 10.
2. The vertices of degree 24 in \(H\) induce a graph with clique number at most seven.

Here is the exhaustion argument. For a clique \(Q\) of the forbidden size, choose a vertex of the host with maximum incidence \(r\) in \(Q\). If \(r=1\), the members of \(Q\) form a matching. One of them sees at most six others, so \(2\le r\le4\) suffices. Expose the root, its four neighbors (the rows), and all edges incident to the rows. We can add fresh leaves to fill missing degrees at the root and then at its neighbors. This preserves the absence of \(K_{2,3}\) and retains all original conflicts. A degree-24 edge stays of degree 24.

The first \(r\) root edges represent the chosen members. Enumerate every subset of the six possible edges between rows. Every outside vertex touching a row is a column specified by the nonempty subset of rows that touch it. Each column has size at most two since it counts common neighbors with the root. Enumerate multisets of these columns with the required row degrees, discarding symmetries preserving the row edges and distinguished rows. A further clique edge either touches a row or has endpoints outside the root and rows whose columns together cover the first \(r\) rows. A vertex farther away has empty column. Only vertices adjacent to a column covering all distinguished rows need be represented with empty column. The sum of free degrees of such full-cover columns suffices, including the possibility that some of the extra vertices coincide in the actual graph.

Function `select` tries all subsets of these candidates subject to degree and clique incidence restrictions. If two members lack a conflict, one of the possible joining edges must be added. Only vertices outside the exposed center and rows can acquire such edges. A unique possible link is forced immediately. Function `fill` branches over all remaining choices, adding a link whenever two missing-conflict members require one. All steps discard a \(K_{2,3}\) as soon as one has formed.

For an exposed edge \(xy\) let \(t=|N(x)\cap N(y)|\) and let \(q\) be the number of known edges within \((N(x)\cup N(y))\setminus\{x,y\}\). Its conflict degree in any completion is at most
\[
 24-4t-q.
\]
To see this, fill degrees to four with fresh vertices if necessary. The endpoint neighborhood union contains \(8-t\) vertices and spans at least \(7+q\) edges. Counting edges touching the union and excluding \(xy\) gives the formula. Additional triangles and internal edges can only reduce the bound. For the first check, function `removed` discards every known edge with capacity below 20, decrementing the capacity of every known neighbor in the conflict graph, iteratively. No edge of a minimum-degree-20 subgraph can be discarded. For the second check, it only tests individual capacities against 24. A surviving configuration would be inconclusive. Both searches found none.

| Target | Last incidence tried | Cumulative row configurations | Selection calls | Link calls |
| --- | ---: | ---: | ---: | ---: |
| 11 in minimum degree 20 | 4 | 23 | 4,944 | 761 |
| | 3 | 55 | 26,458 | 1,485 |
| | 2 | 95 | 180,722 | 6,086 |
| 8 of full degree 24 | 2 | 4 | 5,719 | 378 |

## Critical graph reduction

Use \(k\) for the chromatic number at the current stage, \(n\) for the number of conflict vertices and \(e\) for the number of conflict edges. Write \(d(v)=k-1+i(v)\), calling \(i(v)\) the surplus. At every stage the graph is vertex-critical and
\[
 0\le i(v)\le4,\quad \omega\le10,\quad
 \omega(\{v:i(v)=4\})\le7.
\]
These hold initially by the local checks. To descend, take a maximal independent set containing a specified independent subset and remove it. The remaining chromatic number is exactly \(k-1\), by criticality and the possibility of adding an extra color. Trim to an induced vertex-critical \((k-1)\)-chromatic subgraph. Every retained vertex lost at least one neighbor, so its surplus cannot increase. This proves the inherited bounds.

### Lower edge bounds, function `lo`

For \(n\ge2k-1\) use the [Kostochka–Yancey bound, Theorem 3](https://arxiv.org/pdf/1209.1050)
\[
 e\ge\left\lceil\frac{(k+1)(k-2)n-k(k-3)}{2(k-1)}\right\rceil .
\]
Even if edge-criticality is required, an edge-minimal spanning subgraph of the same chromatic number suffices by vertex-criticality.

For \(k\ge11\) and \(n\le2k-2\) use [Gallai's decomposition, Theorem 2.2 here](https://kostochk.web.illinois.edu/docs/2012/cpc11bs.pdf). A vertex-critical graph of this order is a nontrivial join. Recursively decompose into \(u\) singleton factors and \(q\) nontrivial indecomposable factors. Each factor is vertex-critical, with nontrivial factors satisfying \(k_i\ge3,\ n_i\ge2k_i-1\). Put \(p_i=n_i-k_i\ge k_i-1\ge2\) and \(p=n-k=\sum_i p_i\).

There must be a singleton. Otherwise \(q\ge2\), and each factor's minimum degree together with the join gives \(p_i\ge p-4\). Thus \(p\le4q/(q-1)\), while \(p\ge k-q\). For \(q=2\) this gives \(k\le10\). For \(q\ge3\) it gives \(k\le q+6\le k/3+6\), also impossible.

A singleton is universal, so \(p\le4\). If there is only one nontrivial factor then it has \(k_i\le5\) and its clique number is at least \(k_i-1\). This is immediate for \(k_i=3\). A triangle-free vertex-critical 4-chromatic graph of order at most eight would have a vertex of degree at least three with independent neighborhood. Removing that neighborhood leaves the vertex isolated and at most four other vertices inducing a triangle-free graph, hence a 2-colorable remainder, impossible. For \(k_i=5\) the factor has nine vertices. If it were \(K_4\)-free, an independent triple would leave a subgraph of chromatic number at least four on six vertices. By Gallai's theorem any 4-critical subgraph of this remainder must be a 5-cycle joined to a singleton, since \(K_4\) is excluded. Each vertex in the independent triple has at least four neighbors, all in this wheel. If it saw the hub, it could meet at most two rim vertices, since a consecutive pair would complete a \(K_4\). Thus the hub can share the triple's color while the rim uses three more colors, a contradiction. In the absence of an independent triple, its complement would be triangle-free on nine vertices with independence number at most three, impossible. Indeed its maximum degree is at most three and every vertex has at most five nonneighbors, by the six-vertex Ramsey bound \(R(3,3)=6\). This would give a cubic graph on nine vertices.

Two nontrivial factors require \(p=4\), and both factors are 5-cycles. Thus \(k\le12\). For \(k=12\) the only case is \(K_6\) joined with two mutually joined 5-cycles, giving 110 edges. For \(k=11\), use \(u\ge k-p-\lfloor p/2\rfloor\). The universal vertices have surplus \(p\), so \(2e\ge(k-1)n+pu\). A complete graph on more than ten vertices and the case \(p=1\) are excluded.

### Stable sets and the degree-sum cap

In a graph of maximum degree \(D\) and clique number at most \(w\), a maximum independent set \(I\) has at most \(w-1\) private neighbors per member. The private neighbors of \(v\in I\) are adjacent to \(v\) alone among \(I\), so form a clique with \(v\) by maximal cardinality. Counting edges from \(I\) to its complement gives \(2n\le |I|(D+w+1)\).

At a critical stage choose a maximum independent set minimizing its degree sum. Each private neighbor of \(v\) has degree at least \(d(v)\) by a single swap. If \(i(v)=4\), there are at most six private neighbors by the inherited degree-four-surplus clique bound. Otherwise \(d(v)\le k+2\) and there are at most nine private neighbors. Summing gives
\[
 2n\le (k+13)|I|.
\]
If the independence number is at most two, necessarily \(n\le k+14\) and \(2e\ge n(n-11)\) because the nonneighbors of any vertex form a clique. The calculation treats these necessary conditions as a possible stop. Otherwise set \(s=\max(3,\lceil2n/(k+13)\rceil)\) and take an independent \(s\)-set \(S\) of maximum total surplus \(b\). Extend it to a maximal independent set as in the descent.

Function `cap` bounds \(e\) for each possible \(b\) by enumerating the nonempty support of the surplus distribution, a subset of \(\{0,1,2,3,4\}\). Put \(N_j=|\{v:i(v)\ge j\}|\), \(D=k-1+\max i\), and \(w=7\) if \(j=4\), otherwise 10. A set in these levels of independence number at most \(t\) has size at most \(B(t)=\lfloor t(D+w+1)/2\rfloor\), with the sharper \(B(1)=w\) and \(B(0)=0\).

* If \(sj>b\), then \(N_j\le B(s-1)\). Moreover at most \(q=\lfloor b/j\rfloor\) vertices of \(S\) have surplus at least \(j\). Every outside vertex of surplus at least \(j\) must meet \(S\), since otherwise it could replace a lower member. If it has only one neighbor in \(S\), that neighbor must have surplus at least \(j\) by the same swap. Counting these incidences gives \(2(N_j-q)\le(s+q)(k-1)+2b\).
* If level \(i\) occurs and \(i+(s-1)j>b\), the nonneighbors in levels at least \(j\) of a fixed vertex of level \(i\) have independence number at most \(s-2\). Consequently \(N_j\le k-1+i+B(s-2)+[i\ge j]\).

At each occupied level the bound on \(N_j\) decreases by at least one before the next occupied level. The code propagates these upper bounds and uses \(2e=(k-1)n+\sum_{j=1}^4 N_j\), allowing all supports. It discards an impossible support if the minimum surplus times \(s\) exceeds \(b\), or if the smallest occupied level cannot contain all \(n\) vertices at or above it.

### Descent and replay

Let \(j\) be the number of vertices in the child and \(r=n-j\ge s\). The sum of degrees of deleted vertices is at least \(A=r(k-1)+b\). They span at most \(M=\binom r2-\binom s2\) edges, and there are at least \(j\) crossing edges by maximality. Deletion therefore loses at least
\[
 \max(A-M,\lceil(A+j)/2\rceil,s(k-1)+b)
\]
edges. The last term counts all edges at \(S\). Also \(2e'\le j(k+3)-A+2M\), by subtracting at least \(A-2M\) crossing edges from the original degree sum on retained vertices. The code takes these upper bounds together with \(2e'\le j(k+2)\) and the complete graph bound. For each \((k,j)\) the largest possible upper bound across paths suffices. Any child below its lower edge bound is discarded.

Run `python3 -B check_core.py` and `python3 -B check_order.py` with Python 3.10 or later. The latter starts with all \(41\le n\le55\) at \(k=21\), with \(e\le12n\). Smaller orders were excluded by Gallai's theorem. It reports possible orders \(27,28,29\) at \(k=13\), only 26 at \(k=12\), and no surviving states at \(k=11\). There is no possible early stop. Thus the starting conflict graph must contain at least 56 vertices. This implies the host size bound since \(|E(G)|\le2|V(G)|\).
