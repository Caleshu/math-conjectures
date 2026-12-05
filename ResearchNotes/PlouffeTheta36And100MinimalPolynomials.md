# Plouffe's theta polynomials at 36i and 100i

Let Θ(τ) = θ₃(τ) with nome exp(πiτ). The degree-48 and degree-80 rows in Plouffe's appendix are the primitive minimal polynomials of Θ(36i)/Θ(i) and Θ(100i)/Θ(i), respectively. The proof uses an algebraic norm and a fixed-point integer certificate for vanishing, followed by Hensel lifting for irreducibility. Together with the eight companion certificates, this certifies all ten rows of the appendix. Priority for these two exact certifications remains unverified.

Sources: [Plouffe appendix, row 36 starts on PDF page 9](https://plouffe.fr/articles/polynomials%20for%20%20theta_3.pdf#page=9), [row 100 starts on PDF page 14](https://plouffe.fr/articles/polynomials%20for%20%20theta_3.pdf#page=14), [Nesterenko's polynomial and product](https://msp.org/cnt/2019/8-1/moscow-v8-n1-p07-p.pdf#page=5), [published odd index exact degrees](https://github.com/Caleshu/math-conjectures/blob/94bbb757a43aac0352baa172930b41f477c8829b/ResearchNotes/PlouffeOddThetaFactorization.md).

## The exact norm gap

Write n = 4m, m = p², with p = 3 or 5. Set U = p Θ(mi)/Θ(i), W = 2p θ₄(mi)/Θ(i) and V = 4p Θ(ni)/Θ(i). The even terms of the two theta series at mi give V = 2U + W. The previously certified minimal polynomial of U has degree 6 or 10 and is monic integral. Also U⁴ is a root of P_m(X,8).

At τ = i+1 we have Θ(i+1) = θ₄(i) = 2^(-1/4) Θ(i), using the theta inversion at i and Jacobi's identity. Likewise θ₂(i+1)⁴ = −θ₂(i)⁴, so the lambda input is −1. Since m is odd, Θ(m(i+1)) = θ₄(mi). Nesterenko's identity gives P_m(W⁴/8,−16) = 0. This yields a monic integer polynomial for W by multiplying by 8^ψ(m). Hence V is an algebraic integer and [Q(V):Q] is bounded by 6·4·12 = 288 or 10·4·30 = 1200.

At either τ = i or i+1, a root of the modular product is u² Θ((uτ+2v)/w)⁴/Θ(τ)⁴, with u w = m. Bound the numerator theta series in absolute value by Θ(iu/w) ≤ 1+√(w/u), using the Gaussian integral for the sum over positive indices. Thus each conjugate of U has modulus at most √u+√w ≤ p+1. For W, converting from W⁴/8 gives the bound 2(√u+√w) ≤ 2(p+1). Here Θ(i)>1 and |Θ(i+1)|>2^(-1/4). Every conjugate of V therefore has modulus at most R = 4(p+1).

Let F be the printed polynomial of degree h and leading coefficient a_h. Put Q(X) = (4p)^h F(X/(4p))/a_h. Check every coefficient division. Q is monic integral. Put M = Σ |Q_j| R^j and let D be the degree bound for V. If Q(V) were nonzero, its norm would be a nonzero integer and |Q(V)| ≥ M^(1−D). It suffices to show a strictly smaller rational upper bound on its absolute value.

## Integer fixed-point certificate

The checker performs all arithmetic for vanishing with integer scale S = 2^K. The main runs use K = 59,552 and 452,096. The up-front rational inequality confirms S is large enough for the respective norm gap with ample headroom. Here are error bounds for the particular implementation.

- Machin's identity computes π by the alternating arctangent sums at 1/5 and 1/239. Each retained summand is rounded to its floor in units of 1/S. The error per summand is less than one unit and each alternating tail starts below one unit. Each sum uses at most K terms, so the error in π is less than 2^28 units for K < 2^20.
- Halve the resulting argument s times, with s = 512, then evaluate the alternating series for the exponential at the negative reduced argument. The input error is less than two units. The argument is below 1/2, so the error in each Taylor term from recursing with rounding is less than two units. The first omitted term is below two units and there are fewer than K terms. Including input error gives fewer than 2^24 units. Each of the s squarings multiplies accumulated error by at most two and adds less than one unit since both numbers are in [0,1]. Thus the computed nome differs from exp(−π) by less than 2^(s+26) units.
- Both nomes are less than 1/16. In the theta sums include indices j with 4m' j² < K for m' = 1 and n. Each computed e-th power of the nome has error at most e times the input error plus e−1 units, as follows by unfolding its multiplication tree. Both the number of retained terms and their exponents are below 2^20. Each omitted theta tail has size below four units by geometric comparison. The fixed-point ratio for V uses a denominator at least 1 and a numerator theta sum below 2. All its errors, including the factor 4p and last division, total less than 2^(s+96) units.
- For the fixed-point Horner evaluation at the computed V, the error from truncating each multiplication is bounded by Σ R^j/S ≤ M/S. The error from the substituted argument is at most h M·2^(s+96)/S by the derivative bound on [0,R]. Both arguments are in this interval. The checker adds a generous (h·2^(s+96)+2)M units to the observed residual, multiplies by M^(D−1) and checks that the product is less than S. Thus exact vanishing follows.

The reported norm margins are 1,278 and 1,114 bits, measured as the binary lengths of the integer ratio of S to the inflated residual times M^(D−1). A separate replay with 256 halvings and scales 58,528 and 451,072 bits still passes with margins 510 and 346 bits.

## Irreducibility

For n = 36, reduce Q modulo 5 into four pairwise distinct irreducibles of degree 12. For n = 100, reduce modulo 13 into four pairwise distinct irreducibles of degree 20. The checker verifies the factorizations and the irreducibility of each factor by modular Frobenius and gcd. The four equal-degree factors explain why these primes cannot give a single-factor irreducibility certificate.

For each row lift all four factors simultaneously by Hensel's lemma. At each power of the prime, divide the product error by the current modulus and correct each factor modulo the prime using the inverse product of the other factors. The final product is checked. Lift to a modulus greater than 2·2^h Σ |Q_j|, which takes 64 and 73 lift steps from modulo the prime. Each coefficient of any monic integer factor is at most 2^h Σ |Q_j| by the Mahler measure bound and multiplicativity. A possible factor is then uniquely recovered by centering the lifted product of a nonempty proper subset of the four factors, and it suffices to use the seven subsets that omit a given factor because a rational factorization has a complementary factor. Check the coefficient bound and exact division for each. For 36 all seven fail the coefficient bound. For 100 two fail the coefficient bound and five give nonzero remainders. This proves rational irreducibility. Returning to F via the rational variable scaling preserves irreducibility, and its constant coefficient 1 makes it primitive.

[Standalone checker with all 130 signed source coefficients](check-plouffe-theta-36-100.cjs). From the repository root run `node ResearchNotes/check-plouffe-theta-36-100.cjs --replay`. All 130 signed coefficients matched an independent Poppler text extraction. The PDF page breaks at degrees 29/28 for the 36 row and 67/66 and 42/41 for the 100 row were visually checked.


## Complete appendix index

| Index n | Degree over Q | Certificate |
|---:|---:|---|
| 9 | 6 | [Odd-index certificates](PlouffeOddThetaFactorization.md) |
| 16 | 16 | [Exact duplication](PlouffeThetaDuplicationCertificates.md) |
| 25 | 10 | [Odd-index certificates](PlouffeOddThetaFactorization.md) |
| 36 | 48 | This note |
| 49 | 28 | [Odd-index certificates](PlouffeOddThetaFactorization.md) |
| 64 | 64 | [Exact duplication](PlouffeThetaDuplicationCertificates.md) |
| 81 | 54 | [Odd-index certificates](PlouffeOddThetaFactorization.md) |
| 100 | 80 | This note |
| 121 | 66 | [Odd-index certificates](PlouffeOddThetaFactorization.md) |
| 289 | 136 | [Degree-136 certificate](PlouffeTheta289MinimalPolynomial.md) |

These results concern the explicit multipliers in the supplement, not a new proof of the classical A000122 evaluation. Prior radical evaluations of some of the individual values are credited in the companion notes.

The [power-of-two degree theorem](PlouffeDyadicThetaDegrees.md) extends the 16 and 64 rows to every dyadic level.
