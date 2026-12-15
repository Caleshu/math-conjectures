# Partial results on Sun's zero-sum conjecture 1.1(i)

[Sun's Conjecture 1.1(i)](https://arxiv.org/html/2606.18234v5) concerns $2n-1$ integers, none divisible by $n$. It asks for a subsequence of length $n$ or $n+1$ whose sum is divisible by $n$ but not by $n^2$. This note does not prove the conjecture for unrestricted $n$.

## A single nonzero coset modulo a divisor

Suppose $n=dm$, with $d\ge 2$, and all $2n-1$ terms have the same nonzero residue $r$ modulo $d$. Then one can always take exactly $n$ terms.

Write $a_i=r+db_i$. Repeatedly apply the Erdős–Ginzburg–Ziv theorem modulo $m$ to extract $2d-1$ disjoint blocks of $m$ terms of the $b_i$ sequence, with each block sum equal to $mc_j$ for an integer $c_j$. Before the last extraction there are still $2m-1$ terms available. When $m=1$ just use singleton blocks. A union of $d$ blocks has $n$ terms and its sum in the original sequence is $n(r+\sum_j c_j)$, with the sum taken over the chosen blocks. If all these candidate sums vanish modulo $n^2$, every $d$-subset of the blocks must have $\sum_j c_j\equiv-r\pmod n$. Swapping two block indices while retaining a common set of $d-1$ others gives $c_u\equiv c_v\pmod n$ for all $u,v$; there are enough blocks because $2d-1\ge d+1$. It follows that $dc_u\equiv-r\pmod n$. But $d$ divides $n$ and does not divide $r$. This is a contradiction.

## Exact finite check at the primes 2, 3, 5, 7

For each prime $p$ and each sorted multiset of nonzero residues $r_i$ of length $2p-1$, represent a lifting modulo $p^2$ as $a_i=r_i+p q_i$ with $q_i\in\mathbb F_p$. A lifting is a counterexample if and only if it satisfies the following linear equations for every index subset $I$ of size $p$ or $p+1$ for which $\sum_{i\in I}r_i\equiv0\pmod p$:
$$
\sum_{i\in I}q_i=-\frac{\sum_{i\in I}r_i}{p}\quad\text{in }\mathbb F_p.
$$
The division is over the integers before reducing modulo $p$. To see the equivalence, substitute the lifting into the original sum: the sets of eligible indices depend only on the residues, and exactly the displayed condition makes each eligible sum zero modulo $p^2$. Sorting loses no case since the assertion is permutation-invariant.

An independent exact row-reduction check found that all systems are inconsistent at $p=2,3,5,7$. The numbers of sorted residue multisets examined were $1,6,220,8568$, respectively, including those with a residue of high multiplicity. These are complete finite cases, not a proof for all primes.

Gemini Neon suggested the coset argument and the fixed-residue reduction on December 15, 2026. Andrew Caleshu's research project independently reviewed both and ran the finite verification. No claim of priority is made.
