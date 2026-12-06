# Completing the mixed Aztec matching must replace at least a quarter of its dominoes

**Update:** [Improved bound: at least one third of the existing dominoes must be replaced asymptotically](./ProppAztecCompletionOneThird.md). The original proof below gives exact row and hole identities.

Start with Levine's black-cell-first greedy matching and choose uniformly among currently shortest augmenting paths. Let M_n be the nearly perfect intermediate matching at the logarithmic cutoff in the [published uniform-phase theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecUniformShortestPhases.md), and write N=n(n+1). With probability tending to one, simultaneously for every perfect matching P of the same diamond,

```text
|M_n △ P| ≥ (1/2−o(1)) N,
|M_n \ P| ≥ (1/4−o(1)) N.
```

The same conclusion holds for any sequence of nearly perfect states with all four direction frequencies tending to 1/4 in each fixed positive-area interior window. Thus reaching almost full coverage and homogeneous directional proportions is compatible with a remaining positive-density change of edges. The obstruction uses an exact orientation identity for every perfect Aztec tiling, regardless of how it was generated. It does not decide whether the final output has a frozen region.

[Levine's 2024 MIT question](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Published uniform shortest cutoff](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecUniformShortestPhases.md) · [Published last-repair bound](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecShortestLateRepair.md)

## Exact transverse orientation profiles

Use rotated cell coordinates (s,t), ordering the axes so that black s has n values and black t has n+1. Index black coordinates by (i,j) in {1,…,n}×{0,…,n}, and white coordinates by (a,b) in {0,…,n}×{1,…,n}. The actual coordinates are s_black=−n+2i−1, t_black=−n+2j, s_white=−n+2a and t_white=−n+2b−1. Neighbors have a∈{i−1,i} and b∈{j,j+1}.

For any perfect matching, let r_i count the black vertices in row i which are matched toward increasing s, meaning a=i. White row a=0 can only receive partners from black row 1. Its n matches force r_1=1. For 1≤a≤n−1, the n cells in white row a receive r_a matches from black row a and n+1−r_(a+1) from row a+1. Hence r_(a+1)=r_a+1. Thus

```text
Every perfect matching has exactly i increasing-s edges from black row i.
```

In the other coordinate, let z_j count black row j edges with b=j+1, meaning increasing t. The bottom row j=0 has z_0=n. White row b receives z_(b−1) from black row b−1 and n−z_b from black row b. It has n+1 cells, so z_b=z_(b−1)−1. Every perfect matching therefore has exactly n−j increasing-t edges from black row j.

For a partial matching write h_i^B and h_a^W for the numbers of holes in the corresponding s rows. The same balance gives the exact profile

```text
r_i = i + Σ_(a=0)^(i−1) h_a^W − Σ_(j=1)^i h_j^B.
```

In particular the deviation from the perfect row count is at most u in every row if there are u holes per color.

As a local consequence, in the interior window n/2≤s≤3n/4 and |t|≤3n/4, at least 3/4−o(1) of the edges in every perfect matching point toward increasing s, counting them at their black cells. Across the full s-strip, the increasing-s fraction averages i/(n+1), which is (1+s/n)/2+O(1/n). Its average is 13/16+o(1). The discarded t-band is 1/4+o(1) of the cells, and may be charged entirely to the increasing-s direction. At the published cutoff, the proportion of increasing-s edges in this window tends to 1/2. This deterministic final bias does not require the uniform tiling measure. For related Aztec path representations and background, see [Johansson, Non-intersecting Paths, Random Tilings and Random Matrices](https://arxiv.org/abs/math/0011250) · [Elkies, Kuperberg, Larsen and Propp, Alternating Sign Matrices and Domino Tilings](https://arxiv.org/abs/math/9201305)

## An absolute-coordinate identity bounds the number of changed edges

For a matching M define A(M) by summing |s(w)|−|s(b)| over its edges (b,w) with b black. Each edge has summand in {−1,+1}. In any perfect matching this sum is

```text
D_n = Σ_white |s| − Σ_black |s|
    = n floor((n+1)^2/2) − (n+1) floor(n^2/2)
    = n^2/2       for n even,
      (n+1)^2/2   for n odd.
```

The centered sequence of m coordinate values spaced by 2 has absolute values summing to floor(m²/2), which gives the middle equality. For any partial matching M there is also the exact defect identity

```text
D_n−A(M) = Σ_(unmatched white w) |s(w)| − Σ_(unmatched black b) |s(b)|.
```

Consequently D_n−A(M)≤nu. Moreover, the shared edges of M and any perfect matching P cancel from A(P)−A(M), and each other edge contributes at most one in absolute value. Therefore

```text
|M △ P| ≥ D_n−A(M),
|M \ P| ≥ (D_n−A(M)−u)/2.
```

The second line also uses |P|−|M|=u. These bounds apply simultaneously to every P, including completions selected from M by any rule.

At the uniform shortest cutoff, A(M_n)/N tends to zero in probability. To see this, outside a constant-width band at s=0 its edge summand is sign(s_b) times the signed s step. In any fixed interior window, two of the four orientations contribute +1 and two contribute −1 to the signed step. Apply the published convergence to finitely many rectangles lying strictly inside either side of the diamond. They can cover all but an arbitrarily small area, by also removing thin outer and central strips. The leftover terms have absolute value at most one per black cell. For odd and even n the definition of the short axis may differ, which gives only two fixed choices of partitions and does not change the argument.

Since D_n/N tends to 1/2 and u=O(N/log n) at the cutoff, the two claimed edge-change bounds follow. The hole identity further gives

```text
u ≥ (1/2−o(1)) n
```

at any stage with the same four-direction homogeneity. Thus the previous sufficient condition of o(n) holes for o(n²) final changes cannot be reached while retaining that exact homogeneous profile. Extending the final nonfreezing argument requires a weaker orientation property, such as both physical domino orientations having positive density despite the forced directional gradients.

The integer checker enumerates all 33,866 perfect tilings of orders 1 through 5. It verified both exact row profiles, D_n and the partial-score identity for a submatching of every tiling. The finite identities follow from the proofs above. The lower bound on completion changes is an application of these deterministic balances to the published phase model. Priority for that application is unverified. [Exact checker](./check-propp-aztec-completion-flux.cjs)
