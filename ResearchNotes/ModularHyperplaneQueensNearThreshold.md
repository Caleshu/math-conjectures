# Exact modular hyperplane-queen maxima near the subset-sum threshold

Let H_d(n) be the maximum number of cells in (Z/nZ)^d for which every signed nonzero projection v·x, v∈{−1,0,1}^d, is injective. Two cells are compatible exactly when the 2^d Boolean subset sums of the coordinates of their difference are distinct modulo n. A collision gives a signed projection equal on the two cells. Conversely every signed vector is a difference of two Boolean vectors.

## Odd side lengths just above 2^d

Let n=2^d+r be odd, with r>0, and let p be the least prime factor of n. Then H_d(n)≥p. If p>r, then **H_d(n)=p**.

For the upper bound, let q be any divisor of n with q>r. Suppose two compatible cells agree in some coordinate modulo q. Toggling that coordinate pairs the Boolean subsets without changing their sums modulo q. Hence the number of occupied residues modulo n in every class modulo q is even, since the subset sums were distinct modulo n. Each class has odd size n/q, so each is missing at least one residue. There are only r missing residues in total, contrary to q>r. Thus every coordinate of the placement is injective modulo q and H_d(n)≤q. In particular take q=p if p>r. Equivalently, each coordinate of every compatible difference has gcd with n at most r.

For the lower bound, take t(1,2,4,…,2^(d−1)) modulo n for t=0,…,p−1. The Boolean sums of the binary powers are the integers 0 through 2^d−1, distinct modulo n. The difference of any two t values is a unit modulo n, so multiplying all these sums by that difference preserves distinctness. This works for every n≥2^d, including even n.

This gives the least-prime-factor formula for every n=2^d+1 and every n=2^d+3, since no such latter n is divisible by 3. It also proves impossibility at board sizes where the prime-factor bounds quoted in the original paper leave a gap. At d=9 and n=529=2^9+17=23², the exact maximum is 23. Here 23>2d but 23<2^d. At d=11 and n=2059=2^11+11=29·71, the exact maximum is 29. At d=32 and n=2^32+1=641·6700417, the exact maximum is 641. The checker directly verifies all 9,841 signed projections up to sign of the explicit 23-point placement at n=529 and verifies the Fermat factorization and primality of both factors. [Problem in Halberstam, Lee and Schildkraut, §4](https://arxiv.org/pdf/2611.14754#page=6) · [Nudelman’s 1995 paper](https://doi.org/10.1016/0012-365X(94)00161-5)

## The exact boundary n=2^d

The maximum is **2**, and there is a short description of all compatible differences. The Boolean sums of any compatible difference a exhaust the entire residue ring. For every j=1,…,d and any primitive 2^j-th root ζ, the sum of ζ raised to the subset sums is 0. Factoring that sum gives ∏ᵢ(1+ζ^(aᵢ))=0. Thus one coordinate satisfies aᵢ≡2^(j−1) modulo 2^j. The requirements for different j use different coordinates, so their 2-adic valuations are exactly 0,…,d−1. Conversely, a nonzero signed sum of such coordinates has a unique term of lowest valuation, so it cannot vanish modulo 2^d.

Every pair of compatible cells therefore has parity vectors differing in exactly one coordinate. Three such pairwise parity vectors cannot exist because the binary cube has no triangle. The origin and the binary-powers vector attain 2. There are d!·2^(d(d−1)/2) compatible differences, and n^d times that number divided by two unordered maximum placements. The checker confirms the difference count for dimensions 2, 3 and 4.

## A divisor bound for other board sizes

The same counting argument gives a code bound. Let n ≥ 2^d, r=n−2^d, and q divide n. If two points agree modulo q on ℓ chosen coordinates, toggling any subset of those coordinates partitions the Boolean subsets into orbits of size 2^ℓ. Each residue class modulo q thus contains a multiple of 2^ℓ occupied residues modulo n. Therefore at least q·((n/q) mod 2^ℓ) residues are missing. If this quantity exceeds r, projection onto any ℓ coordinates modulo q is injective and H_d(n) ≤ q^ℓ. For example, every even n<2^(d+1) gives H_d(n)≤2^d by taking q=2 and ℓ=d; this supplies the upper bound for the exact n=14 cube. A board with 2≤n<2^d has maximum one directly from the distinct-subset-sum condition.

## Small three-dimensional checks

The exact maxima at n=7,…,15 are 1, 2, 3, 4, 11, 6, 13, 8 and 9. These were computed by translating one cell to the origin, listing all compatible differences and then searching maximum cliques of the resulting finite graph. The search orders candidate vertices by a greedy proper coloring, which supplies a valid upper bound on the clique size in each prefix. Each resulting witness is separately checked directly in every signed projection. There is also a short upper bound for n=14: all points must reduce to distinct parity vectors, because a pair with the same parity has differences twice a vector mod 7 and then its eight subset sums cannot all be distinct mod 14. The 8-point witness in the checker meets this bound.

The values at n=10, 12 and 15 are finite computations. These formulas do not settle the open d=3, n=49 case or the full classification of all board sizes. Priority for the near-threshold formulas is unverified. [Lab’s active row](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/ClassifyingBoardSizesAdmit) · [Checker](check-hyperplane-queens-near-threshold.cjs)
