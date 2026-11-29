# A000332: Adamson’s generating-function product

<!-- Curated status correction. Future MathResearchLab exports belong in MathResearchLab.md. -->

**Status:** Verified identity (reference). The finite product telescopes in every base b≥2, and the coefficients stabilize. The initial coefficients are 1, 5, 15.

[Proof notes, sources and verification.](../../ResearchNotes/OEISResolvedClaims.md)

## Statement

Original wording (verbatim from the source):

```latex
From Gary W. Adamson, Feb 06 2017: G.f.: Starting (1, 5, 14, ...), x/(1-x)^5 can be written as (x * r(x) * r(x^2) * r(x^4) * r(x^8) * ...) where r(x) = (1+x)^5; as (x * r(x) * r(x^3) * r(x^9) * r(x^27) * ...) where r(x) = (1+x+x^2)^5; as (x * r(x) * r(x^4) * r(x^16) * r(x^64) * ...) where r(x) = (1+x+x^2+x^3)^5; ... (as a conjectured infinite set).

Lean (formal-conjectures):
theorem main : ∀ b : ℕ, 2 ≤ b →
    Tendsto
      (fun N : ℕ => (PowerSeries.X : PowerSeries ℤ) *
        ∏ i ∈ Finset.range N,
          (∑ j ∈ Finset.range b, (PowerSeries.X : PowerSeries ℤ) ^ (j * b ^ i)) ^ 5)
      atTop
      (𝓝 ((PowerSeries.X : PowerSeries ℤ) * (PowerSeries.invOneSubPow ℤ 5).val))
```

Normalized:

From Gary W. Adamson, Feb 06 2017: G.f.: Starting (1, 5, 14, ...), x/(1-x)^5 can be written as (x * r(x) * r(x^2) * r(x^4) * r(x^8) * ...) where r(x) = (1+x)^5; as (x * r(x) * r(x^3) * r(x^9) * r(x^27) * ...) where r(x) = (1+x+x^2)^5; as (x * r(x) * r(x^4) * r(x^16) * r(x^64) * ...) where r(x) = (1+x+x^2+x^3)^5; ... (as a conjectured infinite set).

## Historical novelty pre-check

Verdict: **trivial_or_ill_posed**. For every b ≥ 2, the finite geometric sums telescope, giving the N-factor product with prefactor x exactly as x(1−x^(b^N))^5/(1−x)^5. Its coefficients below degree b^N agree with the claimed limit, so convergence follows immediately. The listed coefficient 14 is a typo for 15. The verdict follows from the identity itself. Absence of a matching search result would not establish openness.

