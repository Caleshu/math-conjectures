# Three well-total-domination conjectures from *Written on the Wall II*

**Results (December 15, 2026):** Complete elementary proofs of Graffiti.pc #317, #318 and #320. In fact, under the hypothesis of each conjecture every inclusion-minimal total dominating set has exactly two vertices. The [catalogue maintained by Ermelinda DeLaVina](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) lists all three as open, but flags earlier proofs of #317 ([J. J. Gebendofer, November 2026](https://www.researchgate.net/publication/411012117_Three_Well-Total-Domination_Conjectures_from_the_Written_on_the_Wall_II_List_Structural_resolutions_of_Conjectures_315_317_and_322)) and #320 ([Kaan Basmacı, submitted December 5, 2026](https://zenodo.org/records/24873599)) as pending review. An earlier [proof of #318 and its sharpness](https://itsdavis.com/solved-conjectures/results/graffiti-pc-318/) was publicly shared November 18, 2026, and is also [formalized in Lean](https://itsdavis.com/solved-conjectures/docs/formalization/). These are independent write-ups, not first solutions. In particular, the #318 sharpness example below agrees with the earlier proof. The #318 proof and the sharpness example were independently checked by a short GPT-6.3 Astra API run after the complement reduction was supplied. These are mathematical proofs, not Lean formalizations.

All graphs below are finite, simple and connected, with order n > 1. A total dominating set S gives every vertex, including each member of S, a neighbor in S. A graph is well totally dominated when every inclusion-minimal total dominating set is minimum. Write H for the complement of G.

## A common lemma for #317 and #318

Let N_H[s] denote the closed neighborhood (including s itself). A set S totally dominates G if and only if the intersection of the sets N_H[s], for s in S, is empty: a vertex x in this intersection has no G-neighbor in S, and conversely.

Suppose every component of H is a tree or has a universal vertex. Then any pairwise-intersecting family of its closed neighborhoods lies in one component. If the component has a universal vertex, the entire family contains it. If the component is a tree, the neighborhoods are connected subtrees, which are Helly: root the tree and choose a subtree whose vertex closest to the root has maximum depth among these closest vertices. For any other subtree, take a vertex in its intersection with the chosen subtree. Both closest vertices lie on the root-to-intersection path, so the other subtree contains the deeper closest vertex of the chosen subtree. Thus a family with empty intersection contains two disjoint neighborhoods. Applying this to a minimal total dominating set shows that it has size two. Total dominating sets exist because G has no isolated vertices, and no singleton is total dominating in a simple graph.

## #317: largest induced tree versus missing edges

The hypothesis is t(G) ≥ |E(H)|, where t(G) is the order of the largest induced tree. Put t = t(G). An induced tree on t vertices accounts for exactly (t−1)(t−2)/2 edges of H. This exceeds t for t ≥ 5, so t ≤ 4 and |E(H)| ≤ 4.

In a graph with at most four edges, any component containing a cycle is a triangle, a triangle with a pendant edge, or a 4-cycle. The first two have a universal vertex. If there is a 4-cycle, H is exactly a 4-cycle plus isolates, and the conjecture's hypothesis requires t = 4. But the complement of a four-vertex tree is either a four-vertex path or a triangle plus an isolate (the two trees are the path and the star). Neither is an induced subgraph of a 4-cycle plus isolates: the graph has no triangles, and any four vertices spanning three edges would have to be all four cycle vertices, which span four edges. This is a contradiction. All remaining components satisfy the lemma.

## #318: even distances versus missing edges

Let e(v) count the vertices at even distance from v, including v at distance zero. The hypothesis is max e(v) ≥ |E(H)|. For an extremizing v, e(v) ≤ 1 + d_H(v) because vertices at positive even distance are G-nonneighbors of v. Hence all but at most one edge of H are incident with v.

If H has a cycle, its only possible form is a triangle through v: the one edge not incident with v must join two H-neighbors of v. In that case v is universal in its H-component, and all other components are isolated vertices. If H has no cycle, all components are trees. In both cases the lemma applies.

## #320: equality of maximum even count and minimum total distance

Write D(x) for the sum of G-distances from x. The hypothesis is max e(v) = min D(x), with e(v) as in #318. Since G is connected and n > 1, each vertex has a neighbor, giving e(v) ≤ n−1. Also D(x) ≥ n−1. Equality therefore forces both sides to be n−1. A vertex attaining the minimum of D is universal, and a vertex attaining the maximum of e has degree one. Conversely, a universal vertex and a leaf give the two equalities: the leaf sees its unique neighbor at distance one and every other distinct vertex at distance two. The leaf's unique neighbor is the universal vertex u (choose either endpoint appropriately when n=2). Every total dominating set must include u to dominate the leaf. Each pair containing u is total dominating, so every minimal total dominating set has size two.

## Sharpness for #317 and #318

Let G have a universal vertex u and four other vertices inducing exactly two disjoint edges. Then H is a 4-cycle plus an isolated vertex, so |E(H)| = 4, while max e(v) = 3 and t(G) = 3. For the last equality, u and two vertices from different edges give an induced path on three vertices; any four vertices including u contain one of the two edges and form a triangle with u, and the four vertices without u are disconnected. The pair consisting of u and any other vertex is a minimal total dominating set of size two. The four vertices other than u are also a minimal total dominating set (removing any one leaves its partner undominated), of size four. Lowering either threshold by one therefore fails. The same example shows that “at most one complement edge not incident with v” in the #318 argument cannot be replaced by “at most two.”
