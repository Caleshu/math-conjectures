# Levine's random greedy Aztec matching covers more than 90% in the limit

For the black-first random greedy matching of an order-`n` Aztec diamond, the matched fraction converges in probability to a constant p. In [Levine's 2024 MIT conference problem](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4), a simulation suggested about 90% coverage. The bounds in this note are rigorous and do not rely on sampling:

    p ≥ 3868594769 / 4294967296 = 0.9007274101022631… > 0.9.

The exact value of p remains open. The [bulk limit and nonfreezing proof](./ProppAztecRandomMaximalMatching.md) already establishes convergence and equal positive densities for all four edge directions. The proof below settles the 90% threshold, not the exact density or the separately posed perfect-matching question.

## A smaller process contained in the full one

Use the same marks as in the original process: each black site has an independent uniform priority and an independent uniform preference permutation of its four neighbors. In the [rotated coordinates of the patch bounds](./ProppAztecRigorousCoverageBounds.md), let the black core be {−1,0,1,2}² and consider the eventual occupation of the target white (0,0). Retain the core and consider these eight exterior black sites, indexed from zero in this order:

    (−2,0), (−2,1), (0,−2), (1,−2), (3,0), (3,1), (0,3), (1,3).

Each exterior site has two neighbors among the core whites and two outside. Give its two outside choices private copies, still in their original preference positions. A comparison may also omit exterior sites. Coupled to the real process, the occupied core whites of the comparison are contained in those of the real process after every common action. Indeed, if a core white chosen in the comparison is still free in the real process, no higher-ranked choice can be available only in the real one: a real free core choice is also free in the comparison by induction, and private copies are always available when their exterior site acts. Omitted blacks can only add sites to the real occupied set. Start with the finite 24-black process, then apply the monotone deletion comparison and the bulk limit to pass to the lattice.

Call an exterior site active if its first choice is one of its two shared whites. Each site is active with probability 1/2 independently. An inactive site would take a private choice and can be omitted without affecting core whites. A retained active site picks either shared white with probability 1/2 when both remain free. When only one remains, it picks that white with probability 2/3: the event that this specified white ranks higher than both private choices has unconditional probability 1/3 and implies activity, of probability 1/2. If it picks a private choice, it has no effect on the core. These laws apply independently at the retained sites once the activity mask is fixed, provided the retention rule depends only on that mask. Priorities remain uniform and independent.

## Exact survival bounds and mask selection

For a fixed retained set, calculate an upper bound on survival of the target white, using the [component recurrence](./ProppAztecCoverageComponentBounds.md). The target counts as an available choice in every surviving state; choosing it contributes zero. The non-target whites shared by remaining blacks determine connected components. Given survival, different components can freely interleave because they share no usable non-target white. Survival factors multiply and components with no target neighbor contribute one. Exterior transitions use weights 6,6 when two shared choices remain and 8,4 when one remains (including the skip); ordinary transitions use weight 12/j for each of j eligible choices. Divide the summed terms by 12 times the number of remaining blacks.

The evaluator stores a survival upper bound on scale Q=2^24, rounding upward after component products and averages. It normalizes by the symmetries of the square, removes whites irrelevant to the remaining blacks, and identifies whites with identical remaining incidence. These operations preserve the exact probability. The scaled operands are at most Q, so products are at most 2^48. The average uses a numerator at most 12·19·Q and a denominator at most 12·19. In the JavaScript checker all integer additions and products are exact; division by Q is exact, and for the small average denominator the floating division error is far below the gap from any nonintegral quotient to an integer before applying the ceiling.

Here are the upper numerators (masks in decimal). To obtain any representative from a contained mask, take the minimum mask under swapping axes and reflecting either black axis about 1/2.

| Mask | Survival upper numerator |
| ---: | ---: |
| 0 | 1803003 |
| 1 | 1747371 |
| 3 | 1690278 |
| 5 | 1691821 |
| 6 | 1692229 |
| 10 | 1692494 |
| 17 | 1692946 |
| 18 | 1692968 |
| 22 | 1638354 |

For each of the 256 equally likely activity masks retain the contained certified pattern with the smallest upper numerator. All retained processes use at most 19 black sites. The patterns above are chosen in 1, 8, 58, 26, 16, 4, 4, 4 and 135 cases respectively. The sum of the numerators is 426372527, so survival is bounded above by 426372527/(256Q). The integer inequality 4263725270 < 4294967296 proves the claimed threshold. Even the four masks 0, 1, 6 and 22 alone suffice: their selection counts are 1, 48, 72 and 135, giving an upper numerator 428695089 and the same strict 90% conclusion.

## Replaying the certificate

Run `node ResearchNotes/check-propp-aztec-coverage-ninety.cjs --sum` to enumerate the mask selection and verify both integer comparisons against the listed bounds. To reproduce the expensive underlying orbit bounds, pass a decimal mask instead, for example `node ResearchNotes/check-propp-aztec-coverage-ninety.cjs 22`. The three-site exterior pattern at mask 22 used 86,958,674 memoized states. It can take several minutes and use roughly 2 GB of memory. For the four-mask proof, replay masks 0, 1, 6 and 22. For the stronger bound, replay all nine listed masks. [Checker](./check-propp-aztec-coverage-ninety.cjs)

The [priority-selected blocking patch](./ProppAztecGreedyPriorityUpperBound.md) bounds p above by 94.341222%.
