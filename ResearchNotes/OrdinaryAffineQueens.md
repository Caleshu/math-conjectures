# Affine queens on the ordinary cube and in higher dimensions

Write [n] for {0,…,n−1}. Fix d≥2, n≥1, coefficients a∈(Z/nZ)^(d−1), and a constant c. Let S be the graph of z=a·x+c mod n, represented in [n]^d. It has n^(d−1) points.

## Exact criterion

The following are equivalent.

1. S is non-attacking on the ordinary board.
2. S is non-attacking on the toroidal board.
3. For each nonzero v∈{−1,0,1}^d, the residue F(v)=v_d−∑_(i<d) a_i v_i is relatively prime to n.

A toroidal attack is exactly a pair q and q+t v in S with t nonzero mod n. The equation describing S is preserved by this move precisely when t F(v)=0 mod n. The criterion follows, and a toroidal placement works on the ordinary board.

For the remaining implication, suppose some prime p divides n and F(v). Set t=n/p. If p=2, q and q+t v have ordinary coordinate gaps of 0 or t, so they attack in the ordinary board.

If p>d, iterate the step t v from any q∈S. All p points remain in S. For each active coordinate, the cyclic list takes exactly one step that wraps around the chosen representatives 0,…,n−1. This holds with either sign of the step, since the coordinate visits all p elements of one congruence class modulo t. There are at most d wrap events across the whole orbit. Some step therefore wraps in no coordinate, giving an ordinary attack with difference t v.

For odd p≤d, necessarily d≥3 and 2^(d−1)>p. Among the 2^(d−1) subset sums of a_1,…,a_(d−1) modulo p, two collide. Their indicator difference is some nonzero u∈{−1,0,1}^(d−1) with a·u=0 mod p. Choose x_i=t when u_i=−1 and x_i=0 otherwise. Both x and x+t u are in [n]^(d−1). Their represented heights agree because t a·u=0 mod n, so the two queens attack on the ordinary board.

The proof covers every offset. The n=1 case is immediate.

## Which orders admit an affine full placement

Equivalently, for every prime p|n the 2^d subset sums of the coefficients of F are pairwise distinct modulo p. Differences of distinct indicator vectors give precisely the nonzero vectors in {−1,0,1}^d up to orientation. Thus every p must exceed 2^d, since 2^d is not prime for d≥2. Conversely take a_i=2^i for 1≤i≤d−1. The nonzero signed sums of the d weights have absolute value in [1,2^d−1], so all such sums are units when every prime factor of n exceeds 2^d.

This gives the exact orders for affine graphs on the ordinary board. Halberstam, Lee and Schildkraut independently settle the possible orders for all full placements on the toroidal board, and discuss the still-open ordinary problems in §4. The elementary argument above shows any ordinary full placement at an order excluded by their theorem must use a height function that is not affine, even after permuting the coordinate axes. The same conclusion holds for reflection or permutation of axes because an affine graph transforms to an affine graph over some coordinate projection. [Halberstam, Lee and Schildkraut, 2026](https://arxiv.org/abs/2611.14754)

## Exact number of labeled affine placements in dimension three

The count is zero if gcd(n,210)>1. Otherwise it is

`n ∏_(p^e∥n) p^(2e−2) (p−7)(p−5).`

For p≥11 write z=ax+by+c. The unit criterion says a, b, a+b and a−b must avoid 0 and ±1 mod p. For fixed a outside {0,±1}, let T={0,±1}. Exactly the residues in T, a+T and −a+T are forbidden for b. The union has size 9 except for a∈{±2,±1/2}, where it has size 7. Indeed each shifted copy meets T in one residue at a=±2, and the two shifted copies meet in two residues at 2a=±1. Other pairwise intersections would require a or 2a to equal one of 0, ±1, ±2. The four exceptional a are distinct and cause no triple intersections for p≥11. There are therefore (p−7)(p−9)+4(p−7)=(p−7)(p−5) admissible pairs modulo p. Lifting the slopes modulo p^e multiplies by p^(2e−2). The Chinese remainder theorem combines slopes, and there are n independent offsets. Each set determines its affine coefficients and offset from the values at the origin and the standard unit vectors when n≥2. The formula also gives one set at n=1.

The checker directly classified 36,351 affine graphs by examining ordinary point pairs in dimensions 2 through 5. It agreed with the unit criterion in every case. At orders 11, 13 and 17 in dimension three the counts are 264, 624 and 2,040. The checker also compares the number-theoretic count with direct enumeration of slopes modulo 121, 143, 169, 221 and 242. This is an independent check of the count formula at prime powers and mixed orders. Run `node check-ordinary-affine-queens.cjs`. [Checker](check-ordinary-affine-queens.cjs)

## Scope and related work

The two ordinary-board questions in §4 concern arbitrary placements and stay Open. This proof does not decide whether every full ordinary placement at orders 11 or 13 is affine. Klarner’s classical construction and the corresponding unit condition for modular affine placements are standard, and Bell and Stevens discuss the sufficient ordinary construction in Theorem 20. Priority for the ordinary-to-toroidal equivalence and the exact affine cube count is unverified. [Bell and Stevens, Theorem 20](https://doi.org/10.1016/j.disc.2007.12.043) · [Lab ordinary Van Rees row](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/VanReesSObstruction) · [Lab eventual existence row](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/FullNonToroidalPlacements)

See [exact affine counts in dimensions four through six](./AffineQueensCounts456.md) for every torus side.
