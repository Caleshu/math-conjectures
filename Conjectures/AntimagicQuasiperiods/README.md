# Beck–Farahmand’s antimagic counting-period bound (Theorem 2)

**Status:** Disproved (counting quasiperiod only).

**False**: a once-subdivided star with r arms has least weak counting quasiperiod lcm(1,…,r−1), unbounded even for diameter-three trees. Distinct positive labels have least quasiperiod lcm(1,…,r).

The six-vertex tree with edges 01, 02, 03, 04, 45 supplies a counterexample under both positive and nonnegative weak-label conventions. Its sixth forward difference on odd label caps is −66; a quasipolynomial of period at most two would give zero because its degree is at most five.

[Proof, source and checker](../../ResearchNotes/AntimagicQuasiperiods.md). The classical antimagic existence question is separate.

**Verification:** Written exact counting and rational-function proof; independent finite checks; not Lean-verified.
