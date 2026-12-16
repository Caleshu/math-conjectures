# Why one fixed pairing does not suffice for Sun 1.1(i)

For an odd prime $p$, the $n=2p$ instance of [Sun’s Conjecture 1.1(i)](https://arxiv.org/html/2606.18234v5) asks for a sum of $2p$ or $2p+1$ entries of a length-$4p-1$ sequence, divisible by $2p$ but not $4p^2$. No entry is divisible by $2p$.

Pairing within each parity leaves one entry $w$ unpaired and gives $2p-1$ integer half-sums $h_j$. A $p$-set of pairs would work if its half-sum were a nonzero multiple of $p$ modulo $2p^2$. **Even when every half-sum is a unit modulo $p$, this need not hold for a fixed pairing.**

Consider $p-1$ copies of $1$, $p-1$ copies of $2$, and one copy of $2p^2-2p+2$. If a $p$-set contains $k$ copies of $1$, its sum modulo $p$ is $-k$. Since $0\le k\le p-1$, the only eligible selection takes no $1$'s, and its sum is exactly $2p^2$. These half-sums even occur in an admissible original input: use $p-1$ pairs $(1,1)$, $p-1$ pairs $(2,2)$, the pair $(2,4p^2-4p+2)$, and the unpaired entry $1$. For this choice of pairing, adding $w$ never makes the resulting sum even. The obstruction concerns the pairing only, **not** the conjecture: a valid choice in the original input is **two of the original ones and $2p-1$ ordinary twos**: this uses $2p+1$ entries and sums to $4p$, which is not divisible by $4p^2$.

The next useful step is a statement about **all** pairings of a hypothetical counterexample, not about one sequence of half-sums. One necessary condition: if two disjoint index sets of the same size have sums congruent modulo $2p$, and there is a common disjoint completion to an eligible set of size $2p$ or $2p+1$, then their sums are congruent modulo $4p^2$ (subtract the two completed sums). A full proof would need to force such common completions or otherwise control the ability to re-pair, including the largely mixed parity regime.

Claude Code identified the fixed-pairing half-sum witness; the lifting to an admissible original input and the direct good selection were checked separately. This records a limitation of one proof strategy, not a solved instance count or priority claim.
