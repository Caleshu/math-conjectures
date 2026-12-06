# An improved lower bound for Levine's greedy Aztec matching

Let p denote the limiting matched fraction of the black-first random greedy matching. In the rotated black coordinates of the published patch proof, retain the black square {−1,0,1,2}² with (−1,2) and (2,−1) omitted, and retain all adjacent whites. The probability of eventually occupying white (0,0) is exactly

`8195951315958807723155033 / 9327484814958145201766400 = 0.8786882507506484…`.

Adding black sites keeps the occupied white sets nested under the common priority and preference coupling from the published note, so p is at least this fraction. The 12-site published lower bound was 0.864244… . The published upper bound is still less than 0.95534. [Published patch proof](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRigorousCoverageBounds.md) · [Levine's question, p. 4](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4)

To replay the rational result, change the skip condition in the lower patch of the published checker to `if ((x === -1 && y === 2) || (x === 2 && y === -1)) continue;`, and use the numerator and denominator above as the expected lower fraction. The original upper-patch code is independent. [Published checker](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/check-propp-aztec-coverage-bounds.cjs)

## Verified 16-site certificate

For the full 4×4 black patch {−1,0,1,2}², two traversals of the component recurrence give a survival upper numerator of 1803003 on scale 16777216. The exact finite-patch occupation probability lies between 14974213/16777216 and 14974245/16777216, or approximately 0.892532646656 to 0.892534554005. Thus **p ≥ 14974213/16777216 > 0.89253**. This improves the published lower bound by over 2.8 percentage points. The checker below reproduces the result with one reflection and 5,072,280 states. Replay with `node ResearchNotes/check-propp-aztec-coverage-components.cjs 16`. [Runnable checker](./check-propp-aztec-coverage-components.cjs)

## An evaluator for larger patches

Evaluate the survival event that the target white stays free. The state records remaining black sites S and occupied non-target white sites O. A black adjacent to the target has one additional available choice throughout a surviving history. Choosing that target contributes zero to survival. Every other choice agrees with greedy matching restricted to non-target choices for that step.

Form the graph of the remaining black sites, joining two when they share an unoccupied non-target white. The survival probability is the product over its components that contain a target neighbor. Components without target neighbors contribute one. To justify multiplication, generate an independent uniform internal permutation of each component and independently interleave these permutations to obtain the uniform global order. On the survival event the components cannot share any white chosen during their future actions, since the target remains free and unused. Independent preference marks give independent internal survival events. There is no dependence on the interleaving, and previously occupied non-target whites stay occupied. An unoccupied white whose remaining neighbor mask matches another white's mask is interchangeable with it throughout the future. The target keeps its own identity.

Inside a component choose the next black uniformly from S. If it has j available whites counting the target when present, average the success-survival values of its j choices with probability 1/j. When j is zero, skip the black. Unoccupied whites private to the next black and different from the target all cause the same successor. Hall deficiency among the remaining black neighbors of the target, measured using their free non-target whites, makes survival impossible. Their final matches would otherwise give an injection from those black sites into these whites, since the target would be available whenever any one of them acts.

One can use a fixed-point integer scale Q = 2^24. Store upper bounds on survival in units of 1/Q, round each component product up after division by Q, and round each weighted state average up. For a component of size r the rounding error is at most (2r−1)/Q. Within a component a successor has at most r−1 sites. When splitting into k nontrivial components of sizes r_i, errors from their product are bounded by the sum of their errors plus at most (k−1)/Q for the product roundings. All probability operands lie in [0,1]. The same induction bounds the full error by 2|S|/Q. The integer product before division is at most 2^48, and the scaled sum before division by 12|S| is at most 12|S|Q because all possible degrees divide 12. A certified value u below Q/10 proves p > 0.9. The rounding also supplies an independent check on rational probabilities of small patches.

The [90% threshold certificate](./ProppAztecCoverageAboveNinety.md) improves this lower bound to 90.072741%.
