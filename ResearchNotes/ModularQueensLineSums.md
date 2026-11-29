# Constant line sums on a modular queens board

Let n,d≥2. On G=(ℤ/nℤ)^d call x+ℤv a queen line for v∈{−1,0,1}^d\{0}. Define

L = gcd(n, lcm(1,2,…,2^d−1)).

**Theorem.** An integer-valued array on G can have sum C on every queen line if and only if L divides C. A subset of G can meet every queen line in exactly C points if and only if 0≤C≤n and L divides C. Consequently G can be partitioned into n/L classes, each meeting every queen line in L points, and any partition into nonempty classes each having constant intersection with queen lines has at most n/L classes.

## Necessity

Let f be an integer-valued array with line sum C. Each direction gives a partition into n^{d−1} lines, so Σf=Cn^{d−1}. Use the character transform convention of Halberstam, Lee and Schildkraut. For any nonzero frequency ξ orthogonal to an attacking direction, the transform of f vanishes by averaging over that direction. This is their Lemma 3.1 with arbitrary C.

Fix k with 1≤k≤min(n,2^d−1) and choose distinct y₀,…,y_k from {0,1}^d. Let g be the integer array obtained by placing a unit at Σ_i α_i y_i for every composition with α_i≥0 and Σ_i α_i=n−k, counting multiplicities. Its total mass is binom(n,k). If ξ is orthogonal to none of the attacking directions, then z_i=exp(2πi⟨ξ,y_i⟩/n) are distinct n-th roots of unity. The transform of g is the coefficient of t^{n−k} in 1/∏_i(1−z_i t). This coefficient vanishes. Indeed ∏_i(1−z_i t) divides 1−t^n and the quotient has degree n−k−1. If k=n, there are n+1 variables, so such a good ξ cannot exist and the claim is vacuous at those frequencies. For k<n, comparing coefficients below degree n gives the stated vanishing directly.

Thus f*g is constant. Its value is C binom(n,k)/n and must be an integer. This extends the source's convolution step from prime k and C=1 to every k in the indicated range and arbitrary C.

For each prime p dividing n, choose a=min(v_p(n), floor(log_p(2^d−1))). If a≥1 take k=p^a. For 1≤j<k, v_p(n−j)=v_p(j), since v_p(j)<a≤v_p(n). Hence binom(n−1,k−1) is a p-adic unit, by its product formula. The identity binom(n,k)=(n/k)binom(n−1,k−1) then gives v_p(binom(n,k))=v_p(n)−a. The integrality condition forces p^a∣C. Combining the primes gives L∣C.

## Construction and sharpness

Put ℓ(x)=Σ_{i=0}^{d−1}2^i x_{i+1} mod n. For any direction v, the integer m=Σ_i2^i v_{i+1} satisfies 1≤|m|≤2^d−1. It is nonzero because its largest nonzero power of two exceeds the sum of all smaller powers. Set h=gcd(n,m). On a line in direction v, ℓ traverses a single residue class modulo h, taking each value in it h times. Since h divides L, each interval of C consecutive residues for C a nonnegative multiple of L at most n contains exactly C/h residues in every class modulo h. The set of points where ℓ lies in such an interval meets every line exactly C times. Taking C=L and using consecutive disjoint intervals partitions the board into n/L classes. An arbitrary integer multiple of L is the line sum of the corresponding integer multiple of this indicator. Each nonempty constant-intersection class meets every line in at least L points, proving the bound on the number of classes.

For example, on the three-dimensional board modulo 25, the least positive common line sum is 5, and the board admits a partition into five classes with five points from each class on every queen line. For C=1 the criterion recovers the known full-placement theorem.

## An equivalent polynomial identity in translations

This gives an algebraic formulation of the Fourier step, without dividing by a numerical Vandermonde. For y∈G let T_y act by translation on functions G→ℚ. These operators commute and T_y^n=I. For r=k+1 let h_{n−k} be the complete homogeneous polynomial of degree n−k in the T_{y_i}. The bialternant polynomial identity gives

Vandermonde(T_{y_0},…,T_{y_k}) · h_{n−k}(T_{y_0},…,T_{y_k})
= det(columns 1,T,…,T^{k−1},T^n) = 0.

The equality on the right uses identical first and last columns. This is a polynomial identity over the integers before substitution, so no operator division is required. The Vandermonde factors are differences of two translations by cube points, equivalently a translation times I−T_v for an attacking direction v. On the rational subspace W of arrays whose sum on every queen line is zero, I−T_v maps W into W and is injective. A T_v-invariant array is constant on each v-line, and zero sum forces each such constant to be zero. Thus the full Vandermonde is injective on W. The array h_{n−k}(T)f−C binom(n,k)/n has zero sum on all lines and is annihilated by the Vandermonde. It is therefore zero. This recovers the same integer divisibility condition by a polynomial in translations.

Williams's earlier degree-eight argument uses polynomials in coordinate values and their marginal sums. The translation identity above is a bridge between polynomial operations and the Fourier method from the recent paper. It does not assert that it recovers the individual terms of Williams's coordinate-polynomial identity. The degree-eight proof cited here is Williams, arXiv v3, Theorem 4.

## Verification and sources

Replayed 55,216 one-dimensional character-level line checks for d=2,…,6 and n=2,…,30 by explicit summation over the n line points. Independently checked for 954 (d,n) pairs that lcm_{1≤k≤min(n,2^d−1)} n/gcd(n,binom(n,k)) equals L, using exact integers. An independent replay also checked 187,612 construction line patterns and the arithmetic for all 124 pairs with $2\le d\le5$ and $2\le n\le32$. The proof covers all $d,n$ and does not depend on computation. The C=1 result and the character certificate are attributed to Halberstam, Lee and Schildkraut. The exact uniform-multiplicity statement is a derived extension. Literature priority for that extension is unverified.

- [Halberstam, Lee and Schildkraut, Modular n-queens in higher dimensions, Sections 1 and 3](https://arxiv.org/html/2611.14754)
- [Kada Williams, Torus Queen Independence v3, Section 3](https://arxiv.org/html/2404.18237v3#S3)

- [Related Research Lab question](../Conjectures/CanPolynomialSumArguments/)
