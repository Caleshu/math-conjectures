# Boundary and corner terms in the variance of Levine's greedy Aztec matching

Let M_n be the number of matched pairs under Levine's black-cell-first rule on the order-n Aztec diamond. In the published [central limit theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyFluctuations.md), σ² is the variance per black site in the infinite-volume limit. There are constants V_B, V_W and K with absolutely convergent local definitions such that

```text
Var(M_n) = σ² n(n+1) + 2n V_B + 2(n+1) V_W + 4K
           + O(n⁴ b_floor(n/10)),
b_r = min(1, 8^r/(r+1)!).
```

Thus both the coefficient of n and the constant term are independent of the parity of n. This is the variance counterpart to the published [mean expansion](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyBoundaryMean.md). It gives convergent definitions for the coefficients. Their numerical values are open here.

## Anchor the covariance sum at a single black cell

Use the rotated coordinates (u,v) of the mean expansion. Black cells have odd u and even v, white cells have even u and odd v, and all adjacency steps are (±1,±1). The diamond is the restriction to [−n,n]². For a region H formed by board half-planes, let X_H(z) indicate that the black cell z is matched. Set X_H(z)=0 for black cells not in H. Couple the matchings using common priorities and preferences. For any black anchor z in H set

```text
a_H(z) = sum over all black w of Cov(X_H(z), X_H(w)).
```

Two elementary estimates justify the sum and show that it stabilizes when a distant boundary is changed.

1. Let h be the largest absolute rotated-coordinate displacement between z and w. Truncate each indicator to the cells within coordinate distance 2r+1 of its anchor, with r=floor(h/5). The necessary black marks lie within distance 2r of their anchor. For h>0 the two sets of black marks are disjoint. A change in either indicator has probability at most b_r by the decreasing-priority dependency bound, since each black dependency step changes each rotated coordinate by at most 2. Replacing both indicators by their truncated versions changes their covariance by at most 4 b_r, using the triangle inequality on the expectation of the product and the product of expectations. The bound is also valid trivially at h=0. A deterministic zero indicator outside H obeys the same bound. Thus each covariance has absolute value at most 4 b_floor(h/5), uniformly in the region. Shell h has at most 8h lattice cells for h≥1.
2. Suppose H' is formed from H by imposing one additional face while keeping z. Let d be the black-row depth of z from this face. For all black w within rotated distance d of z, the face is at literal coordinate distance at least d from both anchors. Both anchors are in H' whenever they were in H, apart from trivial small-depth handling. Use radius 2r+1 with r=floor(d/4). For d≥2 these neighborhoods agree in H and H' because 2r+1≤d. If either anchor is already outside H, the corresponding indicator is identically zero in both. Coupling bounds each covariance difference in this near region by 8 b_floor(d/4). There are O((d+1)²) near cells. For the remaining cells, apply estimate 1 in both regions. Grouping terms with the same floor(h/5), the resulting tail is O((d+1)² b_floor(d/5)). This follows from the ratio 8/(r+2) for the untruncated factorial bound and a geometric majorant once r is large. The constants can absorb any fixed small d. Therefore

```text
|a_H(z)-a_H'(z)| <= O((d+1)² b_floor(d/5)).
```

All constants are uniform in the other faces. Anchoring the covariance at z avoids comparing a whole board variance after adding one face.

## Sum the face interactions

Use the canonical half-planes H_W={u≤0}, H_B={v≤0}, and their intersection from the mean expansion. Let a_0 be the infinite-plane anchor sum, which equals σ² by translation invariance and the published covariance formula. Define a_W(d) using the anchor (−1−2d,0) in H_W, a_B(e) using (−1,−2e) in H_B, and a_WB(d,e) using (−1−2d,−2e) in their intersection. Then

```text
V_T = sum over d>=0 of (a_T(d)-σ²)  for T=B or W
K   = sum over d,e>=0 of (a_WB(d,e)-a_W(d)-a_B(e)+σ²).
```

For the four faces of the diamond, form the alternating difference of the anchor sums over each subset J of faces. Pair terms by toggling a face of maximal depth d in J. Estimate 2 bounds this alternating difference by a constant times (d+1)² b_floor(d/5). The half-plane series converge absolutely. At maximum corner depth d there are 2d+1 pairs, so the corner series converge absolutely as well.

The empty subset contributes σ² at each of the n(n+1) anchors. Two B faces contribute n anchors per black row and two W faces contribute n+1 per row. Each adjacent face pair contributes the same truncated corner series, with the black depth coordinates independent. These are precisely the row multiplicities and corner identifications checked in the published mean expansion. Every other nonempty face subset contains opposite faces. Their black depths sum to at least n−1, so one depth is at least ⌈(n−1)/2⌉=⌊n/2⌋. Multiplying the anchor bound by O(n²) anchors and taking the eventual decreasing tail gives the stated error O(n⁴ b_floor(n/10)). The omitted tails in extending the side and corner sums to infinity start at depth at least n and fit within the same bound. Finally, summing the exact finite-board anchor sums counts the ordered covariance pairs exactly once and gives Var(M_n).

## Finite verification

I enumerated orders 1 and 2 using integer weights over all black orders and white-choice sequences. Each step gives an available white weight 12 divided by the number of choices and gives a forced skip weight 12. The [independent BigInt checker](./check-propp-aztec-greedy-boundary-variance.cjs) computes the first two raw moments: a matched step replaces the remaining count Y by 1+Y, so its second-moment contribution is 1+2E[Y]+E[Y²]. The direct variance agrees exactly with the sum of anchored covariances. Order 1 has zero variance. Order 2 has variance 44,315,159/167,961,600. A separate dynamic program for the two moments reproduced both values and also gave the exact order-3 variance 4,516,952,216,259,039,677,202,778,215,911/8,182,930,678,279,588,799,777,341,440,000. These checks validate the small-board enumeration and the anchor identity. The infinite-volume estimates and the expansion follow from the analytic argument above.

Related general work includes [Penrose on lattice sequential deposition](https://doi.org/10.1016/S0304-4149(01)00152-1) and [Yukich on surface-order variance asymptotics](https://doi.org/10.1214/13-AAP992). The proof specializes to the black-cell-first model and supplies a constant corner contribution. Priority for this specialization is unverified.
