# All-multiplicity Wilf equivalence in restricted growth functions

**Result.** For every pair of positive integers $r,s$, the patterns $1^r2 1^s$ and $1^s2 1^r$ are $k$-Wilf equivalent for every $k\ge0$ in the restricted growth function (RGF) sense. Taking $r=2,s=1$ gives the distinct pair $1121,1211$ and answers [Robert Dorward’s Question 5.2](https://arxiv.org/pdf/2003.05073#page=22) affirmatively as stated. Question 5.1 is separate.

Here an RGF starts at 1 and each later letter is at most one more than the maximum of the preceding letters. Occurrences use subsequences and preserve both equalities and the numerical order of distinct letters. Reversing a word generally does not preserve the RGF condition.

## The involution

For an RGF $w$ with $t$ copies of 1, let $g_j$ be the number of letters in the gap after the $j$th 1 and before the next 1, or after the last 1 if $j=t$. Let $u$ be the RGF obtained by erasing all ones and subtracting 1 from the other letters. It is an RGF because first appearances of the remaining letters stay in increasing order.

Recursively transform $u$, using the empty word as the base case, and add 1 back to its letters. In their resulting order, distribute these letters into the gaps of a row of $t$ ones using gap sizes
$$
(g_{t-1},g_{t-2},\dots,g_1,g_t).
$$
If $t=1$ the only gap is unchanged. The result $T(w)$ is again an RGF: it starts with 1 and the order of first appearances in the higher-letter subsequence is unchanged by the interleaving. Applying the procedure twice restores the original gap sizes and, by induction, the original higher-letter subsequence. Thus $T$ is an involution on RGFs of each length.

## Why it swaps the occurrence counts

An occurrence of $1^r2 1^s$ has a repeated letter $a$ and one larger letter. When $a=1$, each choice of larger letter in the $j$th gap contributes $\binom jr\binom{t-j}s$. Since $s\ge1$, the final gap contributes zero. Reversing the internal gap lengths sends $j$ to $t-j$, which swaps the count with that for $1^s2 1^r$. The higher letters may be permuted recursively, but their actual values make no difference to these contributions because all are larger than 1.

Occurrences with $a>1$ are precisely the occurrences in $u$ after decreasing each letter by one; their counts are swapped by the recursive step. The two cases partition all occurrences. Consequently the number of $1^r2 1^s$ occurrences in $w$ equals the number of $1^s2 1^r$ occurrences in $T(w)$, for every $w,r,s$. In particular the two patterns have exactly the same number of words with any prescribed number $k$ of occurrences, in every length.

## Scope and related work

Mansour’s book contains small exact-occurrence tables including the pair $1121,1211$. [Burstein and Mansour](https://citeseerx.ist.psu.edu/document?doi=f0cde56387bf8299c7ffe4c9cd433b3a445ab1e6&repid=rep1&type=pdf) prove a related strong Wilf equivalence for unrestricted words, in which plain reversal is available for this pair. The proposition here concerns all RGFs and uses a different involution that preserves that restriction. No priority claim is made.

The proof holds for all lengths; a separate literal subsequence enumeration tested the involution on every nonempty RGF through length nine and all nine $(r,s)$ pairs with $1\le r,s\le3$ (26,442 words and 237,978 comparisons).

See the [classification follow-up](./DorwardAllKWilfClassification.md) for all patterns of length at most six, an exact classification of the entire two-run family, and a conditioned counting formula.
