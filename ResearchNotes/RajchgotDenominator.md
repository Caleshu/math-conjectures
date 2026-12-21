# Rajchgot-index generating functions with prescribed inversion and major deficits

**Theorem.** The rational-denominator conjecture (equation (6), Remark 5.10) of William T. Dugan, GaYee Park and Jesse Selover, [*A note on enumerating permutations by their Rajchgot index*](https://arxiv.org/html/2612.29788v1) (2026), holds for every pair of nonnegative integers \(i,j\). If
\[
I(\pi)=\operatorname{raj}(\pi)-\operatorname{inv}(\pi),\qquad
J(\pi)=\operatorname{raj}(\pi)-\operatorname{maj}(\pi),
\]
and \(V_{i,j}(x)=\sum_{n\ge1}\#\{\pi\in S_n:I(\pi)=i,J(\pi)=j\}x^n\), then
\[
(1-2x)^{i+1}(1-x)^j V_{i,j}(x)\in\mathbb Z[x].
\]
This is equivalent to the signs of the denominator in the source. The proof is a finite decomposition of the insertion words, with a long decreasing-block compression, not inference from initial coefficients. [LaTeX article](RajchgotDenominator.tex). AI-assisted proof; independent exact checks below; no human referee or Lean verification.

## The insertion rule

Use the authors' Lemma 5.3. For a permutation of length \(n\), append a letter of standardized rank \(k\in\{1,\ldots,n+1\}\), incrementing all previous values at least \(k\). This is a *lower insertion* if \(k\le\pi_n\), otherwise an *upper insertion*. Let \(g_\pi(v)\) be the minimum terminal value of a longest increasing subsequence beginning at the occurrence of value \(v\). For an upper insertion put \(e_k=\#\{v<k:g_\pi(v)\ge k\}\). Then the increments are
\[
(\Delta I,\Delta J)=
\begin{cases}
(k-1,0),&k\le\pi_n,\\
(e_k,e_k+n+1-k),&k>\pi_n.
\end{cases}
\]
In particular the insertion of a new minimum or maximum is free in both statistics, and every other insertion consumes at least one unit in one statistic. Thus, for a permutation with target \((i,j)\), every nonfree lower insertion has rank \(2\le k\le i+1\), every nonfree upper has \(k=n+1-t\) for \(1\le t\le j\), and the total number of nonfree lower and upper insertions is at most \(i\) and \(j\), respectively. Every permutation has a unique standardized insertion history.

For completeness, the insertion rule follows by noting that appending \(k\) increases the inversion index by \(n+1-k\), and the major index by \(n\) in a lower insertion and by zero in an upper insertion. The Rajchgot index increases by the number of old positions whose longest increasing subsequence length cannot be increased by appending \(k\), since the suffix of each old position gains one entry. For lower insertions, an old value \(\ge k\) cannot use the new entry; if an old value \(<k\) could lengthen a longest increasing subsequence using \(k\), it could already lengthen it using the previous last value instead. (An extending sequence cannot already contain the previous last value, as that value is at least \(k\).) Thus none lengthen. For upper insertions, each of the \(n+1-k\) old values \(\ge k\) cannot lengthen, and the additional positions that cannot lengthen are precisely those counted by \(e_k\). This gives the displayed rule.

## A cutoff after which a free maximum precludes a subsequent nonfree upper insertion

Fix \(N=2i+j+2\). In any admissible history, suppose that a new maximum is inserted at a length at least \(N\), including that new letter. At this moment, the least terminal value of a longest increasing subsequence at every starting position is the new maximum, since every old longest subsequence can be extended and any extended longest subsequence must use that last letter. The new maximum itself also has this property.

Consider the interval after this step up to a hypothetical first subsequent nonfree upper insertion. If further free maxima occur, take the last such maximum before the hypothetical step. There are at least \(N\) starting values with terminal minimum equal to the maximum at that point. All insertions in the interval are now lower insertions. Under a lower insertion of rank \(k\), only the \(k-1\) old starting values smaller than \(k\) can acquire a new terminal minimum different from their previous terminal minimum (with the ranks standardized). Indeed, for all other starts the new final letter cannot occur in an increasing subsequence and existing subsequences are unchanged. The sum of \(k-1\) over lower insertions is at most \(i\). Consequently at least \(N-i\) starts still have terminal minimum equal to the current maximum. A subsequent nonfree upper insertion has rank \(k=n+1-t\) with \(1\le t\le j\). At most \(t\) of those starts have value \(\ge k\). All others contribute to \(e_k\), giving
\[
e_k\ge N-i-t\ge N-i-j>i.
\]
This contradicts the target \(I\le i\).

Hence after the first \(N\) letters, the portion of any admissible history ending at its last nonfree upper insertion (if there is such a later insertion) contains no free maximum. This assertion uses monotonicity of both deficits; no later operation can undo excess cost.

## Compression of the long runs of free minimum insertions

Consider the portion of a history after a fixed standardized prefix of length \(N\), ending precisely at the last nonfree upper insertion after that prefix. The cutoff lemma says that every free insertion in this portion is a new minimum. A min insertion leaves last rank 1, so no positive-cost lower insertion may immediately follow a nonempty run of minima. Thus the history portion consists of a finite ordered list of nonfree events, with a run of zero or more minima immediately before each nonfree upper event. There are at most \(j\) such runs; all runs before lower events must be empty.

The key fact is that in an admissible history any run of \(r\ge B:=2i+2\) consecutive minima in this portion may be replaced by any other number \(r'\ge B\), without changing the costs of its surrounding nonfree events or their admissibility, provided their ranks are encoded as above (fixed rank \(k\) for a lower event, fixed top deficit \(t=n+1-k\) for an upper event). We prove the fact, including control of the \(e_k\) terms.

At the end of the run, the new letters form a consecutive decreasing block in positions, all smaller than the entire preceding permutation. Retain the last \(i+1\) letters at its bottom and call the first \(r-(i+1)\) letters the middle block. The middle block has at least \(i+1\) members. The replacement amounts to inserting or deleting members of that middle block. The remaining relative word, including those bottom \(i+1\) letters, is unchanged.

There are at least \(i+1\) values below all middle letters, at least \(N>j\) values above all of them (those in the preceding permutation). These inequalities continue to hold after each later insertion. In particular every later insertion of rank at most \(i+1\) is below all middle letters, and every later insertion of top deficit at most \(j\) is above them. The same holds for free minima and maxima. In both histories the correspondence of all letters outside the middle block preserves their relative order in position and in value, since new ranks are specified at one of those extremes; this follows inductively. It also preserves whether an event is an upper or lower insertion: the preceding last letter is outside the block, and the insertion-rank comparison is unchanged. The minima in the run itself are free.

A longest increasing subsequence from any **outside** starting letter cannot visit a middle letter. A start before the run is larger than every middle letter; a start after the middle block cannot go backward in position. There are no outside positions interspersed with the middle block. Hence for every outside start the entire set of longest increasing subsequences, and in particular its least terminal value as a relative letter, is unchanged. Comparisons of that terminal value and starting value with a later upper insertion threshold are also unchanged, since the insertion is in the top band, above the middle block.

For a start **inside** the middle block, no later member of that block is larger than it. It is followed by the same set of possible increasing tails for every member: the outside suffix letters are each either below every middle value or above every middle value. Thus all middle starts have the same longest-increasing-subsequence length, with the same possible terminal letters if the length exceeds one. When the length is one, the terminal letter is its own value, below the upper insertion threshold. At any later nonfree upper insertion, all middle starting values lie below its threshold. Their contribution to \(e_k\) is therefore either zero for all of them or one per member for all of them. The latter possibility is incompatible with admissibility, since the block has at least \(i+1\) members. If it contributes zero before the replacement, it contributes zero after it; if it contributes a positive amount, neither history is admissible within the budget. Contributions from outside starts agree exactly. It follows by induction on the subsequent insertions that every admissible upper event has identical \(e_k\), identical top deficit \(t\), and hence identical \((\Delta I,\Delta J)\) in the two histories. Lower event costs depend only on \(k\) and are identical. This proves the compression fact in both directions. In particular a history with several long runs can compress them one by one without affecting its admissibility.

There are finitely many possible nonfree-event lists: the length is at most \(i+j\), lower ranks are in \(\{2,\ldots,i+1\}\), upper deficits in \(\{1,\ldots,j\}\). For a run before an upper event, classify its length by its exact value \(0,1,\ldots,B-1\), or by the case \(\ge B\). Independently replace every long case by its representative \(B\); whether the resulting prefix is admissible, and its final deficits, are common to all lengths in those cases. A short run contributes the monomial \(x^r\), and a long run the series \(x^B/(1-x)\). Each nonfree event contributes \(x\). Therefore the generating functions for these finitely many classes of admissible prefixes have denominators dividing \((1-x)^j\), with integral numerators, including the initial monomial \(x^N\).

## The suffix containing no more nonfree upper insertions

After the final nonfree upper insertion, or after the fixed length-\(N\) prefix if no such insertion occurs later, the current major deficit must already equal \(j\); otherwise this case contributes nothing. Write the remaining inversion deficit budget as \(R=i-I\ge0\). The rest of the word consists only of free minima and maxima and a sequence of nonfree lower letters with ranks \(k_1,\ldots,k_s\ge2\), satisfying \(\sum_{\ell=1}^s(k_\ell-1)=R\), so \(s\le R\le i\).

Before a nonfree lower letter of rank \(k_\ell\), the free gap is either empty, in which case the rank must be at most the preceding last rank, or a nonempty word ending in a free maximum. The latter condition is necessary because a free minimum has last rank 1. It is sufficient because we are beyond length \(N\ge i+1\) and every maximum is at least \(k_\ell\). The number of free words of positive length \(b\) ending in the maximum instruction is \(2^{b-1}\). Thus the gap series, with the appropriate empty-gap indicator \(\epsilon_\ell\in\{0,1\}\), is exactly
\[
\epsilon_\ell+\frac{x}{1-2x}.
\]
The indicator is determined by the rank of the prefix's last letter for the first gap, and by \(k_{\ell-1}\) for the remaining gaps. For a prefix ending in a nonfree upper after length \(N\), the last rank is \(n+1-t\ge i+1\), so the first indicator is 1, unaffected by any long-run compression. For an initial prefix of length \(N\) without later upper events, the last rank is a fixed integer. After the last nonfree lower letter the final free word is arbitrary, giving \(1/(1-2x)\). Accordingly the entire suffix for the chosen list has generating function
\[
\frac{x^s}{1-2x}\prod_{\ell=1}^s\left(\epsilon_\ell+\frac{x}{1-2x}\right).
\]
Its denominator divides \((1-2x)^{i+1}\). This includes \(s=0\), when only the final free word occurs.

## Conclusion

Permutations of lengths \(n<N\) contribute a finite integral polynomial. For \(n\ge N\) take the unique standardized prefix of length \(N\), among finitely many possibilities (discard those already outside the budgets). There are two disjoint cases.

* No subsequent nonfree upper insertion: multiply the prefix weight \(x^N\) by the suffix formula, summing over the finitely many lower lists.
* At least one subsequent nonfree upper insertion: enumerate the finite event lists ending at the last such event and the short/long run classes above; compute the two accumulated deficits by the canonical compressed representative, discard invalid classes or those not having \(J=j\), and multiply the prefix series by the suffix series for the remaining inversion budget. Sum over the finitely many lists and classifications.

This partitions all insertion histories uniquely; there is no overcounting. Every summand has integral numerator and denominator dividing \((1-x)^j(1-2x)^{i+1}\). Adding them, along with the polynomial of lengths below \(N\), proves the theorem. \(\square\)

The argument also supplies a terminating exact procedure for the integer numerator for any fixed \((i,j)\), not necessarily an efficient one as the two parameters grow.

## Reproducibility

[Independent checker](check-rajchgot-denominator.js) computes Rajchgot from longest increasing subsequences and independently evaluates the finite prefix-and-suffix series. It tests the insertion rule at each visited feasible insertion and compares all coefficients through length 12 for each of the nine pairs \(0\le i,j\le2\). The base values and the tested Table 1 examples in the source are recovered. The cutoff and pumping proof establish the denominator bound at all lengths and for all nonnegative parameters; the checks are supplementary, not the proof.
