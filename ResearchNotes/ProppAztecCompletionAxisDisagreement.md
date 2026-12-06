# An axis-disagreement criterion for improving the one-third Aztec repair bound

The neighboring-pair estimate in the [sharp continuum companion](./ProppAztecCompletionContinuumSharp.md) can be replaced by a simpler condition. Let d_L be the probability that the black cells at (0,0) and (1,1) in physical square-grid coordinates are both matched and have different domino axes, after shortest augmenting paths of length at most the odd cutoff L have been exhausted in the infinite-lattice process. Let L_n be the cutoff from the published theorem. If liminf d_(L_n)≥d>0, every perfect completion of the finite diamond replaces at least

```
(1/3+d²/288−o(1)) n(n+1)
```

existing dominoes with high probability. The positive lower bound on d_(L_n) remains open. There is also a deterministic classification of the zero case: every locally limiting perfect tiling with no opposite-neighbor turns has a single axis throughout the lattice. Each sample consists entirely of horizontal dominoes or entirely of vertical dominoes.

## From a diagonal axis disagreement to a turn

For a black vertex b with unit match step a, inspect its opposite white neighbor b−a. If that white vertex is matched, its partner's step is either a or perpendicular to a. The step −a is impossible because in that case the partner would be b, which is already matched to b+a. In the parallel case the partner is exactly b−2a. Consequently, if b is matched along a but the black vertex b−2a is missing or has a different step, then b−a is a white hole or its partner makes a perpendicular turn.

Take black vertices p=(0,0) and r=(1,1). If p is horizontal and r is vertical, consider the common white neighbor w=(1,0). If p points east, p itself occupies w. If p points west, propagation of its step to (2,0) would occupy w. Similarly r occupies w if it points south, and propagation to (1,−1) would occupy w if it points north. Since w cannot receive two partners, at least one of the two potential backward propagations must fail. The possible failures are p pointing west or r pointing north and failing to propagate. If p is vertical and r horizontal, use w=(0,1). The other possible failures are p pointing south or r pointing east and failing to propagate.

The infinite-lattice cutoff law is invariant under the black-preserving translations and the rotations and reflections fixing a black origin. Write q_L for one specified turn probability, with a specified direction a and a specified perpendicular partner step at the opposite neighbor. The eight choices have equal probabilities under this symmetry. If the white hole probability is h_L, each one of the four backward failure events is bounded by 2q_L+h_L. Thus

```
q_L ≤ d_L ≤ 8q_L+4h_L.
```

The first inequality holds because one choice of the turn is exactly a subset of the diagonal disagreement at (0,0) and (1,1). The board approximation applies to both cylinder events by using the same cutoff truncation at the two black cells. The infinite lattice hole density tends to zero with the phase cutoff.

## Quantitative improvement

Let q be the liminf of q_(L_n). In the earlier counting argument the strip 1/3<|x|<1/3+δ, restricted to the two-band intersections, has limiting area fraction (2/3)δ. Each witness there is one of the eight turn patterns. The two tested black sites are at bounded distance. With high probability the normalized pair count is at least (2/3)δq−o(1). The earlier slack inequality and row calculation then give

```
limiting replacement fraction ≥ 1/3 + δq/3 − δ²/8.
```

Choose δ=4q/3. It is admissible because q≤1/4, and the gain is 2q²/9. Since q≥d/8, the displayed d²/288 bound follows. The argument holds for all completed perfect tilings simultaneously.

## Structure if the local turn probability vanishes

Every subsequential local limit as L grows is almost surely a perfect matching, by h_L→0 and the countability of the grid. If q_L tends to zero along that subsequence, no black vertex has an opposite-neighbor turn in the limit, by symmetry and another countable union. The deterministic diagonal argument then forbids any adjacent diagonal pair with different axes. Both diagonal directions are covered by the same geometric argument. These two directions connect the entire black lattice, so all dominoes in each sample have the same axis. In a horizontal sample every horizontal row is perfectly tiled, and each row can choose either of its two alternating phases. The vertical case is analogous. A rotation-invariant local limit in this case gives probability one half to each axis.

In particular, if the one-third lower bound is attained asymptotically with nonvanishing probability along a subsequence, d_(L_n) must tend to zero along that subsequence. Otherwise the quantitative argument would give a strict positive gap with high probability on a further subsequence. Thus sharpness on actual boards would force every further subsequential cutoff local limit to have the single-axis form above, even though the existing macroscopic window theorem gives all four directions in equal proportions.

The exact checker exhaustively enumerated 90,448 perfect tilings of the 4×4 and 6×6 square tori. It verified that the number of diagonal axis disagreements in one specified diagonal direction is bounded by the total number of opposite-neighbor turns. All 160 turn-free tilings were entirely horizontal or entirely vertical. [Exact checker](./check-propp-aztec-completion-axis-disagreement.cjs) · [Published cutoff theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecUniformShortestPhases.md)

[A sufficient condition for positive disagreement: summable hole probabilities](./ProppAztecSummablePhaseHoles.md)
