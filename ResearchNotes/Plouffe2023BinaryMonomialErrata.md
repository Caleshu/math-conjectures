# Four monomial approximations in Plouffe's 2023 appendix

In Simon Plouffe's May 4, 2023 English appendix, four binary sequences are assigned pure exponential values. Each listed value is the contribution of the first 1 when the first listed coefficient starts at exponent zero and the base is e^(2π). Every series has another 1, so the purported closed form is strictly too small in that convention. The May 2023 appendix covers both e^π and e^(2π) and describes 64-decimal working precision in the introduction (PDF pp. 1–2). The appendix presents these as experimental formulas. The conclusion below is that they cannot be exact, not that the displayed approximations are useless. [Appendix, p. 1](https://plouffe.fr/articles/The%20numbers%20in%20base%20exp_pi.pdf#page=1) · [p. 244](https://plouffe.fr/articles/The%20numbers%20in%20base%20exp_pi.pdf#page=244) · [p. 245](https://plouffe.fr/articles/The%20numbers%20in%20base%20exp_pi.pdf#page=245)

Let t=e^(-2π) and G_a(t)=Σ_(n≥1) a(n)t^(n−1). The following lower bounds use only the two indicated coefficients.

| Sequence | Witness indices n with a(n)=1 | Printed value | Positive lower bound for the error G_a(t) minus the printed value |
|---|---|---|---|
| A304570 | 19 and 49 | t^18 | ≥ t^48 > 0 |
| A305821 | 25 and 55 | t^24 | ≥ t^54 > 0 |
| A305892 | 25 and 55 | t^24 | ≥ t^54 > 0 |
| A318880 | 6 and 30 | t^5 | ≥ t^29 > 0 |

## Coefficient certificates

- A304570 lists a triangle by rows with index n(n−1)/2+k at position (n,k). The positions (6,4) and (10,4) qualify because 4 divides 6² and 10² and divides neither 6 nor 10. [A304570](https://oeis.org/A304570)
- A318880 records whether the proper unitary-divisor sum enters a cycle. The unitary-divisor sums give 6→6 and 30→42→54→30. For example, the full sum for 54=2·27 is (1+2)(1+27)=84 and the proper sum is 30. [A318880](https://oeis.org/A318880) · [A003062](https://oeis.org/A003062)
- For A305821, the composite integers 25=5² and 55=5·11 encode x⁴+x³+1 and x⁵+x⁴+x²+x+1. Reversing bit order replaces each polynomial by its reciprocal and preserves irreducibility.
- For A305892, the Stern recurrence B_(2m)=x B_m, B_(2m+1)=B_m+B_(m+1), B_0=0 and B_1=1 yields B_25=1+2x+3x²+x³ and B_55=1+3x+4x²+2x³+x⁴. [Klavžar, Milutinović and Petr](https://users.fmf.uni-lj.si/klavzar/preprints/SternPolyProofs-scan.pdf)
- All four polynomials are monic of degree at most five. Over F₂, each has remainder 1 on division by x and x+1. Their remainders modulo x²+x+1, in the order A305821(25), A305892(25), A305821(55), A305892(55), are x, x+1, 1 and 1. The only monic irreducible polynomials of degrees one and two over F₂ are the three tested divisors. A reducible polynomial of degree at most five has an irreducible factor of degree at most two. Gauss's lemma gives irreducibility over Q.

## A check independent of base and offset conventions

For 0<u<1/2, the map from binary sequences to Σ_(n≥0) a(n)u^n is injective. At the first difference m, the leading difference has magnitude u^m and all later terms have total magnitude at most u^(m+1)/(1−u)<u^m. This proves that a binary input with at least two ones cannot give the value of a single monomial. Use u=e^(-π) or u=e^(-2π). All four printed numbers are monomials in either u, and both ways of placing a(1) preserve at least two 1s.

The two polynomial sequences also have different exact sums for either u and either common offset. At n=65=5·13 the binary polynomial is x⁶+1=(x²+1)(x⁴−x²+1), while B_65=1+2x+x²+x³+x⁴+x⁵. B_65 modulo 2 has remainders 1, 1 and x against the same three divisors, so a_305821(65)=0 and a_305892(65)=1. Injectivity suffices even without identifying their first difference.

The four cases are from the May 2023 appendix. The checked source is distinct from the September 2025 arXiv appendix. The original sequence definitions supply the counterexamples. The [standalone checker](./check-plouffe-2023-monomials.cjs) replays the given coefficient certificates. No priority claim is made.
