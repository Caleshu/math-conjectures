# Sixteen faces are necessary in every dimension

**Theorem.** In [Musin’s two-dimensional-fiber problem](https://arxiv.org/html/2007.08715v8#S6.SS2), a smoothly triangulated spherical representative of the nonzero class in πₙ₊₂(Sⁿ), n ≥ 2, has at least sixteen counted faces over each target facet. The same lower bound applies to geometrically triangulated convex polytopes with the corresponding nonzero boundary class. The stronger [smooth four-sphere bound of eighteen](MusinFourSphereEighteen.md) remains unchanged. Neither bound is shown to be attained.

It suffices to exclude fifteen, by the [previous lower bound](MusinSpernerFifteen.md). Isolating a component with nonzero stable framed class preserves its count (Musin’s Lemma 3.4 and the closed-star construction); that component has fifteen vertices since it cannot have fewer. The [active-color reduction](MusinFifteenFaceReduction.md) excludes all but four active directions: at most three descend to the four-sphere, and at least five fail the edge and rectangle capacity screen. In four directions every remaining profile includes a binary alphabet.

## Parity from a binary direction

Let Qᵢⱼ count rectangles varying in directions i and j; assume i uses just two values and there are no j-triangles. Fix a pair of j-values and form a graph whose vertices are the j-edges with that pair. Join opposite j-edges of each incident rectangle. Each edge of the fiber belongs to two faces, so this graph is 2-regular. Its two neighbors are distinct: two opposite j-edges determine at most one rectangle. An edge of this auxiliary graph changes the i-value exactly when its rectangle varies in i and j. Every cycle makes an even number of such changes, since each one toggles the binary i-value. Summing over cycles and over j-value pairs gives Qᵢⱼ even.

Thus odd Qᵢⱼ with a binary i-alphabet requires positive Tⱼ. This uses the actual alphabet sizes before compression, since compression may shrink an alphabet.

## Exact exclusion

Apply this new necessary condition together with the [earlier edge, triangle, rectangle, connectivity and Euler constraints](MusinFifteenFaceReduction.md). Enumerate the 38 sorted four-direction alphabet profiles with entries at least two and sum at most fifteen. The [rectangle-first checker](check_musin_fifteen_exclusion.js) examines 256,476 compressed ideals of cardinality fifteen containing the origin and all unit directions, counting an ideal separately in each enclosing profile. Of these, 4,963 pass the initial capacity screen and none passes the final constraints. A [triangle-first replay](check_musin_fifteen_exclusion_triangles_first.js) returns the same counts using the same ideal generator and a separate order for assigning face counts. Both can be run with Node.js without external packages.

The geometric assertion follows by the same pyramid comparison as in the preceding bound: a smaller geometric example would give a spherical representative of the stabilized nonzero class with the same count. This is a computer-assisted lower bound, not an existence claim or a Lean verification.
