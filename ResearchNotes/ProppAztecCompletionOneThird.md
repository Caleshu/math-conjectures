# Finishing the mixed Aztec matching requires replacing at least one third of its dominoes

Let N=n(n+1). At the logarithmic path-length cutoff in the published uniform shortest-augmentation process, write M_n for the intermediate matching. With probability tending to one, simultaneously for every perfect matching P of the same diamond,

```
|M_n \ P| ≥ (1/3−o(1)) N,
|M_n △ P| ≥ (2/3−o(1)) N.
```

The proof also applies deterministically along any sequence of matchings with o(N) holes of each color and all four direction frequencies tending to 1/4 per black cell in every fixed positive-area interior rectangle. The fraction of the dominoes already placed tends to the same lower bound since |M_n|/N tends to 1.

[Exact row counts and original quarter bound](./ProppAztecCompletionFlux.md) · [Published uniform-cutoff theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecUniformShortestPhases.md) · [Levine's 2024 conference question](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4)

## Score a domino in the two outer pairs of strips

Use rotated black coordinates s=2i−n−1 and t=2j−n, where 1≤i≤n and 0≤j≤n. A matching edge goes from (i,j) to white index (a,b), where a∈{i−1,i} and b∈{j,j+1}. Fix 0<q<1. An edge earns one point for moving away from the s-center when |s|>qn and one point for moving toward the t-center when |t|>qn. Its score is 0, 1 or 2. Let S_q(M) be the sum of these scores. Let W_q(M) count the existing dominoes in the intersections |s|,|t|>qn which move in the wrong direction on both axes.

If M has u black holes, then for every perfect P,

```
|M \ P| ≥ S_q(P) − S_q(M) − W_q(M) − 2u.
```

Group the score change by black vertex. A retained edge contributes zero. A replaced edge gains at most one point except when both coordinates are active and its current score is zero, the edges counted by W_q(M). At those vertices it can gain a second point. Each originally unmatched vertex contributes at most two points. This proves the finite inequality without imposing any rule for choosing P.

## Take the limit

In a perfect tiling the counts of increasing-s and increasing-t edges in their respective rows are exactly i and n−j. Each row identity follows by starting at the boundary white row and counting its incident matched edges from the adjacent black rows. Consequently, at fixed s or t the appropriate good-direction fraction is (1+|s|/n)/2+O(1/n) and (1+|t|/n)/2, respectively. Thus

```
S_q(P)/N → 2 ∫_q^1 (1+x)/2 dx = (1−q)+(1−q²)/2.
```

This limit is deterministic and uniform over P. In the mixed state, each active coordinate earns one point for two of the four equally frequent directions. The two active strip sets each occupy a fraction 1−q of the black cells. Their intersection occupies (1−q)² and exactly one of four directions is wrong on both coordinates in each of the four intersection rectangles. Hence

```
S_q(M_n)/N → 1−q,        W_q(M_n)/N → (1−q)²/4.
```

These uses of the local law hold by applying it to finitely many fixed interior rectangles, then letting the omitted outer margin shrink. The count over that margin is bounded by the number of omitted black vertices times two. For random M_n the convergences are in probability, and the cutoff has u=o(N). The lower bound is therefore

```
(1−q²)/2 − (1−q)²/4 = 1/3 − 3(q−1/3)²/4.
```

At q=1/3 this gives the claimed one-third bound. The symmetric difference equals 2|M_n \ P|+u. The proof gives a constraint on distance to every perfect tiling. The orientation law of the final shortest-path output remains open.

The finite checker enumerated 33,866 perfect tilings through order 5, verified the exact combined score for each, and replayed 270,928 pairs of a perfect tiling and a black-first greedy partial matching. It verified the finite inequality with exact integer arithmetic. [Exact checker](./check-propp-aztec-completion-one-third.cjs)


The one-third constant optimizes this common strip-threshold bound, not necessarily the minimum distance to a perfect tiling. The exact minimum-distance constant and final shortest-path freezing remain open.

[Sharpness in the continuum relaxation](./ProppAztecCompletionContinuumSharp.md) · [A local criterion for a strict improvement](./ProppAztecCompletionAxisDisagreement.md)
