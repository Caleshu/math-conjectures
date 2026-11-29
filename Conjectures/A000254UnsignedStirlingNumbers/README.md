# A000254: Detlefs’s four Stirling-number congruences

<!-- Curated status correction. Future MathResearchLab exports belong in MathResearchLab.md. -->

**Status:** Proved in the literature. [Sela Fried, Theorem 1](https://oeis.org/A000254/a000254_1.pdf) proves all four tracked congruences, including the n=4 exception in the first.

[Proof notes, sources and verification.](../../ResearchNotes/OEISResolvedClaims.md)

## Statement

Original wording (verbatim from the source):

```latex
Detlefs' conjectures above and below are true (see Fried link).

Lean (formal-conjectures):
theorem main :
    (∀ n : ℕ, 2 ≤ n → n ≠ 4 →
      (n.Prime → a n % n = n - 1) ∧ (¬ n.Prime → a n % n = 0)) ∧
    (∀ n : ℕ, 3 ≤ n →
      (n.Prime → a (n + 1) ^ 2 - a n ^ 2 ≡ 4 * n [MOD n ^ 2]) ∧
      (¬ n.Prime → (a (n + 1) ^ 2 - a n ^ 2) % n ^ 2 = 0)) ∧
    (∀ n : ℕ, 3 ≤ n →
      (n.Prime → (a (n + 1) ^ 3 - a n ^ 2) % n = n - 2) ∧
      (¬ n.Prime → (a (n + 1) ^ 3 - a n ^ 2) % n = 0)) ∧
    (∀ n : ℕ, 3 ≤ n →
      (n.Prime → (a n ^ 2 + a (n + 1) ^ 2) % n = 2) ∧
      (¬ n.Prime → (a n ^ 2 + a (n + 1) ^ 2) % n = 0))
```

Normalized:

Detlefs' conjectures above and below are true (see Fried link).

## Historical novelty pre-check

Verdict: **likely_resolved**. The source states, “Detlefs' conjectures above and below are true (see Fried link).” This covers all four congruence claims. The returned records omit the linked proof, but that omission does not establish openness.

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Exhaustive check of the four clauses and the square-difference quotient** [succeeded, finite computation]: Checked all applicable indices through 1000. Found 0 failed checks. ([code](computations/mrl_6231e14d.py), [result](computations/mrl_6231e14d.result.json))
  - [Computational Mathematician] The run passed its indexing check against direct counts of permutations with two cycles for every $0\le n\le6$. Using exact integer arithmetic and trial-division primality testing, it found zero failures in the first clause for $2\le n\le1000$ with $n\ne4$, in each of the last three clauses for $3\le n\le1000$, and in the quotient identity for $2\le n\le1000$. This is exhaustive finite verification on those ranges. The argument below covers arbitrary $n$.

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-27 run 0a46495f](research/2026-11-27-run-0a46495f.md): completed. orchestrator: The reviewed arguments agree on the reductions, the prime and composite cases, and the exceptional index. E-6231e reports zero failures through $n=1000$ on the applicable domains. Neither unreviewed observation is needed to conclude the research round.

