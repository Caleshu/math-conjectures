# Gonality bounds for the 120-cell

The 120-cell graph has **discrete divisorial gonality between 17 and 180**. The lower bound holds for all positive metric edge lengths. The upper bound holds for unit lengths and the wider family specified below. These bounds do not determine the exact value or establish discovery priority. The 120-cell is one of the examples proposed in [Beougher et al., §6](https://arxiv.org/html/2407.05158#S6).

The [standalone certificate](PolytopeGonality/check_120_cell_gonality.cjs) generates the graph and checks both bounds using exact arithmetic. Run `node ResearchNotes/PolytopeGonality/check_120_cell_gonality.cjs` from the repository root. The proof is computer-assisted.

## Graph construction

Use the polar description: dual vertices are tetrahedral facets of the 600-cell, adjacent when they share a triangle. Use the [standard 600-cell coordinates](https://linear.pugetsound.edu/eagts/section-12.html), scaled to squared norm 4; the edge dot product is 2φ, the largest dot product of distinct vertices. Each 4-clique forms a tetrahedral facet: the sum of its four vertices has dot product 4+6φ with each member and at most 8φ with every other vertex, so it exposes precisely that tetrahedron. Conversely every tetrahedral facet is a 4-clique. The replay constructs 600 such facets, tests that each of their 1,200 triangles is incident to exactly two, and checks that the resulting dual graph is simple, connected and 4-regular.

## Lower bound: a scramble of order at least 17

Let A be the adjacency matrix. The replay checks an integer polynomial p of degree 27 with p(A)=0, by applying it to each standard basis vector. It divides p by x−4 and verifies that every coefficient of the quotient evaluated at x+771/200 is positive. Thus the quotient has no real zeros at or above 771/200. Since the graph is connected and 4-regular, the eigenvalue 4 is simple; the Laplacian gap is at least 4−771/200=29/200.

Take all connected sets of 146 vertices as eggs. A cut with an egg on each side has smaller side of size s with 146≤s≤300. The Laplacian gap applied to its centered indicator gives a cut of size at least (29/200)s(600−s)/600 >16. Since every cut is even, the egg-cut number is at least 18.

If a set of t≤16 vertices hit all eggs, every remaining component would have at most 145 vertices. For a component with m vertices the same spectral bound gives at least (29/200)m(1−145/600) boundary edges. All those boundary edges lead to the deleted vertices. Summing over components gives more than 64 edges, since (29/200)(1−145/600)(600−16)>64. But there can be at most 4t≤64. This proves the hitting number is at least 17.

The scramble comparison bounds [discrete gonality](https://arxiv.org/abs/2006.01020) and [metric gonality](https://arxiv.org/pdf/2103.15253#page=9) below by 17.

## Upper bound: a 180-chip certificate

Quaternion conjugation on the four vertices of each tetrahedron specifies 15 classes. Place six chips at each vertex of the first 20-vertex class, three at each vertex of the second 20-vertex class, and none elsewhere. The linked script gives one integer firing vector for each target class. The class labels only encode the divisor and potentials; they impose no symmetry restriction on the definition of gonality. For each target q, the replay checks D−Lf−[q]≥0 at every vertex, a total of 360,000 integer inequalities on the original graph. This proves rank at least one.

For the metric statement, give a common positive length ℓ to the 720 edges on which at least one listed potential changes, and arbitrary positive lengths to the other 480 edges. Scale every potential by ℓ and extend linearly along each edge. The slopes are integers: they equal the discrete potential differences on the changing edges and vanish on the rest. With the sign matching the chosen Laplacian convention, the same transfers occur. The original vertices suffice to test rank one by [Luo's theorem](https://arxiv.org/abs/0906.2807). This gives the 180 upper bound for the indicated family, not for arbitrary independent lengths.
