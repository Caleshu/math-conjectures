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


## Prime bad liftings are constant on each residue class

For an odd prime $p$, assume that a length-$2p-1$ sequence of nonmultiples of $p$ has no good sum using $p$ or $p+1$ positions. Then any two entries with the same residue modulo $p$ have the same residue modulo $p^2$. This is stronger than the averaging reduction in the finite checker: it concerns the actual lifts in every hypothetical counterexample.

**Common completions.** Let $T$ be $2p-3$ nonzero residues, with all multiplicities at most $p-1$. The union of its $(p-1)$-term and $p$-term sumsets contains every nonzero residue. We prove this using Cauchy–Davenport.

* If the maximum multiplicity is at most $p-2$, order equal entries consecutively, pair positions $i$ and $i+p-2$ for $1\le i\le p-2$, and leave one singleton $z$. Each pair consists of distinct residues. Selecting one term from each pair and the singleton gives at least $p-1$ sums. If this exhausts just $p-1$ sums and not $p$, then any two pairs have a sumset of size at most three by adding the remaining pairs and applying Cauchy–Davenport. Their differences therefore agree up to sign, so orient all pairs as $\{u_i,u_i+d\}$ for a fixed $d\ne0$. Write $U=\sum_i u_i$. The original selections omit only $z+U-d$. Selecting both terms of pair $i$, no singleton, and one from each other pair instead omits exactly $U+u_i-d$ and $U+u_i$. For the original missing residue to stay missing, $z$ must belong to pair $i$ for every $i$. This makes the multiplicity of $z$ at least $p-1$, a contradiction. Hence the $(p-1)$-term sums alone fill the field.
* If one residue $x$ has multiplicity $p-1$, subtract $x$ from each of the other $p-2$ terms, obtaining a sequence of nonzero differences. Write $W$ for all of their subset sums including the empty subset, and $W^+$ for sums of nonempty subsets. The $(p-1)$-term sums are $W-x$, and the $p$-term sums are $W^+$. Cauchy–Davenport gives $|W|\ge p-1$. If $W$ is the whole field, so is $W-x$. Otherwise $W$ omits one residue, say $e$. Then $W^+$ can omit only $0,e$, and $W-x$ omits only $e-x$. Because $x$ is nonzero, these two sumsets together omit no nonzero residue.

Now remove two positions of equal residue $r$ from the hypothetical bad lifting. The high-multiplicity argument above ensures that the remaining sequence satisfies the hypothesis just proved. Choose a set of $p-1$ or $p$ remaining positions with sum $-r$ modulo $p$. Appending either removed entry gives an eligible sum, which by badness must be zero modulo $p^2$. Subtracting shows those entries are congruent modulo $p^2$.

Gemini Neon found the common-completion argument; the project checked it independently and simplified the second case. This is a structural restriction, not a proof of the prime case.

## Composite modulus 6 (December 15, 2026)

The finite claim also holds at $n=6$, including mixtures of residues that do not share a nonzero coset. The [exact JavaScript checker](check_sun_zero_sum_6.js) enumerates all $\binom{15}{4}=1,365$ sorted profiles of 11 residues in $\{1,2,3,4,5\}$. For each profile write $a_i=r_i+6q_i$ modulo 36. A bad lift exists exactly when, for every six- or seven-term index set $I$ with $6\mid\sum_{i\in I}r_i$, the equations
\[
\sum_{i\in I}q_i=-\frac{1}{6}\sum_{i\in I}r_i\pmod 6
\]
are simultaneously solvable. By the Chinese remainder theorem, this is equivalent to solvability over both $\mathbb F_2$ and $\mathbb F_3$. Exact elimination rules out 1,152 profiles already over $\mathbb F_2$ and the other 213 over $\mathbb F_3$. A separate streaming elimination, interleaving the two fields, also ruled out all 1,365.

Run `node ResearchNotes/check_sun_zero_sum_6.js` from the repository root. This is a complete finite-modulus check, not a proof for arbitrary composite $n$. No priority claim is made.


## Composite modulus 8 (December 15, 2026)

The conjecture also holds at n=8, without assuming the terms have the same parity. The [standalone exact replay](check_sun_zero_sum_8.js) enumerates all binom(21,6)=54,264 sorted profiles of 15 nonzero residues modulo 8. Every profile has at least one eligible count vector (length 8 or 9 and residue sum divisible by 8), and all 54,264 systems are inconsistent modulo 8. A separate integer elimination, using a pivot of least 2-adic valuation and both row and column swaps, replayed all profiles with identical totals.

For each entry of residue r write its lift as r+8q. For a given profile, call a class split if an eligible count vector uses at least one but not all copies. In any bad lifting, the q values of a split class coincide modulo 8: keep all other positions of the eligible set and swap any two members of the class, then subtract the two sums modulo 64. An unsplit class is always entirely included or entirely omitted, so only its total q enters. That total is unrestricted modulo 8 (set one member to the desired value and all others to zero). Thus the search uses one variable per class, including classes of even multiplicity, without dividing by multiplicities. Each eligible count vector c gives a row with coefficient c_r for a split class and the indicator of c_r>0 for an unsplit class, and right side −sum(r c_r)/8 modulo 8. Solvability is equivalent to a bad lift, since any solution can be expanded to lifts with the specified class values or totals.

The replay uses ordinary elimination for unit pivots over Z/8Z. When no odd coefficient is left, an odd right side is impossible; otherwise divide all equations by two and solve over Z/4Z, then analogously over Z/2Z. This is exact because every solution to the reduced system lifts to a solution of the even equations in the original modulus, and eliminated unit pivots can be recovered by back-substitution. Run `node ResearchNotes/check_sun_zero_sum_8.js` from the repository root. This settles modulus 8 only, and makes no priority claim.

## Two residue classes, for every modulus

Sun's Conjecture 1.1(i) holds for any \(n>1\) if the sequence uses at most two residue classes modulo \(n\). More generally, the swap observation below handles any sequence with a residue of multiplicity at least \(n+1\).

Call a selection eligible if it has \(n\) or \(n+1\) positions and its sum is zero modulo \(n\). If all eligible sums vanish modulo \(n^2\), then an eligible selection using a nonempty proper subset of a residue class forces all entries in that class to be equal modulo \(n^2\): fix the other positions and replace one chosen entry by any unchosen one.

If a nonzero residue \(a\) occurs at least \(n+1\) times, an eligible \(n\)-selection solely from that class splits it. Its entries therefore all equal some \(A\) modulo \(n^2\); its sum is \(nA\not\equiv 0\pmod{n^2}\), a contradiction.

Otherwise, in the two-class case the multiplicities are \(n\) for \(a\) and \(n-1\) for \(b\). Let \(d\) be the additive order of \(a-b\) modulo \(n\). If \(d<n\), choose \(n-d\) entries of residue \(a\) and \(d\) of residue \(b\). This is eligible and splits the \(a\)-class. If \(d=n\), solve \(j(a-b)+b\equiv 0\pmod n\) with \(0\le j<n\). The solution is neither 0 nor 1 since \(b,a\ne0\) modulo \(n\). Hence \(2\le j<n\). Choose \(j\) entries of residue \(a\) and \(n+1-j\) of residue \(b\); this is also eligible and splits the \(a\)-class. In both cases the swap observation makes all \(n\) entries of residue \(a\) congruent modulo \(n^2\), so taking the entire class gives the desired nonzero multiple of \(n\) modulo \(n^2\).

This is an elementary restricted proof, not a solution for arbitrary residue support. An exact arithmetic check replayed the count selections for all 87,360 ordered nonzero distinct residue pairs over \(2\le n\le65\). No priority claim is made.

## Twice an odd prime, with exactly one even entry

**Proposition.** If \(p\) is an odd prime, Sun's Conjecture 1.1(i) holds for \(n=2p\) whenever exactly one of the \(4p-1\) entries is even.

Write the \(4p-2\) odd entries as \(1+2x_i\). If there are three disjoint \(p\)-term zero-sum blocks of the \(x_i\) modulo \(p\), denote their integer sums by \(pc_1,pc_2,pc_3\). The corresponding original entries from any two blocks have sum \(2p(1+c_i+c_j)\). If all three of those \(2p\)-term sums are zero modulo \(4p^2\), then all the \(c_i\) are congruent modulo \(2p\) and \(1+2c_1\equiv0\pmod{2p}\), impossible. It suffices to find a zero-sum set of \(3p\) of the \(x_i\), since two applications of Erdős–Ginzburg–Ziv peel off two \(p\)-term blocks and the remaining block is also zero-sum.

Here is the needed structural dichotomy. Let \(m_r\) be the multiplicities of the \(x_i\) modulo \(p\) and put \(k=p-2\). If some \(m_r\ge3p\), there is an immediate monochromatic zero-sum set of length \(3p\). Otherwise, if at least three residues occur then \(\sum_r\min(m_r,k)\ge2p-3=2k+1\). Indeed, two classes of size at least \(k\) and a third supply \(2k+1\); if there is exactly one such class then at least \(p-1\) entries lie outside it, and no outside multiplicity is truncated. If there is no such class, the sum is \(4p-2\). Take \(\min(m_r,k)\) entries per residue and partition them into \(k\) nonempty groups, each with distinct residues: in a list with each residue contiguous, distribute the entries round-robin among the groups. By iterated Cauchy–Davenport, the \(k\)-term sums formed by taking one from each group have at least \(\min(p,\sum_r\min(m_r,k)-k+1)=p\) possible residues. Choose the sum equal to the total of all \(4p-2\) entries. The complement is the required zero-sum \(3p\)-set.

It remains to consider two residues of the \(x_i\) (one residue is already immediate). If the sum of the integer quotients of their multiplicities upon division by \(p\) is at least three, take three disjoint monochromatic blocks. Otherwise both multiplicities must be \(p-1\bmod p\), since they total \(4p-2\). Up to order the possibilities are \((p-1,3p-1)\) and \((2p-1,2p-1)\). The first has an odd residue modulo \(2p\) with at least \(2p+1\) entries, handled by the preceding high-multiplicity observation.

For the balanced case let \(a,b\bmod 2p\) be the two odd residues, with \(2p-1\) entries each, and \(e\) the lone even entry. The residues \(a,b\) are distinct modulo \(p\), and \(e\not\equiv0\pmod p\) as \(e\) is even and not divisible by \(2p\). Let \(j\) be the unique integer \(1\le j\le p-1\) with \(j(a-b)+e\equiv0\pmod p\). For \(i=j\) and for \(i=j+p\), the selection of \(i\) entries from class \(a\), \(2p-i\) from class \(b\), and \(e\) is eligible: parity and the congruence modulo \(p\) give divisibility by \(2p\). If both families of sums vanish modulo \(4p^2\), swaps in the first family force a common lift \(A\) for class \(a\), and swaps in the second force a common lift \(B\) for class \(b\). Subtract the two sums to get \(p(A-B)\equiv0\pmod{4p^2}\), contradicting \(a\ne b\pmod p\).

This is a restricted proof, not a resolution for general even \(n\) or multiple even entries. The block approach builds on the odd-coset argument above. An exact subset-sum replay checked the dichotomy for all 7,381 multiplicity profiles at \(p=3,5\), and separately checked the two balanced selections for 37,796 residue triples at primes through 31.

## All even moduli, with exactly one even entry

**Theorem.** Sun's Conjecture 1.1(i) holds for every even \(n\) when exactly one entry is even. The case \(n=2\) is vacuous because every even entry would be divisible by \(n\). Write \(n=2m\) with \(m\ge2\), and write the \(4m-2\) odd entries as \(1+2x_i\). The three-block argument above works unchanged with \(m\) replacing \(p\). In particular, a zero-sum subsequence of \(3m\) of the \(x_i\) modulo \(m\) suffices.

We show that, if such a subsequence does not exist, the \(x_i\) use exactly two residues with difference a generator of \(\mathbb Z/m\), each with multiplicity \(-1\bmod m\). For \(m=2\) this follows by counting monochromatic pairs: the sum of the two multiplicities is six, and taking integer halves gives at least three pairs unless both are odd.

For \(m\ge3\) set \(k=m-2\) and \(G=\mathbb Z/m\), and let \(H\) be the stabilizer of the set of \(k\)-term sums of the \(x_i\) in \(G\). Complements show that this set omits the total sum, and hence \(d=[G:H]\ge2\). By [DeVos–Goddyn–Mohar, Corollary 1.5](https://www.sfu.ca/~mohar/Reprints/2009/BM09_AM220_DeVos_KneserAdditionTh.pdf#page=4), if \(M_C\) counts entries in each coset \(C\) of \(H\), then
\[
\sum_{C\in G/H}\min(k,M_C)\le k+d-2.
\]
Indeed the sumset occupies at most \(d-1\) cosets, and Corollary 1.5 gives the lower bound \(1-k+\sum_C\min(k,M_C)\) on the number occupied.

If \(H\) is nontrivial, \(d\le m/2\), so \(2k>k+d-2\). There must be exactly one coset with multiplicity at least \(k\): two violate the inequality, and if none is truncated the left side is \(4m-2\). At most \(d-2\) entries lie outside that coset. Set \(q=m/d\), and translate the coset to the cyclic group \(H\) of order \(q\). From at least \(4m-d\) entries there, repeatedly use Erdős–Ginzburg–Ziv to extract \(3d\) disjoint zero-sum blocks of \(q\) translated entries. This extraction needs only \((3d+1)q-1\) entries, and \(4m-d-((3d+1)q-1)=(d-1)(q-1)\ge0\). Group these into three groups of \(d\) blocks. Each group has \(m\) entries and translates back to a zero-sum block modulo \(m\), a contradiction.

For \(H=\{0\}\), the inequality becomes \(\sum_r\min(k,M_r)\le2m-4=2k\). A class of size at least \(3m\) gives three monochromatic blocks. If there are at least three classes but no such large class, then two classes of size at least \(k\) and a third supply at least \(2k+1\) in the capped sum. If there is just one class of size at least \(k\), the other classes supply at least \(m-1=k+1\) and are not truncated. If there is none, the capped sum is \(4m-2\). All contradict the bound. The single-class case also gives monochromatic blocks, so exactly two classes remain. To avoid three monochromatic \(m\)-blocks their two multiplicities must both be \(-1\bmod m\), as their sum is \(4m-2\). After extracting two monochromatic blocks, there are \(m-1\) of each class left. If their difference has additive order \(D<m\), then \(D\) of one and \(m-D\) of the other give a third block. Thus their difference generates \(G\), proving the dichotomy.

As above, multiplicities \((m-1,3m-1)\) are handled by the high-multiplicity swap observation. Otherwise the two odd residue classes modulo \(2m\), denoted by integer representatives \(a,b\), both have \(2m-1\) copies. Let \(e\) be the even entry. Now \((a-b)/2\) is invertible modulo \(m\), and \(e/2\not\equiv0\pmod m\). Choose \(1\le j\le m-1\) with \(j(a-b)/2+e/2\equiv0\pmod m\). The two eligible selections with \(e\) take \(j\) or \(j+m\) copies of \(a\), with the balance of their \(2m\) odd entries from \(b\). If all eligible sums vanished modulo \(4m^2\), swaps in the first selection force a common lift \(A\) of \(a\), and swaps in the second force a common lift \(B\) of \(b\). Subtracting the two sums gives \(m(A-B)\equiv0\pmod{4m^2}\), contradicting their distinct residues modulo \(2m\).

The proof does not require a search. An exact check of the intermediate dichotomy replayed all 88,798 transformed residue profiles at \(2\le m\le6\). This strengthens the odd-prime case above, but does not address arbitrary mixtures of even and odd entries and is not a solution of the unrestricted conjecture.

## All even moduli, with exactly two even entries

**Theorem.** Sun's Conjecture 1.1(i) holds at every even modulus \(n=2m\) when exactly two entries are even.

The case \(m=1\) is vacuous. At \(m=2\), fix the two even residues to 2 modulo 4, assign 1 or 3 to each of the five odd positions, and lift each of the seven positions by any multiple of 4 modulo 16. Direct checking of the \(32\cdot4^7=524288\) choices against all 4- or 5-position selections gives a good sum in each. For \(m=3,4\) use the full modulus checks above. Assume \(m\ge5\), and suppose all eligible sums vanish modulo \(n^2\).

A residue class of size \(n+1\) or more is already handled by the swap argument. A class of size \(n\) is also impossible, for any modulus. Let its residue be \(a\), and subtract \(a\) from each of the \(n-1\) outside residues. If these differences have a nonempty zero-sum subset, top it up with copies of \(a\) to make a splitting eligible \(n\)-selection. If not, any ordering of the differences has \(n\) distinct partial sums (including 0); thus it enumerates the group. Swapping adjacent terms changes only one partial sum, which must stay the same. So all the differences are equal, and their subset sums are the entire group. Choose a subset summing to \(-a\). It has size at least 2, since the original entries are nonzero modulo \(n\). Top it up to \(n+1\) terms with \(a\), again making a splitting eligible selection. In either case swaps make the lifts of \(a\) all equal, so using the whole class gives a contradiction. Consequently all odd residue multiplicities are at most \(2m-1\).

Write the \(4m-3\) odd entries as \(1+2x_i\). Any zero-sum \(3m\)-set of the \(x_i\) modulo \(m\) yields three blocks by EGZ, and comparing their three pairwise unions gives the parity contradiction above. Otherwise the \((m-3)\)-term sums omit the total sum. Put \(k=m-3\) and let \(H\) be their stabilizer, of index \(d\ge2\). The [DeVos–Goddyn–Mohar bound](https://www.sfu.ca/~mohar/Reprints/2009/BM09_AM220_DeVos_KneserAdditionTh.pdf#page=4) gives \(\sum_C\min(k,M_C)\le k+d-2\) for coset multiplicities. For nontrivial \(H\), \(2k>k+d-2\); exactly one coset has at least \(k\) entries, and at most \(d-2\) entries lie outside it. Its size is at least \(4m-d-1\ge (3d+1)(m/d)-1\), since \(m-d-m/d=(d-1)(m/d-1)-1\ge0\). The same subgroup EGZ extraction as above gives three blocks. Thus \(H\) is trivial.

The cap is now \(2k+1\). At most two residue classes have at least \(k\) entries. If only one did, at least \(3m-1\) entries would be in it, which is impossible by the class-size bound; if none did, the full \(4m-3\) entries exceed the cap. Thus there are precisely two heavy classes and at most one singleton outside them. Both heavy classes have at least \(2m-3\) entries, by the total length and the upper bound \(2m-1\) on each. After extracting \(m\) copies from each, their leftovers are \((m-1,m-2)\), \((m-2,m-2)\), or \((m-1,m-3)\), up to order. If the difference of the two \(x_i\) residues had order \(2\le D<m\), then \(D\le m/2\le m-3\) for \(m\ge6\) (and no such proper order occurs for \(m=5\)). Taking \(D\) from the smaller leftover class and \(m-D\) from the other would give a third block. Therefore the difference generates \(\mathbb Z/m\).

In the original odd sequence, taking \(m\) copies of each heavy class has sum zero modulo \(2m\) and splits both classes. Let \(A,B\) be their common lifts, forced by swaps; we have \(m(A+B)\equiv0\pmod{4m^2}\) and \((A-B)/2\) is a unit modulo \(m\).

**With a singleton**, normalize the heavy \(x_i\) residues to \(0,1\), with 1 representing the smaller class. The singleton has normalized residue \(z\in[2,m-1]\). A block using it would need \(m-z\) copies of 1 and \(z-1\) copies of 0, both in \([1,m-2]\). This works with balanced leftovers; with \((m-1,m-3)\) it only fails at \(z=2\). Write \(C\) for the original singleton lift. The eligible selection consisting of it and \(m-2\) copies of \(B\), \(m+1\) of \(A\), gives \(C\equiv2B-A\pmod{4m^2}\). When selecting \(2m\) odds, count \(C\) as two \(B\)'s minus one \(A\) for computing their sum. Without \(C\) the effective \(B\)-count ranges from 1 to \(2m-3\); with \(C\) it ranges from 2 to \(2m-1\). Fix one even entry \(E\). The eligible selections augmented by \(E\) have effective count in a single nonzero residue class modulo \(m\), since \((B-A)/2\) is a unit and \(E/2\) is not zero modulo \(m\). Both representatives from 1 to \(2m-1\) are attainable. Subtracting the two sums gives \(m(B-A)\equiv0\pmod{4m^2}\), impossible.

**Without a singleton**, take \(A\) to have multiplicity \(2m-1\) and \(B\) to have \(2m-2\). Put \(u=(A-B)/2\). For a selection of \(2m\) odds and one particular even entry \(E\), the allowed counts \(i\) of \(A\) range from 2 to \(2m-1\), and eligibility requires \(ui+E/2\equiv0\pmod m\). If the nonzero required residue for \(i\) were not 1, there would be two representatives in this interval differing by \(m\); comparing their eligible sums is impossible as above. Hence each even entry forces \(i\equiv1\pmod m\). Substituting \(i=m+1\) and using \(m(A+B)\equiv0\) gives both even lifts congruent to \(E\equiv B-A\pmod{4m^2}\).

Now take both even entries and \(2m-2\) odds. The \(A\)-count \(i\) can range from 0 to \(2m-2\), with eligibility \(ui\equiv B-E\equiv A\pmod m\). The only residue without two representatives is \(m-1\). At \(i=m-1\) the sum is \((m-1)(A+B)+2E\equiv0\pmod{4m^2}\). This gives \(A+B\equiv2(B-A)\), so \(B\equiv3A\pmod{4m^2}\). But then \(m(A+B)\equiv0\pmod{4m^2}\) implies \(m\mid A\), contradicting that \(u\equiv-A\pmod m\) is a unit.

Arbitrary parity mixtures, and hence the full conjecture, remain open.

### Independent check: odd walks of blocks

A Claude Opus 5.5 proof attempt independently closed the two exceptional residue patterns used in the two-even proof, without checking the preceding stabilizer reduction. It also supplied this stronger block criterion for use in later cases.

Form the graph whose vertices are \(m\)-term subsets of the odd positions with \(x\)-sum zero modulo \(m\), with edges between disjoint blocks. An odd closed walk in this graph suffices. If the sums on its blocks are \(ms_i\), then failure on every adjacent union gives \(s_i+s_{i+1}\equiv-1\pmod{2m}\). In particular the parities of the \(s_i\) must alternate, which is impossible on an odd closed walk. The three-disjoint-block argument is the triangle case.

In particular, suppose a zero-sum \(m\)-block has counts \(c_r\) in each residue class \(r\), and each used class contains at least \(2c_r+1\) available positions. Within such a class, label \(2c_r+1\) positions cyclically, and take the \(c_r\)-position intervals starting at the multiples of \(c_r\). Consecutive intervals are disjoint, producing a closed walk of odd length \(2c_r+1\). Lengthen shorter walks by traversing an edge out and back until all have the same odd length. At each step take the union of the class-wise intervals. This produces the required odd closed walk in the block graph.

## All even moduli, with exactly three even entries

**Theorem.** Sun's Conjecture 1.1(i) holds for every even \(n\) when exactly three entries are even.

Let \(n=2m\). The case \(m=1\) is vacuous, and \(m=3,4\) follow from the full modulus checks above. The [standalone replay](check_sun_zero_sum_three_even.js) directly checks 262,144 lifts at \(m=2\). At \(m=5,6\), after skipping the profiles covered by the high-multiplicity or three-block arguments above, it rules out respectively 12,900 and 12,390 pairs of odd and even residue profiles by exact modular elimination. The same split-class argument used for modulus 8 is valid here: every split odd class has a common lift by swaps, and an unsplit one contributes its total lift. The three even lift variables remain separate. The code solves the systems modulo the prime-power factors of \(2m\); after eliminating unit pivots over a prime power, the unused rows must have right sides divisible by the prime, and one divides those rows through by that prime to continue.

Assume \(m\ge7\) and all eligible sums vanish modulo \(4m^2\). Each class modulo \(2m\) has at most \(2m-1\) entries by the high-multiplicity argument. Write the \(4m-4\) odd entries as \(1+2x_i\). A \(3m\)-term zero sum among the \(x_i\bmod m\) would give three disjoint blocks as above. Assuming none exists, apply the [DeVos–Goddyn–Mohar bound](https://www.sfu.ca/~mohar/Reprints/2009/BM09_AM220_DeVos_KneserAdditionTh.pdf#page=4) to the complementary \(k=m-4\) sums. For their stabilizer \(H\) of index \(d\), this gives \(\sum_C\min(k,M_C)\le k+d-2\). If \(H\) were nontrivial then \(d\le m/2\), so \(2k>k+d-2\) and exactly one coset has at least \(k\) entries. That coset has at least \(4m-d-2\) entries. With \(q=m/d\), this is at least \((3d+1)q-1\) since \((d-1)(q-1)\ge2\). The subgroup EGZ argument then gives three blocks, a contradiction. Thus \(H\) is trivial and the cap is \(2k+2\).

As \(k\ge3\), there are at most two classes with multiplicity at least \(k\). If there were one such class, there would be at most \(k+2=m-2\) other entries, so that class would have size at least \(3m-2\). If there were none, the cap would fail. Hence just two heavy classes remain, with \(t\le2\) entries outside them. Write their multiplicities \(2m-r\), \(2m-s\), where \(r,s\ge1\), \(r+s=4+t\). Their \(x_i\)-residue difference must generate \(\mathbb Z/m\). Otherwise its order \(D\) is between \(2\) and \(m/2\), and there exists a multiple \(j\) of \(D\) in \([3,m-3]\): take \(j=D\) if \(D\ge3\), else \(j=4\). An \(m\)-block with \(j\) from one and \(m-j\) from the other then meets the odd-walk criterion above, since each class contains at least \(2m-5\) entries.

Taking \(m\) copies from each heavy class gives an eligible \(2m\)-selection that splits both classes. Let \(A,B\) be their common odd lifts modulo \(4m^2\), \(v=(B-A)/2\) a unit modulo \(m\); the selection gives \(m(A+B)\equiv0\pmod{4m^2}\), so \(A\equiv-v\pmod m\). Normalize the two \(x_i\) residues to 0 and 1. An outside entry of normalized residue \(c\in\{2,\ldots,m-1\}\) can go into a \(2m\)-selection with only that outside entry and with \(j=m-c\) or \(2m-c\) copies of \(B\), filling with \(A\). The first count is feasible iff \(c\le m-r+1\), the second iff \(c\ge s\). They cannot both fail since \(r+s\le6\), and cannot both be feasible since subtracting the eligible sums would give \(m(B-A)\equiv0\pmod{4m^2}\). Thus each such entry is congruent modulo \(4m^2\) to \(A+w(B-A)\), where either \(w=c\in[2,s-1]\) or \(w=c-m\in[2-r,-1]\).

For a selection of \(L\) odds, define the effective \(B\)-count to be the actual \(B\)-count plus the sum of the selected outside weights. Choosing \(h\) specified outside entries of total weight \(w'\) makes the attainable interval
\[
\left[w'+\max(0,L-h-2m+r),\;w'+\min(2m-s,L-h)\right].
\]
Take the union over all subsets of the \(t\) outside entries, yielding \(I\) for \(L=2m\) and \(J\) for \(L=2m-2\). Two attainable counts in the same residue modulo \(m\) that differ by \(m\) cannot both be eligible, because their sums differ by \(m(B-A)\).

Here is the full finite endpoint check (only the deficits \(r,s\) and the at most two outside weights are enumerated, not the modulus). Each constituent interval has constant lower endpoint and upper endpoint \(2m\) plus a constant. The unions are intervals: direct substitution at \(m=7\) checks overlaps, which are preserved as \(m\) grows. Discard cases in which \(I\) contains two representatives of 0 modulo \(m\). For the others \(I=[a,2m+b]\) with \(a>0>b\); the only nonzero residues not represented twice are \(Z=\{1,\ldots,a-1\}\cup\{b+1,\ldots,-1\}\) (signed notation). Enumerating \(r+s=4+t,\ t=0,1,2\) and each weight in the two stated ranges yields 30 unordered patterns, 18 discarded for residue 0 and five more for \(Z=\varnothing\). The remaining seven are:

| \(r,s\) | Weights | \(Z\) | \(J\) |
|---|---|---|---|
| \(1,3\) | none | \(\{-2,-1\}\) | \([0,2m-3]\) |
| \(2,2\) | none | \(\{-1,1\}\) | \([0,2m-2]\) |
| \(3,1\) | none | \(\{1,2\}\) | \([1,2m-2]\) |
| \(1,4\) | \(2\) | \(\{-1\}\) | \([0,2m-2]\) |
| \(2,3\) | \(2\) | \(\{1\}\) | \([0,2m-1]\) |
| \(3,2\) | \(-1\) | \(\{-1\}\) | \([-1,2m-2]\) |
| \(4,1\) | \(-1\) | \(\{1\}\) | \([0,2m-2]\) |

Every even entry \(E\) must have \(-E/(2v)\bmod m\) in \(Z\): this is the eligible count residue in \(I\) when adding just \(E\), and it is nonzero. Among the three even entries, two therefore have the same signed value \(z\in Z\). Select both of them and \(2m-2\) odds. Since \(A\equiv-v\bmod m\), the eligible effective count in \(J\) is \(2z-1\bmod m\). In every row the displayed \(J\) contains two representatives of this residue with difference \(m\) for each \(z\in Z\). The two sums cannot both vanish modulo \(4m^2\). This contradiction closes the three-even case.

This theorem does not assert the conjecture for arbitrary mixtures.

## Any fixed number of even entries, for all sufficiently large even moduli

**Theorem.** Let \(t\ge1\), and let \(n=2m\) with \(m\ge10(t+1)^2\). Then Sun's Conjecture 1.1(i) holds for every sequence with exactly \(t\) even entries. In particular, the number of even entries in any counterexample at large even modulus must grow at least on the order of the square root of the modulus.

Suppose every eligible selection has sum zero modulo \(4m^2\). The high-multiplicity argument above ensures that every residue class modulo \(n\) has size at most \(2m-1\). On the \(4m-1-t\) odd entries write \(a_i=1+2x_i\). If the transformed sequence has a zero-sum subsequence of length \(3m\) modulo \(m\), the three-block argument applies. Otherwise the \(k=m-1-t\) sums omit the total. For their stabilizer \(H\) of index \(d\ge2\) in \(\mathbb Z/m\), [DeVos–Goddyn–Mohar](https://www.sfu.ca/~mohar/Reprints/2009/BM09_AM220_DeVos_KneserAdditionTh.pdf#page=4) gives \(\sum_C\min(k,M_C)\le k+d-2\). If \(H\) is nontrivial then \(d\le m/2\) and \(2k>k+d-2\), so exactly one coset has at least \(k\) entries and at most \(d-2\) are outside it. With \(q=m/d\), the coset size is at least \(4m+1-t-d\ge(3d+1)q-1\): for \(d,q\ge2\), \(d+q\le m/2+2\). Subgroup EGZ gives three blocks, a contradiction.

For trivial \(H\) the cap is \(2k+t-1\). Since \(k>t-1\), at most two classes have multiplicity at least \(k\); if there were just one, it would have at least \(3m+1-t>2m-1\) entries, and if there were none the cap would fail. Thus there are two heavy classes and \(j\le t-1\) outsiders. Let their sizes be \(2m-r,2m-s\), where \(r,s\ge1\) and \(r+s=1+t+j\le2t\). Their difference in the \(x_i\)-residues generates \(\mathbb Z/m\). Otherwise it has order \(2\le D\le m/2\); a multiple \(c\) of \(D\) in \([t,m-t]\) exists (take \(D\) when \(D\ge t\), otherwise the least multiple \(\ge t\)). A mixed zero-sum block taking \(c,m-c\) copies of the two classes satisfies the cyclic-interval criterion above, again a contradiction.

Normalize the two \(x_i\)-residues to \(0,1\), and let \(A,B\) be the corresponding original odd lifts. The eligible selection of \(m\) from each splits both, so swaps force common lifts and \(m(A+B)\equiv0\pmod{4m^2}\). Put \(v=(B-A)/2\), which is invertible modulo \(m\); thus \(A\equiv-v\pmod m\). As in the three-even case, an outsider of normalized residue \(c\in[2,m-1]\) can be included with \(m-c\) or \(2m-c\) copies of \(B\) and the balance \(A\), making \(2m\) odds. The first count is feasible iff \(c\le m-r+1\), the second iff \(c\ge s\). At least one works and both cannot work. The outsider therefore equals \(A+w(B-A)\) modulo \(4m^2\), with \(w\in[2,s-1]\cup[2-r,-1]\). Let \(j_+,j_-\) count the positive and negative weights, and let \(M_+,M_-\) be their respective sums of absolute values; in particular \(M_\pm\ge j_\pm\), \(j_++j_-=j\) and \(M_++M_-\le2t(t-1)\).

For every even entry \(E\), write \(z=- (E/2)v^{-1}\bmod m\), taking the signed representative in
\[
[1,r-1]\ \cup\ [1-s,-1].
\]
Such a representative exists because we may select \(2m\) odds without any outsiders, with \(B\)-count from \(r\) to \(2m-s\), and then add \(E\). Any nonzero residue outside the indicated signed set would occur twice in that interval, at distance \(m\). The corresponding eligible sums cannot both vanish because the change is \(m(B-A)\not\equiv0\pmod{4m^2}\).

In general select \(k'\) even entries, and enough odds to make size \(2m\) if \(k'\) is even, size \(2m+1\) if \(k'\) is odd. The odd count is \(L=2m-2\lfloor k'/2\rfloor\), so the desired effective \(B\)-count modulo \(m\) is
\[
u=\sum_{\text{chosen evens}}z-\lfloor k'/2\rfloor .
\]
This follows by dividing the total sum by two and using \(A\equiv-v\pmod m\). If we include a specified set of \(h\) outsiders of total weight \(w'\), the feasible effective counts form the interval
\[
[w'+\max(0,L-h-2m+r),\quad w'+\min(2m-s,L-h)].
\]
This is just the available \(A\)- and \(B\)-multiplicity constraint. Two counts a distance \(m\) apart in the required residue would contradict failure.

Let \(P_+\) and \(P_-\) count the positive and negative \(z\)'s of the \(t\) even entries.

* If \(P_+>0\), choose all the positive \(z\)'s and all \(j_-\) negative outsiders. Then \(u\ge P_+-\lfloor P_+/2\rfloor>0\), and the lower endpoint is \(-M_-+\max(0,r-2\lfloor P_+/2\rfloor-j_-)\). If \(r\le P_++\lfloor P_+/2\rfloor+j_-+M_-\), both \(u\) and \(u+m\) are feasible. They clear the lower endpoint by the displayed inequality, and are below the upper endpoint by the size bound on \(m\). Therefore failure requires \(r\ge P_++\lfloor P_+/2\rfloor+j_-+M_-+1\).
* If \(P_->0\), choose all the negative \(z\)'s and all \(j_+\) positive outsiders. Then \(u\le-P_--\lfloor P_-/2\rfloor\), and the upper endpoint is \(2m+M_+-\max(s,2\lfloor P_-/2\rfloor+j_+)\). If \(s\le P_-+\lfloor P_-/2\rfloor+M_+\), both \(u+m\) and \(u+2m\) are feasible. For the upper endpoint, also use \(2\lfloor P_-/2\rfloor+j_+\le P_-+\lfloor P_-/2\rfloor+M_+\). The lower endpoint is cleared by the size bound on \(m\). Thus failure requires \(s\ge P_-+\lfloor P_-/2\rfloor+M_++1\).

For these endpoint checks, \(|u|\le2t^2\), all outsider shifts have magnitude at most \(2t(t-1)\), and the unshifted interval bounds differ from 0 and \(2m\) by at most \(2t\). Thus \(u+m\) is far from both ends whenever it is used.

If both signs occur, adding the necessary inequalities gives \(r+s\ge t+2+j_-+M_-+M_+\ge t+2+j\), a contradiction. If all \(z\)'s are positive, the necessary inequality for \(r\) and \(r+s=t+1+j\) imply \(s\le j_+\). Choose no evens and all positive outsiders. Their shift makes the upper endpoint \(2m+M_+-\max(s,j_+)\ge2m\), while the lower endpoint is below \(m\). The two eligible counts \(m,2m\) give a contradiction. If all \(z\)'s are negative, the necessary inequality for \(s\) implies \(r\le j-M_+\le j_-\). With no evens and all negative outsiders, the lower endpoint is at most zero and the upper endpoint exceeds \(m\). The eligible counts 0 and \(m\) again contradict failure.

This proof is uniform in \(t\) and has no finite-search step. It does not settle even moduli when the number of even entries is larger than the stated bound, nor the general odd-modulus conjecture.

### Linear cutoff: \(n\ge8t+4\)

The same result holds under the stronger cutoff \(m\ge4t+2\). The structural proof above (the stabilizer bound, heavy-class reduction, generator criterion, and signed outsider weights) already works with this bound. The only bounds that used \(m\) quadratic in \(t\) came from taking whole sign classes. Choosing prefixes instead gives the linear bound below. The sign-interval contradiction was also independently obtained by Claude Opus 5.5.

Retain \(r,s,j\) and write \(a,b\) for the numbers of negative and positive outsider weights, with sums of absolute values \(U,W\), respectively. Thus \(a+b=j\), \(U\ge a\), and \(W\ge2b\). Put \(R=r-a-U\) and \(S=s-W\).

**First \(R,S\ge1\).** If \(R\le0\), choose a smallest prefix of negative outsiders with total absolute weight \(U'\) and count \(a'\) satisfying \(U'+a'\ge r\). Each weight magnitude is at most \(r-2\). Minimality gives \(U'\le2r-3\) and \(U'+a'\le2r-2\). With no evens, choose actual \(B\)-counts \(U'\) and \(m+U'\); the corresponding effective counts are \(0,m\). They fit the actual-count interval \([\max(0,r-a'),\,2m-\max(s,a')]\), since \(U'\ge r-a'\) and \(U'+\max(s,a')\le\max(2r+s-3,2r-2)<4t+2\). This contradicts failure. If \(S\le0\), choose a smallest prefix of positive outsiders with total weight \(W'\ge s\) and count \(b'\). Then \(W'\le2s-2\) and \(W'\ge2b'\). Actual counts \(m-W',2m-W'\) fit the interval \([\max(0,r-b'),\,2m-\max(s,b')]\) and give effective counts \(m,2m\), again a contradiction. In the lower endpoint check use \(W'+r\le2s+r-2<4t+2\). Consequently
\[
 R+S=t+1+j-a-U-W\le t+1-j.
\]

**Use prefixes of the even sign classes.** For positive \(z\)'s let \(p\) count the whole class. If \(p+\lfloor p/2\rfloor\ge R\), take a shortest prefix of \(k'\ge1\) of them for which \(\sum z+\lfloor k'/2\rfloor\ge R\). Put \(c=2\lfloor k'/2\rfloor\) and \(u=\sum z-\lfloor k'/2\rfloor\). The increment in the crossing quantity \(u+c\) is at most \(r\), since positive \(z\le r-1\). Thus \(R\le u+c\le R+r-1\). Include all negative outsiders. Actual counts \(u+U,u+U+m\) meet the lower bound \(\max(0,r-c-a)\). They meet the upper bound \(2m-\max(s,c+a)\) since
\[
u+U+\max(s,c+a)\le \max(2r+s-1-a-c,\ 2r-1)<4t+2.
\]
The effective counts \(u,u+m\) are both eligible. Thus failure requires \(R\ge p+\lfloor p/2\rfloor+1\), also true when \(p=0\) by \(R\ge1\).

For the negative sign let \(\nu\) be its size, and if \(\nu+\lfloor\nu/2\rfloor\ge S\) take a shortest prefix with \(-u=-\sum z+\lfloor k'/2\rfloor\ge S\). The increment bound is \(s\), so \(-u\le S+s-1\). Include all positive outsiders. The actual counts \(u+m-W,u+2m-W\) lie below \(2m-\max(s,c+b)\): we have \(-u\ge S=s-W\), and \(-u\ge k'+\lfloor k'/2\rfloor\ge c+b-W\). The lower bound \(\max(0,r-c-b)\) holds since \(-u+W+r\le2s+r-1<4t+2\). Thus effective counts \(u+m,u+2m\) are both eligible. Failure requires \(S\ge\nu+\lfloor\nu/2\rfloor+1\), again including the empty sign class.

Adding gives \(R+S\ge p+\nu+2=t+2\), contradicting \(R+S\le t+1-j\). Therefore at any even modulus \(n\ge8t+4\) the conjecture holds for sequences with exactly \(t\) even entries; the proportion allowed here is now bounded below by a positive constant as \(n\) grows.

## All even moduli, with exactly four even entries

The conjecture also holds when \(t=4\), at every even modulus. For \(m\ge18\), the preceding linear cutoff applies directly. At \(m=2\) the [exact replay](check_sun_zero_sum_four_even.js) verifies all 131,072 lifts (four even and three odd positions); \(m=1\) is vacuous and \(m=3,4\) were fully checked above. For \(m=5,6,7,8\), start with all odd residue profiles, skip those handled by the high-multiplicity or odd-block criteria, and test whether the eligible all-odd selections alone already contradict failure. The numbers not discarded by these preliminary steps are \(60,60,90,120\), respectively. The exact split-class CRT verifier then checks all \(2,100, 4,200, 11,340, 25,200\) combinations with four even residues. All systems are inconsistent; the even variables were left separate.

For completeness, here is the reduction used for \(9\le m<18\). Apply the structural proof for fixed \(t\) with \(k=m-5\ge4\). In the nontrivial stabilizer case the majority coset supplies \(4m-d-3\) entries, at least \((3d+1)(m/d)-1\): for factors \(d,q\ge2\) of \(m\ge9\), \((d-1)(q-1)\ge3\). With trivial stabilizer, the cap \(2k+3\) leaves two heavy classes and \(j\le3\) outsiders. Their difference must generate modulo \(m\): if its order \(D\) is proper, the half-type interval
\[
[m-\lfloor(A_{\rm size}-1)/2\rfloor,\ \lfloor(B_{\rm size}-1)/2\rfloor]
\]
has at least \(m-5\) integers, since the two class sizes total at least \(4m-8\). This is at least \(D\) for \(m\ge10\), and also for \(m=9\) where \(D\le3\). A multiple of \(D\) in that interval gives an odd walk. The lift and signed weight argument above now applies: \(r+s=5+j\), and each outside weight is in \([2,s-1]\cup[2-r,-1]\).

The remaining endpoint check enumerates the 230 patterns of \(r,s\) and the unordered list of outside weights. For any fixed odd count \(L\), compute each interval of effective \(B\)-counts from the formula above and take their union (the code checks interval overlap). If the interval for \(L=2m\) already has two representatives of 0 modulo \(m\), the pattern is impossible. Otherwise the four even entries each have a signed value \(z\) lying among the nonzero residues not twice represented by that interval. The code enumerates the ordered nondecreasing four-tuples of these values. For each pair and triple it checks whether \(J\), the interval for \(L=2m-2\), contains two representatives of \(\sum z-1\bmod m\). That is the eligible count for two or three evens. Such a pair or triple forces a good selection by an \(m\)-swap. No pattern survives. The replay also runs this endpoint check at larger \(m\), although only \(9\) through \(17\) are required here.

The four-even proof still does not settle unrestricted parity mixtures.

### Shorter greedy proof of the linear swap step

Claude Opus 5.5 independently found the following version, which greedily mixes the two kinds of entries rather than choosing outsider prefixes and even prefixes separately. This proves the final swap step whenever \(m\ge r+s+\max(r,s)-1\), in particular under the fixed-\(t\) structural reduction with \(m\ge4t+2\).

There are two pools. The positive pool consists of \(z>0\) evens and \(w<0\) outsiders. For a subset of that pool with \(k'\) evens and \(h\) outsiders let \(p=\lfloor k'/2\rfloor\), \(u=2p+h\), and \(F=\sum z+p+\sum(|w|+1)\). The negative pool consists of \(z<0\) evens and \(w>0\) outsiders; use \(G=\sum |z|+p+\sum w\) there. Both scores are at least \(u\). The full scores sum to at least \(t+2j\ge r+s-1\); thus at least one full score reaches its target \(r\) or \(s\), respectively. Take the first prefix reaching that target in that pool. Each increment is at most \(r\) for \(F\) and \(s\) for \(G\), so \(r\le F\le2r-1\) or \(s\le G\le2s-1\).

With positive score \(F\), choose the actual numbers of heavy \(B\)- and \(A\)-entries to be \((F-u,2m-F)\). These are nonnegative and within the available counts, and remain so after translating this pair by \((m,-m)\): the limiting upper bound is \(F-u+s\le2r+s-1\le m\). The effective \(B\)-count of the first is \(\sum z-p\), so these are both eligible. With negative score \(G\), choose \((m-G,m+G-u)\) and again translate by \((m,-m)\). Both fit because \(G-u\ge0\), \(G\ge s\), and \(G+r-u\le2s+r-1\le m\). The effective count is \(m+\sum z-p\), so again both are eligible. In either case the swap contradiction finishes the argument.

### Neon’s independent inverse-EGZ proof of the three-block dichotomy

Gemini Neon independently proved the exactly-one-even case using a shorter structural argument. In a length-\(4m-2\) sequence modulo \(m\) with no three disjoint zero-sum \(m\)-sets, use EGZ twice to remove \(B_1,B_2\). The remainder, by the [inverse EGZ theorem](https://www.sciencedirect.com/science/article/pii/0012365X9400328G), affinely normalizes to \(0^{m-1}1^{m-1}\). A removed block with an entry \(z\in[2,m-1]\) can be exchanged with the block containing that entry, \(z-1\) of the remainder's zeros and \(m-z\) of its ones. In the new remainder both 0 and 1 still occur, so inverse EGZ forces exactly \(m-1\) of each. Thus the removed block had exactly the multiset \(z,0^{z-1},1^{m-z}\). If it instead has only zeros and ones it must be monochromatic.

If one removed block is mixed and the other monochromatic, the original sequence contains three pure blocks (two of the monochromatic residue and one of the other). If both are mixed, with entries \(z,w\), use a pure zero block, a pure one block, and a block of type \(z,0^{z-1},1^{m-z}\): the total zeros and ones suffice because \(w\ge2\) and \(w\le m-1\). Either would contradict the premise. So both removed blocks are monochromatic: the two original multiplicities are \(3m-1,m-1\) or \(2m-1,2m-1\), with generating residue difference. The end of Neon's proof then uses the same two eligible selections differing by \(m\) copies in the balanced case. This independently confirms the stated one-even theorem and gives an alternative to its DGM step.

## All even moduli, with exactly five even entries

The conjecture holds with exactly five even entries at every even modulus \(n=2m\). The linear cutoff settles \(m\ge22\). At \(m=1\) the premise is impossible; \(m=2\) is covered by 65,536 direct lift checks, and \(m=3,4\) by the full modulus checks above. The [exact replay](check_sun_zero_sum_five_even.js) handles the other moduli. In particular, the zero-sum \(3m\)-set prefilter uses the **\(m-6\)** complementary length, since the odd sequence has length \(4m-6\).

For \(5\le m\le10\), use the split-class CRT verifier, with the three-block, large-class, odd-walk, and odd-only-system prefilters used for four evens. At \(m=9,10\), additionally apply DGM to the \(k=m-6\) complementary sums. If their set omits the total and its stabilizer has index \(d\) and nontrivial order \(q=m/d\), then \(2k>k+d-2\), so exactly one coset is heavy. Its population is at least \(4m-d-4\ge (3d+1)q-1\), since \((d-1)(q-1)\ge4\). Subgroup EGZ would yield three blocks. Thus the stabilizer is trivial and the cap is \(2k+4\). At \(m=9\) the checker retains one odd profile per orbit under multiplication by units modulo \(2m\); every even profile is still tested for each retained odd profile. Multiplying the complete input by that unit preserves parity and divisibility modulo both \(2m\) and \(4m^2\). At \(m=10\), it suffices here to test the three-heavy-class case: when there are three, their capped sum exhausts the cap so there are exactly three classes and each has size \(\ge m-6\). The two-heavy-class case at \(m=10\) is covered by the endpoint test below; one or zero heavy classes violate the class bound or the cap.

| \(m\) | Odd profiles enumerated | Reaching full lift test | Combined odd/even profiles tested |
|---:|---:|---:|---:|
| 5 | 3,060 | 220 | 12,320 |
| 6 | 33,649 | 136 | 17,136 |
| 7 | 376,740 | 204 | 51,408 |
| 8 | 4,272,048 | 272 | 125,664 |
| 9 | 375,051 (cap-pruned, before unit symmetry) | 36 | 28,512 |
| 10 | 726,175 (cap-pruned, before the three-class test) | 8 | 10,296 |

Every tested lift system is inconsistent. Even entries retain independent lift variables even if they share a residue.

For \(11\le m\le21\) the cap leaves only two heavy classes and at most four outsiders. The two dominant sizes are at least \(2m-9\); their difference must generate modulo \(m\), because the half-type interval has at least \(m-6\) integers, at least any proper order for \(m\ge12\), and \(m=11\) is prime. In the two-heavy-class case at \(m=10\), both sizes are at least 11 and the larger is at least 15. If the difference had proper order 2 or 5, use a half-type block with respectively 4 from the smaller and 6 from the larger class, or 5 from each. So the difference generates here too.

Apply the signed outsider reduction from the linear proof, with \(r+s=6+j\), \(j\le4\). The replay enumerates the \(1,729\) deficit and unordered outsider-weight patterns for each \(m\) from 10 through 21. It computes the effective-count sets for \(2m,2m-2,2m-4\) chosen odds. Two counts congruent to zero in the first set suffice. Otherwise any even signed value must avoid residues with two representatives in the first set. For every remaining five-tuple of such values, the checker examines all subsets of size \(k'\): it looks for two representatives of \(\sum z-\lfloor k'/2\rfloor\bmod m\) in the effective-count set for \(2m-2\lfloor k'/2\rfloor\) odds. This forces success, since the effective count range has width less than \(m^2\) (actual counts span at most \(2m-1\), and outsider shifts span at most 32): distinct eligible counts differ by \(am\), with \(0<|a|<m\), and give lifted sums differing by \(2amv\ne0\bmod4m^2\). No pattern survives.
