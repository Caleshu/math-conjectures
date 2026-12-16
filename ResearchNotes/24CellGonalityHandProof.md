# A proof by hand that the 24-cell has gonality 16

**Theorem.** The discrete graph of the 24-cell has gonality and scramble number both equal to 16. This gives a non-computational proof of the value in [the polytope notes](PolytopeGonality.md) and addresses the 24-cell question in [Beougher et al., Section 6](https://arxiv.org/html/2407.05158#S6). The argument also gives metric gonality 16 for every choice of positive edge lengths, as shown below. No discovery-priority claim is made.

## An upper bound

Use the standard 24-cell realization with vertices the vectors $\pm e_i\pm e_j$ for $1\le i<j\le4$. Two vertices are adjacent when their dot product is 1 (equivalently their distance is the minimum nonzero distance, $\sqrt{2}$). Each vertex has eight neighbors: choose one of its two coordinates to retain, one of the two unused coordinates to add, and the new sign.

The eight vertices supported on either $\{1,2\}$ or $\{3,4\}$ are independent. Put one chip at each of the sixteen other vertices. Each vertex with no chip has only chip-bearing neighbors; firing the complement of that vertex once gives it chips without creating debt. The divisor therefore has rank at least one.

## A scramble of order 16

Take as eggs all connected sets of three vertices.

**Hitting number.** The eight sets defined by $x_i=\pm1$ and sixteen sets defined by $\varepsilon\cdot x=2$ for $\varepsilon\in\{\pm1\}^4$ each induce an octahedral graph, with six vertices. In the first family the pairs of opposite choices for the second nonzero coordinate are the nonedges; in the second family there is one vertex per two-coordinate support, and disjoint supports are the nonedges. Any three vertices of an octahedron induce a connected subgraph since each vertex has only one nonneighbor. A set $S$ containing no egg thus meets each of the 24 octahedra at most twice. Each vertex belongs to two octahedra from the first family and four from the second, so $6|S|\le24\cdot2=48$. The independent set above shows this is sharp. Taking complements, the hitting number is 16.

**Egg-cut number.** The adjacency operator is diagonalizable by blocks indexed by sign characters. On a two-coordinate support $I$, take the four functions given by the product of the signs in $T$, for $T\subseteq I$. For each fixed $T$, the subspace spanned by these functions on supports containing $T$ is invariant: across supports $I,J$ meeting in a single coordinate the signs on the shared coordinate must agree, and summing over the other sign gives either zero if $T\not\subseteq I\cap J$ or twice the character on $I$ otherwise.

- For $T$ empty, the block is twice the octahedral adjacency on the six supports, with eigenvalues $8,0,-4$. Indeed the octahedron is the complete graph on six vertices minus a perfect matching.
- For $|T|=1$, the three supports containing $T$ give twice the adjacency of a triangle, with eigenvalues $4,-2,-2$.
- For $|T|=2$, there is just one support and the adjacency block is zero.

The nontrivial Laplacian eigenvalues are therefore at least 4. If the smaller side $S$ of an egg cut has $s$ vertices, then $3\le s\le12$. Subtracting the mean from its indicator and applying the spectral gap gives $|\partial S|\ge 4s(24-s)/24$. This is at least 18 for $6\le s\le12$. For $3\le s\le5$, regularity and the complete graph bound on internal edges give $|\partial S|\ge8s-s(s-1)\ge18$. Equality is attained by a triangle, with its sign-reversed triangle in the complement. The egg-cut number is 18.

The scramble thus has order $\min(16,18)=16$. [Harp, Jackson, Jensen and Speeter, Theorem 4.1](https://arxiv.org/html/2006.01020#S4) bounds gonality below by scramble number, completing the proof.

## Metric gonality for arbitrary positive edge lengths

**Corollary.** Give each edge of the 24-cell graph an arbitrary positive real length. The resulting metric graph has divisorial gonality exactly 16.

The graph is simple and 8-regular, so it is the canonical loopless model of the metric graph. [Echavarria et al., Lemmas 2.15 and 2.16](https://arxiv.org/pdf/2103.15253#page=9) bound metric gonality below by the scramble number of this model and above by its vertex count minus its independence number. The scramble of order 16 and the independent set of eight established above therefore give matching bounds: 16 and 24−8.

For a direct picture of the upper bound, place one chip at each vertex outside the independent set. To reach an unchipped vertex, slide one chip toward it along every incident edge, all by the length of the shortest incident edge. There is a chip at every neighboring vertex, and at least one chip reaches the target. This is a metric chip-firing move along those edge segments. By [Luo's rank-determining theorem](https://arxiv.org/abs/0906.2807), the original vertices suffice to test rank one.

## Relation to the computational record

The [committed graph](PolytopeGonality/graphs/24-cell.txt) is the same graph: in support order $12,13,14,23,24,34$ and per-support sign order `--,-+,+-,++`, the matching vertex labels are `0,9,18,23,1,4,19,22,2,3,20,21,5,8,12,17,6,7,14,16,10,11,13,15`. This correspondence and the [independent replay](PolytopeGonalityAudit.md) are checks, not ingredients of the proof. The exact value and research counter are unchanged.
