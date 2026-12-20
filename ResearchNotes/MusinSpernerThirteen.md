# Thirteen faces are necessary in Musin's two-dimensional-fiber problem

**Theorem.** For every \(n\geq2\), a simplicial map from a smoothly triangulated \(S^{n+2}\) to \(\partial\Delta^{n+1}\) representing the nonzero class in \(\pi_{n+2}(S^n)\) has at least thirteen source \((n+1)\)-simplices over each target facet. The same lower bound holds for fully labeled \((n+1)\)-simplices in a geometrically triangulated convex \((n+3)\)-polytope whose boundary labeling induces that class.

The proof combines the [twelve-face bound](MusinSpernerNineFaceSharpness.md), the [four-sphere exclusion of twelve](MusinSpernerFourSphereThirteen.md), and two reproducible finite enumerations. This improves the quantitative bound for [Musin's Conjecture 6.4](https://arxiv.org/html/2007.08715v8#S6.SS2), already disproved by the earlier bound. A [stronger follow-up](MusinFourSphereSeventeen.md) now excludes thirteen in all dimensions. This AI-assisted proof has not been peer reviewed or Lean-formalized.

## 1. Fiber reductions

In the notation of [Musin, Sections 3 and 5.3](https://arxiv.org/html/2007.08715v8#S3), choose a point inside the target facet. The product-framed fiber is a closed oriented surface, with one vertex per counted simplex. A vertex is a tuple of source vertices, one per color in the facet; edges change one coordinate. Faces are collinear triangles or coordinate rectangles. They are uniquely determined by their vertex sets, because those specify their supporting source simplices. The graph of a connected component is simple, two-connected and has minimum degree three. For a closed component of \(V\) vertices and \(E\) edges, \(\chi\ge V-E/2\).

Suppose the total fiber count is at most twelve. The stable class of the map is nonzero (Musin, §1.2), so some component has nonzero Arf invariant. The earlier twelve-face argument forces this component to have all twelve vertices; it is not a sphere. If it has at most three varying coordinates, apply Musin's vertex-link model (Lemma 3.5) to any fixed source vertex whenever the target dimension exceeds two. This deletes that coordinate from every counted simplex, preserving the whole projected component and its stable framed class. Repetition gives a nontrivial \(S^4\to S^2\) with twelve counted faces, contradicting the four-sphere proof.

## 2. Reducing the alphabet sizes

By Musin's Lemma 3.8, the sum of the varying alphabet sizes is at most twelve. We upper bound the actual edges by all Hamming edges on the tuple set.

For each coordinate, compress all parallel lines by replacing each line's selected indices with the initial interval of the same size. Edges within those lines remain fixed in number. Edges along another coordinate between two lines are counted by intersection of their selected index sets, which can only increase when both sets are made initial intervals. More importantly **every active coordinate stays active**: in the compressed direction it still has a line of size at least two, and an edge in another direction means two neighboring lines remain nonempty, so after compression there is an edge at their common zero index. The actual fiber graph is connected, so originally every varying coordinate had an edge. Compress repeatedly, with the sum of all tuple index weights as a strictly decreasing potential for any change. The final tuple set is an order ideal of the original ambient box and contains zero and all unit vectors. In an ideal, each vertex v contributes exactly sum(v_i) edges to lower tuples; thus the total edge bound is that sum over vertices.

The first half of the checker enumerates the size-twelve ideals. Here are its maximum edge counts (ordered alphabet sizes; each digit is one size):
- Four active coordinates with largest size at most four: (2222:20), (2223:21), (2224:23), (2233:22), (2234:23), (2333:22), (2244:23), (2334:23), (3333:22).
- Five active: (22222:18), (22223:19), (22224:21), (22233:21).
- Six active: (222222:17); seven are impossible by the alphabet bound.
Every listed maximum is below 24, which forces positive Euler characteristic and hence a sphere. The only other profiles with at least four active coordinates and sum at most twelve are 2225, 2226 and 2235.


## 3. What a binary coordinate forces

Choose a binary direction \(i\). Its active lines are the lines carrying an \(i\)-edge, one per line. The graph of active lines joins two when they are opposite sides of a fiber rectangle. Each vertex of this graph has degree two: an \(i\)-edge has two incident faces, neither can be a triangle, and the same pair of active lines determines at most one rectangle. Its cycles give disjoint cylinders of squares. Each has length at least three and uses twice that many vertices.

There cannot be two cycles unless each has length three and together they use all twelve vertices. In that case each cylinder ends in a triangle at each binary value. The portions outside the cylinders lie in the two layers of fixed \(i\); in each layer, the two boundary triangles are disjoint. If capped separately each cap is a disk (three vertices, and no room for any additional edge). If joined, these triangles have at most three cross edges: for parallel coordinate lines cross edges match equal values in the varying coordinate, and for differently directed lines they are a star or at most one edge. To see the latter, if the two ambient lines intersect then any cross edge has one endpoint at their intersection; if they do not intersect, adjacency requires both varying coordinates to match, so at most one pair works. Thus the joined piece has six vertices, boundary length six and at most nine edges. The face count \(F\ge\lceil(2E-6)/4\rceil\) forces \(\chi\ge0\). A connected orientable surface with two boundary components then has \(\chi=0\): equality forces nine edges and three rectangles. The cross edges form a perfect matching, since a boundary vertex without a cross edge would require a rectangle to turn between two edges of the same direction. The triples must therefore lie on parallel lines and match equal varying values. If both layers join their triangles, the cylinders and annuli use only three varying coordinates: the binary direction, the triangle direction, and the one coordinate connecting the two parallel triples. If just one layer joins the triangles, the total surface is a sphere. If neither does, the original component was disconnected. All outcomes are excluded here.

Thus there is one cylinder, of length \(b\) between 3 and 6. The remainder is a connected cap in each layer with one boundary component (any piece disjoint from the cylinder would be a separate fiber component). The two caps share \(12-2b\) extra vertices between them. For a cap with \(V\) vertices, \(E\) edges and boundary length \(b\), counting edge incidences gives \(\chi\ge V-E+\lceil(2E-b)/4\rceil\). A cap with positive Euler characteristic is a disk.

**b=6.** There are no extra vertices. All three other coordinates must vary around the base cycle to get four active coordinates. Each changes at least twice around the cycle, so each changes exactly twice and takes two values. Each cap's graph lies on six vertices of the binary cube. Such a six-set has at most 7 edges (delete two vertices and use their possible common edge). With b=6 and V=6 the Euler bound is positive.

**b=5.** The base cycle varies along at most two coordinates, as each varying coordinate changes at least twice. Choose a coordinate plane containing the cycle (allowing a second free direction even if the cycle uses only one). Its base vertices sit in a coordinate plane with at most two changing coordinates. Some extra cap vertex must lie outside that plane because the whole fiber has four active coordinates. An outside vertex can have at most one neighbor in the plane and at most one other outside neighbor, since there are only two extra vertices total. There are no i-edges among the extra vertices: any i-edge would be part of the cycle of active lines. Thus this outside vertex has degree at most two in the fiber, impossible.

**b=4 with two varying coordinates.** The base cycle is a coordinate rectangle, and some cap vertex lies outside its plane. An outside vertex has at most one planar neighbor, so the cap containing one must contain at least three outside vertices by minimum degree three. There are only four extra vertices total. The other cap has at most one extra vertex, is in the plane, and its graph has at most 4 edges with no extra, or 6 with one extra (a new planar point touches at most two rectangle corners); thus it is a disk. In the cap with outsiders, let s be planar and t nonplanar. If (s,t)=(4,3), E≤4+3+3=10 and V=7. If (s,t)=(5,3), E≤6+3+3=12 and V=8. Both caps are disks by the same Euler formula. If (s,t)=(4,4), E≤4+6+4=14 and V=8. For E≤13 the bound is positive. For equality, all four outside vertices form a clique, hence are collinear, and each has just one cross edge. In each outside vertex's link, two consecutive same-direction edges give a triangular face, since a rectangle turns between coordinates. Hence there is at least one triangle. Then F≥ceil((28−4+1)/4)=7 and chi≥1, also a disk.

**Remaining.** A length-three cycle is necessarily collinear, since three mutually adjacent base tuples cannot vary in different directions. A length-four cycle cannot use three directions because each uses at least two edges. The only remaining cycles are therefore collinear of length 3 or 4, in a nonbinary base coordinate.

## 4. The finite certificate

Choose two binary coordinates \(i,j\), leaving coordinates \(k,\ell\). Each found cylinder exhausts its binary direction. Its points have both values in its own direction, fixed values in two further directions, and a three- or four-element set of values in the last direction. The latter direction must be \(k\) or \(\ell\). Independently permute each coordinate's alphabet. Normalize the \(i\)-cylinder by taking its two fixed values to be zero and its varying values to be an initial interval. Then take the \(j\)-cylinder's fixed \(i\)-value to be zero (this swap preserves the first cylinder); enumerate every remaining fixed value and varying subset. This normalization includes a representative of every possible pair.

For each pair the checker chooses every completion of the union to twelve distinct tuples. Its upper-envelope graph includes all Hamming edges in \(k,\ell\), and only the two specified sets of vertical edges in \(i,j\). It must contain the actual fiber graph. A completion is discarded only if the envelope has minimum degree below three or lacks one of the four directions. Among the rest, the maximum edge count is 21 for each box, whereas a nonspherical twelve-vertex fiber needs at least 24.

| Alphabet sizes | Cylinder pairs | Completions tested | Maximum edges after filtering |
| --- | ---: | ---: | ---: |
| 2,2,2,5 | 36 | 7,386 | 21 |
| 2,2,2,6 | 69 | 16,101 | 21 |
| 2,2,3,5 | 86 | 50,518 | 21 |

A tuple set can recur for different pairs. The [standalone checker](check_musin_thirteen.js) runs both enumerations with Node.js; it does not enumerate triangulations.

## 5. The geometric case

By [Musin's pyramid comparison, Proposition 2.1](https://arxiv.org/html/2007.08715v8#S2.SS1), the fully labeled face count of the geometric polytope becomes the count over one facet of a smooth spherical representative of the suspended boundary class. The suspension of the nonzero class is nonzero by Musin's §1.2. The spherical result therefore gives the same lower bound, thirteen, in the geometric problem.
