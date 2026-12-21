# Two reversals in Litt's game

**Independent proofs of both parts** of [Vaios Laschos, arXiv:2612.29309v1, Section 12, Question 2](https://arxiv.org/html/2612.29309v1#S12). Multiple reversals exist, but every fixed word length has a finite uniform bound on the number of reversals, independent of alphabet size and positive letter probabilities. **Prior work update (December 21, 2026):** [Laschos v2, submitted December 18, §14](https://arxiv.org/html/2612.29309v2#S14), already proves both affirmative answers, with an explicit bound in Theorem 36. That version predates this note. Our proofs, examples and arbitrary-delay theorem are retained as independent work; no priority or formal verification claim.

**[Quantitative follow-up](late-reversal-timing.md):** as the heads probability approaches $1-1/\sqrt{2}$ from above, the final reversal index equals $(\sqrt{2}-1)/(8(h-1+1/\sqrt{2}))+O(1)$. This refines the delayed-reversal discussion in Laschos v2. The exact checker finds switches at tosses 50 and 469 through 500 for $h=0.293$.

Toss a coin with heads probability 293/1000. Alice counts HTTTTH and Bob counts TTHHTT, including overlapping occurrences in the same string. Both words have the same probability in any six-toss window.

| Number of tosses | Alice strict win | Bob strict win | Favored |
|---:|---:|---:|---|
| 10 | 0.094680956503 | 0.093760534559 | Alice |
| 100 | 0.390601188873 | 0.390623187117 | Bob |
| 500 | 0.452980713445 | 0.452980465930 | Alice |

Exact integer arithmetic establishes the three signs; the displayed probabilities are rounded. [Standalone checker](check.py). The [original short paper source](paper.tex) additionally proves that, by varying the bias, a second or later reversal can be delayed arbitrarily far, using Laschos's Theorem 23 at the critical bias 1−1/√2.

An independent elementary construction from the grant-funded Astra run gives consecutive reversals at lengths 21, 22, 23 using words 011022220110 and 121200001212, with letter probabilities (80,639,81)/800. The proof counts pairs of occurrences, requiring neither a numerical search nor an asymptotic theorem. Exact checker reproduces its normalized leads as well.

The note credits Laschos for his word pair and asymptotic theorem. The results were developed with AI assistance and independently checked using exact arithmetic. No claim of exactly two reversals or a sharp numerical bound.

## Full result: a uniform bound

The [expanded paper](full-paper.tex) proves existence of a finite uniform bound for each word length. Its proof uses a marked overlap generating function, an elementary spectral lower bound on the singular scale, uniform coefficient asymptotics with a discrete Chebyshev argument for long horizons, and linear independence of rare-word scaling profiles to control the transition region. The grant candidate's difficult exceptional degeneration is eliminated by the independent spectral path estimate. The analytic arguments were reviewed with AI assistance only; the revised manuscript expands uniform continuation, coefficient asymptotics, the determinant derivation and exact certificate details. Neither human peer review nor Lean verification is claimed.

## Separate question: strict winning probability below one half

[Two sufficient regimes for Laschos’s Question 1](strict-half-partial.md), independently audited after a grant run. The unrestricted strict-half bound was also proved in [Laschos v2](https://arxiv.org/abs/2612.29309v2); these two regimes remain independent restricted arguments.
