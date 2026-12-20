# Two reversals in Litt's game

**Resolved:** the existence part of [Vaios Laschos, arXiv:2612.29309v1, Section 12, Question 2](https://arxiv.org/html/2612.29309v1#S12). The uniform-bound part is not claimed here. No literary priority or formal verification claim.

Toss a coin with heads probability 293/1000. Alice counts HTTTTH and Bob counts TTHHTT, including overlapping occurrences in the same string. Both words have the same probability in any six-toss window.

| Number of tosses | Alice strict win | Bob strict win | Favored |
|---:|---:|---:|---|
| 10 | 0.094680956503 | 0.093760534559 | Alice |
| 100 | 0.390601188873 | 0.390623187117 | Bob |
| 500 | 0.452980713445 | 0.452980465930 | Alice |

Exact integer arithmetic establishes the three signs; the displayed probabilities are rounded. [Standalone checker](check.py). The [paper source](paper.tex) additionally proves that, by varying the bias, a second or later reversal can be delayed arbitrarily far, using Laschos's Theorem 23 at the critical bias 1−1/√2.

An independent elementary construction from the grant-funded Astra run gives consecutive reversals at lengths 21, 22, 23 using words 011022220110 and 121200001212, with letter probabilities (80,639,81)/800. The proof counts pairs of occurrences, requiring neither a numerical search nor an asymptotic theorem. Exact checker reproduces its normalized leads as well.

The note credits Laschos for his word pair and asymptotic theorem. The results were developed with AI assistance and independently checked using exact arithmetic. No claim of exactly two reversals or a bound on their number.
