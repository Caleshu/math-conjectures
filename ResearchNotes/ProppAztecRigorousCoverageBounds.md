# Exact finite-patch bounds for Levine's greedy Aztec matching density

Let p be the limiting covered proportion in the black-first random-order greedy matching of a large Aztec diamond. The same process and existence of p were proved in the earlier bulk note. Two exact finite-patch computations give

19224149747291921431 / 22243887398309068800 ≤ p ≤ 552506602786438359089 / 578341072356035788800.

These were the original bounds. The current rigorous interval is **90.072741% ≤ p ≤ 94.341222%**, with outward rounding, by the [threshold certificate](./ProppAztecCoverageAboveNinety.md) and the [priority-selected blocking patch](./ProppAztecGreedyPriorityUpperBound.md). The exact density remains open. [Bulk theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRandomMaximalMatching.md) · [Levine's question, page 4](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4)

## Compare occupied white sets when retaining fewer black sites

Use the same continuous priority and the same uniform neighbor preference permutation for each common black site. Each black site retains all four of its white neighbors even when some other blacks have been omitted. At corresponding stages the occupied white set in the smaller process is contained in the full process's occupied white set. To prove this, use induction. An extra black action can only add a site in the full process. At a common action the smaller process's chosen site is either already occupied in the full process or is also the full process's first available site, because the set of available sites in the full process is a subset of the smaller process's. This proves the invariant.

Consequently the probability that a prescribed white site is eventually occupied in a black patch is a lower bound on its full-lattice occupation probability p. Conversely, if a retained black site has all four neighbors occupied before its turn in a black patch, it is certainly blocked in the full lattice too. The probability of this finite event is a lower bound on 1−p. This uses equality of the black and white coverage probabilities from the bulk theorem. The comparison on the infinite lattice follows by coupling the finite restriction to a large finite lattice containing it and then taking the local limit using decreasing paths. Taking increasing patches also gives lower and upper bounds which approach the same p.

## The two finite patches

Represent the black sites by integer coordinates (x,y) after rotating and rescaling the black sublattice. Index the incident white sites by the four pairs (x−1,y−1), (x−1,y), (x,y−1), (x,y).

- For the lower bound, monitor the eventual occupation of white (0,0). Retain the 12 black sites in {−1,0,1,2}² other than its four corners. The exact probability is 19224149747291921431/22243887398309068800.
- For the upper bound, monitor whether black (0,0) is blocked at its priority. Retain the 3×3 black square {−1,0,1}² plus the four black sites (−2,0),(2,0),(0,−2),(0,2). The exact blocking probability is 25834469569597429711/578341072356035788800. Subtracting from one gives the upper bound.

## Finite recurrence and exact verification

A state consists of the remaining black sites S and the already occupied white sites O. Conditional on this state after a revealed history, the remaining priority order is uniform and the unused preference permutations are independent. The next black site is therefore uniform in S. If it has j available choices, each one occurs with conditional probability 1/j. A black with no available sites is skipped. Because 1, 2, 3 and 4 divide 12, use denominator C_s=s!12^s for a state with s remaining blacks. This works inductively by multiplying the count from the next state by 12/j and summing over next sites and choices, with multiplier 12 for a blocked skip. A terminal success or failure has numerator C_s or zero.

For efficiency, discard occupied white sites that are no longer adjacent to any remaining black. Also discard components of the graph on remaining blacks that share available white sites when those components cannot affect the target. For the white observation keep the components touching the target white. For the black observation keep the origin waiting, and keep all components which can affect any one of its four free target whites. Removed components have disjoint remaining white choices. Deleting their events does not change the relative priority order of retained sites, and future occupation cannot add an available edge. If a reduction leaves t remaining sites instead of s−1, multiply its stored numerator by C_(s−1)/C_t before applying the transition weight. The black observation succeeds as soon as the four target whites are occupied, and fails when the target black is processed sooner or when a free target white has no other black that can occupy it.

The stand-alone integer checker visits 265,429 memoized states for the 12-black lower patch and 402,788 for the 13-black upper patch. It checks both fractions in reduced form. The underlying recurrence and coupling prove the reported interval without approximating a choice probability or sampling an order. These two patches do not determine which side of 90% the limit lies on. Replay with `node ResearchNotes/check-propp-aztec-coverage-bounds.cjs`. [Checker](./check-propp-aztec-coverage-bounds.cjs)

A [larger exact finite-patch certificate](./ProppAztecCoverageComponentBounds.md) raises the lower bound to 89.253%.

The [90% threshold certificate](./ProppAztecCoverageAboveNinety.md) improves this lower bound to 90.072741%.
