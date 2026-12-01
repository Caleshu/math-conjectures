# A000330: Square pyramidal numbers: a(n) = 0^2 + 1^2 + 2^2 + ... + n^2 = n*(n+1)*(2*n+1)/6.

<!-- Curated from the original MathResearchLab report. New app reports are written separately. -->

**Status:** Open; checked partial results

[Six-term identities and an affine optimality obstruction](../../ResearchNotes/PyramidalSixAffine.md). The three-term conjecture remains open.

## Statement

Original wording (verbatim from the source):

```latex
Conjecture: Every integer can be represented as a sum of three generalized square pyramidal numbers. A related conjecture is given in A336205 corresponding to pentagonal case. A stronger version of these conjectures is that every integer can be expressed as a sum of three generalized r-gonal pyramidal numbers for all r >= 3. In here "generalized" means negative indices are included.

Lean (formal-conjectures):
theorem main : ∀ r : ℕ, 3 ≤ r → ∀ z : ℤ, ∃ a b c : ℤ,
    z = generalizedPolygonalPyramidal r a + generalizedPolygonalPyramidal r b +
      generalizedPolygonalPyramidal r c
```

Normalized:

Conjecture: Every integer can be represented as a sum of three generalized square pyramidal numbers. A related conjecture is given in A336205 corresponding to pentagonal case. A stronger version of these conjectures is that every integer can be expressed as a sum of three generalized r-gonal pyramidal numbers for all r >= 3. In here "generalized" means negative indices are included.

## Historical Lab novelty pre-check

Verdict: **likely_open**. R2 connects triples of square pyramidal numbers to arithmetic polygons. Its existence theorem concerns polygon side counts and leaves representation of an arbitrary integer unresolved. The earlier assessment reports solvability modulo every modulus and a four-summand bound for the square case. Neither establishes equality over the integers with three summands. The supplied evidence leaves the square, pentagonal, and general cases unresolved. Absence of a reported resolution is not proof of openness.

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Least index bound for signed integer targets** [succeeded, finite computation]: Completed exhaustive index boxes for 10 of 10 requested r values. Least-bound arrays run from -Z through Z. Null means the box contains no witness. ([code](computations/mrl_c8b4e4e9.py), [result](computations/mrl_c8b4e4e9.result.json))
  - [Computational Mathematician] The run completed for $r\in\{3,4,5,6,7,8,12,24,100,1009\}$, $|z|\le300$, and $\max(|a|,|b|,|c|)\le192$. Keeping the least-absolute-value index for each summand value preserves the minimum height, and sorting the three values preserves every possible sum. Thus each finite minimum reported is exact even among unrestricted triples, since any improvement would lie in the searched box. For $r=4$, the missing targets are precisely $\pm73,\pm88,\pm102,\pm128,\pm133,\pm238,\pm262,\pm263,\pm282$. For $r=3$, they are precisely $\pm107,\pm138,\pm183$. Each missing target would require height at least $193$ if representable. The supplied output is truncated during the $r=4$ row, so the later coverage counts are unavailable. The recurrence, small-box enumeration, and witness checks passed.
- **Congruence obstructions for every polygon parameter** [succeeded, finite computation]: Checked every parameter class for 99 consecutive moduli starting at 2. Found 0 obstructed modulus-parameter pairs. ([code](computations/mrl_270c59ed.py), [result](computations/mrl_270c59ed.result.json))
  - [Computational Mathematician] The exhaustive check found full three-summand coverage for every $2\le m\le100$ and every class of $d=r-2\pmod m$, covering $5049$ modulus–parameter pairs. The binomial formula makes $d\bmod m$ sufficient, and $6m$ is an index period modulo $m$ because $6P_r(n)$ is an integer-coefficient polynomial. The run therefore covers all $r\ge3$ and all signed indices for those moduli. The cube control, coefficient checks, and direct triple comparisons passed. The conclusion for larger moduli follows from the argument below.
- **Unrestricted pair search at the four opposite-index obstruction parameters** [succeeded, finite computation]: r=27 has no triple for -20000 <= c <= 20000, inclusive, with unrestricted a,b. r=52 has no triple for -20000 <= c <= 20000, inclusive, with unrestricted a,b. r=77 has no triple for -20000 <= c <= 20000, inclusive, with unrestricted a,b. r=102 has no triple for -20000 <= c <= 20000, inclusive, with unrestricted a,b. ([code](computations/mrl_357d810a.py), [result](computations/mrl_357d810a.result.json))
  - [Computational Mathematician] All four searches reached the index limit. Each exhausted $40001$ third indices, including both endpoints, and passed all $137$ bounded pair-set comparisons. For each parameter the search also recovered $(1,1,-4)$ at the control target $8-10(r-2)$. The divisor test covers every integer pair for each examined $c$, so each miss is an exact finite exclusion.
- **Verify the small-index exclusion with the other two indices unrestricted** [succeeded, finite computation]: The entire small-index interval is excluded, with both other indices unrestricted. ([code](computations/mrl_af634e25.py), [result](computations/mrl_af634e25.result.json))
  - [Computational Mathematician] The run exhausted all $40{,}001$ integers $-20{,}000\le c\le20{,}000$, with $a,b\in\mathbb Z$ unrestricted, and recovered all $66$ planted pairs. By permutation symmetry, it excludes every representation with $\min(|a|,|b|,|c|)\le20{,}000$.
- **Search beyond the cutoff by fixing the sum of two indices** [succeeded, finite computation]: The specified pair-sum and third-index region is exhausted without an exterior witness. ([code](computations/mrl_9f96fee3.py), [result](computations/mrl_9f96fee3.result.json))
  - [Computational Mathematician] The run exhausted all $257$ pair sums $-128\le a+b\le128$ with $20{,}000<|c|\le20{,}000{,}000$ and $|a|,|b|>20{,}000$. It validated all four planted triples and found no witness after $4{,}427{,}417$ exact tests following the modular sieves. By symmetry, the exclusion applies whenever any permutation meets these bounds.
- **Audit every admissible signed divisor across the full interval** [succeeded, finite computation]: Yes. All 40001 bounded indices are rejected with the other two indices unrestricted. ([code](computations/mrl_44c9c8b3.py), [result](computations/mrl_44c9c8b3.result.json))
  - [Computational Mathematician] The run exhausted both divisor signs. Across the full interval, $54{,}309$ pairs $(c,s)$ passed divisibility and the size bound. None passed both the square test and the index congruences. All three planted representations were recovered, including cases with a negative divisor, equal indices, and $sD<0$. This decides the stated finite exclusion. Existence with all three index magnitudes above $20000$ remains open.
- **Audit the full interval with the signed-divisor test** [succeeded, finite computation]: The exhaustive interval audit returned an empty witness list. ([code](computations/mrl_f36e78f7.py), [result](computations/mrl_f36e78f7.result.json))
  - [Computational Mathematician] The run completed all $40001$ fixed-index checks, tested $79360$ signed divisors, and returned an empty witness list. It recovered all three planted controls, including divisors of both signs and a case with equal indices. The completed loop and the exhaustive divisor criterion establish the bounded exclusion. Triples with all three index magnitudes above $20000$ remain open.
- **Check the divisor condition modulo $13$** [succeeded, finite computation]: 0 of 13 index classes satisfy the necessary divisibility condition. ([code](computations/mrl_878fe535.py), [result](computations/mrl_878fe535.result.json))
  - [Computational Mathematician] The run exhaustively checked $c=0,1,\ldots,12$. In that order, the residues of $D(c)$ modulo $13$ were $2,9,3,3,2,6,8,1,4,10,12,3,2$. The planted control passed with $D=103896=52\cdot1998$ for the modified constant. Since $D(c)$ is an integer polynomial in $c$, the thirteen tested classes cover every integer index.
- **Check the five lifts of the sole candidate modulo $5$** [succeeded, finite computation]: 1 residue pairs modulo 5 lift to 0 residue pairs modulo 25. ([code](computations/mrl_a2390b5f.py), [result](computations/mrl_a2390b5f.result.json))
  - [Computational Mathematician] The run checked all $25$ pairs $(c,k)\in\{0,1,2,3,4\}^2$ modulo $5$. Only $(2,0)$ survived. For its lifts modulo $25$, the five residues $c\in\{2,7,12,17,22\}$ all gave right-hand side $5$, and the five residues $k\in\{0,5,10,15,20\}$ all gave left-hand side $0$. This exhausts the possible lifts. The normalization check passed at four distinct inputs, which suffices for a polynomial identity of degree at most three.
- **One lift test for the entire divisor class** [succeeded, finite computation]: The congruences have no solution in the specified divisor class. ([code](computations/mrl_9daeec7a.py), [result](computations/mrl_9daeec7a.result.json))
  - [Computational Mathematician] The run compared all $25$ pairs $(c,h)\in\{0,1,2,3,4\}^2$, where $d=50h$. Only $(2,0)$ passed modulo $5$ in the reduced equation. The run checked one representative of its $25$ lifts modulo $25$. Both partial derivatives vanish modulo $5$ at $(2,0)$, so that representative covers every lift. The control $(c,s,d)=(7,1202,250)$ passed modulo $3125$ and gave residual $3125$ modulo $15625$, confirming that the last lift is necessary.

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-27 run 74796540](research/2026-11-27-run-74796540.md): completed. orchestrator: Iteration 2 exhausts the two-round limit. The stopping assessment has author_support = "proved_here". Its justification is that E-357d81 exhausts triples with at least one index of absolute value at most $20000$, while P-f82c42 supplies no bound placing a solution in that range. Extending the search could find a witness, but another finite miss would still leave the unrestricted case
- [2026-11-28 run 9a270a03](research/2026-11-28-run-9a270a03.md): completed. focused round complete
- [2026-11-28 run e02eeebe](research/2026-11-28-run-e02eeebe.md): completed. focused round complete
- [2026-11-28 run 31e0adc6](research/2026-11-28-run-31e0adc6.md): completed. focused round complete
- [2026-11-28 run 37095d8c](research/2026-11-28-run-37095d8c.md): completed. focused round complete
- [2026-11-28 run dd7761d0](research/2026-11-28-run-dd7761d0.md): completed. focused round complete
- [2026-11-28 run 34667d41](research/2026-11-28-run-34667d41.md): completed. focused round complete

