# Graffiti.pc #213: reduction to a majority clique

**Partial, not a solution.** [Written on the Wall II #213](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks whether a connected simple graph G on n>1 vertices is traceable whenever γ₂(H)≥k+2, where H is the complement, k is its lower median degree, and γ₂ is the smallest size of a selected set giving every vertex outside it two selected neighbors. The following is a checked portion of an Astra argument. It does not establish the existence of a Hamiltonian path in the residual split cases.

## Cutsets cannot certify nontraceability under the hypothesis

Suppose G−S has at least |S|+2 components, and set t=|S|. Connectivity forces t≥1. In H every vertex in one component is adjacent to every vertex in another. Selecting S and one vertex each from three components 2-dominates H. Hence γ₂(H)≤t+3 and k≤t+1. There are at least 2t+2 vertices, so at least one vertex v outside S has H-degree ≤k. If Q is its component of G−S, then t+1≤c(G−S)−1≤n−t−|Q|≤d_H(v)≤k≤t+1. Equality requires that there be exactly t+1 other components and all of them be singletons. Selecting S and two of these singleton vertices already 2-dominates H, so γ₂(H)≤t+2=k+1, a contradiction.

## Closure and the split reduction

Apply the Bondy–Chvátal closure for Hamiltonian paths, adding a nonedge when its endpoints' G-degrees sum to at least n−1 (apply cycle closure after adjoining a universal vertex). This preserves traceability in both directions. In H it deletes edges, weakly increasing γ₂ and weakly decreasing the lower median, so it preserves the hypothesis. Recompute k afterward.

We have k≤(n−1)/2. Otherwise put d=n−1−k; choose d vertices of H-degree at least k (there are at least floor(n/2)+1 such vertices) and select their complement B of size k+1. Each vertex not selected has at most d neighbors in G, so has at least k+1−d≥2 neighbors in H inside B, a contradiction.

Let A be the at least ceil(n/2) vertices of H-degree ≤k, and C the vertices of G-degree ≥k. Every vertex of A has G-degree ≥n−1−k≥k. By closure, each vertex of A is adjacent to every other vertex in C. Any two vertices in C∖A each have at least |A| neighbors and so are adjacent by closure. Thus C is a majority clique. Put X=V∖C.

For any selected set B of size k+1, every vertex x outside B in X automatically has two H-neighbors in B, since d_G(x)≤k−1. The exact remaining test is a set problem: for every Y⊆X of size at most k+1 there must be at least k+2−|Y| clique vertices with fewer than two H-neighbors in Y. Otherwise choose Y and all such deficient clique vertices, and pad to size k+1, yielding a 2-dominating set of H. Conversely any 2-dominating set of size k+1 would violate the test by taking its intersection with X.

Deleting G-edges within X preserves that test, keeps the lower median (H-degrees in X were already above k), and cannot create a Hamiltonian path. After these deletions there cannot be two isolated vertices: in that case they would be universal in H and 2-dominate it, contradicting the hypothesis. If there is only one isolated vertex x, connectivity of the pre-deletion graph implies that x has a neighbor y in X, and y has a clique neighbor (all other vertices in X do). Retain just xy. Thus any counterexample reduces to a connected split graph with the stated clique/complement condition, or such a split graph plus one leaf attached to the independent side. A Hamiltonian-path argument or example for those residual families is still needed.
