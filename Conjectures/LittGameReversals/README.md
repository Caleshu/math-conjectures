# Laschos’s Litt-game reversal question (Section 12, Question 2)

**Status:** Proved (both parts affirmative).

[Laschos, arXiv:2612.29309v1, §12 Question 2](https://arxiv.org/html/2612.29309v1#S12) asks whether the strict winning-probability advantage of equally probable patterns can reverse more than once, and whether the number of reversals is bounded by the word length.

Both answers are affirmative. With heads probability 293/1000, HTTTTH is favored after 10 flips, TTHHTT after 100, and HTTTTH again after 500. The second reversal can occur arbitrarily late for the same word pair, by varying the bias. Nevertheless a finite bound on the number of reversals exists at every fixed word length across all finite alphabets and letter laws.

[Full proofs, source and exact checker](../../ResearchNotes/LittGameReversals/). The bound is qualitative, not a sharp number. Independently AI-audited written proof; no claim of Lean verification or human peer review. Laschos is credited for the original words and asymptotic theorem. Other questions in §12 remain separate.
