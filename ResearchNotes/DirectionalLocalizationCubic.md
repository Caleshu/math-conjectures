# Three directional probes suffice on every cubic graph

AI-assisted research note • 27 December 2026

**Theorem.** For every finite connected simple graph G with Δ(G) ≤ 3, the partial-feedback directional localization number satisfies ζ_d(G) ≤ 3. In particular ζ_d(G) ≤ Δ(G) for every cubic graph. This answers the cubic case of [Jones and Kinnersley, Question 6.3](https://arxiv.org/pdf/2609.01745v1#page=29) without restrictions on radius, girth or connectivity beyond connectedness.

**Rules.** Write D for graph distance. The cops choose all probes of a round simultaneously. A probe at v reports v on a hit and otherwise an arbitrary neighbor one step nearer the robber. A unique possible position wins. After an unresolved round the robber may stay or move one edge. The strategy must win in bounded time. See [Jones and Kinnersley, §2.1](https://arxiv.org/pdf/2609.01745v1#page=3).

## A median probe

For a nonempty set S of candidates, choose a vertex m minimizing F(v) = Σ_{x∈S} D(v,x) over **all** vertices. For any possible non-hit reply m → w, let A consist of the x ∈ S for which w is one step nearer. Moving from m to w decreases each distance to A by one and increases each other distance by at most one. Hence

    0 ≤ F(w) − F(m) ≤ |S| − 2|A|.

Thus at most ⌊|S|/2⌋ candidates in S survive this reply, even with ties between shortest paths. This is the standard graph-search median argument of [Emamjomeh-Zadeh, Kempe and Singhal, §2, Theorem 3](https://arxiv.org/pdf/1503.00805#page=6).

## Clearing a moving distance layer

Before probing, let P be the possible positions and a the current base. Let r = max_{x∈P} D(a,x). Start with P = V(G) and any base, for example a graph center. For r = 0 the location is known. For r = 1 probing a identifies it.

For r ≥ 2, put T = {x ∈ P : D(a,x)=r} and k=|T|. Choose any y ∈ T. Probe **a, y and a median of T ∖ {y}**, omitting the median if the set is empty. These choices all precede the replies. Coincident probes need only be made once.

Unless a hit wins, y is excluded. The median bound leaves at most ⌊(k−1)/2⌋ positions of T. Write b for the reply at a. Every surviving x satisfies D(b,x)=D(a,x)−1, so it lies within r−1 of b. Only survivors from T can be exactly r−1 away.

After the robber moves, all possibilities lie within r of b. Every position now at distance r must come from a survivor at distance r−1. Since r−1 ≥ 1, that survivor has an inward neighbor toward b. At most two neighbors remain, and staying put cannot reach distance r. Consequently the new number k′ of possible positions at distance r from b satisfies

    k′ ≤ 2⌊(k−1)/2⌋ < k.

Replace a by b. If k′ = 0 the radius drops. Otherwise the radius is unchanged and its outer count strictly decreases. This proves bounded capture. In fact ⌈k′/2⌉ ≤ ⌈k/2⌉−1, so with n vertices and initial radius R ≥ 1 the strategy takes at most 1+(R−1)⌈n/2⌉ rounds. The argument is independent of computation.

**Sharpness.** The cubic graph K₃,₃ has ζ_d(K₃,₃) = 3 by [Jones and Kinnersley, Proposition 2.2(iv)](https://arxiv.org/pdf/2609.01745v1#page=5).

## Verification and scope

The [companion C++20 verifier](check-q63-median.cpp) checks all 8,055 labelled connected simple subcubic graphs on two through six vertices. It considers every nonempty pre-probe set and every base, including all choices of y and all minimizing medians when r ≥ 2. It allows every legal simultaneous reply, including ambiguous shortest directions, and includes stays in the subsequent movement. The checks passed on 2,925,650 set/base pairs and 13,561,920 feasible answer vectors for the r ≥ 2 step. The optional `--cubic8` run passed for all 19,320 connected labelled cubic graphs on eight vertices, with another 39,412,800 set/base pairs and 760,515,840 feasible answer vectors. Both computations illustrate the proof and are unnecessary for its validity.

For general maximum degree d the same argument gives only k′ ≤ (d−1)⌊(k−1)/2⌋. That inequality need not be strict for d ≥ 4. No general-degree conclusion or priority claim is made.

## Extension to certain graphs of maximum degree four

For any finite connected simple graph G satisfying |N(x)\N[p]|≤2 for every oriented edge (p,x), the partial-feedback directional localization number is ≤3. This is a scoped extension of Jones–Kinnersley Q6.3 (arXiv:2609.01745v1), not a solution for arbitrary maximum degree. Each geodesic predecessor p of x relative to anchor b has distance d(b,x)−1, so every outward neighbor z of x lies outside N[p] by the triangle inequality. Consequently every vertex except the anchor has at most two outward neighbors, uniformly in anchor. In particular, this holds for maximum degree≤3, degree-four graphs in which each edge lies in a triangle, and line graphs of connected simple subcubic graphs with an edge (neighbors of x through the endpoint shared with p lie in N[p]; at most two others). The line graph of a cubic graph is 4-regular.

For a current anchor a and possible robber set, let r be maximum distance and T the outer set of size k. If r≤1, probe a. Otherwise probe a, y∈T, and a graph median m of T\{y} (omit if empty). A hit immediately wins; a non-hit direction on m can preserve at most floor((k−1)/2) old outer locations because distance-sum minimization forbids a strict majority decreasing. The anchor reply b is adjacent to a and every surviving candidate is one closer to b than a. On the next robber move only surviving old outer vertices can reach new radius r, since all other vertices have distance≤r−2 from b. Each old outer surviving vertex is at distance r−1≥1 from b and has at most two outward moves. Thus radius decreases or k≤2floor((k−1)/2)<old k. At fixed radius ceil(k/2) decreases; from initial eccentricity R≥2 and max sphere size M over all anchors for radii≥2, at most 1+(R−1)ceil(M/2) rounds. This proves the corollary.

Sharp regular example: L(K3,3) is the 3×3 rook graph. Any ≤2 probes omit one row; from each probe respond with the cell in the unprobed row in its column. All three cells of that row are consistent and closed-neighborhood union is entire graph. Thus repeat. Three diagonal probes: if no hit the robber at (i,j), i≠j, gives a forced reply (i,j) from probes (i,i) and (j,j). The first reply is consistent only with cells in column j; second only with cells in row i; intersection identifies robber. Hence ζ_d=3. This sharp example also follows from the [Hamming-product theorem](DirectionalLocalizationProducts.md).

The extension has no priority claim and leaves the unrestricted Question 6.3 open. The proof was independently checked, not Lean-formalized or externally refereed.
