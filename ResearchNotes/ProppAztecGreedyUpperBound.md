# Upper certificates from an enlarged blocking patch

Let p be the limiting matched fraction in the black-first greedy process. By the existing monotone patch comparison, the probability that the focal black is blocked at its arrival in any finite subgraph retaining that black gives a lower bound on 1−p. Retaining extra black sites can only occupy more whites at a common stage under the same ranks and preferences. The finite graph considered here retains all four white neighbors of every black site. [Published patch proof](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRigorousCoverageBounds.md) · [Published lower bound](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecCoverageAboveNinety.md)

A starting control is the previously published black cross, with center (0,0), all eight remaining sites of {−1,0,1}², and (±2,0),(0,±2). In rotated coordinates black (x,y) touches whites (x−1,y−1), (x−1,y), (x,y−1), (x,y). Additional flanks can be chosen in this order: (−2,−1), (−2,1), (2,−1), (2,1), (−1,−2), (1,−2), (−1,2), (1,2).

The state records the remaining black sites excluding the focal black, the occupied whites, and the focal black still pending. If all four target whites are occupied, the event has already succeeded. Otherwise the focal black's arrival contributes zero to the numerator, and the next action is uniform among that black and the retained relevant black sites. Components are determined by sharing currently free whites. Keep every component which touches an unoccupied target white. Later actions can only take whites away, so discarded components can never affect the event. The relative order of the retained sites and the focal black is uniform after the deletion. A Hall deficiency for the remaining unoccupied target whites implies the event is impossible.

For a non-focal next black, available white choices are uniform. A choice with no remaining incident black other than the actor and which is different from the target has no future effect, so these choices can be counted together. Non-target whites with the same remaining incidence are interchangeable. Global patch symmetries fix the focal black and permute target whites, also preserving the blocking event.

Store probabilities as lower numerators on a fixed power-of-two scale Q. The averaging sum uses integer weights 12/j for each of j possible choices, with weight 12 for a skip, and divisor 12 times the number of remaining relevant blacks including the focal black. Rounding down at each state preserves the lower bound. Along a branch at most n non-focal sites can be processed, so the finite patch's true blocking probability is at most n/Q above the computed lower endpoint. For Q=2²⁸ and these patch sizes all weighted sums are exact integers in JavaScript. The divisor is small enough that floating division before the floor preserves the exact floor. The old 13-site control returns lower numerator 11990997 at this scale, and its directed interval contains the published rational probability 25834469569597429711/578341072356035788800.

## Verified 15-site bound

Adjoin (−2,−1) and (−2,1) to the 13-site cross. The reflection about y=0 preserves the patch. The evaluator visited 1,583,779 states and returned lower blocking numerator 13318179 on scale 268435456. Thus the limiting coverage satisfies p ≤ 255117277/268435456 = 0.950385916978… . This lowers the published upper endpoint by just under half a percentage point. The finite patch blocking probability lies between 0.0496140830218… and 0.0496141351759… . [Checker](./check-propp-aztec-greedy-upper.cjs)

## Verified 17-site bound

Adjoin the four sites (−2,−1), (−2,1), (2,−1), (2,1) to the 13-site cross. The two coordinate reflections preserve the patch. The evaluator visited 7,607,828 states and returned the lower numerator 14773971 on scale 268435456. Hence

`p ≤ 253661485 / 268435456 = 0.9449626691639423… .`

The finite patch's blocking probability lies between 14773971/268435456 and 14773987/268435456. Only the lower blocking endpoint transfers to a bound on p. Together with the published strict lower bound above 90%, this gives the interval 90.072741% ≤ p ≤ 94.496267%, rounded outward to the stated precision. Replay with `node ResearchNotes/check-propp-aztec-greedy-upper.cjs 0,1,2,3 24`. The `control` argument replays the original 13-site bound. [Checker](./check-propp-aztec-greedy-upper.cjs)

The [priority-selected patch](./ProppAztecGreedyPriorityUpperBound.md) lowers the upper endpoint further.
