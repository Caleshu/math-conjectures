# A summable hole tail would make the infinite shortest-repair process converge

Index odd cutoff lengths as 2j+1 for j≥0, so j=0 is the initial black-first greedy maximal matching. Let h_j be the probability that a fixed black vertex is a hole after exhausting lengths at most 2j+1 in the stationary infinite-lattice process. Let W_n count black partner updates up to the published growing cutoff in the finite diamond, including both old partners replaced and the newly matched black endpoints. One full augmenting-path flip count is between W_n and 2W_n. Write N=n(n+1).

The following gives a sufficient condition for a strict gap above the published one-third completion lower bound. If Σ_j h_j<∞, then the infinite process converges almost surely to an ergodic, rotation-invariant perfect matching, its limiting diagonal axis disagreement is positive, and the earlier quantitative criterion improves the actual finite-board replacement lower bound above one third. Conversely, if the one-third bound is attained asymptotically with nonvanishing probability on any subsequence, then W_n/N tends to infinity in probability along the full sequence. These are conclusions about the growing intermediate cutoff and its overlap with completions. Final shortest-path freezing remains open.

[Published axis-disagreement criterion](./ProppAztecCompletionAxisDisagreement.md) · [Uniform cutoff theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecUniformShortestPhases.md) · [Related factor-of-IID augmentation framework on nonamenable graphs](https://arxiv.org/abs/0911.0092)

## Expected update count

In phase j≥1 every selected path has length 2j+1 and includes exactly j+1 black vertices, counting its newly matched black endpoint. Use that endpoint as the source of one mass unit to each black vertex on the path. Black holes only disappear and the endpoints filled in phase j have density h_(j−1)−h_j. Stationarity and mass transport give an expected update count of (j+1)(h_(j−1)−h_j) at the origin in phase j. In a given phase the selected paths are vertex-disjoint, so each vertex updates at most once; the expected count also equals the probability of a change in that phase.

We know h_j→0. Tonelli therefore gives the exact expected update count over all phases after J:

```
A_J = Σ_(j>J) (j+1)(h_(j−1)−h_j)
    = (J+2)h_J + Σ_(j>J) h_j.
```

The second equality expands the nonnegative excess j+1−(J+2) as a sum of ones and uses h_k=Σ_(j>k)(h_(j−1)−h_j). It holds even when the sums diverge.

## A finite tail implies disagreement and a strict gap

If Σ h_j is finite, then the expected total number of updates at the origin is finite, so the actual number is almost surely finite. The same holds simultaneously at all black vertices. The almost-sure limiting edges form a matching, and h_j→0 on both colors implies that it is perfect. Its construction uses exactly the union of the independent mark fields for all phases of the published infinite process. The pointwise limit commutes with all black-preserving translations and rotations, so its law is ergodic under the former and rotation-invariant.

If the limiting disagreement between the black sites (0,0) and (1,1) were zero, symmetry and stationarity would give no disagreements on either diagonal direction anywhere on the black lattice. The connected diagonal graph would then force all dominoes to use the same axis in each sample. Ergodicity forces that axis to be deterministic, contradicting rotation invariance. Thus the limiting disagreement d_∞ is positive and the published criterion gives an improvement of at least d_∞²/288 above one third. More quantitatively, the disagreement probabilities at cutoff J and at the limit differ by at most 2A_J, by the union bound on changes at the two tested sites.

## Work at the growing cutoff concentrates around its lattice value

Write J_n=(L_n−1)/2 and let B_J denote the expected lattice update count through phase J, excluding the initial greedy construction. Then

```
W_n/N = B_(J_n) + o_P(1),
B_J = Σ_(1≤j≤J) (j+1)(h_(j−1)−h_j)
    = 2h_0 + Σ_(1≤j<J) h_j − (J+1)h_J,  J≥1.
```

For the first identity, truncate the entire history of each black site's partner at the radius R=O(n/(log n)²) from the cutoff theorem. Its common-mark good event rules out all long ancestor chains through length L_n and therefore controls all phase prefixes at once. The displayed factorial bounds in that theorem give error o(1/log n) per site, since the polynomial prefactors there are O(n^4) while r≥20 log n. Each site contributes at most J_n=O(log n) updates. On the O(nR) boundary sites the normalized worst-case error is O(J_n R/n)=O(1/log n); in the interior the mean discrepancy is o(1) by the truncation error. The truncated contributions at distance greater than 2R are independent and bounded by J_n, so the variance of their normalized sum is O(J_n² R²/N)=O(1/(log n)²). Finally stationarity gives mean B_(J_n) up to the same truncation and boundary error. The last identity is finite summation by parts.

In particular, if Σ h_j is finite, then W_n/N converges in probability to the expected total number of updates at the lattice origin. If Σ h_j diverges, then B_(J_n) tends to infinity by the nonnegative tail identity with J=0, and W_n/N tends to infinity in probability.

If the one-third bound is asymptotically sharp on any subsequence with nonvanishing probability, finite Σ h_j would contradict the uniform strict gap proved above. Therefore that sharpness forces divergent normalized work. The condition to test is a direct single-vertex estimate on the defect tail, for example h_j=O(j^(−1−ε)) for any ε>0. The general O(1/j) estimate alone leaves the alternative unresolved.

[Static obstruction to faster hole decay](./ProppAztecHoleTailSnapshotObstruction.md): the dynamics matter even when all directions mix and diagonal disagreement stays positive.
