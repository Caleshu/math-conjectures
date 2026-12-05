# Exact degrees of the theta ratios at every power of two

For k ≥ 1, let r_k = θ₃(2^k i)/θ₃(i), using the nome e^(πiτ). Its degree over Q is d_k = 2^k for even k and 2^(k+1) for odd k. The prime 2 is totally ramified in the degree-d_k field, and every conjugate has 2-adic valuation −(2k+1)/4. The primitive minimal polynomial with positive leading coefficient has leading coefficient 2^[d_k(2k+1)/4] and constant coefficient 1. Thus the two published Plouffe rows at k=4 and 6 are instances of the same theorem. At k=5 and 7 the ratios at 32i and 128i have degrees 64 and 256. The ratio for k=0 is 1.

The standard theta duplication and inversion identities are the only analytic inputs. Targeted searches found general algebraic-dependence work but no verified priority for this degree theorem. [DLMF theta identities](https://dlmf.nist.gov/20.7) · [Elsner–Tachiya, related algebraic dependence](https://arxiv.org/abs/1603.04528) · [Plouffe’s 16 and 64 certificate](https://github.com/Caleshu/math-conjectures/commit/334c6128c3a0af15906b606af34a19d6f9bd58a7)

## The duplication tower

Define A_k = 2^k θ₃(2^k i)²/θ₃(i)² and B_k = 2^k θ₄(2^k i)²/θ₃(i)². Jacobi inversion at i gives θ₂(i)=θ₄(i), so A₀=1 and B₀=1/√2. The theta duplication identities give

- A_(k+1) = A_k + B_k.
- B_(k+1)² = 4 A_k B_k, with B_(k+1)>0 at the given real place.
- A_k = A_(k−2) [1 + B_(k−1)/(2 A_(k−2))]² for k≥2, by the first two recurrences.

Put K_j = Q(B₀,…,B_j). Then A_k ∈ K_(k−1) and [K_j:Q] ≤ 2^(j+1). The recurrences make all these numbers integral after inverting 2.

## Reduction at 5 proves that A_k generates K_(k−1)

Fix a prime above 5 in K_(k−1), and let a_j and b_j denote the reductions. Put F_j = F₅(b₀,…,b_j). The initial b₀²=1/2 is nonsquare in F₅, so F₀=F₂₅. The norm of b₀ to F₅ is −1/2, a nonsquare, so b₀ is itself a nonsquare in F₀.

Inductively suppose b_j is a nonsquare in F_j and [F_j:F₅]=2^(j+1). The element a_j is a square in F_j. It equals 1 when j=0 and lies in the subfield F_(j−1) when j≥1, so a nonzero a_j is a square in its quadratic extension. Nonvanishing also follows from a_j=a_(j−1)+b_(j−1), since b_(j−1) generates its quadratic extension for j≥2, and a₁=1+b₀ cannot vanish. The radicand 4a_jb_j is nonsquare. Its square root b_(j+1) therefore generates the next quadratic extension. Its norm is −4a_jb_j, which is nonsquare because −1 is square. So b_(j+1) is nonsquare as well.

For k≥2, a_k=a_(k−1)+b_(k−1) lies outside F_(k−2), the unique maximal proper subfield of F_(k−1). For k=1, a₁=1+b₀ already generates F₂₅. Thus the residue degree of A_k over F₅ is exactly 2^k. The minimal polynomial of A_k is 5-integral and has degree at least the residue degree. The tower bound gives equality, so Q(A_k)=K_(k−1). The same argument works for every prime ℓ≡5 mod 8, where 2 is nonsquare and −1 square.

## The odd square root doubles the degree

With v₂(2)=1, at every embedding into an algebraic closure of Q₂, v₂(B₀)=−1/2 and v₂(A₁)=−1/2. For j≥1, induction gives v₂(A_j)=−1/2 and v₂(B_j)=3/2−3/2^(j+1). The term B_j is always of higher valuation, so adding it leaves v₂(A_(j+1)) unchanged. Since the denominator of v₂(B_j) in lowest terms is 2^(j+1), the ramification index at 2 of K_j is at least 2^(j+1), and the degree bound gives equality. For j=0 the same conclusion follows from B₀.

For even k, the displayed square-class identity gives that A_k is a square in K_(k−1), by descending to A₀=1. For odd k, it gives the square class of A₁. In K₀ the norm of A₁=1+B₀ is 1/2, a nonsquare rational, and the norm of A₁/B₀=1+√2 is −1. Thus A₁ is nonsquare in K₀ and remains nonsquare in K₁=K₀(√B₀). For j≥2, if A₁ first became square in K_j, it would have the square class of A_(j−1)B_(j−1) over K_(j−1), since K_j is obtained by adjoining a square root of that element. But the valuation of A₁/[A_(j−1)B_(j−1)] in the normalized valuation of K_(j−1) is −2^j v₂(B_(j−1)), which is odd. This is impossible for a square.

Since A_k=2^k r_k² and √2 already lies in K_(k−1), the degree of r_k is exactly 2^k when A_k is square and twice that when A_k is nonsquare.

For k even the primitive minimal polynomial reduces irreducibly at every prime ℓ≡5 mod 8, since the reduction of r_k² has degree d_k. For odd k≥3 it reduces to two distinct factors of degree 2^k there. Indeed the square-class identity shows a_k is square in F_(k−1): its k−2 term is in the previous field and therefore a square. Both roots have degree 2^k and cannot be conjugate over F_ℓ because a_k generates F_(k−1). For k=1 the norm of a₁ to F_ℓ is 1/2, a nonsquare. Division by the factor 2^k can be done via its square root, since √2 already belongs to F₀, so the degree-4 polynomial at k=1 stays irreducible.

## Total ramification at 2

The odd square class argument also works after any finite unramified base extension E/Q₂. Indeed the valuations already proved give [E(B₀,…,B_j):E]=2^(j+1), with full ramification index, because v₂(B_j) still has denominator 2^(j+1) and E has value group Z. At the first two steps, use the norms 1/2 and −1 from E(B₀) to E. Neither is a square in E: 1/2 has odd valuation, and if x²=−1 then (x−1)²=−2x forces v₂(x−1)=1/2. For subsequent steps the same normalized odd valuation obstructs the required square class. Thus the degree of r_k over E is d_k for every such E. If Q₂(r_k) had a nontrivial maximal unramified subextension, taking it as E would lower this degree. Therefore Q₂(r_k)/Q₂ has full ramification index d_k. Its degree equals the global degree, so the prime 2 is totally ramified in Q(r_k).

## Leading and constant coefficients

At any prime away from 2, both A₀+B₀ and A₀−B₀ are units because their product is 1/2 and each factor is integral. The equality A_j²−B_j²=(A_(j−1)−B_(j−1))² shows each A_j±B_j is a unit at all such primes. Hence r_k is a unit away from 2. Its conjugates all have 2-adic valuation v₂(r_k)=−(2k+1)/4 by the formula for A_k. Each rational elementary symmetric coefficient is therefore integral away from 2 and has denominator dividing 2^E, with E = d_k(2k+1)/4. The norm has absolute value exactly 2^(−E), which forces the primitive positive leading coefficient to be 2^E and the constant coefficient to have absolute value 1. The least positive integer c such that c r_k is an algebraic integer is 2^(floor(k/2)+1).

The constant coefficient is positive. The degree is even, so its sign is the sign of the norm of r_k. For odd k the relative norm to K_(k−1) is −A_k/2^k, and [K_(k−1):Q] is even. For k≥2 the relative norm of A_k to K_(k−2) is A_(k−1)²−B_(k−1)²=(A_(k−2)−B_(k−2))², giving a positive absolute-field norm. At k=1 the norm of A₁ is 1/2. For even k the relative norm of √A_k from K_(k−1) to K_(k−2) is A_(k−2)−B_(k−2), using the square-root identity above with B_(k−1) conjugated to its negative. For k≥4 the norm of this difference from K_(k−2) to K_(k−3) is (A_(k−3)−B_(k−3))². At k=2 the norm of A₀−B₀ is 1/2. Division by 2^(k/2) preserves positivity.

For example, at k=1 the primitive polynomial is 8X⁴−8X²+1; at k=2 it is 32X⁴−64X³+48X²−16X+1. For k=4 and 6 the leading powers are 2^36 and 2^208, exactly the printed leading coefficients. For k=1 through 7 the degrees are 4, 4, 16, 16, 64, 64, 256. The standalone finite-field check verifies the tower through k=7 using exact Frobenius and Euler tests. A floating-point comparison of the duplication recurrence with the defining theta series is only a secondary convention check, with maximum difference 1.12e−16. [Checker](check-plouffe-dyadic-theta.cjs). Run `node ResearchNotes/check-plouffe-dyadic-theta.cjs`. The finite check is illustrative; the result for all k follows from the proof.

The [field and prime-splitting companion](PlouffeDyadicThetaFields.md) identifies the multiplier fields and gives residue degrees at every odd prime.
