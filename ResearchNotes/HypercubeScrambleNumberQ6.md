# The scramble number and screewidth of the six-cube are both 30

**sn(Q₆) = scw(Q₆) = 30.** So scramble number falls exactly two short of the gonality gon(Q₆) = 32 ([proof](../Conjectures/GonalityQ6/SIGNED_CUBE_PROOF.md)). [Cenek et al.](https://arxiv.org/abs/2108.09821) showed sn(Qₙ) < 2ⁿ⁻¹ for n ≥ 6 but did not give the exact value for n = 6. Discovery priority is unverified; a screewidth preprint cited in [the Q₇ note](HypercubeGonalityQ7LowerBound49.md) was not checked for this value.

## Upper bound: a tree-cut decomposition of width 30

Screewidth bounds scramble number from above ([Cenek et al., *Scramble number and tree-cut decompositions*](https://arxiv.org/abs/2209.01459)). Take a star-shaped tree-cut decomposition:

- the hub bag holds the 32 even-weight vertices except 000000 and 001111;
- these two vertices are at distance 4, so their closed neighborhoods are disjoint, and each forms a leaf bag of 7 vertices;
- each of the remaining 20 odd-weight vertices is its own leaf bag.

Odd vertices are adjacent only to even ones, and the two centers' neighbors all lie in their own bags, so no edge joins two leaf bags and no edge passes through the hub. The hub therefore has width 30. Each 7-vertex leaf sends 6 × 5 = 30 edges to the hub, and each single-vertex leaf sends 6. The width is 30, so sn(Q₆) ≤ scw(Q₆) ≤ 30.

The same construction in Q₅ gives links of 5 × 4 = 20 > 16 edges, which is why scrambles still reach gon(Q₅) = 16.

## Lower bound: a scramble of order 30

Call W ⊆ V(Q₆) **cheap₂₈** if |W| ≤ 10 and |∂W| ≤ 28. Let the eggs be the connected sets contained in no cheap₂₈ set.

**Hitting number ≥ 32.** The [signed-cube proof](../Conjectures/GonalityQ6/SIGNED_CUBE_PROOF.md) (§1, "A majority of the cube contains an egg") shows that every set of at least 33 vertices contains a connected set lying in no *cheap* set, where cheap means |W| ≤ 10, |∂W| ≤ 30 and W is not a closed neighborhood. Every closed neighborhood has boundary exactly 30, so every cheap₂₈ set is cheap. Hence every egg of that proof is an egg here, and a set of at most 31 vertices misses some egg.

**Egg-cut number ≥ 30.** Suppose A and its complement each contain an egg. If both sides have at least 11 vertices, Harper's edge-isoperimetric inequality gives |∂A| ≥ 32 (the bound 6m − 2Σ_{i<m} popcount(i) is at least 32 for 11 ≤ m ≤ 53). Otherwise the smaller side has at most 10 vertices and contains an egg, so it is not cheap₂₈: its boundary is at least 29, hence at least 30, because every boundary in the 6-regular cube is even.

The scramble has order at least 30, so sn(Q₆) ≥ 30.

## Verification

```sh
python3 ResearchNotes/check-hypercube-q6-scramble-screewidth.py
```

checks the decomposition's width, the Harper values and the boundary of every closed neighborhood. The lower bound uses no computation beyond the signed-cube proof. Before that proof existed, the hitting-number step was confirmed by the exhaustive search in [Conjectures/GonalityQ6/computations](../Conjectures/GonalityQ6/computations/) (Lemma 2 of [PROOF.md](../Conjectures/GonalityQ6/PROOF.md)), which applies here for the same reason.

The argument was found with Claude (Anthropic); it is not Lean-formalized or human-refereed.
