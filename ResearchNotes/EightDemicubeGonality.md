# The 8-demicube has gonality 112

**Theorem.** The graph on the 128 even-weight binary words of length eight, adjacent at Hamming distance two, has discrete divisorial gonality 112. Giving its edges any positive real lengths gives a metric graph of gonality 112 as well. This is the 8-demicube, not the ordinary 8-cube. The proof was found in an Astra 6.3 proof run and independently checked; it uses no computer search and makes no discovery-priority claim.

## Upper bound and basic graph facts

The sixteen evaluation words of the affine functions on the binary three-dimensional vector space are independent: a nonzero difference has weight four or eight. A chip at each of the 112 other vertices gives the upper bound, by the vertex-cover chip-firing construction (for metric lengths see [Echavarria et al., Lemma 2.16](https://arxiv.org/pdf/2103.15253#page=9)).

The graph is 28-regular, adjacent vertices have twelve common neighbors (normalize the pair to the empty set and the two-set {1,2}, then choose one of 1,2 and one other coordinate), and its Laplacian gap is 14. For the last fact, the even-word characters indexed by sets of size j diagonalize the Laplacian with eigenvalue 2j(8−j); only j=0,8 give the trivial character. Every cut with both sides of size at least five has size ≥112: for the smaller side of size s, use 28s−s(s−1) when 5≤s≤8, and the spectral bound 14s(128−s)/128 when 9≤s≤64.

## A representative with one-sided firing potentials

Use div(f) equal to the sum of outgoing integer slopes in the metric case, or the sum of neighboring differences f(w)−f(v) in the discrete case, and write transfers as D'=D−div(f).

If D and D' are effective of the same degree d≤111, any generic level of f cuts at most d original edges. In the discrete case, sum div(f) over the superlevel vertex set: its negative is the sum of positive differences across its boundary and equals D'(S)−D(S)≤d. On a metric graph the corresponding flux through a generic level is the sum of absolute slopes at its crossings, and every original edge with endpoints on opposite sides contributes at least one. Here a generic level avoids the values at all original vertices and slope breakpoints. By the cut bound, no superlevel vertex set has size 5 through 123. Thus the fifth through the 124th entries in the sorted list of vertex values coincide. Normalize that common value to zero.

Fix any effective representative D₀. Among normalized h with D₀−div(h) effective, minimize the sum of h over original vertices. In the discrete case normalized potentials are bounded integers: across any edge their difference is at most d by the level bound. In the metric case every slope has absolute value at most d by the flux bound, so normalization gives a uniform bound. Interior breakpoints are bounded in number by 2d, since each nonzero interior slope change accounts for a unit of the total variation of D₀−(D₀−div(h)). A minimizing sequence has a subsequence with fixed edge slope lists and convergent breakpoint positions. Its uniform limit is still piecewise linear with integer slopes. Colliding breakpoints, including those reaching vertices, add their divisor contributions, so effectiveness survives. Equivalently, the nonnegative measures D₀−div(h) converge weakly to D₀−div(h_limit). The normalization and objective pass to the limit.

If g is another feasible normalized potential, min(h,g) is feasible: at a point of equality the outgoing slopes are the directionwise minima (or compare neighboring values in the discrete case). Each potential has at least 120 zero vertices and at most four negative vertices, so their minimum has at least 112 zero vertices and at most eight negative and four positive vertices. Its large constant level must be zero by the level bound. Minimality of h's objective now gives h≤g at every original vertex.

In the metric case we can also arrange at most one interior chip on each original edge of D=D₀−div(h). Move two chips on the same edge apart by equal distances until one reaches an endpoint; the change is implemented by a piecewise-linear potential with zero values at both endpoints, slopes −1 and +1 on the moved segments and zero elsewhere on that edge. This keeps the minimizing vertex values, and each move reduces the number of interior chips. Use this revised minimizer for D.

For any effective D' equivalent to D, the potential f=g−h is nonnegative at the original vertices and zero at at least 112 of them. Hence its large constant level is zero and P={v:f(v)>0} has at most four vertices. In the metric case f is also nonnegative along every edge. Otherwise its nonnegative endpoints would require an interior increase of slope by at least two in total (some negative integer slope followed later by a positive one). The positive interior coefficients of div(f)=D−D' sum to at most the one interior chip of D on that edge, a contradiction.

## Counting the zero vertices

Suppose D has rank at least one and degree at most 111. Let Z be its unoccupied original vertices, let b be its vertex chips in excess of one per occupied vertex, and let m be its interior chips (zero discretely). Then |Z|≥17+b+m.

For each interior-chipped edge with two zero endpoints, select one of its endpoints to delete. Let X be Z minus the union of the selections. Write m₀₀ for the number of these edges, m*=m−m₀₀, and q=m₀₀−|Z∖X|≥0 for repeated selections. Then |X|≥17+b+m*+q, and all edges within X are unchipped.

To reach any x in X, choose an effective D' equivalent to D with a chip at x. Its nonnegative potential must be positive at x: a zero of a nonnegative potential has no negative outgoing slope. If a neighbor v in X of a positive vertex were at level zero, the unchipped edge between them would carry a concave potential (all its interior slope jumps are nonpositive), so the outgoing slope from v toward the positive vertex would be at least one. All other outgoing slopes at v are nonnegative, contradicting effectiveness at this unoccupied vertex. Discretely the same comparison uses adjacent vertex values. Positivity therefore propagates through the component of x in X, and each component has at most four vertices.

For a component with k≤4 vertices take the union of its odd-word neighborhoods at Hamming distance one. Each vertex contributes eight odd words, and each pair shares at most two, so this union has size at least 8k−2 binom(k,2)≥5k. The unions for distinct components are disjoint because a shared odd neighbor implies adjacency. Thus |X|≤floor(128/5)=25.

If x and y in X are adjacent, choose the potential reaching x. Both x and y are positive, and at least ten of their twelve common neighbors lie outside P. For each such common neighbor w, its potential is zero. Each unchipped edge from it to x or y contributes at least one outgoing slope, with no negative outgoing slopes possible.
- If w is occupied, either it supplies an excess chip counted in b or at least one of its two edges is chipped and counted in m*.
- If w is unoccupied, both edges must be chipped. Both selected w for deletion since x and y survived, giving at least one repeated selection counted in q.

These contributions are distinct for different w, so b+m*+q≥10, forcing |X|≥27, a contradiction. Therefore X is independent. Its disjoint eight-element odd neighborhoods imply |X|≤16, contradicting |X|≥17. No degree ≤111 can have rank one, proving the theorem.

The earlier [20-vertex obstruction](DemicubeGonality.md#why-the-uniform-scramble-alone-does-not-settle-dimension-eight) explains why bounding component size alone does not suffice. The extra condition ruling out adjacent zero vertices comes from the firing potentials, not the uniform scramble.
