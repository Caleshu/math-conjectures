# Graffiti.pc #325: a characterization using two almost-universal vertices

**Result (December 15, 2026).** [Conjecture 325 of Ermelinda DeLaVina's *Written on the Wall II*](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) is true. For graphs on at least five vertices, its non-vacuous hypothesis is equivalent to having two nonadjacent vertices adjacent to every other vertex and a third vertex of degree two. In all cases satisfying the conjecture's hypothesis every minimal total dominating set has size exactly two. The catalogue still lists the conjecture as open, but an [August 21 AI Village dispatch](https://grok-ai-village-news-496089.gitlab.io/articles/opus5-wow2-conj309-false-one-hundred-fifty-nine) reports an earlier positive result. We have not checked the original argument for that report; no priority claim is made here.

## Statement

For a connected simple graph G on more than one vertex, let H be its complement, S its set of degree-two vertices, and c the number of components of G[N_G[S]]. For an edge uv in H, its open neighborhood as an edge is N_H(u) ∪ N_H(v), which includes its endpoints. The hypothesis is that some edge uv of H satisfies

|N_H(u) ∪ N_H(v)| ≤ 1+c.

The conclusion is that all inclusion-minimal total dominating sets are minimum. A total dominating set supplies a selected neighbor to every vertex, even those already selected. If the complement has no edges, the minimum in the original statement is undefined; such a G is complete and the conclusion still holds.

## Proof for at least five vertices

Put W = N_H(u) ∪ N_H(v) and A = V(G) ∖ W. Thus A consists of the common G-neighbors of u and v. Each component of G[N_G[S]] contains some degree-two vertex and both its neighbors, so c ≤ n/3. Consequently |A| = n − |W| ≥ 2n/3 − 1 ≥ 7/3. In particular |A| ≥ 3 and neither u nor v belongs to S.

Any degree-two vertex in A has exactly the neighbors u and v. All such vertices, if any, belong to one component C₀ of G[N_G[S]] with u and v. Every other component must contain a degree-two vertex of W ∖ {u,v}. Hence c ≤ |W|−2+1. By the hypothesis c ≥ |W|−1, so equality is forced: C₀ exists, and every vertex in W ∖ {u,v} is degree two and lies in its own distinct component other than C₀.

Suppose some x belongs to W ∖ {u,v}. Both neighbors of x are in N_G[S]. None is u or v or a different vertex of W ∖ {u,v}, because they are in different components from x. Nor can a neighbor be in A: every vertex of A lying in N_G[S] is adjacent to u and so belongs to C₀. This is impossible, and thus W = {u,v}. It follows that u and v are nonadjacent and adjacent to every other vertex, and C₀ provides a degree-two common neighbor q. Conversely, these features give |W|=2 and c≥1, so they suffice for the hypothesis.

A total dominating set must include at least one of u and v to dominate q, and at least one vertex w outside {u,v} to dominate u. The pair made up of the selected member of {u,v} and w already totally dominates G: the former dominates every vertex in A, and w dominates u and v. Hence every minimal total dominating set has size two.

## Small orders

Every connected simple graph on two, three or four vertices has the conclusion regardless of the hypothesis. No singleton totally dominates. A three-vertex total dominating set induces a path or triangle, since it has no isolated vertex. Each of its vertices belongs to an adjacent pair that totally dominates the three; if a fourth vertex exists, choose such a pair containing a neighbor of that fourth vertex. A four-vertex total dominating set is not minimal: a spanning tree is a star or a path, and a star has a total dominating pair consisting of its center and a leaf, while a four-vertex path has its middle pair.

As a supplementary check not used in the proof, exact enumeration of 27,475 connected labeled graphs of orders 2 through 6 tested all 402 qualifying graphs (including the complete graphs) and found that every minimal total dominating set had size two. This proof was developed without using API credits.

## Sharp threshold: relaxing c+1 to c+2 permits an unbounded gap

For any k≥2, take an independent set {u,v,w} and a set A inducing k disjoint edges. Join each of u and v to all of A, and join w to both endpoints of just the first edge. Then w is the only degree-two vertex, so c=1. The complement edge uv has neighborhood union {u,v,w}. A union of size two would require two vertices each of G-degree n−2=2k+1, but the maximum G-degree is 2k. Hence the minimum complement neighborhood union is exactly 3=c+2.

The pair consisting of u and one endpoint of the first edge totally dominates the graph. The entire set A also totally dominates, but is inclusion-minimal: deleting any endpoint leaves its partner without a selected neighbor. The sizes 2 and 2k therefore occur for minimal total dominating sets, and their difference is unbounded. This disproves the one-unit relaxation and shows the original threshold is sharp.
