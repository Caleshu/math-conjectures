# Laschos’s Litt-game reversal question (Section 12, Question 2)

**Status:** Independent proofs of both affirmative answers; prior public resolution by Laschos. His [December 18, 2026 revision, §14](https://arxiv.org/html/2612.29309v2#S14) includes multiple reversals and the explicit uniform bound in Theorem 36, before our December 20 note. This entry is not counted as a new conjecture resolution.

[Laschos, arXiv:2612.29309v1, §12 Question 2](https://arxiv.org/html/2612.29309v1#S12) asks whether the strict winning-probability advantage of equally probable patterns can reverse more than once, and whether the number of reversals is bounded by the word length.

Both answers are affirmative. With heads probability 293/1000, HTTTTH is favored after 10 flips, TTHHTT after 100, and HTTTTH again after 500. A second or later reversal can occur arbitrarily late for the same word pair, by varying the bias. Nevertheless a finite bound on the number of reversals exists at every fixed word length across all finite alphabets and letter laws.

[Full proofs, source and exact checker](../../ResearchNotes/LittGameReversals/). The bound is qualitative, not a sharp number. AI-reviewed written proof; no claim of Lean verification or human peer review. Laschos is credited for the original words and asymptotic theorem. The same revision also proves the strict-half bound (Question 1).
