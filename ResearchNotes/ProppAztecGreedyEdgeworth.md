# A first-order local Edgeworth expansion for Levine's greedy Aztec matching

Use the black-cell-first matching on an order-n Aztec diamond. Write N=n(n+1) for its number of black cells, and let Y_n be either the four direction counts (dimension d=4) or their sum (dimension d=1). Let μ_n=E Y_n and V_n=Cov(Y_n)/N. For an integer outcome m put x=(m−μ_n)/√N. Let g_V be the centered Gaussian density with covariance V.

There is a constant symmetric third-order tensor τ such that, uniformly for m in Z^d,

```text
N^(d/2) P(Y_n=m)
  = g_(V_n)(x)
    − (1/(6√N)) Σ_(i,j,k) τ_ijk ∂_i∂_j∂_k g_(V_n)(x)
    + O(N^(-1)).
```

Here τ_ijk is the limit of the joint third cumulant divided by N. The proof below gives an absolutely convergent lattice series and an O(n) error in the unnormalized third cumulant. The exact finite-board covariance is used in the leading Gaussian. In dimension one the formula is the ordinary centered Gaussian times 1 + τ H_3(x/√V_n)/(6√N V_n^(3/2)), where H_3(z)=z³−3z. The proof does not determine the sign or nonvanishing of the limiting tensor.

Sources: [Levine's conference question](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Published joint central limit theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyFluctuations.md) · [Published lattice local limit and frequency bound](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyLocalLimit.md) · [Féray, Méliot and Nikeghbali, Theorem 5](https://arxiv.org/pdf/1712.06841#page=4)

## Fixed-order cumulants cluster

Let X_H(z) be the bounded direction-indicator vector of black site z when the rule is restricted to H. In the scalar case use its coordinate sum, the matching indicator. Put X_H(z)=0 for black z outside H. Work in the rotated coordinates of the [variance expansion](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyBoundaryVariance.md). Use the maximum coordinate distance. The infinite process and the finite restrictions can be coupled with common independent black marks. The truncation of one outcome to radius 2r+1 uses only black marks within radius 2r and disagrees with the full outcome with probability at most b_r=min(1,8^r/(r+1)!).

Fix a cumulant order j≥2 and j black sites of diameter h>0, allowing repetitions. Join site indices when their centers are at distance less than h/(2j). The graph is disconnected because a path uses at most j−1 edges and so cannot connect a pair of distance h. With r=floor(h/(10j)), truncated mark sets in distinct components are disjoint since 4r<h/(2j). The joint cumulant of the truncated coordinates is zero by independence of two groups. The partition formula for cumulants and a union bound over the sites show that replacing the original variables by their truncated copies changes the cumulant by O_j(b_r). The proof also applies to a projection onto a real unit vector because each site's outcome is zero or a coordinate vector. The case h=0 has a uniform constant bound. For a fixed first site, the number of other site tuples of diameter at most h is O_j((h+1)^(2j−2)). Consequently the anchored sum of absolute cumulants converges uniformly in the domain, and every fixed cumulant of the overall scalar projection is O_j(N), uniformly over unit projections.

For j=3, define τ_ijk by anchoring coordinate i at a fixed black origin on the infinite lattice and summing the joint cumulant with coordinates j and k over all black positions. To compare the finite and infinite anchor sums, let a black anchor have minimum black-row depth d from the four faces. For partners within rotated distance d of the anchor, all their coordinate distances to the faces are at least d. Use common truncations of radius 2 floor(d/4)+1 for d≥2. Their agreement bounds each cumulant difference by O(b_floor(d/4)). For all remaining partner tuples the diameter is >d. The preceding clustering estimate bounds the total of their absolute cumulants by a summable function of d, for instance O((d+1)^4 b_floor(d/30)) after grouping by the floor and absorbing small d into the constant. The near-partner total has the same upper bound. Every depth has O(n) possible anchors. Multilinearity therefore gives

```text
cum((Y_n)_i,(Y_n)_j,(Y_n)_k) = N τ_ijk + O(n).
```

The symmetry of the finite tensors also gives symmetry of the limit.

## The characteristic function on the central region

Truncate all outcomes at R=ceil(30 log n/log log n) for sufficiently large n, and call the resulting sum Y_n^*. It has a dependency graph of maximum degree D−1=O(R²), since inputs to sites at distance greater than 4R are disjoint. The original and truncated vectors differ with probability at most N b_R=n^(−28+o(1)). For any fixed j≤4 and unit projection, their cumulants differ by O_j(N^(j+1)b_R). Indeed each raw moment of order k≤j differs by O(N^k N b_R), and the cumulant partition formula has factors whose degrees sum to j. This transfers the fixed-order bounds to the truncated vector for orders 3 and 4 and transfers the first two cumulants to the accuracy needed below.

For a unit projection U of Y_n^*, Theorem 5 of Féray, Méliot and Nikeghbali bounds |κ_j(U)| by N(2D)^(j−1) j^(j−2). Since j^(j−2)/j! ≤ e^j, the cumulant series converges on |z|<1/(2eD). The exponential of that series equals the moment-generating function there by analytic continuation from zero, which justifies using it at imaginary arguments. When |s|≤A√log n for any fixed A, substitute z=i|s|/√N and project in direction s. Terms of order j≥5 have total absolute value O(D^4 |s|^5/N^(3/2)), using a geometric series once 2eD |s|/√N≤1/2. Since D^4=o(√N), this is O(|s|^5/N). The fourth-order term is O(|s|^4/N) by the fixed-order bound. Centering the truncated characteristic function at the exact μ_n, and replacing its second and third cumulants by V_n and Nτ as above, gives

```text
log E exp(i s·(Y_n^*−μ_n)/√N)
 = −sᵀV_n s/2 + (1/(6√N)) Σ τ_ijk (i s_i)(i s_j)(i s_k)
   + O((1+|s|^5)/N).
```

The logarithm means the branch supplied by the series. The O(n) difference in the third cumulant produces O(|s|³/N) after normalization. The V_n have eigenvalues bounded above and bounded away from zero for large n by the published directional or scalar CLT covariance estimates. On the central region the cubic term is O(|s|³/√N) and the remainder tends uniformly to zero. Expanding the exponential leaves a characteristic-function error O(e^(−c|s|²)(1+|s|^6)/N) for the truncated vector. The difference between original and truncated characteristic functions is at most 2N b_R everywhere. Its integral over the central region is o(N^(-1)).

## Fourier inversion and the uniform error

The published shielded configurations give |E exp(i t·Y_n)|≤exp(−cN|t|²) for the whole fundamental cube [−π,π]^d. On changing variables to s=√N t, the portion |s|>A√log n contributes O(N^(-1)) if A is chosen large enough. The Gaussian and its cubic polynomial factor have tails of the same order. The integrated central-region error is O(N^(-1)) too, so Fourier inversion bounds the error uniformly over m. Inverting the cubic multiplier gives minus the third derivative of g_(V_n) because the inverse kernel uses exp(−i s·x). This proves the expansion.

The use of exact V_n matters at this error scale. A bulk covariance replacement can add a correction of order n^(-1), comparable to the skew term.

For scalar totals, the boundary variance expansion also gives a bulk-only form. With g=g_(σ²), the right-hand side is g(x)+N^(-1/2)[(V_B+V_W)g''(x)−(τ/6)g'''(x)]+O(N^(-1)), uniformly in x. Indeed V_n−σ²=2(V_B+V_W)/√N+O(N^(-1)); use ∂_V g_V=(1/2)∂_x²g_V and the uniform boundedness of the next derivatives with V in a compact positive interval. Centering still uses the finite mean, or the published mean expansion including its constant term.

## Finite checks

An exact dynamic program for the raw moments through degree four enumerates black orders and uniform white choices with denominator m! 12^m for m remaining black sites. A successful match adds one to the future count, so its moment update uses the binomial formula. A forced skip leaves the count unchanged. At order 1 both cumulants vanish. At order 2 κ_3=−7036828811/1088391168000 and κ_4=−525306066596881/4701849845760000. At order 3 the same calculation gives κ_3≈−0.09096 and κ_4≈−0.02241. These check the finite moment calculation, and do not establish the sign or nonvanishing of the limiting skewness. [Exact checker](./check-propp-aztec-greedy-edgeworth.cjs)

Priority for this application is unverified.
