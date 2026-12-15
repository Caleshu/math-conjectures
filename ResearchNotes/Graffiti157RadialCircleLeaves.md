# Graffiti.pc Conjecture 157: radial circles and spanning-tree leaves

**Result:** A complete elementary proof, with a sharp strengthening for every positive radial edge count. No computation or Lean formalization is needed for the proof. This AI-assisted note does not claim priority.

[Ermelinda DeLaVina's *Written on the Wall II*, Conjecture 157](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=90) (announced August 8, 2005) asks for the following inequality in every finite simple connected graph \(G\):
\[
L_s(G)\ge p+\sqrt{2M}.
\]
Here \(L_s\) is the maximum number of leaves of a spanning tree; \(p\) is the number of degree-one vertices of \(G\); and \(M\) is the maximum, over centers \(v\), of the number of edges induced by \(R(v)=\{u:d_G(v,u)=\operatorname{rad}(G)\}\). The [catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) and the [Formal Conjectures statement](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/WrittenOnTheWallII/GraphConjecture157/) were checked on December 15, 2026; the entries consulted list it as open.

[Earlier work on spanning-tree leaf bounds](https://github.com/takumayellow/math-autoresearch/blob/c24c95c4e0f706f5e236ad6b5bd68ca9a851710c/README.md) also proves Conjecture 157 using a layer-drop lemma that includes the sphere-plus-pendants estimate. The Formal Conjectures source additionally records a proof submitted on November 25, 2026. The note below gives a direct proof and describes equality for each positive radial edge count and each pendant count.

## Proof

In fact, fix **any** root \(v\) and let \(R\) be its farthest distance layer, at distance \(\operatorname{ecc}(v)\). For \(|V(G)|\ge2\), build a breadth-first spanning tree rooted at \(v\): each nonroot vertex selects one neighbor that is one step closer to \(v\). The selected edges form a tree because parent paths strictly decrease the distance and end at \(v\).

Every vertex in \(R\) is a leaf of this tree: no vertex is farther from \(v\) to select it as a parent. Also, every graph vertex of degree one is a leaf of every spanning tree, including the root if it has degree one. These two sets may overlap. However, a degree-one vertex in \(R\) has its only neighbor in the preceding distance layer, so it is **not incident to an edge inside \(R\)**. If \(a\) is the number of vertices incident to any edge of \(G[R]\), then these \(a\) vertices give distinct spanning-tree leaves in addition to the \(p\) pendant vertices. Therefore
\[
L_s(G)-p\ \ge\ a,\qquad |E(G[R])|\ \le\ \binom a2.
\]
When \(G\) has one vertex, \(p=M=0\) and the inequality holds directly.

Apply this to a center maximizing \(|E(G[R])|\). If \(M=0\), the desired bound is \(L_s(G)\ge p\). If \(M>0\), let \(k\) be the least integer such that \(\binom{k}{2}\ge M\). Then
\[
L_s(G)\ge p+k
= p+\left\lceil\frac{1+\sqrt{1+8M}}2\right\rceil
\ge p+\sqrt{2M}.
\]
This proves the conjecture for all finite simple connected graphs.

## Sharpness for positive \(M\)

Fix any integers \(M>0\) and \(p\ge0\) and take \(k\) as above. On \(k\) vertices choose a graph \(H\) with exactly \(M\) edges. It has no isolated vertices, since \(M>\binom{k-1}{2}\). Add a universal vertex \(v\) joined to all vertices of \(H\), and add \(p\) vertices adjacent only to \(v\).

Exactly those last \(p\) vertices have degree one. The graph has radius one, and for each center \(u\) (which is necessarily universal), deleting \(u\) removes \(k+p\) edges and leaves exactly \(M\) edges. Thus the radial-circle edge parameter is \(M\). The star at \(v\) has \(k+p\) leaves, which is the largest possible on \(1+k+p\ge3\) vertices. Hence the strengthened bound is exact for every pair \((M,p)\) with \(M>0\).

*Check:* An independent connected-domination computation on the NetworkX graph atlas verified the rootwise inequality in 6,781 rooted cases; the equality construction was also replayed for \(1\le M\le120\) and \(0\le p\le8\). These checks are supplementary.
