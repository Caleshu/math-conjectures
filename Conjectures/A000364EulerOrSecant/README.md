# A000364: Bala’s pure periodicity conjecture for secant numbers

<!-- Curated status correction. Future MathResearchLab exports belong in MathResearchLab.md. -->

**Status:** Disproved. Modulo 27, a(1) ≡ 1 but a(19) ≡ 10. Since φ(27)=18, no period dividing φ(27) works. This counterexample was already established by [trureturing](https://the-omega-institute.github.io/trureturing-mdbook/Problems/oeis-a000364-secant-number-pure-period-refutation.html) and independently reproduced in the Lab.

[Proof notes, sources and verification.](../../ResearchNotes/OEISResolvedClaims.md)

## Statement

Original wording (verbatim from the source):

```latex
Conjecture: taking the sequence [a(n) : n >= 1] modulo an integer k gives a purely periodic sequence with period dividing phi(k). For example, the sequence taken modulo 21 begins [1, 5, 19, 20, 16, 2, 1, 5, 19, 20, 16, 2, 1, 5, 19, 20, 16, 2, 1, 5, 19, ...] with an apparent period of 6 = phi(21)/2. · Peter Bala's conjectured congruences, a(2n) == 5 (mod 60) for n >= 1 and a(2n + 1) == 1 (mod 60), hold due to the results of Stern (mod 4) and Knuth & Buckholtz (mod 3 and 5).

Lean (formal-conjectures):
theorem main :
    ∀ k : ℕ, 0 < k → ∃ p : ℕ, 0 < p ∧ p ∣ k.totient ∧
      ∀ n : ℕ, 1 ≤ n → Int.ModEq k (secantNumber (n + p)) (secantNumber n)
```

Normalized:

Conjecture: taking the sequence [a(n) : n >= 1] modulo an integer k gives a purely periodic sequence with period dividing phi(k). For example, the sequence taken modulo 21 begins [1, 5, 19, 20, 16, 2, 1, 5, 19, 20, 16, 2, 1, 5, 19, 20, 16, 2, 1, 5, 19, ...] with an apparent period of 6 = phi(21)/2. · Peter Bala's conjectured congruences, a(2n) == 5 (mod 60) for n >= 1 and a(2n + 1) == 1 (mod 60), hold due to the results of Stern (mod 4) and Knuth & Buckholtz (mod 3 and 5).

## Historical novelty pre-check

Verdict: **likely_resolved**. The recorded recurrence computation gives a(1) ≡ 1 and a(19) ≡ 10 modulo 27. Since φ(27) = 18, any period dividing 18 would force a(1) ≡ a(19). This counterexample rules out the universal claim. The original text also says the separate modulo-60 congruences “hold due to the results of Stern (mod 4) and Knuth & Buckholtz (mod 3 and 5).”

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Independent recurrence check of the counterexample** [succeeded, finite computation]: 5 of 128 moduli have a mismatch at an index from 1 through 48. ([code](computations/mrl_6cff9027.py), [result](computations/mrl_6cff9027.result.json))
  - [Computational Mathematician] For each $1\le k\le128$, the run tested the shift $\varphi(k)$ over $1\le n\le48$, stopping at the first mismatch. Exactly $k\in\{27,54,81,108,125\}$ failed, each at $n=1$. The recurrence follows by comparing coefficients in $\cos(x)\sec(x)=1$, and reduction modulo a common multiple of all tested moduli preserves each residue. The modulo-$21$ sanity check passed. Each mismatch is decisive for its modulus. Each passing row certifies agreement through $n=48$.
- **Exact onset of periodicity for small odd moduli** [succeeded, finite computation]: The totient shift holds from index 1 for 115 of 121 odd moduli. Each row gives its exact first index of permanent agreement. ([code](computations/mrl_2ac8f738.py), [result](computations/mrl_2ac8f738.result.json))
  - [Computational Mathematician] For all $121$ odd moduli $3\le k\le243$, the run checked every $1\le n<B(k)$ and checked $n=B(k)$, where $B(k)=\max_{p^e\parallel k}\lceil e/2\rceil$. The modulo-$21$ sanity check passed. Exactly $115$ moduli had onset $1$, precisely the cube-free ones in this range. The tail bound proved below covers every $n\ge B(k)$, so the finite search determines the exact onset for each tested modulus.

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-27 run 6f322b0e](research/2026-11-27-run-6f322b0e.md): completed. orchestrator: The reviewed witness and independent recurrence check settle the original question. Another research round on tail periods, the full modulus classification, or literature attribution would not change that verdict.

