# Gonality bounds for the 600-cell

The 600-cell graph has discrete divisorial gonality between **54 and 96**, inclusive. Its metric gonality lies in the same interval for **every assignment of positive edge lengths**. The exact value is not determined here. The 600-cell is one of the open directions in [Beougher et al., §6](https://arxiv.org/html/2407.05158#S6). This is an AI-assisted, computer-checked bound, with no discovery-priority claim.

Run the [standalone replay](PolytopeGonality/check_600_cell_gonality.cjs) from the repository root with `node ResearchNotes/PolytopeGonality/check_600_cell_gonality.cjs`. It generates the graph, checks the local enumerations and clique bound, and uses exact integer matrix elimination rather than numerical eigenvalues.

## The graph and the upper bound

Use the [standard coordinates](https://linear.pugetsound.edu/eagts/section-12.html) scaled to radius two: eight axis points, sixteen sign vectors, and the even permutations of the signed coordinates (0, 1, φ, φ−1), with independent signs on the three nonzero entries. Here φ is the golden ratio. Adjacency is dot product 2φ, the largest dot product of distinct vertices. The resulting simple graph is connected and 12-regular on 120 vertices.

The 24 axis and sign-vector vertices form an independent set, in agreement with [Dutour Sikirić's cuts data](https://mathieudutsik.github.io/SpecialCuts/index.html). Placing one chip on each vertex outside that set gives the upper bound 96. For the metric version use the same independent-set bound of [Echavarria et al., Lemma 2.16](https://arxiv.org/pdf/2103.15253#page=9).

## A scramble of order at least 54

Use all connected eight-vertex sets as eggs. The replay tests all subsets of the 13-vertex closed neighborhood of each vertex. Within each such neighborhood, a subset containing no connected eight-vertex set has at most seven vertices. A hitting set therefore deletes at least six vertices in every neighborhood. Since each vertex belongs to 13 closed neighborhoods, the hitting number is at least ceil(120 × 6 / 13) = 56.

Suppose an egg cut has size at most 52, and let its smaller side have s vertices spanning e edges. Then 8 ≤ s ≤ 60 and e ≥ 6s−26.

* **8 ≤ s ≤ 10.** Choose a vertex of maximum degree within the side; its closed neighborhood meets the side in j ≥ 1+ceil(2(6s−26)/s) vertices. Write E[j] for the maximum number of edges on j vertices containing the center in a closed neighborhood; the checker tabulates these exactly. Each of the o = s−j outside vertices has at most three contacts in the closed neighborhood, by the common-neighbor bound for nonadjacent pairs. Thus e ≤ E[j] + 3o + o(o−1)/2. Each allowable j makes this strictly less than 6s−26.
* **11 ≤ s ≤ 30.** Make an auxiliary graph H by keeping the original edges and adding all nonedges with three common neighbors. The replay verifies H is 32-regular, has clique number 8, and has second adjacency eigenvalue at most 1971/100. In the original graph each adjacent pair has five common neighbors, pairs added to H have three, and pairs not in H have at most one. Let t count the pairs on the side outside H and let d = 2e/s. Counting length-two paths with endpoints on the side gives Σ binom(deg(v),2) ≤ 3 binom(s,2)+2e−2t, with degrees taken inside the side. Convexity gives d(d−3) ≤ 3(s−1)−4t/s. Turán's theorem gives one lower bound on t by balancing s vertices among eight parts. The centered indicator of the side gives another: e_H ≤ [(1971/100)s + (32−1971/100)s²/120]/2. The checker verifies for each s that the larger lower bound on t contradicts the inequality when d ≥ 12−52/s (on this range d(d−3) is increasing).
* **31 ≤ s ≤ 60.** The original graph Laplacian gap is at least 57/25. Applying it to the centered indicator yields a cut of size at least (57/25)s(120−s)/120 > 52.

All cuts have even size, so every egg cut has size at least 54. The two scramble conditions prove the discrete lower bound by [Harp, Jackson, Jensen and Speeter](https://arxiv.org/abs/2006.01020) and the metric lower bound by [Echavarria et al., Lemma 2.15](https://arxiv.org/pdf/2103.15253#page=9).

For reproducibility, the spectral certificate for a k-regular adjacency matrix A and proposed second-eigenvalue upper bound p/q checks that 120(pI−qA)+(qk−p)J is positive semidefinite, where J is the all-ones matrix. Fraction-free elimination checks 119 positive leading pivots and a final zero; on the subspace orthogonal to the constant vector this certifies the desired bound.
