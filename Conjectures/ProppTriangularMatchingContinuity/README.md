# Propp’s 2-adic continuity question for triangular matchings (A071093)

**Status:** Proved. The continuity proof is analytic; an additional exact-period theorem uses a bounded computation.

Let A(k) be the number of perfect matchings in the kth admissible triangular graph, starting with the empty graph at k=0 and then using side lengths 3, 4, 7, 8, and so on. [Propp’s 2023 paper, §6](https://math.colgate.edu/~integers/x30/x30.pdf#page=11) asks whether the odd part of A(k) is 2-adically continuous. Equivalently, for each power of two, the odd parts modulo that power depend only on the index modulo a sufficiently large power of two.

The answer is **yes, for all indices and all powers of two**. The least period of the odd parts modulo 2^a is 1 for a=1, 8 for a=2,3,4, and 2^(a−1) for a≥5. In particular, the repeating block modulo 16 is 1, 1, 3, 5, 3, 5, 1, 1.

[Full proof and verification instructions](../../ResearchNotes/ProppTriangularMatchingContinuity.md). The analytic proof was independently audited; the computation was independently reproduced. This is a separate question from the [earlier proof of the valuation formula](../ProppTriangularMatchingValuation/). Neither result here is claimed as peer-reviewed or Lean-formalized.
