# The seven-cube has divisorial gonality at least 56

A computer-assisted proof gives **56 ≤ gon(Q₇) ≤ 64**. This strengthens the [lower bound of 55](HypercubeGonalityQ7LowerBound55.md); the exact value remains open here. The upper bound uses the same parity-class divisor. Discovery priority is unverified.

## Classifying legal cuts at degree 55

As in the [signed-eigenvector argument](HypercubeGonalityQ7LowerBound53.md), an effective positive-rank divisor of degree at most 55 yields a legal cut of size at most 55 with an egg on each side. The exact cube isoperimetric boundary at size m is 7m minus twice the sum of popcounts of 0,…,m−1. Among m=18,…,64 the minimum is 56; at m=21,22,23 the respective exact boundaries are 63,64,65.

The smaller side W of a hypothetical egg-separating legal cut has at most 17 vertices. Its egg component C compresses to a downset with all seven singletons, as in the degree-54 proof. At r=|C|−8=6,7,8,9, at most 1,2,2,3 triples fit; four triples would require at least six pairs, so r≥10. This forces |∂C|≥42+3r−2·(number of triples)>55. Thus |C|≤13. The prior unique-neighbor argument covers |C|≤12. If |C|=13 and smaller support parity a≠1, the published lower bounds on unique neighbors leave only a=2 or 6. The a vertices and their 12−a forced opposite-parity unique neighbors already occupy 12 vertices with exactly 12−a edges among them. An extra vertex contributes at most seven edges, fewer than the minimum of 18 required in a set of 13 with boundary ≤55. Therefore a=1, and W=N[0]∪T after translation.

Write r=|T|, a=# weight-two additions and q=r−a. The boundary is 42+7r−2(2a+e(T)). For r=6,…,9 the score 2a+e(T) must be at least 15,18,22,25; e(T)≤7,9,12,13 gives q≤2,2,3,3. With b other even additions, e(T)≤(q−b)(3+b)≤3q, so the score is at most 2r+q, too small. For r=5, e(T)≤5 and required score 11 force a≥3. If a=3, two odd additions cannot meet five of the three pairs in total: a triple meeting all three and a second triple share at most one pair. With one extra even addition there are instead at most four edges. Thus a=4 and the other addition is a triple containing three added pairs (boundary 55). The r≤4 shapes can be generated exhaustively.

Below, for boundary 52 through 55 we omit the one pair plus isolated addition: fire just the neighborhood-plus-pair and use a budget of 10 extras over the one-pair base. Every other cut at these boundaries gives an outside boundary divisor that reduces to zero at an empty sink for every multiset of the available extras. Group by all 7! coordinate permutations; isolated two adjacent high-weight vertices are included. Exact counts by boundary 52/53/54/55: 1/3/17/38 cut orbits, 357,760/24,768/2,176/38 rank-zero checks. Totals are 384,742. Anchored cuts by r=2,3,4,5 are 294, 21,315, 7,910, 630. All tested at the maximal budget, so smaller budgets follow by monotonicity. q-reduction first checks all-ones, falling back to other initially empty sinks. This independently repeats the preceding run’s checks of the newly admitted types with symmetry rather than relying on those checks.

## Rank-zero checks

A legal firing forces the boundary divisor on its side plus an effective remainder. Its inside and outside boundary divisors are equivalent. At boundaries below 52, the classified cases are the closed neighborhood and its isolated high vertex, handled by the [13-extra proof](HypercubeGonalityQ7Degree55ClosedNeighborhood.md); the one-pair addition, handled by the [10-extra proof](HypercubeGonalityQ7Degree55OnePair.md); and the [four other small-boundary types](HypercubeGonalityQ7Degree55SmallCuts.md). The omitted boundary-52 case reduces to the one-pair case by counting the seven chips on the isolated vertex as extras. Every legal egg-separating firing therefore forces a rank-zero divisor, proving the lower bound.

The compact cases used exact reductions, not sampling. Run from the repository root:

```sh
node ResearchNotes/check-q7-degree55-closed-neighborhood.cjs
node ResearchNotes/check-q7-degree55-compact-cuts.cjs
node ResearchNotes/check-q7-degree55-small-cuts.cjs
```
