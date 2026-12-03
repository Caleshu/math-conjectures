# All-orders valuation tests for perfect powers in A000521

Write c(n)=[q^n]j, so c(0)=744. These are structural exclusions and exact congruences for the indexed sequence. The general perfect-power question remains open. [Sun’s original problem](https://mathoverflow.net/questions/484846/on-the-coefficients-of-the-j-function)

## A multiplicative test at 7, and a combined test at 5 and 7

Hans-Fredrik Aas’s congruence (1.8), for a≥1 and gcd(m,7)=1, is

    c(7^a m) ≡ −7^a 5^(a−1) m σ₃(m)  (mod 7^(a+1)).

Thus v₇(c(7^a m))=a if and only if σ₃(m) is nonzero modulo 7. Factor m=∏p^e. Each σ₃(p^e) is Σ_{j=0}^e (p³)^j, and p³ is ±1 modulo 7. If p³=1, its factor is nonzero exactly when e≠6 modulo 7. If p³=−1, its factor is nonzero exactly when e is even. When both tests hold at all factors, a perfect-power exponent must divide a. In particular every such value at a=1 is excluded, including c(7s²) for every positive squarefree s coprime to 7. For n=7p with p prime other than 7, the obstruction applies exactly when p≡1,2,4 modulo 7. This last statement concerns the v₇=1 obstruction. [Aas, equation (1.8)](https://www.mscand.dk/article/download/10727/8748#page=2)

For a≥1, let n=25·7^a s² with squarefree s coprime to 35. Then the same factor test gives v₇(c(n))=a. Aas’s (1.7), now with the power of 5 equal to 2, gives v₅(c(n))=3 whenever σ₁(7^a s²) is nonzero modulo 5. For any prime p|s, 1+p+p² is nonzero modulo 5 because there is no element of order 3 and p≡1 gives 3. The 7 factor gives Σ_{j=0}^a 2^j≡2^(a+1)−1 modulo 5, zero exactly at a≡3 (mod 4). Therefore c(25·7^a s²) is never a perfect power when a≠3 modulo 4 and 3∤a. The two valuations then have gcd 1. These are direct consequences of Aas, with no novelty claim about the original congruences. [Aas, equation (1.7)](https://www.mscand.dk/article/download/10727/8748#page=1)

## A mod-4 reduction for the other potentially odd progression

Let P(q)=∏_{d≥1}(1−q^d) and A(q)=P(q)^2/P(q²). The product factors in A are (1−q^d)/(1+q^d). Modulo 4, multiplying them leaves 1+2Σ_{d,k≥1} q^(dk), which equals 1+2Σ_{r≥1}q^(r²) since a number has an odd number of divisors exactly when it is a square. It follows that A^−3≡A modulo 4. Also P(q)^4≡P(q²)^2 modulo 4 by the single-variable binomial identity (1−X)^4≡(1−X²)^2.

Using E₄≡1 (mod 4) and applying that binomial identity twice gives qj≡P(q⁴)^−6 (mod 4). Extracting the even powers in P(q)^−6=P(q²)^−3 A(q)^−3, and halving the exponents, gives P(q)^−3 A(q²) modulo 4, because the even-indexed squares are (2r)². Substitute A(q²)=P(q²)^2/P(q⁴) and apply the binomial identity again to get P(q)/P(q⁴). Therefore for every h≥1,

    c(8h−1) ≡ [q^h] P(q)/P(q⁴)   (mod 4).

This complements the Lab’s quadratic-form criterion for c(8h+3). The other progressions have c(n)≡0 modulo 4. In particular any coefficient congruent to 2 by the formula is excluded from all perfect powers. A coefficient congruent to 3 excludes every even power. The formula reduces the residue to Euler’s pentagonal coefficients convolved with ordinary partitions on multiples of four. Its priority is unverified. [Earlier Lab criterion](https://github.com/Caleshu/math-conjectures/blob/eaec2dd3e138b2e0e9d17102f9b8b1e7d1758456/Conjectures/A000521CoefficientsModularFunction/research/2026-12-02-run-0f7d3399.md)

## Exact checks

The companion checker regenerated coefficients through c(20000). It matched all 2,857 eligible mod-7 congruences, all 4,000 eligible mod-5 congruences, and all 2,500 mod-4 formulas. The a=1 criterion excluded 666 coefficients. For h=1 through 2,500 the latter formula gave 608 residues equal to 2. These counts validate the formulas on a finite range. The arguments above hold without an index cutoff.

Run `node ResearchNotes/check-a000521-valuations.cjs` to replay. The [exact search through index 20,000](A000521PerfectPowersThrough20000.md) is separate finite evidence.
