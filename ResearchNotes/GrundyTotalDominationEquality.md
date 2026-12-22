# Equality in the upper bound for Grundy total domination

An answer to [Brešar–Henning–Rall, Section 9, Problem 1](https://arxiv.org/abs/1601.07525) (Discrete Mathematics 339 (2016), 1665–1676), also restated in the [Workshop on Graph and Hypergraph Domination booklet, Problem 8](https://www.renyi.hu/conferences/graphdom/dominationworkshopbooklet.pdf#page=5). AI-assisted written proof with an independent proof audit and reproducible finite checks. Not human-refereed or Lean-formalized; priority is not asserted.

Let \(G\) be a finite simple graph of order \(n\) and minimum degree \(d\ge1\). Write \(N(x)\) for the open neighborhood, \(N[x]=N(x)\cup\{x\}\), and \(\gamma_{\rm gr}^t(G)\) for the greatest length of a sequence of distinct vertices which covers all vertices by open neighborhoods and at every step covers at least one previously uncovered vertex. The upper bound \(\gamma_{\rm gr}^t(G)\le n-d+1\) is Proposition 2.4 of the source.

## Matching characterization

**Theorem 1.** Equality holds iff there exist degree-\(d\) vertices \(x,y\), allowing \(x=y\), with \(xy\notin E(G)\), such that the bipartite graph \(H_{x,y}\) with row set
\[
 R=V(G)\setminus(N(y)\cup\{x\})
\]
and column set
\[
 C=V(G)\setminus(N(x)\cup\{y\})
\]
and edges \(r_Rc_C\) exactly when \(rc\in E(G)\) has a unique perfect matching. The empty bipartite graph has one perfect matching.

**Proof.** In a balanced bipartite graph a perfect matching is unique iff its matched pairs can be indexed \((r_i,c_i)\) so that there is no edge \(r_ic_j\) with \(i<j\). Indeed, consider the digraph on matched pairs with arc \(i\to j\) for an off-matching edge \(r_ic_j\). A directed cycle permits a different perfect matching. Conversely, any different matching gives a directed cycle. A reverse topological ordering of the acyclic digraph therefore gives the desired indexing, and such a triangular indexing forces the matched pairs successively from the first row.

Suppose equality holds and select a maximum legal sequence \((s_1,\dots,s_k)\) with \(k=n-d+1\). Since the first vertex covers at least \(d\) vertices and every later one at least one, these are exact: \(x=s_1\) has degree \(d\) and every later vertex covers exactly one new vertex. Let \(y\) be the vertex newly covered by the final selection. The first \(k-1=n-d\) selections avoid \(N(y)\). Since \(\deg(y)\ge d\), they are precisely \(V(G)\setminus N(y)\), and \(\deg(y)=d\). In particular \(x\) is not adjacent to \(y\). The middle selections are exactly \(R\); their new vertices are exactly \(C\). Each middle selection has an edge to its new vertex, and no edge to a vertex first covered by a later middle selection. Their corresponding perfect matching of \(H_{x,y}\) is thus unique.

Conversely take a triangular indexing of a unique perfect matching of \(H_{x,y}\). Select \(x\), then the indexed rows in order, then any \(z\in N(y)\). Each middle vertex covers its matched column for the first time, since that column avoids \(N(x)\) and every earlier row. The last vertex covers \(y\) for the first time because all earlier selections avoid \(N(y)\). The selections are distinct; \(R\) avoids \(x,N(y)\). The covered vertices include \(N(x),C,\{y\}\), whose union is \(V(G)\). The length is \(2+|R|=n-d+1\), so the bound is attained. \(\square\)

## Structural characterization in the original graph

Define \(\mathcal L\) recursively from the empty graph: adjoin two new adjacent vertices \(u,v\), with \(u\) having no neighbors among the old vertices and \(v\) allowed arbitrary old neighbors. Equivalently, successively deleting a leaf together with its sole neighbor can reduce a graph in this family to the empty graph. This family is equivalent to the labeled-vertex characterization in the source's Theorem 4.2 for \(\gamma_{\rm gr}^t(F)=|V(F)|\).

**Theorem 2.** Equality holds iff at least one of the following conditions is satisfied.

1. A degree-\(d\) vertex \(x\) has \(G-N[x]\in\mathcal L\).
2. There exist distinct nonadjacent degree-\(d\) vertices \(x,y\) with
\[
 A=N(x)\setminus N(y),\quad B=N(y)\setminus N(x),\quad
 W=V(G)\setminus(N[x]\cup N[y]),\quad q=|A|=|B|\ge1.
\]
Among unordered families of \(q-1\) vertex-disjoint simple paths from \(A\) to \(B\) with internal vertices in \(W\), exactly one family \(\mathcal P\) leaves a graph \(F=G[W\setminus V(\mathcal P)]\) admitting a spanning collection of disjoint edges and simple cycles. For this unique family, \(F\in\mathcal L\).

Paths of one edge and empty families/collections are permitted. Uniqueness concerns the actual paths and edges; competing families must be tested even if their remainder admits a cycle rather than just a perfect matching of ordinary edges.

**Proof.** For an arbitrary graph \(F\), let \(D(F)\) be the bipartite graph on separate row and column copies of \(V(F)\) with edges defined by adjacency in \(F\). We first show that \(D(F)\) has a unique perfect matching iff \(F\in\mathcal L\). If \(F\) is nonempty and \(D(F)\) uniquely matchable, the triangular indexing from Theorem 1 exhibits a degree-one row, so its original vertex \(u\) is a leaf of \(F\) with neighbor \(v\). The row and column copies of \(u\) are both degree one; both \(u_Rv_C\) and \(v_Ru_C\) must be matched. Deleting these two matched pairs leaves exactly \(D(F-\{u,v\})\) with a unique perfect matching. Induction proves necessity; adjoining a new leaf-pair forces these same two edges and proves sufficiency.

If \(x=y\) in Theorem 1, \(H_{x,x}=D(G-N[x])\), giving condition 1. Otherwise its row and column sets are \(A\cup W\cup\{y\}\) and \(B\cup W\cup\{x\}\). Represent every matched pair by an arc in \(G\) from its row to its column. The column \(x\) is matched from some \(a\in A\), and row \(y\) is matched to some \(b\in B\). Thus \(q\ge1\). The two arcs \(a\to x\) and \(y\to b\) are isolated directed components, as \(A,x,y,B\) have the prescribed row/column exclusions. The remaining vertices of \(A\) are sources, the remaining vertices of \(B\) sinks, and all vertices of \(W\) have indegree and outdegree one. Hence the other arcs decompose into \(q-1\) vertex-disjoint paths from \(A\) to \(B\) with interiors in \(W\), and directed cycles on unused vertices of \(W\). A directed cycle of length two means an ordinary edge; longer directed cycles yield ordinary cycles.

Conversely, fix one path family. It uniquely determines \(a,b\) and the two exceptional arcs; the remaining arcs are precisely the matchings of \(D(F)\) on the unused \(W\). Those matchings exist iff \(F\) admits a spanning collection of edges and cycles (orient each long cycle and use opposite arcs for each edge). Different path families produce disjoint sets of matchings. Consequently \(H_{x,y}\) has exactly one perfect matching iff exactly one family leaves such a spanning collection and its remainder has a unique matching in its double cover, equivalently \(F\in\mathcal L\). This gives condition 2. \(\square\)

## Recognition algorithm and finite cross-check

Enumerate the at most \(n^2\) eligible endpoint pairs. Construct each residual bipartite graph and repeatedly remove a degree-one row and its unique neighboring column, maintaining row degrees in a queue. Each deletion is forced and preserves the number of perfect matchings. If the graph empties it has a unique perfect matching; getting stuck in a nonempty graph certifies that it does not. Each instance takes \(O(n+m)\) time with adjacency lists, so equality is recognizable in \(O(n^2(n+m))\) time, even though computing the unrestricted Grundy total domination number is NP-hard.

The [independent checker](check-grundy-total-domination-equality.js) enumerates every labeled graph of orders 2 through 6 with no isolated vertices, computes the maximum legal sequence length by dynamic programming on covered vertex sets, and independently counts perfect matchings of each eligible residual graph (saturating at two). All 28,263 graphs agree. Equality counts by order are 1, 1, 28, 208, 9,928. At order six, 90 labeled equality graphs have only distinct-endpoint witnesses, illustrating why condition 2 is necessary. No finite computation is used in the proof.
