# Shortest-path ties change the first Aztec repair phase by order n²

Start with Levine's black-cell-first greedy matching M on the order-n Aztec diamond. Complete it by repeatedly choosing a globally shortest augmenting path. The first possible repair length is three because M is maximal. Call the time up to exhausting all length-three repairs the length-three phase.

There is an absolute constant c>0 such that, with probability tending to one, the same initial M permits two globally shortest-path policies whose length-three phases repair numbers of holes differing by at least c n(n+1), counted in black-white pairs. More strongly, the attainable phase counts include a consecutive interval of length at least c n(n+1). A local component attains the worst-case factor three between a maximal packing and a maximum packing of length-three paths. This factor is a local witness. The asymptotic distribution and freezing of the final perfect matching remain open.

[Levine's 2024 MIT conference question](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Published repair-cost lower bound](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRepairTransport.md) · [Hopcroft and Karp's shortest-path phases](https://web.eecs.umich.edu/~pettie/matching/Hopcroft-Karp-bipartite-matching.pdf#page=4)

## The length-three phase is a packing problem

Represent each initial length-three augmenting path by the triple (b,c,w), where b is its unmatched black endpoint, w its unmatched white endpoint, and c the black vertex of the matched central edge. Its internal white vertex is M(c) and is determined by c. Two paths are vertex-disjoint exactly when their triples are disjoint in the three corresponding resource classes.

After a length-three repair both endpoints stay matched, and the only new matched edges meet formerly unmatched endpoints. Neither new edge can become the central edge of another length-three augmenting path. Its formerly unmatched endpoint had no initially unmatched neighbor of the opposite color because M was maximal, and the sets of unmatched vertices only shrink. Every remaining initial path with three unused resources is still available. Thus the length-three phase takes exactly an inclusion-maximal packing of the initial triples. Any such packing can be executed in any order. This phase characterization also follows from the general shortest-path phase lemma of Hopcroft and Karp.

A maximum packing can be found via a layered unit-capacity flow from black holes to eligible central edges and then to white holes. Split each central vertex to enforce capacity one. Each center permits every combination of its incident black and white holes. A maximal packing is at least one third the size of any maximum packing because each selected triple intersects at most three triples of a disjoint packing.

## A finite isolated component has maximal sizes 1, 2 and 3

Use ordinary grid coordinates, with black parity even. Require the following 29 matched edges.

| Early black | Prescribed white |
| --- | --- |
| (1,-1) | (1,0) |
| (2,0) | (2,-1) |
| (-1,-1) | (0,-1) |
| (0,-2) | (1,-2) |
| (-1,1) | (0,1) |
| (-2,0) | (-1,0) |
| (-3,1) | (-3,0) |
| (-2,-2) | (-1,-2) |
| (3,1) | (2,1) |
| (5,1) | (4,1) |
| (2,2) | (3,2) |
| (3,-1) | (3,0) |
| (0,2) | (1,2) |
| (-1,3) | (0,3) |
| (2,4) | (2,3) |
| (3,3) | (3,4) |
| (3,5) | (2,5) |
| (1,5) | (1,4) |
| (2,6) | (1,6) |
| (0,4) | (0,5) |
| (-1,5) | (-1,4) |
| (-3,3) | (-2,3) |
| (-2,2) | (-3,2) |
| (-4,2) | (-4,3) |
| (-4,0) | (-4,-1) |
| (-3,-1) | (-3,-2) |
| (-4,-2) | (-4,-3) |
| (-3,-3) | (-2,-3) |
| (-1,-3) | (0,-3) |

The black holes are B=(0,0), B′=(1,1) and B″=(1,3). Their four white neighbors are all prescribed targets. The white holes are W=(−1,2), W′=(−2,1) and W″=(−2,−1). Their four black neighbors are all prescribed owners. Hence all six sites are unmatched whenever the prescribed edges occur in the maximal greedy matching.

A central edge used by any path from one of these black holes or to one of these white holes is prescribed, since it is incident to one of their neighbors. For each candidate central edge, inspect its black neighbors on the white side and its white neighbors on the black side. Whenever it can connect to one of the six holes, the potential partners on the opposite side are either among the six named holes or have their own prescribed match. The resulting list of centers and endpoint sets is as follows. A pair from the left and right sets specifies one allowed path.

| Center black | Center white | Black endpoints | White endpoints |
| --- | --- | --- | --- |
| (−2,0) | (−1,0) | B | W′, W″ |
| (−1,1) | (0,1) | B, B′ | W, W′ |
| (−1,−1) | (0,−1) | B | W″ |
| (0,2) | (1,2) | B′, B″ | W |
| (−1,3) | (0,3) | B″ | W |

These are ten paths. Any external path sharing one of their center edges would share one of the named endpoints too, by the same neighbor inspection. Any external path sharing a named endpoint would already be in the table. The ten paths are therefore an isolated component of the path conflict graph.

The path (B,(−1,1),W) meets all ten through its black hole, center, or white hole. That path by itself gives a maximal packing of size one. The three paths

```text
(B,  (-1,-1), W″)
(B′, (-1, 1), W′)
(B″, ( 0, 2), W)
```

are disjoint and give a maximal packing of size three because they use all three black holes. A packing of size two is given by (B,(−2,0),W″) and (B′,(−1,1),W). Every listed path shares a resource with this pair. The checker enumerates all packings and returns 1 maximal packing of size one, 11 of size two and 4 of size three.

## The pattern appears at positive density

The 29 prescribed whites are distinct, and so are their designated black owners. Require those owners all to arrive before every other black neighbor of the 29 whites, and to put their designated white first. The exact neighbor enumeration gives 18 other black competitors. This event has probability

```text
q = 4^(-29) / binom(47,29) > 0.
```

On the event each early site claims its designated white. All potential earlier contenders are other early sites, and those sites choose distinct whites. Marks outside these 47 black sites cannot affect the certificate. The event is sufficient for the match geometry. A repair policy can detect the pattern directly from the initial matching by testing whether the 29 edges are present.

Translate the pattern on an even grid of spacing 16 and retain placements fully inside the diamond. Its relevant coordinates are contained in [−5,5] by [−4,7], so these events use disjoint input marks, and the certified path components are disjoint. The number of placements is N/128+O(n), where N=n(n+1): the diamond has area 2N+O(n) in grid units and one placement per 256 units of area, up to a strip of fixed width. Independence and the law of large numbers imply that the number of successful certificate events divided by N tends in probability to q/128. The resulting matching may contain other copies as well.

Choose one common maximal packing on the complement of the detected components. In each detected component independently choose a packing of size one, two, or three. The union is a maximal packing of the initial length-three paths. On a board with X detected components, all integers between the outside count plus X and the outside count plus 3X are attainable. As long as a chosen path remains, it is globally shortest. After this phase any globally shortest rule extends either policy to a perfect matching, since the diamond is tileable. Every fixed c<q/64 therefore gives the claim for the width of the interval. Equivalently, the counts of unmatched black cells at the phase boundary differ by that much.

Replay with `node ResearchNotes/check-propp-aztec-length-three-ties.cjs`. [Exact witness and packing checker](./check-propp-aztec-length-three-ties.cjs)

The geometry and all 1,023 nonempty subsets of the ten paths were checked. Priority for this Aztec-diamond statement is unverified.

## The minimum and maximum phase counts each have a limiting density

Let L_n and U_n be the smallest and largest number of length-three repairs possible on the initial matching. Then L_n/N and U_n/N each converge in L¹ and probability to deterministic limits λ_min and λ_max. Moreover λ_max−λ_min≥q/64. This addresses the leading-order phase counts for the two extreme policies.

First, for any two finite families of paths of length three, suppose every path in their symmetric difference meets a set S of physical vertices. Both the maximum packing number and the minimum size of a maximal packing change by at most 4|S|. For the maximum, discard from an optimum packing the paths absent from the other family. There are at most |S| of them since they are disjoint. For the minimum, start with a smallest maximal packing, discard the paths absent from the other family, and extend what remains to a maximal packing in that family. Any added path either is new and meets S or belonged to the old family and must meet one of the discarded paths, by maximality in the old family. If k paths were discarded, the set consisting of S and their at most 4k vertices meets every added path. They are pairwise disjoint, so there are at most |S|+4k additions. The net increase is at most |S|+3k≤4|S|. Apply the argument in both directions. This comparison uses actual path vertices, so it applies even when a vertex switches between the matched and unmatched classes.

Couple the diamond matching with the infinite-lattice greedy matching by common marks. For each cell, compare its matched status and mate, and use the stabilization bound of the published bulk proof. At boundary distance k the probability of disagreement is at most a constant times a factorially decaying function of k. For a white cell inspect its four black neighbors. There are O(n) cells per distance layer. Thus the expected number of disagreements is O(n). If all four vertices of a path have the same status and mates in both runs, its augmenting-path membership is unchanged. In the diamond compare the initial phase family with the infinite-lattice path family restricted to paths entirely in the diamond. Their symmetric difference meets the set of disagreements. Hence either extreme count changes by O(n) in L¹ under this replacement. The phase packing theorem above is only needed for the actual finite matching. The infinite-lattice family here is used as a stationary comparison.

Fix an even integer block side length ℓ. Tile the ordinary grid with disjoint ℓ-by-ℓ blocks, keeping only blocks completely within the diamond. In the infinite-lattice comparison, drop paths crossing block boundaries or touching the leftover region of the diamond. Every dropped path meets a strip of width three along these boundaries or a leftover site. The total number of such sites is O(N/ℓ+nℓ) for fixed ℓ and large n. The comparison bound shows that either extreme count differs from the sum of the corresponding block counts by at most O(N/ℓ+nℓ). On the retained family the extremes add, since maximality and disjointness are both tested block by block.

The block counts come from one stationary law under the translated block lattice because ℓ is even. For fixed ℓ their average converges in L¹ to the mean of one block. One way to see this is to truncate the match indicators used by each count to a fixed distance r. The block statistics then depend on marks in a fixed enlargement of their own blocks and have bounded dependence degree. The variance of their average tends to zero. For fixed ℓ the expected per-block truncation error tends to zero as r grows, by a union bound and the factorial stabilization estimate. Thus no assumption about connected components of the phase conflict graph is required. The number of black cells per block is ℓ²/2. The ratio of the total black cells in the retained blocks to N tends to one for fixed ℓ.

For either extreme, denote the expected block count per black cell by a_ℓ. The above estimates yield limsup in n of E|count/N−a_ℓ|≤C/ℓ with C independent of ℓ. Applying this estimate for two block sizes and using the triangle inequality shows that the a_ℓ are Cauchy. Sending ℓ to infinity proves L¹ convergence to the corresponding deterministic limit. The high-probability interval proved above and convergence in probability imply the claimed difference of the limits.

[Later phases under uniform ties](./ProppAztecUniformShortestPhases.md)
