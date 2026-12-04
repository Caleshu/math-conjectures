# A320140: Plouffe’s weighted theta evaluation

**Status:** Disproved as printed. This is the special-value equality, not the definition of the sequence.

Let a(n) be the number of integer solutions of x²+2y²+3z²+5w²=n. Plouffe’s [2025 paper, PDF page 20](https://arxiv.org/pdf/2509.15609#page=20) and [OEIS A320140](https://oeis.org/A320140) identify the sum Σₙ₌₀∞ a(n)e^(−πn) with the Gamma expression recorded in [A389050](https://oeis.org/A389050).

The weighted sum is greater than 1, while the proposed expression is its exact reciprocal and is therefore less than 1. In decimal terms, the sum starts 1.090668853995…; the printed expression starts 0.916868576871….

[Full disproof and corrected value](../../ResearchNotes/PlouffeA320140Disproof.md) · [Exact checker](../../ResearchNotes/check-plouffe-theta-audit.cjs)
