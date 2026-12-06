# A priority-selected patch gives an Aztec upper bound below 94.342%

For Levine's black-first random greedy matching, the limiting matched fraction p satisfies

`p ≤ 253245287/268435456 = 0.9434122107923031… .`

Together with the published lower bound, this gives 90.072741% ≤ p ≤ 94.341222% with outward rounding. [Published lower bound](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecCoverageAboveNinety.md) · [Earlier upper bound](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyUpperBound.md)

## Select the sides by their first priority

Retain the 13-site cross about the origin. The eight diagonal offsets with one coordinate of magnitude two and the other of magnitude one split into groups A={(−2,−1),(−2,1),(2,−1),(2,1)} and B={(−1,−2),(1,−2),(−1,2),(1,2)}. Inspect all eight priorities and retain all four black sites in the group containing the first arrival. The comparison uses the original priority and neighbor preference of each retained site.

The occupied-white inclusion for a fixed retained set is a pointwise property of the marks. Therefore choosing the retained set based on those same marks still gives inclusion at each common arrival. If the origin is blocked in the chosen process, it is also blocked in the full process. This puts a lower bound on 1−p. Rotation interchanges A and B, so it suffices to compute conditional on A being selected. [Monotone occupied-white coupling](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRigorousCoverageBounds.md)

Transform the priorities to rate-one exponential times by a common increasing map. Conditional on the group A winning, the first exterior clock has rate eight and its identity is uniform in A, independently of the first time. The remaining three clocks in A have independent rate-one residuals. The core clocks and all preference orders are unaffected by this conditioning. This law can be realized by giving the four exterior sites rate two up to the first exterior action and rate one thereafter. Core sites always have rate one.

## Integer certificate

The state records the remaining black sites, with the focal black pending separately, and the occupied whites. The rate-two phase is equivalent to all four exterior sites still being present. Until that phase ends, retain each exterior clock and its component in the free-white interaction graph, even if it does not touch a target white. Outside this phase, retain just the components touching a free target white. A discarded component cannot later acquire a connection because all moves remove free whites. The pure rate-one control is the published checker.

If all target whites are occupied, return Q=2²⁸. Otherwise the focal clock contributes zero. A Hall deficiency among the free targets also contributes zero. For a non-focal site of rate r with j available choices, each transition receives weight 12r/j. A site with no free neighbor has a single skip of weight 12r. Divide the sum by 12 times the total clock rate including the unit focal clock, and round down. Equivalent whites and the symmetries of the patch preserve the conditional clock law. Integer weights and directed rounding certify a lower blocking probability.

The 17-site calculation returns 15190169 lower blocking units on scale 268435456 after 8,177,921 memoized states. The finite patch's true blocking probability is at most 16/268435456 above that value. It follows that p is at most (268435456−15190169)/268435456. The state numerator never exceeds 12·21·Q. All these integers fit exactly in JavaScript, and division error is less than the distance between a noninteger quotient and its neighboring integer. Replay with `node ResearchNotes/check-propp-aztec-greedy-priority-upper.cjs adaptive17`. [Replay checker](./check-propp-aztec-greedy-priority-upper.cjs)
