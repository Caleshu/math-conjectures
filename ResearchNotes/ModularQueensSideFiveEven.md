# Side-five modular queen packings in every even dimension

Write Q_d(5) for the maximum number of nonattacking queens on (ℤ/5ℤ)^d and χ_d(5) for the chromatic number of the attack graph. For every m≥1,

Q_{2m}(5)=χ_{2m}(5)=5^m.

There are at least 10^((5^m−1)/4) distinct maximum subsets in any fixed pairing and ordering of coordinates. Each of these subsets tiles the board under translations and gives an optimal coloring. The construction includes nonaffine maximum subsets for m≥2. Moreover, every maximum subset, including ones outside this construction, is uniformly distributed under every nonzero signed sum of the coordinates.

## Upper bound from the pentagon

For distinct points on the side-five board, a pair attacks exactly when all nonzero coordinate differences have the same cyclic absolute value, either 1 or 2. A nonattacking pair therefore differs by cyclic distance 2 in at least one coordinate. In graph terms, a nonattacking set is an independent set in the strong power of the pentagon C₅.

For completeness, use the orthonormal representation from Lovász's pentagon argument. Put c=1/√5, θ=2π/5, and u_j=(√c, √(1−c) cos(jθ), √(1−c) sin(jθ)) for j modulo 5. These are unit vectors. The inner product for cyclic distance 2 is c+(1−c)cos(4π/5)=0. Tensor these vectors in the d coordinates. The tensors U_x for a nonattacking set S are pairwise orthogonal. Their squared inner products with E=e₀^{⊗d}, where e₀=(1,0,0), all equal c^d. Bessel's inequality proves |S|≤c^(−d)=5^(d/2). This is an application of the classical pentagon bound to the modular queen graph.

## Constructions and optimal colorings

Write coordinates in ordered pairs (x_i,y_i) for i=1,…,m. For each prefix p=(x₁,…,x_{i−1}), choose a_i(p)∈{2,3} and b_i(p)∈ℤ/5ℤ independently. Set y_i=a_i(p)x_i+b_i(p). All x∈(ℤ/5ℤ)^m are used.

For distinct x and x′, take the first coordinate i where they differ. The prefix is the same. The coordinate pair differences are t and a_i(p)t with t≠0, so their cyclic absolute values differ. This certifies nonattack for the two board points. Thus the set has size 5^m and attains the bound.

Every distinct set of locally chosen affine rules gives a different subset. For each prefix, recover the rule by comparing y_i at two values of x_i. This counts 10^(1+5+⋯+5^(m−1)) subsets in the construction. A slope a₂(x₁) that changes with x₁ gives a nonaffine map and hence a nonaffine graph. Shifting the full y vector by each of the 5^m choices of offset partitions the board into translates of any one of these maximum subsets. The independence bound forces at least 5^m colors, so the coloring is optimal.

## Equality is equivalent to uniform signed marginals

Let S be any maximum set in dimension d=2m. Equality in Bessel implies that E lies in the orthogonal span of its U_x and E=c^(d/2)Σ_{x∈S}U_x. For a nonzero r∈{0,±1}^d, contract this identity using the tensor product of e₀ at coordinates with r_i=0 and the complex linear form (u₁,u₂)↦u₁+i r_i u₂ on the last two components at coordinates with r_i≠0. The left side vanishes. The right is a nonzero constant times Σ_{x∈S} exp(2πi r·x/5), so that character sum is zero. Multiplication by 2 on the full board is a graph automorphism. Applying the same argument to 2S proves the vanishing at 2r. The negative frequencies also vanish, so every nontrivial character of r·x has zero sum. Fourier inversion on ℤ/5ℤ gives exactly 5^(m−1) points in each residue of r·x.

Conversely, suppose a nonempty nonattacking set is uniform under every nonzero signed sum. As above, every nonconstant contraction from the tensor product of the three coordinate forms (the first coordinate and the two complex forms on the last two coordinates) vanishes on Σ U_x. These forms are a basis of the dual of the complexified tensor space. Hence Σ U_x=|S|c^(d/2)E. Taking squared norms and using pairwise orthogonality gives |S|=|S|²c^d, so |S|=5^(d/2). In particular no nonempty nonattacking set in odd dimension has all these uniform marginals.

For odd d≥3, the published seven-point cube and paired products give 7·5^((d−3)/2)≤Q_d(5)≤floor(5^(d/2)). The odd-dimensional classification is unresolved here.

## Checks and sources

Checked 203,060 pair differences in explicit triangular examples of dimensions 2, 4, 6 and 8. Also checked all 816 signed-form marginal distributions for those examples in dimensions 2, 4 and 6. These are corroborations of the proofs. Literature priority for applying the pentagon bound and the structural conclusions to side-five modular queens remains unverified.

- [László Lovász, On the Shannon Capacity of a Graph (1979)](https://people.orie.cornell.edu/miketodd/cornellonly/or637/lovshannon.pdf)
- [Halberstam, Lee and Schildkraut, Modular n-queens in higher dimensions, Section 4](https://arxiv.org/html/2611.14754#S4)
- [Prior exact small-board note and side-five cube](ModularQueensSmallBoards.md)
