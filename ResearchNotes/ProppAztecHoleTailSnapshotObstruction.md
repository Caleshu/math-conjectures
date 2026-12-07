# Absence of short augmentations and four-direction mixing allow a nonsummable defect scale

For every integer L≥1, there is a stationary, dihedrally symmetric law of partial nearest-neighbor matchings of the square grid with the following properties.

- No augmenting path has length at most L.
- The hole probability conditional on either color is exactly 1/[16(L+1)].
- The four matched directions are equally frequent in large windows. Their frequencies per black site are each (1−1/[16(L+1)])/4.
- If L grows while L/n→0, the same concentration holds in every fixed positive-area observation window of diameter of order n.

These are separately constructed laws at each cutoff. They are not claimed to be states of the uniform shortest-path process. The theorem shows that the published one-point mixing and absence of short repairs, even together with square-grid geometry and the full symmetries, cannot imply a summable upper bound on h_L. An argument for a faster decay needs more about the actual process. [Summability criterion](./ProppAztecSummablePhaseHoles.md) · [Uniform cutoff theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecUniformShortestPhases.md) · [Generic shortest-path approximation bound](https://smferdous1.github.io/files/pdf/papers/Pothen%20et%20al_2019_Approximation%20algorithms%20in%20combinatorial%20scientific%20computing.pdf#page=6)

Let r=L+1. Partition the grid into squares of side 8r. In each square use local coordinates x,y∈{0,…,8r−1}. First construct the horizontal reference matching. For the 2r even rows with 2r≤y<6r, leave two holes at x=2r and x=6r−1 and match each remaining row segment horizontally. The three segment lengths are 2r, 4r−2 and 2r. Match every other row completely. In each changed row the two holes have opposite colors, so each block has 2r holes of each color among 32r² sites of that color.

The two hole columns in a block have different colors, and their horizontal separation is 4r−1. Every hole is at least 2r lattice units from the block's boundary sites. Consequently, any black hole and any white hole are separated by more than L, both within one block and across block boundaries. Independently apply a uniformly chosen square symmetry to the pattern in each block. This preserves the separations and equal counts, even when the chosen symmetry exchanges the colors. No augmenting path can be shorter than the Manhattan separation of its endpoints.

Finally choose the block grid offset uniformly modulo 8r in both axes. This gives stationarity under black-preserving translations and dihedral symmetry about any black site. Conditional on that offset, complete blocks have independent patterns with equal expected counts in the four black-to-white directions. Quarter-turns act transitively on the four directions, including the sign reversal due to the color exchange for a rotation about the center of an even block. In a window of area of order n², discarded boundary blocks cover O(rn) sites. Each complete block contributes at most O(r²) to a single count, so the variance of its normalized total is O(r²/n²). This proves concentration even when L grows with n and L=o(n).

### The obstruction also allows persistent local axis disagreement

In the two horizontal margins, 0≤y<2r and 6r≤y<8r, replace the horizontal reference tiling by a tiling of 2×2 squares, alternating the domino axis with the column index of the square. No holes change. For either choice of color and any one of the four diagonal displacements (±1,±1), there are 4r−1 possible starting columns that cross from one 2×2 column to the next inside a block. In each such column, each margin has at least r−1 starting rows with the desired parity for which the diagonal stays inside that margin. Each of these pairs uses opposite axes. Thus the probability of diagonal axis disagreement is at least (4r−1)(2r−2)/(32r²) ≥ 1/10 for r≥2. The lower bound holds after the independent square symmetries, since it was uniform over both colors and all four diagonal displacements. The previous window concentration proof still applies. In particular, adding persistent diagonal axis disagreement to the static assumptions cannot force faster hole decay.

The exact checker verified 32 representative odd cutoffs through 63 and checked 2,928,640 block sites for complete matching off the designated holes, correct parity, and the required guard. It also checked the diagonal bound for both colors and four displacements per block. [Exact checker](./check-propp-aztec-hole-tail-snapshot.cjs)


[Finite torus simulations for the actual process](./ProppAztecHoleTailLateSimulation.md) are separate evidence, not part of the proof.

[Stronger obstruction: retain only holes of the actual greedy matching](./ProppAztecHoleTailInitialMaskObstruction.md)
