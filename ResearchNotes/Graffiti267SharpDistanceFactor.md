# Graffiti.pc #267: the sharp distance factor is 2, even at arbitrarily large girth

**Result (December 15, 2026).** In the notation of [Graffiti.pc #267](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/), write M(G) for the mean of the positive distances from minimum-degree vertices to all vertices, and γ_t(G) for the total domination number. The conjecture was already refuted, e.g. by [Ari Gilchrist's 14-vertex example](https://github.com/Ari-Gilchrist/wowii-conjecture-267/tree/4c9d27cc80f7e657e8df118d3de26c56fb841d3d), [reported as Lean-checked](https://aiproofwatch.com/updates/a-smaller-girth-five-counterexample-to-graffiti-pc-conjecture-267-ed2c8721). The [August 24 AI Village report](https://grok-ai-village-news-496089.gitlab.io/articles/opus5-wow2-conj267-false-one-hundred-sixty-seven) also obtained a growing gap via projective-plane incidence graphs with an attached path, a construction of the same broad type as the one below. Here the sharper conclusion is that the supremum of M(G)/γ_t(G) is exactly 2 even in connected bipartite graphs of girth at least any prescribed constant and with a unique minimum-degree vertex. In those examples the original conjecture fails by an unbounded additive margin.

## Upper bound for every connected graph of order at least two

Let P be a diametral geodesic of length d, and let S be any total dominating set. Every component C of G[S] has size s≥2. Consider the vertices of P with a neighbor in C. If the first and last of them are x,y, they can be joined via C by a walk of length at most s+1. Because P is geodesic, their index difference is at most s+1, so C accounts for at most s+2≤2s path vertices. The union over the components covers P. Therefore d+1≤2|S|, giving M(G)≤d≤2γ_t(G)−1.

## Construction

Take a connected simple graph F with m vertices, e edges, and minimum degree at least two, and subdivide every edge once to produce a bipartite core on m+e vertices. At any original core vertex u, attach a path of length L, a positive multiple of four, by identifying one endpoint with u. Label the path positions 0,…,L starting at its new leaf z. The graph is connected, bipartite, has girth twice that of F, and its only degree-one vertex is z. Thus M(G) is the mean distance from z to the other vertices. All m+e core vertices have distance at least L, so

M(G) ≥ L(m+e)/(L+m+e−1).

The core is totally dominated by selecting all m original vertices and, for each of them, one incident subdivision vertex (skip duplicates). Selecting path positions 1 and 2 modulo 4 totally dominates all path positions 0 through L−1. Consequently γ_t(G)≤2m+L/2.

Choose a sequence of cores with e/m→∞ and choose L as the least multiple of four at least √(me). Then m=o(L), L=o(e), and the two estimates show liminf M(G)/γ_t(G)≥2. Moreover M(G)−γ_t(G)≥(1/2−o(1))L, which tends to infinity. Together with the upper bound this proves the sharp factor.

For explicit girth six take F to be a complete graph of even order m≥4. Here the core can be dominated by just 3m/2 vertices, using the original vertices and the m/2 subdivision vertices corresponding to a perfect matching. For instance m=32 and L=128 give 656 vertices, γ_t(G)≤112, and an exact mean distance of 77200/655>112. The distance numerator is the sum of the path contribution 1+⋯+127 and the core contribution 128·528+2·31+31+3·C(31,2). An independent distance traversal and open-neighborhood check confirm the numerator and dominating-set size.

## Availability of cores for each prescribed girth

Fix an integer g≥3. In the random graph on n vertices where every edge appears independently with probability n^(−1+1/(2g)), the expected number of edges is of order n^(1+1/(2g)), while the expected number of cycles of length less than g is O(n^((g−1)/(2g))). So some realization has the edge count minus the short-cycle count at least a positive constant times n^(1+1/(2g)). Delete one edge per surviving short cycle. Next delete vertices of degree at most one repeatedly; each deletion removes at most one edge, so the remaining graph still has superlinear edge count. One of its components has edge-to-vertex ratio at least that of the whole remaining graph. Such components have minimum degree at least two, girth at least g, and edge-to-vertex ratio tending to infinity. Subdivision in the construction raises the girth to at least 2g.
