# Fifteen faces are necessary in every dimension

**Theorem.** In [Musin’s two-dimensional-fiber case](https://arxiv.org/html/2007.08715v8#S6.SS2), any nonzero simplicial representative on a smoothly triangulated sphere has at least fifteen counted faces over each target facet. The same bound holds for geometrically triangulated convex polytopes under the corresponding nonzero boundary class. The [stronger four-sphere bound of eighteen](MusinFourSphereEighteen.md) is unchanged. The subsequent [sixteen-face theorem](MusinSpernerSixteen.md) rules out fifteen in every dimension; attainment of the latest bounds remains open.

## Reduction to four or more active colors

Suppose a facet has only fourteen counted faces, the remaining possibility after the earlier [uniform bound of fourteen](MusinFourSphereSeventeen.md). Select a component of the fiber with nonzero stable framed class. It can be isolated with exactly its original count by the closed-star construction and Musin’s Lemma 3.4, as detailed in [the four-sphere follow-up](MusinFourSphereEighteen.md#reduction-to-one-component); this argument works in all dimensions. Thus its count is fourteen. A component with at most three active colors descends by Musin’s Lemma 3.5, retaining count and nonzero stable class, to the four-sphere, where fourteen is impossible. It suffices to exclude a connected nonspherical fourteen-vertex fiber with at least four active coordinates.

## Necessary inequalities

For coordinate i let E_i and T_i count edges and triangles in that direction. Let Q_ij count rectangles in directions i,j and let R_i be the sum of the Q_ij incident with i. Every edge is incident with two polygonal faces. This gives E_i = 3T_i/2 + R_i, so T_i is even.

Each active i has R_i ≥ 3, including when the color projection is zero in homology. If there are no i-triangles, any i-edge is incident with two rectangles; their opposite i-edges are on different lines since two opposite edges uniquely specify the rectangle. Then E_i = R_i ≥ 3. Otherwise the set of i-triangles is a nonempty proper subset of the surface faces. Its mod-two boundary is nonzero by face adjacency, with a separately closed edge chain on each i-line. Projection of this boundary to the monochromatic complex is zero: the mod-two fundamental cycle projects to a cycle and all non-i faces collapse in dimension. On any single line the projection is injective, so the boundary occupies at least two lines, with at least three edges on each. Each rectangle has at most two such edges, giving R_i ≥ 3.

Writing V for vertices, S = (sum of T_i)/2 and Q = sum of Q_ij over unordered pairs, Euler characteristic gives S + Q = V + 2(g−1) for positive genus g. For any feasible counts we must therefore have S + Q ≥ V and S + Q ≡ V (mod 2).

## Bounding capacity by coordinate compression

All tuples lie in a box whose active alphabet sizes sum to at most V by Musin’s Lemma 3.8. An i-line of length k has actual edge graph lying in the two-sphere link of the simplex given by the fixed coordinates. Its edge bound is 0 for k≤1, 1 for k=2, and 3k−6 for k≥3. The potential triangle bound for the line is binomial(k,3). Both functions are discretely convex, so coordinate compression cannot decrease their directional totals (the row alignment and majorization proof is in [Section 4 of the four-sphere paper](MusinFourSphereSeventeen.md#4-compress-the-tuples-bounding-edges-by-planarity-on-each-line)). It also cannot decrease the capacity for any pair of rectangle directions, by the two-line or four-line intersection argument [here](MusinFourSphereEighteen.md#a-compression-bound-for-rectangular-faces). These compression proofs work with any number of coordinates: keep all unaffected coordinates fixed in each block.

In the resulting order ideal, the directional edge and triangle capacities are respectively the sums of min(x_i,3) and binomial(x_i,2) over its tuples x. The rectangle capacity in directions i,j is the sum of x_i x_j, counting each potentially occupied rectangle at its largest corner.

## Exact exclusion at fourteen

For V=14 enumerate sorted boxes with at least four active coordinates and sizes summing to fourteen; smaller boxes are covered by padding the largest coordinate. Enumerate size-fourteen ideals with all unit vectors. First discard ideals with summed edge capacity below 28, any directional edge capacity below 3, or incident rectangle capacity below 3 in any direction. Then loop over nonnegative integer rectangle counts within their caps. For chosen incident counts R_i ≥ 3 and total Q, a triangle half-count s_i can take exactly the whole range from zero to the smaller of floor(triangle capacity / 2) and floor((edge capacity − R_i)/3). Therefore all integers up to the sum of these maxima can occur as S in this relaxation. The minimum nonnegative S with S+Q ≥ 14 and S+Q ≡ 14 (mod 2) suffices for the feasibility test. No ideal passes. A separately ordered enumeration with reversed count selection (triangle half-counts first, rectangles second) reproduced every row.

| Box | Ideals | Pass preliminary capacity screen | Pass incidence test |
| --- | ---: | ---: | ---: |
| (2,2,2,8) | 652 | 3 | 0 |
| (2,2,3,7) | 1787 | 5 | 0 |
| (2,2,4,6) | 2654 | 12 | 0 |
| (2,2,5,5) | 2954 | 14 | 0 |
| (2,3,3,6) | 4346 | 7 | 0 |
| (2,3,4,5) | 5871 | 14 | 0 |
| (2,4,4,4) | 7129 | 21 | 0 |
| (3,3,3,5) | 9392 | 9 | 0 |
| (3,3,4,4) | 11318 | 10 | 0 |
| (2,2,2,2,6) | 5404 | 0 | 0 |
| (2,2,2,3,5) | 11562 | 0 | 0 |
| (2,2,2,4,4) | 13815 | 0 | 0 |
| (2,2,3,3,4) | 21522 | 0 | 0 |
| (2,3,3,3,3) | 33046 | 0 | 0 |
| (2,2,2,2,2,4) | 29063 | 0 | 0 |
| (2,2,2,2,3,3) | 43433 | 0 | 0 |
| (2,2,2,2,2,2,2) | 59619 | 0 | 0 |

Run the [standalone checker](check_musin_fourteen_exclusion.js) with Node.js. In total it checks 263,567 ideals, with 95 passing the preliminary screen and none passing the final test. The same inequalities alone leave feasible count vectors at fifteen; those are not geometric constructions.

Finally the nonzero boundary class in the geometric setting suspends to a nonzero spherical class with the same face count by Musin’s Proposition 2.1. The spherical lower bound of fifteen therefore applies there as well.

AI-assisted proof with independently reproduced exact enumeration; not peer-reviewed or Lean-formalized.
