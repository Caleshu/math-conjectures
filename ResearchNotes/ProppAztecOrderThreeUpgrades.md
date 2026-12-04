# Exact order-three obstruction for shortest Aztec augmentations

For Levine’s random greedy maximal matching of the order-3 Aztec diamond, the smallest total variation distance from the uniform perfect-tiling law achievable by a globally shortest augmenting-path policy is

    80777108330407 / 953527409049600 = 0.084713986786...

The distance is optimized over randomized policies, including policies that retain all previous history. With no restriction on path length, exact uniformity is attainable at order 3. This extends the [exact order-2 dichotomy](./ProppAztecMatchingUpgrades.md) for the augmentation question posed by Lionel Levine at the 2024 MIT conference. The large-order behavior of globally shortest policies remains open. [Conference problem, pp. 3–4](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Initial greedy matching theorem](https://github.com/Caleshu/math-conjectures/blob/bc99b426a2186bf75cc272b633517968a6890e66/ResearchNotes/ProppAztecRandomMaximalMatching.md)

## Enumerate the exact initial law

Use integer coordinates (x,y) with |2x+1|+|2y+1|≤2n and color by x+y modulo two. The two sides each have 12 vertices at n=3. There are 8,214 maximal matchings, including 64 perfect ones. Their counts by sizes 8, 9, 10, 11 and 12 are 190, 2,280, 4,144, 1,536 and 64.

To compute a fixed terminal matching m’s weight, let S denote the set of already processed black vertices. On histories consistent with m, the occupied white set is exactly the set of m partners of black vertices in S. To append a black vertex b, count its available neighbors d. If m matches b, its prescribed partner is necessarily available and the step has integer multiplicity 12/d. If m leaves b unmatched, permit the step exactly when d=0 and then use multiplicity 12. Multiply along the history, add to S∪{b}, and aggregate at the full set. The common denominator is D=12!·12^12=4,270,826,380,475,341,209,600. The 8,214 positive integer weights sum to D. The replay stores each value in base 2³² with a low word and an exact integer high word. Every subtotal is at most D; the high word is therefore below 2⁵³, and multiplying a low word by a step factor of at most 12 is also exact. Exact carry arithmetic is checked at runtime, and a separate BigInt recurrence recomputes 180 selected weights, including every initially perfect tiling.

## Compute which perfect tilings each start can reach

A legal augmentation matches two previously unmatched vertices and never unmatches a previously covered vertex. Maximality is therefore preserved along every route. Each step goes from one enumerated maximal state to the next higher cardinality.

One calculation enumerates simple alternating paths from each unmatched black vertex. For the shortest rule, keep the paths of minimum length across all unmatched starts at that state. For unrestricted paths keep them all. Each augmented state is one step closer to a perfect matching, so the reachable destination sets can be memoized from higher cardinalities.

A second calculation compares every pair of enumerated maximal states in adjacent cardinality layers, for 16,345,008 comparisons. Accept a transition exactly when their symmetric difference is one path of alternating edges, starting at a black vertex unmatched in the smaller state and ending at a white vertex unmatched there. The length is the size of that symmetric difference. The second calculation independently agrees on both destination sets at all 8,214 starts.

## Exact transport and a certificate for the positive gap

Aggregate the supply of any initial states with identical reachable destination sets. Each of the 64 perfect tilings has uniform demand D/64 in integer units. Connect starts to reachable targets and compute the maximum feasible flow. For any set T of targets, all starts whose destination lists are contained in T must contribute their supply to T. This gives a lower bound on total variation equal to their total supply divided by D minus |T|/64. By max-flow min-cut, the largest such deficit is also achievable. Transport the maximum mass to its destination within the uniform demand, then assign any remaining initial mass along an available route. A policy can sample the destination conditional on its start and then follow a stored route from that start to the destination.

For shortest paths, the residual cut consists of 28 perfect tilings. The 3,786 constrained initial matchings send them mass at least 2,230,285,271,019,254,802,432/D, against uniform mass 28/64. The gap numerator is 361,798,729,561,293,023,232. The maximal flow independently transports exactly D minus this numerator, certifying attainability. For unrestricted path lengths the flow transports all D units, certifying a uniform completion. Both computations also reproduce the minimum distances 301/5184 and zero at order 2. [Max-flow min-cut theorem](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/resources/18200-lecture-15-version-2_mp4/) · [Standalone exact checker](./check-propp-aztec-order-three-upgrades.cjs)

These are finite exact results. The apparent increase in minimum bias between orders 2 and 3 gives no monotonicity or asymptotic conclusion. Priority has not been established.
