# Exact perfect-power exclusion for A000521 through index 20,000

For c(n)=[q^n]j(q), no c(n) is a perfect power for 0≤n≤20,000. The statement uses c(0)=744. The universal assertion remains open. This independently replays Sun’s reported range through 3,000 and the external range through 12,000 reported in an open Lean reduction, and extends the checked range by 8,000 indices. [Sun's original question](https://mathoverflow.net/questions/484846/on-the-coefficients-of-the-j-function) · [External finite range and conditional reduction](https://github.com/lefttosolve2/open-math-agents/pull/117438)

## Exact coefficient method

Let F(q)=Π(1−q^d). Then Δ=qF^24. The weight-12 identity 691E₄³=691E₁₂+432000Δ follows by matching constant and linear coefficients in the two-dimensional space. Since 691E₁₂=691+65520Σσ₁₁(n)q^n, this gives

    691qj = (691 + 65520Σσ₁₁(n)q^n)/(F³)^8 + 432000q.

Generate the numerator by a divisor sieve. For the sparse denominator use Jacobi’s cubic identity F³=Σ_{j≥0}(−1)^j(2j+1)q^{j(j+1)/2}. Eight triangular series divisions give the exact coefficients. Every final division by 691 is exact. An independent replay also compared the first 1,003 coefficients of qj, through c(1001), with the Lab companion’s direct E₄³ times partition-product recurrence. [Weight-12 identity](https://math.ou.edu/~kmartin/mfs/mfs.pdf#page=78) · [Published independent coefficient recurrence](https://github.com/Caleshu/math-conjectures/blob/747837aa3d79a7767a46366a4efcdf807029ff24/ResearchNotes/check-a000521-ratios.cjs)

## Exact power test

For x=c(n)>1, a perfect power has a prime exponent p and positive base at least 2, so p is less than x's bit length. Any such p divides the gcd of the valuations at primes through 31. A gcd of zero imposes no restriction. For surviving exponents, optional modular exclusions come from exhaustive residue sets at primes through 97 when p divides the modulus minus 1. The remaining cases use an integer Newton root from an upper bound. Both sides of the resulting root bracket are asserted before comparing powers. The checker includes exact powers 57^p and both adjacent integers for p=2,3,5,251.

Across 20,001 coefficients, small-prime valuations alone exclude 17,989. The modular stage discarded 2,565 coefficient/exponent pairs. Exactly 11,108 integer root checks remained, of which 6,280 were at indices above 12,000. No exact powers occurred. In this recorded run every square and cube was eliminated by the valuation and modular stages, including cases where all valuations at primes through 31 were zero. These filters are finite evidence across the stated range.

Run `node ResearchNotes/check-a000521-perfect-powers.cjs` to replay. See also the [structural valuation tests](A000521StructuralValuations.md) for all-index exclusions.
