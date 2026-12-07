# Uniform shortest repairs stay mixed through a logarithmic cutoff

Start with Lionel Levine's black-cell-first greedy matching on the order-n Aztec diamond. At each repair choose uniformly among the currently shortest augmenting paths. Let N=n(n+1). The state after cutoff L is the state once all augmenting paths of lengths at most the odd integer L are exhausted, including empty phases. The initial greedy matching is the state at L=1.

For each fixed L the matching indicators converge locally to a stationary lattice law, and the bulk proportions converge in L¹. The fraction of black cells still unmatched is a constant δ_L. It satisfies 0<δ_L≤2/(L+3), and δ_L<δ_(L−2) whenever L≥3. Every direction has limiting count (1−δ_L)/4 per black cell in each fixed positive-area interior window.

The orientation conclusion holds through a growing cutoff. For sufficiently large n, if L_n is the largest odd integer at most (log n−6 log log n)/log 4, then after exhausting paths up to L_n the diamond has O(N/log n) unmatched black cells. In each fixed interior window the four direction counts per black cell all converge in probability and L¹ to 1/4. This proves mixing of directions for a nearly perfect intermediate matching under uniform shortest tie-breaking. The limiting law of the final perfect matching remains open.

[Levine's 2024 MIT question](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Hopcroft and Karp](https://web.eecs.umich.edu/~pettie/matching/Hopcroft-Karp-bipartite-matching.pdf#page=4) · [Nguyen and Onak's local matching approximation](https://onak.pl/download/publications/Nguyen_Onak-constant_time_approximation.pdf#page=6) · [Published initial-matching stabilization](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRandomMaximalMatching.md)

## Independent priorities realize the uniform shortest policy

For each odd length ℓ≥3 give independent continuous uniform priorities to all oriented simple lattice paths of length ℓ starting at black. Independently sample the initial greedy marks. Use the same marks on the finite board, on the lattice, or on a truncation. In phase ℓ the candidates are the paths that are augmenting for the matching at the beginning of that phase. Process them in increasing priority and accept a path exactly when it shares no vertex with a previously accepted path. Flip the accepted paths.

The shortest-phase lemma identifies the available length-ℓ paths throughout the phase with its initial candidates disjoint from all accepted paths. One can see this in the directed alternating graph with a source at the black holes and a sink at the white holes. Give vertices their original source distances before the phase. Every arc between reached vertices increases that distance by at most one. Arcs reversed on a shortest augmenting path decrease it by one. The source and sink arcs at its endpoints disappear. Any remaining path of the original shortest length must increase layer by one at every step. It cannot use a reversed arc, and it cannot use the internal vertices of an accepted path because the uniquely available matched arc entering its black vertex or leaving its white vertex has been reversed. It cannot use the accepted endpoints either. Conversely disjoint original candidates remain augmenting. This is the standard layered form of Hopcroft and Karp's phase lemma.

Initially the priority order of the candidates is uniform. After taking the first path, delete it and all its conflicts. Conditional on the chosen path, the relative order among the surviving candidates remains uniform. Iterating gives exactly uniform selection among the currently shortest paths. Successive length phases use independent priorities. The conflict-graph version of this construction is related to the local matching approximation of Nguyen and Onak.

## Fixed-cutoff stabilization

For a site z, there are at most K_ℓ=(ℓ+1)4^ℓ potential length-ℓ paths touching z. A potential path intersects at most D_ℓ=(ℓ+1)²4^ℓ potential paths, by summing this bound over its vertices. These counts may include the same path or repeated entries, which only enlarge the bound. The acceptance of any candidate is determined recursively by its smaller-priority neighbors among candidates. In the graph of all potential paths, the chance that a decreasing chain of r steps starts from any path touching z is at most K_ℓ D_ℓ^r/(r+1)!. Every such chain has distinct paths and one required order of their independent priorities. Considering all potential paths lets the bound hold without conditioning on the matching.

If the event fails to occur, the ancestor paths relevant to z lie within distance (r+1)ℓ of z. Their candidate status is determined by the previous-phase mates of the vertices along those paths. At the initial greedy stage one can determine a mate within distance at most 2r+2 except on a decreasing-chain event of bound at most 4·8^r/(r+1)!, using the published common-mark construction and checking at most four neighbors for a white cell.

These bounds recursively define the matching on the full lattice at each fixed cutoff. Every ancestor set at a stage is finite almost surely, and validity requires mates at finitely many previous-stage sites. Decisions agree where the recursions overlap because the decreasing priority order determines each decision. Within a stage the accepted paths are disjoint, so flipping them simultaneously defines a matching. The field is invariant under all color-preserving translations and under rotations about a black site.

For a quantitative version, let R=(r+2)(L+2)². To compare two domains that agree on the lattice ball of distance R around z, check decreasing-chain events for all z-rooted or nested site inquiries in that ball, using the infinite path-priority fields. It suffices to forbid them at every site in the ball at each stage. On that event the first inquiry grows by at most (r+1)ℓ at the length-ℓ stage and at most 2r+2 at the initial stage. Their sum is less than R, so the domains and their marks agree throughout the resulting inquiry. The probability of a discrepancy is therefore at most a constant times

```text
(R+1)² [4·8^r/(r+1)! + Σ_(ℓ odd, 3≤ℓ≤L) K_ℓ D_ℓ^r/(r+1)!].
```

For fixed L this gives a tail of the form A_L exp(−a_L R log R) after adjusting constants. In particular, finite-board outcomes agree with their lattice versions with high probability at any site whose distance to the boundary tends to infinity. The same comparison with an induced ball gives a truncated outcome determined by marks inside that ball.

Apply this to each direction indicator, or the indicator of being unmatched. Truncated indicators for sites in disjoint balls are independent. For fixed R, the variance of their regional average is O(R²/N) in a window with a positive-area scaling limit. The expected discrepancy tends to zero as R grows. The same reasoning works for the whole diamond by discarding a thickness-R boundary strip first. These bounded averages converge in L¹. Rotation about a black lattice site makes all four direction probabilities equal.

## A nearly perfect cutoff growing with n

For the stated L_n, the largest depth parameter D=(L_n+1)²4^(L_n) is O(n/(log n)^4). Take r=ceil(4eD+20 log n) and R=(r+2)(L_n+2)². Then R=O(n/(log n)^2)=o(n). The factorial bounds are at most 4^(−r) times their prefactors, because r!≥(r/e)^r. The union bound above tends to zero even with all stages and all sites in the radius-R inquiry ball: each prefactor is polynomial in n and r≥20 log n. The variance bound O(R²/N) still tends to zero. Thus bulk orientation averages are close to their lattice expectations at this growing cutoff as well.

For completeness, a deterministic argument bounds the number U of black holes after cutoff L for every shortest-path tie policy. The symmetric difference with any fixed perfect matching has U disjoint augmenting paths for the current matching. No such path can have length at most L. Each therefore uses at least (L+3)/2 black vertices, giving U/N≤2/(L+3). This also bounds the fixed-L lattice marginal δ_L after taking the finite-board limit. It follows that the lattice orientation probabilities at L_n tend to 1/4, and the finite-board deficit is O(N/log n).

## Every fixed odd phase performs a positive density of repairs

Let ℓ≥3 be odd. In the square lattice begin with the horizontal matching that sends each black cell to the white cell on its right. On row zero, leave black (0,0) and white (ℓ,0) unmatched by moving the partners of black cells 2,4,…,ℓ−1 one step to their left and deleting the original edge at (0,0). This is a matching of the infinite lattice with the two named holes. The straight row segment between them is alternating, of length ℓ.

In the initial greedy matching force every edge of this auxiliary matching meeting the rectangle [−ℓ,2ℓ] by [−ℓ,ℓ]. Require the distinct designated black owners to arrive before all other black neighbors of the designated white targets, and require each owner to rank its target first. All targets are distinct. Every prescribed edge is then present. The named black hole has all its neighbors claimed before its turn, and every neighbor of the named white hole is committed to a different target. The rectangle therefore has exactly the two named holes. The event uses finitely many independent marks, has positive probability q_ℓ, and is unchanged by any exterior marks. The exact geometry check covers ℓ=3,5,…,99.

Any path of length at most ℓ touching the straight segment must have both endpoints in the rectangle, since its endpoints lie within distance ℓ of the segment. The sets of holes only shrink. No repair of length less than ℓ can therefore affect the segment or match either of its endpoints, which are at mutual distance ℓ. At length ℓ the segment is the unique possible path touching it because a shortest grid path between its endpoints has to be straight. While it is present, exhausting this phase requires flipping it. This holds for every choice of shortest paths.

The certificate marks are contained in [−ℓ−2,2ℓ+2] by [−ℓ−2,ℓ+2]. Place translated copies on a grid of even spacing 4(ℓ+2). Their marks are disjoint and a positive fraction of the interior placements succeed with probability tending to one. For every shortest policy this forces a positive fraction c_ℓ of black holes to be repaired at phase ℓ. For the uniform policy it proves strict decrease of δ_L at every odd step. Applying the next phase's witness gives δ_L>0.

## The uniform first phase lies strictly between the two extremes

In the isolated ten-path component from the [first-phase tie certificate](./ProppAztecLengthThreeTies.md), exact enumeration of the 10! independent priority orders gives probabilities 1/10, 14/25 and 17/50 for making 1, 2 and 3 repairs respectively. The mean is 56/25. This is a local law conditional on occurrence of the certificate because the path priorities are independent of the initial greedy marks.

The earlier certificate event has probability q=4^(−29)/binom(47,29), and its spacing-16 placements have density 1/128 per black cell. On each successful independent copy the uniform packing exceeds the local minimum by k−1 and falls short of the local maximum by 3−k. Either extremum on the complement bounds the corresponding uniform count there. The law of large numbers for these independent copies and the existing extremal-density results therefore give gaps of at least 31q/3200 above the minimum and 19q/3200 below the maximum.

Replay with `node ResearchNotes/check-propp-aztec-uniform-shortest-phases.cjs`. [Checker for the corridor and the 10! priority orders](./check-propp-aztec-uniform-shortest-phases.cjs)

The local approximation framework has prior literature. Priority for these specific Aztec-diamond conclusions is unverified.

[Deterministic bound on the last shortest repairs](./ProppAztecShortestLateRepair.md)

[Improved bound: at least one third of the existing dominoes must be replaced asymptotically](./ProppAztecCompletionOneThird.md).

[Monotone alternating distances across all shortest repair phases](./ProppAztecAlternatingDistanceMonotonicity.md)
