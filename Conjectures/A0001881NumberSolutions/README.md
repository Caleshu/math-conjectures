# A000188: Yanev’s square-multiple identity

<!-- Curated status correction. Future MathResearchLab exports belong in MathResearchLab.md. -->

**Status:** Proved in the literature. [Sela Fried, Theorem 1](https://oeis.org/A006519/a006519.pdf) proves Yanev’s exact identity.

[Proof notes, sources and verification.](../../ResearchNotes/OEISResolvedClaims.md)

## Statement

Original wording (verbatim from the source):

```latex
Conjecture: a(n) = Sum_{k=1..n} A010052(n*k). · Yanev's conjecture is true (see Fried link).

Lean (formal-conjectures):
theorem main : ∀ n : ℕ, 1 ≤ n →
    ((Finset.range n).filter (fun x => x * x % n = 0)).card =
      ((Finset.Icc 1 n).filter (fun k => IsSquare (n * k))).card
```

Normalized:

Conjecture: a(n) = Sum_{k=1..n} A010052(n*k). · Yanev's conjecture is true (see Fried link).

## Historical novelty pre-check

Verdict: **trivial_or_ill_posed**. A short argument proves this. Write n = t*s^2 with t squarefree, so A000188(n) = s. n*k is a square iff t*k is a square iff k = t*m^2 (since t is squarefree). The bound k <= n gives m <= s, so the right-hand side counts exactly s values of k. The left-hand side (solutions of x^2 == 0 mod n) also equals s, which is the defining characterization (1) of A000188 and easy to check prime by prime. The identity therefore holds for every n >= 1. The 'Yanev's conjecture is true (see Fried link)' part reads as an already-settled claim. None of the search results is relevant, so no R-ref is cited; the verdict rests on the argument alone. Nothing in the repository matches.

