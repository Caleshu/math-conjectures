# Unimodality of the radial defect (Sinclair, Conjecture C)

**Status:** Disproved by an explicit counterexample, checked in exact arithmetic.

[Conjecture C in version 2](https://arxiv.org/html/2608.18519v2#S1) predicts that for every simple matroid the difference between its radial and classical apolar Hilbert functions is unimodal. It is distinct from the withdrawn front-loading conjecture and from Conjecture B about log-concavity of the radial Hilbert function.

Take the simple rank-six binary matroid represented by columns `2, 3, 4, 5, 8, 9, 16, 17, 30, 31, 32, 33`, read as six-bit vectors. Its defect is `(0, 1, 0, 5, 0, 0, 0)`, which dips at degree two and then rises. The matroid is defined over the binary field; the two Hilbert functions are computed over the rationals.

[Counterexample, proof, and exact verification instructions](../../ResearchNotes/SinclairDefect/). The explicit result is computer-checked, not Lean-formalized or peer-reviewed.
