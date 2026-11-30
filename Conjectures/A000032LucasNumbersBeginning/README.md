# A000032: Forberg’s and Purath’s Lucas divisibility observations

**Status:** Proved for the [four normalized clauses](https://github.com/lefttosolve2/open-math-agents/pull/1251/files), not for every literal reading of the source. The second observation omits p=5 and is an implication with exact division, not a characterization. Its converse fails at p=401. The third treats odd primes.

[Proof and source reconciliation](../../ResearchNotes/LucasAndThetaResolvedClaims.md)

## Statement

Historical Lab import (truncated). See the linked normalized statement above for the complete four clauses.

```latex
A conjecture on the divisibility of infinite subsequences of Lucas numbers by prime(n)^m, m >= 1, is given in A266587, together with the prime "entry points". · From Klaus Purath, Apr 19 2019: While all prime numbers appear as factors in the Fibonacci numbers, this is not the case with the Lucas numbers. For example, L(n) is never divisible by the following prime numbers < 150: 5, 13, 17, 37, 53, 61, 73, 89, 97, 109, 113, 137, 149 ... See A053028. Conjecture: Three properties can be determined for these prime numbers: First observation: The prime factors > 3 occur in the Fibonacci numbers with an odd index. Second observation: These are the prime numbers p congruent to 2, 3 (modulo 5), which occur both in Fibonacci(p+1) and in Fibonacci((p+1)/2) as prime factors, or the prime numbers p congruent to 1, 4 (modulo 5), which occur both in Fibonacci((p-1)/2) and in Fibonacci((p-1)/(2^k)) with

Lean (formal-conjectures):
theorem main : Forberg ∧ PurathFirst ∧ PurathSecond ∧ PurathThird
```

Normalized:

A conjecture on the divisibility of infinite subsequences of Lucas numbers by prime(n)^m, m >= 1, is given in A266587, together with the prime "entry points". · From Klaus Purath, Apr 19 2019: While all prime numbers appear as factors in the Fibonacci numbers, this is not the case with the Lucas numbers. For example, L(n) is never divisible by the following prime numbers < 150: 5, 13, 17, 37, 53, 61, 73, 89, 97, 109, 113, 137, 149 ... See A053028. Conjecture: Three properties can be determined for these prime numbers: First observation: The prime factors > 3 occur in the Fibonacci numbers with an odd index. Second observation: These are the prime numbers p congruent to 2, 3 (modulo 5), which occur both in Fibonacci(p+1) and in Fibonacci((p+1)/2) as prime factors, or the prime numbers p congruent to 1, 4 (modulo 5), which occur both in Fibonacci((p-1)/2) and in Fibonacci((p-1)/(2^k)) with

## Historical novelty pre-check

Verdict: **trivial_or_ill_posed**. The statement ends at “with” before specifying k in PurathSecond. The choice matters because the earlier assessment reports that p = 521 defeats the reading “for some k ≥ 2” while leaving the reading k = v₂(p−1) viable. The Lean declaration names Forberg and PurathThird without defining them. The full conjunction therefore cannot be reconstructed from the supplied text. The absence of a resolving R-ref does not establish openness.

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Classify each prime by a complete recurrence cycle and test the choice of $k$** [succeeded, finite computation]: Completed exact parity-aware cycles for 239 of 239 primes through 1500. ([code](computations/mrl_bea0e081.py), [result](computations/mrl_bea0e081.result.json))
  - [Computational Mathematician] The run covered all $239$ primes $p\le1500$. Returning to the initial Fibonacci pair, Lucas pair, and index parity certifies every subsequent index for each tested prime. The absent primes below $150$ agree exactly with the quoted list. For every odd prime in range, Lucas absence, an odd Fibonacci zero, and odd Fibonacci rank agreed. For every $5<p\le1500$, the maximal-$k$ test agreed with Lucas absence. The existential-$k$ test first disagreed at $29$. These are exhaustive comparisons over the stated primes.
- **Measure Lucas entry indices and all hit residues modulo prime powers** [succeeded, finite computation]: Completed 55 of 55 prime-power cycles. Each completed residue list describes every index for its modulus by periodicity. ([code](computations/mrl_4c3722d4.py), [result](computations/mrl_4c3722d4.result.json))
  - [Computational Mathematician] All $55$ cycles completed, and the predicted least positive entry and full set of zero residues agreed in every case. The effective range was exactly the prime powers $p^m\le1849$ with $p\le97$ and $m\ge1$. This range can be recovered despite the truncated table. The displayed rows exhaust $44$ powers through base $43$, including $43^2=1849$. The rows for $2$ stop at $2^{10}$, so the modulus bound was below $2048$. Each of the remaining $11$ cases must therefore be a first power, giving the consecutive primes from $47$ through $97$. Each completed period certifies all indices for its modulus. The finite comparison alone does not settle lifting for arbitrary primes or exponents.

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-27 run 40191a8d](research/2026-11-27-run-40191a8d.md): completed. orchestrator: Iteration 2 exhausts the two-round limit. The remaining decision depends on the definitions of the conjuncts. Further recurrence checks cannot recover a missing quantifier or establish which assertion Forberg makes.

