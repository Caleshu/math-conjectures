# At least seventeen triangles over a facet of a nonzero four-sphere map

**Update.** A [follow-up](MusinFourSphereEighteen.md) rules out seventeen as well for the smooth four-sphere.

**Theorem.** Let a smoothly triangulated four-sphere map simplicially to the boundary of a tetrahedron, and suppose its class in π₄(S²) is nonzero. At least seventeen source triangles map bijectively onto each target triangle.

This is a new proof for the base sphere case, not an attainment claim. Together with the already checked [reduction of any thirteen-face witness to the base case](MusinThirteenFourSphereReduction.md), it gives at least fourteen in all spherical dimensions in Musin's codimension-two question, and at least fourteen for the geometric polytopes by [the pyramid comparison](https://arxiv.org/html/2007.08715v8#S2.SS1). The argument here does not transfer the full seventeen to higher dimensions. The sharp bound is still unknown.

## 1. Each color projection carries a nonzero integral 2-cycle

Fix a target facet ABC, an interior point y, and one of its colors i. Let h be the i-th target barycentric coordinate composed with f. Fix r with 0 < r < h(y). The set N = {h ≥ r} is a compact oriented PL 4-manifold with boundary M = {h = r}. This is the usual sliced neighborhood of the full monochromatic i-subcomplex K_i. One can see the local manifold assertion directly: around any point of M in the relative interior of a source simplex, that simplex contains both a vertex of height 0 and a vertex of height 1. In a sufficiently small neighborhood in its star these two barycentric weights stay positive, and shifting barycentric mass between those two vertices gives a product chart in the height direction. Within each coface, normalizing the i-weights deforms N onto K_i, preserving the source simplex (compare [Musin, Lemma 3.2](https://arxiv.org/html/2007.08715v8#S3.SS2)).

Let g: M → S¹ be the angular map obtained from f by normalizing the other three target barycentric coordinates. Its target is the boundary triangle which is the link of i. The north cap {i-weight ≥ r} in the target sphere is a closed disk. Put α = g*[S¹] in H¹(M; Z).

**Claim:** α does not extend over N. Otherwise, since maps into S¹ are classified by H¹, a representative map N → S¹ of an extension class would agree with g up to homotopy on M. By the boundary collar, arrange exact agreement on M. Replace f on N by this extension at constant height r, leaving f fixed on S⁴ minus the interior of N. Since both old and new maps on N land in the closed north-cap disk and agree on M, they are homotopic relative to M. The replacement avoids y both inside and outside N, making f nullhomotopic, a contradiction.

Let z be the normalized angle of y. Put F_r = g⁻¹(z), oriented as the fiber of the angular map. It represents the Poincaré dual of α in M: locally over a small interval about z the angular map is a product, as follows by scaling the barycentric weights in each of the other two colors of ABC. Poincaré–Lefschetz duality and the cohomology exact sequence for (N,M) identify the nonzero obstruction δα ∈ H²(N,M; Z) with the pushforward of [F_r] to H₂(N; Z), up to sign. Hence its retraction into K_i is nonzero. Scaling the weights of the colors identifies F_r with the usual fiber F = f⁻¹(y), cell by cell, and does not change the normalized i-weights.

The retraction maps a coordinate-i triangular fiber cell bijectively to its monochromatic source triangle, with sign; it sends rectangles and all other triangular cells into dimension at most one. Thus projecting the oriented cellular fundamental cycle of F gives a simplicial 2-cycle in K_i which is nonzero in homology. In particular its support has at least four distinct triangles: choose a triangle with nonzero coefficient; each of its three edges needs a different other support triangle for cancellation. Its support also uses at least four distinct source vertices of color i, so the i-alphabet has size at least four. This holds separately for all three target colors.

## 2. We may work with one connected nonspherical surface at counts 13–16

The previous [base-case proof](MusinSpernerFourSphereThirteen.md), or the all-dimensional thirteen-face paper, excludes fewer than thirteen. To see connectedness for a count ≤16, the nonzero stable class is the mod-two sum of the components' spin Arf invariants (Musin §5.3). In that same base-case proof, an odd component has at least thirteen vertices: an odd component of at most eleven is excluded before counting the other components; a twelve-vertex odd component has no fixed coordinate and would force the all-three-color join S¹ * S² to be the entire source, regardless of any other components. Every additional component has at least four vertices, since the tuple graph is simple with minimum degree three. Thus F is connected and nonspherical, and Musin's coordinate-count lemma gives s₁+s₂+s₃ ≤ V. We only use it for the connected graph of an actual surface.

## 3. Each direction uses at least ten actual edges

Fix coordinate i. By §1 there are at least four distinct projected i-triangles in the nonzero projected chain. There must be triangular i-faces on at least two distinct i-lines. Otherwise the projection on their common line is simplicially injective, and the nonzero projected cycle would already give triangles closed under adjacency across every edge of that line in F. Edge adjacency of the connected surface forces F to consist entirely of that line, incompatible with activity in all three coordinates. This observation also excludes a full tetrahedral boundary of actual triangles on one line.

If there are at most nine i-edges total, the only way to have four triangular faces on multiple lines is to have their edge counts split 6+3. In fact every triangle-carrying line uses at least three edges. Three such lines at 3+3+3 yield three faces. In a simple graph 3–4 edges permit at most one triangle, 5 edges at most two, and three distinct triangles with only six edges force K₄: a pair sharing an edge occupies the diamond, and one added edge can produce a third triangle only by completing that K₄; if all pairs are edge-disjoint, there would be at least nine edges. The 6-edge line cannot carry all four faces of its tetrahedral boundary because that closes the surface. So there are exactly three tetrahedron faces on one line and one triangle on another. Their projected cycle must use the missing tetrahedron face for the fourth triangle: the three boundary pairs of the first line must cancel under projection. Each of these three pairs is on exactly two i-edges, one on each line. The two copies each have one triangle incidence, so a rectangle must join the copies for each pair. The 3-triangle disk, the 1-triangle disk, and the three side rectangles then give a closed sphere made from actual fiber cells. It must be the whole connected surface, a contradiction. This proves E_i ≥ 10.

Writing E for the total edge count and T for the number of triangular faces, the triangle–rectangle incidence identity gives 4χ = 4V − 2E + T. Nonpositive Euler characteristic and T ≥ 12 imply E ≥ 2V + 6.

## 4. Compress the tuples, bounding edges by planarity on each line

For an i-line with k occupied tuples, its actual i-edge graph embeds into the triangulated S² link of the source edge given by the two fixed tuple coordinates. A fiber i-edge projects to the corresponding edge in that link. Thus its edge count is bounded by p(k), where p(0)=p(1)=0, p(2)=1, and p(k)=3k−6 for k≥3. The ambient number of collinear triples on the line is binom(k,3). Both p(k) and binom(k,3) are discretely convex.

Compress repeatedly in each direction, replacing each parallel line's occupied indices by an initial interval of the same length. For the compressed direction the line sizes are unchanged. For any other direction, freeze the third coordinate and view the affected block as a 0–1 matrix whose rows are the lines being compressed. Left-aligning each row makes the new column-sum vector majorize the old one: the sum in any k old columns is at most the sum over the rows of min(k,row size), achieved by the first k new columns. So the sums of both convex functions over i-lines do not decrease in any direction. Every change decreases the sum of the tuple coordinates, so the process stops at an order ideal. Activity in every coordinate survives, because p-sum ≥10. For that ideal, in each direction the cap sum is at least 10, the collinear triple sum is at least 4, and the total cap sum must be at least 2V+6.

An ideal can be represented by a grid of heights weakly decreasing along both grid axes. For V between 13 and 16, the sorted alphabet sizes are each ≥4 and sum to at most V, so it suffices to use all enclosing sorted boxes whose sizes sum to exactly V. Smaller boxes are included by padding the largest dimension. The table gives the maximum cap sum among ideals passing the per-direction tests; no such ideals exist at V=13 or 14. At V=15 every enclosing box gives a maximum of 32 (<36); at V=16 every box gives 36 (<38). Thus 13–16 are also impossible.

| V | Enclosing boxes | Maximum total cap sum |
|---|---|---|
| 13 | 445 | none |
| 14 | 446, 455 | none |
| 15 | 447, 456, 555 | 32 in each |
| 16 | 448, 457, 466, 556 | 36 in each |

The following checker generated row-major height grids and independently reproduced the tuple-ideal enumeration. It states both total and passing counts for every box.

Run the [standalone checker](check_musin_four_sphere_seventeen.js) with Node.js. The table was also reproduced independently by direct predecessor-ordered ideal enumeration.

AI-assisted research, independently checked; not peer reviewed or Lean-verified.
