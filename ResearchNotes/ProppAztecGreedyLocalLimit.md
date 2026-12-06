# Local Gaussian probabilities for Levine's greedy Aztec matchings

Let C_n be the four direction counts for the order-n greedy Aztec matching, B_n the number of black cells, and μ_n=E C_n. Let Γ be the positive definite covariance in the published joint CLT. With g_Γ the centered Gaussian density on R⁴ of covariance Γ,

sup_(m∈Z⁴) | B_n² Pr(C_n=m) − g_Γ((m−μ_n)/√B_n) | → 0.

There is no lattice-period correction. In particular every integer count vector within a fixed multiple of √B_n of μ_n is attainable for all large n. The matched-pair count M_n=sum C_n likewise has a one-dimensional local CLT of variance σ²=1ᵀΓ1. This strengthens the earlier weak limits to probabilities of exact count vectors or exact totals. It does not evaluate the limiting coverage or resolve the 90% threshold.

The proof uses the earlier joint CLT and two shielded local configurations. Shielding for local limits is related to the method of Penrose and Peres for stochastic geometry and sequential adsorption. [Published joint CLT](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyFluctuations.md) · [Published mean expansion](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyBoundaryMean.md) · [Penrose and Peres](https://arxiv.org/abs/1006.3523)

## Local replacements generate the full lattice

The two-cell gadget in the joint CLT has count alternatives 2e_W and e_E with probabilities 3/4 and 1/4. Its difference 2e_W−e_E changes the total by one. For a difference that preserves the total, take one central black A=(0,0), leaving the whites (1,0) and (0,1) available for it. Require the seven following black cells to arrive in the first third of the time interval and prefer the indicated targets first:

| Early black | First white |
|---|---|
| (−2,0) | (−1,0) |
| (0,−2) | (0,−1) |
| (2,0) | (3,0) |
| (1,1) | (2,1) |
| (1,−1) | (2,−1) |
| (0,2) | (0,3) |
| (−1,1) | (−2,1) |

The targets are distinct. Put A in the middle third and all other black neighbors of these targets in the last third. This requires eleven late sites and gives probability γ₁=3^(−19)4^(−7). Every competing black for either retained white has already acted. The only free choices for A are therefore east and north, each with probability 1/2. As in the two-cell gadget, the inside choice cannot change any outside decision.

Three rotations of this one-cell gadget provide differences e_E−e_N, e_N−e_W and e_W−e_S. Together with 2e_W−e_E they form a Z-basis of Z⁴. The first three span exactly the integer vectors with sum zero, and the last has sum one. The checker verifies the seven-target shield, the two alternatives in all 24 permutations, and determinant 1 of the four difference vectors.

## Characteristic function bound

Place disjoint widely separated copies of each of the four gadget types, each at positive density among black cells of the board. As in the CLT, reveal the exterior marks and for each candidate copy reveal whether the internal priorities belong to the required middle interval. If a copy fails its shield, reveal its internal marks as well. Conditional on the revealed data, the unrevealed good copies contribute independent two-point random vectors; the rest of the count is fixed. The event that a copy is good only uses its own local marks, so the indicators of good copies are independent across these disjoint placements.

Let v_j be the difference vector for type j, q_j its two-point probability, and γ_j the probability its shield succeeds. For a fixed Fourier variable t the modulus factor for one good copy is

a_j(t)=|(1−q_j)+q_j exp(i〈v_j,t〉)|.

The identity a_j(t)²=1−4q_j(1−q_j)sin²(〈v_j,t〉/2) shows that 1−a_j(t)≥2q_j(1−q_j)sin²(〈v_j,t〉/2). Conditional multiplication followed by averaging over the good-copy indicators gives

|E exp(i〈C_n,t〉)| ≤ exp(−c B_n Σ_j sin²(〈v_j,t〉/2))

for some c>0 and all large n. Since the v_j form an integral basis, the sum vanishes on [−π,π]⁴ only at zero. More explicitly, write V for the integer matrix with rows v_j. If α is the representative of Vt modulo 2π in the cube, then t is a representative of V⁻¹α modulo 2π because V⁻¹ is integral. The cube representative minimizes the Euclidean norm, so ||t|| ≤ ||V⁻¹||·||α||. Since sin²(α_j/2) ≥ α_j²/π², the sum is at least ||t||²/(π²||V⁻¹||²). This gives an integrable Gaussian majorant after diffusively rescaling t.

## Fourier inversion and conditioning on the total

After t=u/√B_n, the exact lattice inversion integral for a count vector has the centered characteristic function and phase exp(−i〈m−μ_n,u〉/√B_n). Its domain grows to R⁴ and the bound above gives an integrable majorant independent of n. The published CLT gives pointwise convergence of the centered characteristic function to exp(−uᵀΓu/2). Thus the Fourier integrands without the phase converge in L¹, proving a uniform error over m. For the total count alone, the size-changing gadget has difference one and directly bounds the characteristic function by exp(−cB_n sin²(t/2)). The same inversion proves the scalar local limit theorem. The mean expansion may be used to center either statement, since its error is o(√B_n).

There is also a conditional local limit. Write s=(m−E M_n)/√B_n and x=(k−(μ_n)_{1:3})/√B_n for an integer total m and first-three vector k. Uniformly over all k and all m with |s|≤K for any fixed K, B_n^(3/2) times the conditional probability of k given M_n=m differs by o(1) from g_Γ(x₁,x₂,x₃,s−x₁−x₂−x₃)/g_(σ²)(s). This follows by dividing the joint local limit by the scalar one, whose scaled denominator is bounded away from zero on that compact interval. The map from the four counts to the first three and the total has determinant 1.

As a consequence, one can also fix the total in the weak limit. If m_n is integer and (m_n−E M_n)/√B_n → s, the conditional law of (C_n−μ_n)/√B_n given M_n=m_n converges to the Gaussian of covariance Γ conditioned on 1ᵀZ=s. To see this, sum the conditional local limit on bounded regions to obtain the corresponding Gaussian Riemann sums in the first three coordinates. The ratio of limiting Gaussian densities integrates to one, giving tightness and hence conditional weak convergence. By direction symmetry the conditional mean is (s/4)1, and the conditional covariance on the hyperplane is Γ−Γ11ᵀΓ/(1ᵀΓ1).

Priority for this specialization and the joint orientation statement is unverified. Replay with `node ResearchNotes/check-propp-aztec-greedy-local-limit.cjs`. [Exact shield and lattice checker](./check-propp-aztec-greedy-local-limit.cjs)

[Sharper Gaussian approximation with a skewness correction](./ProppAztecGreedyEdgeworth.md)
