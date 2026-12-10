# Two initial-cycle-size conjectures have the same limiting constant

## Statement and source

Choose a uniform permutation of n labeled elements subject to its set of cycle sizes being exactly {1,…,J_n} for some J_n. Let K_n denote its total number of cycles, including repeats. Then E[J_n] ~ E[K_n] ~ sqrt(2n). Both variables divided by sqrt(n) concentrate exponentially on sqrt(2), with probability ≤exp(−c_ε sqrt(n) log n) of deviating by any fixed ε>0 for all sufficiently large n. This proves the two sqrt(n) equivalents in Marko Riedel’s separate February 2026 notes: [distinct cycle sizes (OEIS A393036)](https://combinatorialsums.risc.jku.at/papers/dcs-statA.pdf#page=3) and [total cycles (OEIS A392215)](https://combinatorialsums.risc.jku.at/papers/dcs-statB.pdf#page=3). The notes’ finite-size estimates were respectively 1.27 and 1.57; the common answer is sqrt(2)=1.41421356…. These are not the nested-cycle partitions from A392471.

If a_n counts all such permutations, the same calculation also answers the logarithmic version of the counting question in Riedel’s first note: log(n!/a_n)=(1/sqrt(2)) sqrt(n) log n + O(sqrt(n)). In particular the empirical e^(−1.218 n^(2/3)) fit is not the leading logarithmic scale of a_n/n!. No exact multiplicative equivalent for a_n is asserted.

## Proof

Let T_m=m(m+1)/2 and let M be the largest integer with T_M≤n. Let A_(n,m) be the number of permitted permutations with J_n=m, divided by n!. The marked EGF at fixed m is
`(z^T_m/m!) product_(j=1)^m g(w z^j/j),  g(x)=(exp(x)−1)/x`,
where w marks the extra cycles L=K_n−J_n. This follows by forcing one cycle of every size j≤m and then using the coefficients 1/(l+1)! for l additional cycles of that size. By positivity and g(x)≤e^x for x≥0, we can bound each coefficient by evaluating the product at positive z and w.

**A usable denominator.** Write d=n−T_M, so 0≤d≤M. If d=0, take one cycle of every size 1 through M, yielding normalized count 1/M!. If d>0, take those cycles and one extra cycle of size d, yielding normalized count 1/(2d M!). Therefore a_n/n!≥1/(2M M!).

**The maximum size is near its feasible upper bound.** For a given m take z=M^(1/m), w=1, writing H_m=Σ_(j≤m)1/j. Convexity gives M^(j/m)≤1+(M−1)j/m for 1≤j≤m; hence Σ z^j/j≤H_m+M−1. Consequently
`A_(n,m) ≤ exp(H_M+M)/(m! M^((n−T_m)/m))`.
Relative to 1/M! the exponent of M is at most
`M−m−(n−T_m)/m ≤ −[(M−m)^2+(M−m)]/(2m)`,
using M!/m!≤M^(M−m) and n≥T_M. Summing over m≤(1−δ)M and using the denominator bound yields P(J_n≤(1−δ)M)≤exp(−c_δ M log M) for large M. Also J_n≤M deterministically. Summing the same upper bound over all m yields a_n/n!≤M exp(H_M+M)/M!. The two bounds give log(n!/a_n)=log(M!)+O(M); Stirling and M=√(2n)+O(1) give the stated count asymptotic on the log scale.

**Repeat cycles contribute less than √n.** Fix ε>0; it suffices to handle 0<ε<1. Discard m≤(1−δ)M with δ=ε/4 using the previous bound. For remaining m, choose z=1 and w=√M. The part of the normalized count with L≥ε M is at most
`exp(√M H_M) M^(−ε M/2)/m!`.
After dividing by our denominator, M!/m!≤M^(δM), so summing over these m gives an exp(−c_ε M log M) tail. Thus L/M→0 with that bound and K_n/M→1. Both variables are at most n, so these bounds control all positive fixed moments of the scaled variables and, in particular, their means.

The estimates also give the nonoptimized error O(M/√log M) in both means. For fixed large M write Δ=3M/√log M. The first bound gives probability exp(−Ω(M)) for m≤M−Δ, since squared loss times log M is at least 4.5M. On the remaining range use w=√M and L≥8M/√log M: the gain M!/m! has log at most 3M√log M and the penalty is at least 4M√log M. Even multiplied by n, both exceptional probabilities are negligible.

## Verification

An exact labeled-cycle dynamic program and an independent enumeration of nonzero cycle multiplicities agreed on total count, the unnormalized J_n mean, and the unnormalized K_n mean for every n=1,…,70; the DP ran to n=120. The first totals agree with the source (1,1,4,7,26,181,652,3459,22780,265591,1546436 for n≥1). For n=120 the exact mean ratios divided by sqrt(n) are about 1.22577 and 1.55482, explaining why finite fits can appear to have different leading constants. The proof supplies the asymptotic, not extrapolation. A scoped search did not find an existing resolution of these two named OEIS-linked questions; no priority claim.

**Sharper logarithmic count.** The same evaluation sharpens the error to O(M/log M): when m≥M/2, split Σ M^(j/m)/j at m/2. For the first half, the convex chord on [0,1/2] gives at most H_M+√M. For the second half, bound 1/j≤2/m and sum the geometric progression backwards to get at most 2M/[m(1−exp(−log(M)/m))]=O(M/log M). For m<M/2 the earlier bound suppresses the total mass relative to 1/M! by exp(−Ω(M log M)). Summing and using the denominator bound gives log(n!/a_n)=log(M!)+O(M/log M). In terms of n this is (1/√2)√n log n + ((log 2−2)/√2)√n + O(√n/log n). No multiplicative asymptotic for the raw count follows from this error.

Independent audit: verified the two primary February notes, the residual extra-cycle lower bound even when the residual is exactly M, and both the large-deviation and sharpened logarithmic estimates. An independently written labeled-cycle recurrence reproduced the first eleven totals and ran through n=80. At n=80, E[J]/√n≈1.19195572 and E[K]/√n≈1.59800988. No finite computation is needed in the proof.
