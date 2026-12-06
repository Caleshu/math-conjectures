# Boundary and corner terms in the mean of Levine's Aztec matchings

Let M_n be the number of matched pairs in Levine's black-first greedy matching of the order-n Aztec diamond. Write p for the infinite-volume match probability of a black cell. There are constants S_B, S_W and C, with absolutely convergent half-plane and corner definitions below, such that

E M_n = p·n(n+1) + 2n S_B + 2(n+1) S_W + 4 C + O(n² b_⌊n/2⌋),

where b_r=min(1,8^r/(r+1)!) for r≥0. In particular this is an exact bulk, boundary and corner expansion with a superexponentially small remainder as n grows. The boundary constants do not alternate with the parity of n.

This identifies the centering in the published Gaussian limit. Put β=2(S_B+S_W). If σ² is the positive variance constant from that result, then (M_n−p n(n+1))/√[n(n+1)] converges to N(β,σ²). Subtracting βn produces the centered normal limit. For the joint direction count, centering at the vector with every coordinate p n(n+1)/4 gives limiting mean vector (β/4,β/4,β/4,β/4). The proof does not evaluate p, β, or the boundary constant numerically. [Published bulk coupling](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRandomMaximalMatching.md) · [Published Gaussian limit](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyFluctuations.md) · [Standard Aztec geometry](https://arxiv.org/pdf/math/9201305#page=1)

## The two side types and one corner type

The cell centers are (a+1/2,b+1/2) with |a+1/2|+|b+1/2|≤n. Write u=a+b+1 and v=a−b. The vertices now have integer coordinates of opposite parity, black when u is odd and v even. Neighbor steps are (±1,±1). The board is the induced subgraph on [−n,n]² in these coordinates.

Call a side type B if its outermost coordinate carries black cells and W if it carries white cells. There are two of each. For each B side the number of black normal rows is n+1 and the number of black cells along each such row is n. For a W side these counts are n and n+1. A site's depth from a given side is its black normal row index, starting at zero. If a side is sign·z_axis=n its depth at z is floor((n−sign·z_axis)/2).

Use the canonical half-planes H_W={u≤0} and H_B={v≤0}, and the canonical corner H_W∩H_B. For depth d≥0 let q_W(d) be the matching probability in H_W at (−1−2d,0), and let q_B(d) be the probability in H_B at (−1,−2d). Translation along the side by an even step leaves these probabilities invariant. Let q_WB(d,e) be the probability in the canonical corner at (−1−2d,−2e). Every side with its black depth is equivalent to its canonical side. For a pair of adjacent sides, reflect signs to bring them to the upper right, swap the two coordinates if n is odd, and subtract n from both. That operation preserves the color classes and adjacency and brings the sides, depths, and observed black cell to their canonical forms. It explains why all four corners contribute the same constant and why the two side coefficients have no parity effect.

The constants are

S_T = Σ_(d≥0) (q_T(d)−p) for T∈{B,W},

C = Σ_(d,e≥0) (q_WB(d,e)−q_W(d)−q_B(e)+p).

## Inclusion–exclusion with stabilization

Put independent marks on all black lattice sites and restrict them to any intersection of the four board half-planes. This includes the entire lattice for the empty intersection. For a black site z of the board and a subset J of faces, let m_J(z) be its match probability in the graph restricted to those half-planes. Let Δ_J(z)=Σ_(I⊆J)(−1)^(|J|−|I|)m_I(z). Möbius inversion says the finite-board probability at z is Σ_J Δ_J(z).

Let d be the largest depth over faces in a nonempty J. Pair summands of Δ_J by the inclusion of a face attaining d. For each pair, the two restrictions only differ across that face. A black dependency step changes either rotated coordinate by at most 2. For d ≥ 1, if there is no decreasing path of length d from z, all its ancestors are at most d−1 dependency steps away. Their neighboring whites therefore differ from z by at most 2(d−1)+1 < 2d in the face's normal coordinate. Since the face is at least 2d away, deleting the other side of that face cannot change the decision. For d=0 the trivial bound b_0=1 applies. Therefore |Δ_J(z)|≤2^(|J|−1)b_d. The singleton and corner series converge absolutely, since for a specified maximum depth there are only 2d+1 ordered pairs of corner depths.

The empty subset contributes p for every black site. Summing the singleton terms by row gives the stated side terms truncated at the end of the board. For each adjacent pair, the depths run independently through the two normal ranges so the sum is the corresponding truncated corner series. Every other nonempty subset contains opposite faces. The depths to opposite faces sum to at least n−1; their maximum is at least ⌊n/2⌋, so these terms contribute O(n² b_⌊n/2⌋) altogether. Extending the truncated side and corner sums to infinity costs no more than this bound, since their omitted terms start at depth at least n and the factorial tails are summable. The signed leading correction is βn and the finite constant is 2S_W+4C.

The individual direction means are exactly E M_n/4. In the rotated coordinates the two sign reflections preserve the colors and the board and act transitively on the four neighbor directions. The normal-limit statements follow by combining the mean expansion with the published covariance limit and √[n(n+1)]/n→1.

## Reproducible geometry and approximation

The checker independently starts from unit cells in the standard diamond, confirms their rotated parity and row widths, and verifies the canonical corner coordinates. It covers 96 orders, 304,192 black sites and 1,216,768 corner mappings. The coefficients can in principle be enclosed to arbitrary precision by truncating the half-plane and corner series and evaluating each local probability with a finite decreasing-path cutoff. The error for every probability is at most b_r for cutoff r, and the omitted series are bounded as above. Replay with `node ResearchNotes/check-propp-aztec-greedy-boundary.cjs`. [Exact geometry checker](./check-propp-aztec-greedy-boundary.cjs)

The [variance companion](./ProppAztecGreedyBoundaryVariance.md) derives the side and corner corrections to the variance of the total matched count.
