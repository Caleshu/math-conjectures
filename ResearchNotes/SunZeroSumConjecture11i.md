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


## Prime multiplicity reductions and exact verification at p = 11

Let $h$ be the maximum multiplicity of a nonzero residue modulo $p$. The conjecture holds when $h\ge p$. If $h>p$, replace one position at a time in eligible monochromatic $p$-subsets. In a bad lifting the swap forces all lifts of that residue to coincide modulo $p^2$, but then their $p$-term sum is a nonzero multiple of $p$. If $h=p$, take the distinguished residue $a$ and subtract $a$ from each of the other $p-1$ residues. All the differences are nonzero. Their subset sums fill $\mathbb F_p$, since each new difference strictly expands the running sumset unless already full. A subset summing to $-a$ has size $k\ge2$: it cannot be empty, and a singleton would correspond to an original zero residue. Combine these $k$ terms with any $p+1-k$ terms of residue $a$. Each such sum is eligible, and swaps again force the lifts of $a$ to coincide.

For the opposite range, distribute occurrences of each residue across distinct indexed layers, putting the $j$th occurrence in layer $j$. Write $s_j$ for the layer sizes and $D=\sum_j\lfloor s_j^2/4\rfloor$. Choose a central number of terms from each layer (floor or ceiling of half its size), rounding up on one more odd layer than is rounded down. The selected numbers sum to $p$. The reduction modulo $p$ is injective on each layer, whether or not the lifts repeat across layers. The second assertion of [Lemma 4.1 in *The zero-sum constant* $s_p^*$ *and inverse problem*](https://hub.valency.io/works/W_7yep59j3) applies to the sumset of these selections: if $D\ge2p-1$, there is a good $p$-term sum. In particular, from $\lfloor s^2/4\rfloor\ge2s-4$ we get $D\ge4p-2-4h$, so this settles $h\le(p-1)/2$ for odd primes. The remaining range is $(p+1)/2\le h\le p-1$ with $D\le2p-2$.

At $p=11$, [the exact C replay](check_sun_zero_sum_11i_p11.c) enumerates all 14,307,150 residue profiles. After removing $h\ge11$ and choosing one representative per multiplicative orbit, 1,338,337 profiles remain. The layer condition disposes of 967,027 of those, and exact row reduction finds all other 371,310 systems inconsistent. Counts by $h=6,7,8,9,10$ are 12,684; 75,864; 111,240; 102,654; 68,868. An independent reimplementation reproduced these counts.

The replay uses one lift variable per nonzero residue, not one per position. This is exact: in a bad lifting, if an eligible count vector uses a proper nonempty portion of the copies of a residue, swaps force all lifts in that residue to agree. Otherwise eligible subsets use either all or none of those copies, so replacing their lifts by their mean in $\mathbb F_{11}$ preserves every equation. This mean exists because the multiplicities are less than 11. Conversely a solution with one variable per residue is directly a bad lifting. Multiplication of all lifts by a unit gives the residue-scaling symmetry. To replay, run the saved C file after compiling it with a standard C compiler, for example using cc with optimization enabled.

This settles the finite modulus 11 and narrows the prime case in general; it is not an all-primes result. The layer argument uses the referenced preprint's lemma, rather than a new proof of that lemma. The high-multiplicity argument, compression, and finite audit were checked by the project.
