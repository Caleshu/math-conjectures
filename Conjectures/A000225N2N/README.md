# A000225: Wu’s Mersenne prime-pair criterion

**Status:** Open generally. The power-of-two direction is proved, and exact certificates verify the full intended equivalence through m=1010.

[Verified range, prime certificates, and exact source](../../ResearchNotes/WuA000225VerifiedRange.md)

## Statement

Original wording (verbatim from the source):

```latex
Conjecture: except for a(2)=3, numbers m such that 2^(m+1) - 2^j - 2^k - 1 is composite for all 0 <= j < k <= m.

Lean (formal-conjectures):
theorem main : ∀ m : ℕ, AllComposite m ↔ (∃ n : ℕ, m = 2 ^ n - 1) ∧ m ≠ 3
```

Normalized:

The [pinned Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/4cb0811e6d29982e2f1f7b1d24947ea2468caf2e/statements/oeis-a000225.lean) uses negated primality. Its sole candidate at m=1 is zero, which is nonprime but not composite in the strict sense. The historical wording below is preserved for reference.

Conjecture: except for a(2)=3, numbers m such that 2^(m+1) - 2^j - 2^k - 1 is composite for all 0 <= j < k <= m.

## Historical novelty pre-check

Verdict: **likely_open**. The supplied records and repository notes give no resolution of the two-exponent criterion. That absence does not establish openness. The first case to audit is m = 1, because the definition of AllComposite determines whether zero counts.

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Audit the Lean predicate at one and check the proposed Fermat divisors** [succeeded, finite computation]: Exact audit of the only pair at m=1 and proper-divisor checks for n=3 through 10. Lean status: local Lean toolchain or compiled target module unavailable ([code](computations/mrl_7bfbf9a1.py), [result](computations/mrl_7bfbf9a1.result.json))
  - [Computational Mathematician] The run exhaustively checked the sole pair at $m=1$. It also verified $1<F_{v_2(k-j)}<N$ and $F_{v_2(k-j)}\mid N$ for all $698{,}020$ admissible pairs over $3\le n\le10$, with $m=2^n-1$. The Lean audit found no target source and produced no compiler transcript. Its `decide_value` was `null`.
- **Search in increasing gap for a prime witness at each eligible index** [succeeded, heuristic search]: Witnesses at 57 certified-prime and 944 probable-prime indices; 0 exhausted, 1 interrupted, 1987 unstarted. ([code](computations/mrl_fda31b4c.py), [result](computations/mrl_fda31b4c.result.json))
  - [Computational Mathematician] Of the $2{,}989$ eligible indices in $0\le m\le3000$, the search completed all $1{,}001$ through $m=1010$. It found certified prime witnesses at all $57$ eligible indices through $m=62$ and probable-prime witnesses at all $944$ eligible indices from $64$ through $1010$. It interrupted $m=1011$ at its time budget and left $1{,}987$ later eligible indices unstarted. The search tested gaps in increasing order and rejected every candidate at each smaller gap. Thus each reported gap is minimal for a certified prime row. For a probable-prime row, it is a lower bound on any prime-witness gap, attained if the reported candidate is prime.
- **Recover the declaration from Git and check the signed proposition in Lean** [succeeded, finite computation]: No formal verdict obtained. ([code](computations/mrl_3defcdaa.py), [result](computations/mrl_3defcdaa.result.json))
  - [Computational Mathematician] The program reported `UNKNOWN` because it found no Git object database at the specified path. It inspected zero revisions and attempted zero Lean proofs. Exit code 0 records that the program handled the error.  (marked UNTRUSTWORTHY by the agent)
- **Verify the revision-to-source link and inspect the predicate at zero** [succeeded, finite computation]: Missing provider revision record. No target source or formal verdict obtained. ([code](computations/mrl_11d73311.py), [result](computations/mrl_11d73311.result.json))
  - [Computational Mathematician] The run passed its synthetic controls and returned at the missing-record check. Its target coverage was zero commits, zero source blobs, and zero evaluated pairs. The output establishes that this run lacked the required input. It gives no verdict on $\mathrm{AllComposite}(1)$.

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-30 run 2c14ed36](research/2026-11-30-run-2c14ed36.md): completed. focused round complete
- [2026-11-30 run 98ca4bbd](research/2026-11-30-run-98ca4bbd.md): completed. focused round complete
- [2026-11-30 run d36bf168](research/2026-11-30-run-d36bf168.md): completed. focused round complete
- [2026-11-30 run cf344fb2](research/2026-11-30-run-cf344fb2.md): running. 

