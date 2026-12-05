# A000122: Plouffe’s Jacobi theta special value

**Status:** Proved in the literature. [Romik’s equations (1) and (3)](https://danromik.com/resources/papers/jac3.pdf#page=2) give the classical theta value; Euler reflection gives the requested form.

[Proof and source reconciliation](../../ResearchNotes/LucasAndThetaResolvedClaims.md)

[Companion: three related Plouffe evaluations from classical theta identities](../../ResearchNotes/PlouffeThetaSpecialValues.md). [Fried’s Theorem 40](https://arxiv.org/html/2607.24832v1#S3.SS1) concerns Bala’s separate generating-function identity.

[Separate result from the same paper: exact minimal polynomial of the theta ratio at 289i](../../ResearchNotes/PlouffeTheta289MinimalPolynomial.md).

## Statement

Original wording (verbatim from the source):

```latex
Conjecture: Sum_{k>=0} a(k) / exp(k*Pi) = Pi^(1/4)/Gamma(3/4) = A175573.

Lean (formal-conjectures):
theorem main :
    (∑' k : ℕ, (a k : ℝ) / Real.exp (k * Real.pi)) =
      Real.pi ^ (1 / 4 : ℝ) / Real.Gamma (3 / 4 : ℝ)
```

Normalized:

Conjecture: Sum_{k>=0} a(k) / exp(k*Pi) = Pi^(1/4)/Gamma(3/4) = A175573.

## Historical novelty pre-check

Verdict: **likely_resolved**. The generating function identifies the sum as θ₃(e^(−π)). R14 studies the Taylor expansion at exactly this point. Its constant term is the classical value Γ(1/4)/(√2·π^(3/4)), which equals π^(1/4)/Γ(3/4) by Euler’s reflection formula. The abstract omits the explicit constant, but that omission is not evidence of openness.

