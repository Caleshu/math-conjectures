# Intermediate-frequency bound from contiguous singleton blocks

Let N be the total word length, R the number of copies of nonsingleton letters, and φ(t) the characteristic function of the tournamented major index of a uniform word. For absolute positive c and t₀, if R+1≤N/8 and 0<|t|≤t₀, then

|φ(t)| ≤ exp[−c N t² min(|t|^(−2/3), N/(R+1))].

In particular, for singleton tournaments this gives exp(−c N |t|^(4/3)) once |t|≥C N^(−3/2), extending the fixed-pair estimate exp(−c N t²) at small intermediate frequencies. It gives uniform decay once |t|≫N^(−3/4), but leaves a gap down to the scale N^(−1) for regular singleton tournaments.

## Block lemma

Writing T for any tournament on m≥2 letters, let B_T count backward arrows in a uniform permutation and v=Var B_T. The clock decomposition in SparseLimit.md gives m(m−1)/24≤v≤C₀m³ and E[(B_T−E B_T)^4]≤C₁v² uniformly. For the latter, the fourth moment of the linear independent sum is O((Σ d_i²)^2). Expanding the fourth power of the bounded, degenerate quadratic sum, any term with a vertex appearing just once vanishes by conditioning on its clock. Four edges therefore occupy at most four vertices in every surviving summand, so their contribution is O(m⁴). Combine these by the fourth-power triangle inequality and the variance lower bounds. For X=B_T−B_T' with an independent copy, E X²=2v and E X⁴≤C₂v². Since cos x≤1−x²/2+x⁴/24, one gets |E exp(itB_T)|²=E cos(tX)≤1−v t²/2 whenever t²v≤c₀. Hence |E exp(itB_T)|≤exp(−c₁ t²m²) for |t|m^(3/2) bounded by a sufficiently small absolute constant.

## Conditional factorization

Partition the positions into floor(N/m) consecutive full blocks of length m. Freeze the word outside the blocks containing only singleton letters, and within those blocks reveal their unordered sets only. This partitions words into classes: block membership is unchanged by all internal permutations. Conditional on a class the unrevealed permutations are independent and uniform. The part of the statistic contributed by pairs from different blocks, or by a singleton and any letter outside its block, is unchanged by these permutations because the filtered two-letter words retain the same relative orders. Thus the conditional characteristic function is a unit phase times one singleton-tournament factor for each clean block. There are at least floor(N/m)−R clean blocks. Choose m=max(2, floor(min(δ|t|^(−2/3), N/[2(R+1)]))) with δ small and t₀ so small that δ|t|^(−2/3)≥2. Then m≤N/[2(R+1)], giving at least N/(2m) clean blocks; and |t|m^(3/2)≤δ^(3/2). Multiply the block lemma bounds and apply the triangle inequality over classes. Combined with the adjacent-pair estimate exp(−c K t²) on t∈[−π,π], this confines the remaining lattice Fourier problem to lower frequencies, not a local limit theorem or an adjacent-coefficient sign result.

Literature guard: the [tracked major-only problem](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open. No priority claim.
