# Partial cases of Sun's conjecture with few odd entries

This complements the [few-even-entry results](SunZeroSumConjecture11i.md), using [Sun's Conjecture 1.1(i)](https://arxiv.org/html/2606.18234v5). Write the modulus \(n=2m\) and each even entry as \(2x\), with \(x\not\equiv0\pmod m\). Claude Opus 5.5 proposed these restricted arguments; the project checked and simplified them. Arbitrary mostly-even sequences are not covered.

## A large class among the evens

Suppose there are at most two odd entries. A transformed residue class \(r\bmod m\) with at least \(2m+1\) entries forces a good choice: any \(2m\) from it have sum divisible by \(m\), and if all such sums vanish modulo \(2m^2\), swaps force the entries to be equal modulo \(2m^2\). Their \(2m\)-term sum then cannot vanish because \(r\ne0\).

The same is true for a class of exactly \(2m\) entries if there are at least \(m\) other even entries, in particular for \(m\ge3\) with at most two odd entries. Subtract \(r\) from the outside transformed entries and use the cyclic Davenport constant to find a nonempty zero sum using at most \(m\) of them. Add sufficiently many entries of class \(r\) to make a \(2m\)-selection; this splits the class. In a failure, swaps force equal lifts in that class; taking the whole class now gives the contradiction. Consequently the conjecture holds with no odd entries and at most two transformed residues, since \(4m-1\) entries on at most two residues force a class of size at least \(2m\).

## One odd entry and at most two transformed residues

Under these assumptions the conjecture holds for every \(m\). The large-class argument reduces to sizes \(2m-1,2m-1\). Let \(u,v\) be the respective transformed lifts modulo \(2m^2\), forced to be common lifts by swapping in the \(2m\)-selection taking \(m\) from each class. If all eligible choices fail, this selection gives \(m(u+v)\equiv0\pmod{2m^2}\), so \(v=-u+2mw\) modulo \(2m^2\).

Let \(g=\gcd(u-v,m)\), \(h=m/g\). A \(2m\)-selection taking \(i\) from the first class is eligible iff \(h\mid i\); failure would give
\((i-m)u-mi w\equiv0\pmod{m^2}\).
If \(g=2\), taking \(i=m/2\) implies \(m\mid u\). If \(g\ge3\), subtract twice the congruence at \(i=h\) from that at \(i=2h\), again giving \(m\mid u\). Both are contradictions. If \(g=1\), then \(u-v\equiv2u\pmod m\) is a unit, so \(m\) is odd. The two \(2m+1\)-selections with first-class counts \((m+1)/2\) and \((3m+1)/2\) are feasible and eligible. Their lifted sums differ by \(m(u-v)\), a nonzero residue modulo \(2m^2\). Thus they cannot both fail.

## Two odd entries: the pair can be necessary

At modulus 6, take the nine even entries \(8,8,8,8,8,16,16,16,16\). The only even-only admissible 6- or 7-term total is 72, a multiple of 36. This is not a counterexample to the conjecture. If the two odd entries sum to \(s\), then according as \(s\equiv0,2,4\pmod6\) one can add even-entry sums \(\{48,72\},\{40,64\},\{32,56\}\), respectively, with admissible lengths. Each pair differs by 24, not a multiple of 36, so at least one full selection succeeds. This example shows that the odd pair cannot always be ignored.

## All even moduli with zero or exactly one odd entry

**Theorem.** Sun's Conjecture 1.1(i) holds at every even modulus \(n=2m\) if the sequence contains no odd entries or exactly one odd entry.

For \(m=1\) no even entry is allowed, so both cases are vacuous. Otherwise write each even entry as \(2x_i\), so \(x_i\not\equiv0\pmod m\). There are at least \(4m-2\) such entries. Call a set of \(m\) transformed entries with sum divisible by \(m\) a *block*, and write \(\psi(B)=\sum_{i\in B}x_i/m\bmod 2m\). If every eligible selection fails, the original sum on the union of two disjoint blocks is \(2m(\psi(B)+\psi(C))\equiv0\pmod{4m^2}\), so their \(\psi\)'s are opposite modulo \(2m\). If \(B,C\) intersect, the complement of their union has at least \(2m-1\) entries, so EGZ supplies a common disjoint block, and their \(\psi\)'s are equal. Three pairwise disjoint blocks therefore force \(2\psi=0\bmod 2m\), i.e. \(\psi\equiv0\pmod m\) on all three and hence, by the pairwise relations, on every block.

If there are \(4m-1\) even terms, three disjoint blocks are guaranteed by repeated EGZ. If there are \(4m-2\), the [three-block structural dichotomy](SunZeroSumConjecture11i.md#all-even-moduli-with-exactly-one-even-entry) gives three such blocks unless the transformed sequence uses at most two residues; the preceding theorem already handles that latter case.

Finally, [Sun's Theorems 1.3 and 1.4, Remarks 1.4 and 1.5](https://arxiv.org/html/2606.18234v5#S1) give a block whose transformed sum is *not* divisible by \(m^2\): the threshold is at most \(4m-3\) for \(m\ge4\), at most 7 for \(m=3\), and 3 for \(m=2\). Each is at most \(4m-2\). This contradicts the forced \(\psi\equiv0\bmod m\) and completes the proof. The argument does not cover two or more odd terms in general.

## Exactly two odd entries at twice a prime

**Theorem.** Sun's Conjecture 1.1(i) holds for \(n=2p\), \(p\) prime, when exactly two entries are odd.

Moduli 4 and 6 were handled above. In fact the following proof works for every \(m\ge5\) for which Sun's exact-length constant satisfies \(s_1(m)\le4m-4\). For primes \(p\ge5\), this is supplied by [Cong Lin, Corollary 1.2](https://arxiv.org/html/2611.14248v1#Thmtheorem1.2), which gives \(s_1(p)=2p+1\).

There are \(4m-3\) transformed even entries \(x_i\). For a block \(B\) use \(\psi(B)=\sum_{i\in B}x_i/m\bmod 2m\). Under failure, disjoint blocks have opposite \(\psi\). If two blocks intersect in at least two positions, their complement has at least \(2m-1\) terms and EGZ gives a common disjoint block, forcing equal \(\psi\).

Suppose there are three disjoint blocks. They all have \(\psi=0\bmod m\) by the opposite-sign rule. Any block \(D\) with \(\psi(D)\ne0\bmod m\) must intersect each of these three in exactly one position: disjointness or an intersection of size at least two would force \(\psi(D)=0\bmod m\). Thus \(D\) contains the entire \(m-3\) positions outside the three blocks. Delete one of those outside positions. By \(s_1(m)\le4m-4\), the remaining sequence still contains a block with \(\psi\ne0\bmod m\), contradiction.

If there are no three disjoint blocks, the [structural reduction for \(4m-3\) residues](SunZeroSumConjecture11i.md#all-even-moduli-with-exactly-two-even-entries) applies to the transformed evens. Its hypotheses are exactly absence of three blocks and the multiplicity bound \(2m-1\); the latter follows here from the large-class argument in this note. Thus there are two heavy classes with generating difference; either they have sizes \(2m-1,2m-2\) and exhaust the sequence, or they have sizes \(2m-1,2m-3\) and the singleton has normalized residue 2 when the larger and smaller classes are normalized to 0 and 1.

Take \(m\) entries from each heavy class. This is an admissible set and splits both classes, so swaps imply common transformed lifts \(U,V\bmod 2m^2\), with \(U+V\equiv0\pmod{2m}\). The difference \(V-U\) is a unit modulo \(m\), hence \(m\) is odd. If a singleton \(C\) occurs, another admissible \(2m\)-set uses it and takes \(m+1\) copies of \(U\), \(m-2\) of \(V\). Comparing sums shows \(C\equiv2V-U\pmod{2m^2}\); count it as two \(V\)'s minus one \(U\) in an effective count.

A selection of \(2m+1\) transformed entries is admissible precisely when its effective \(V\)-count \(i\) satisfies \(2i\equiv1\pmod m\), using \(U+V\equiv0\pmod m\). Without the singleton, every count \(i\in[2,2m-2]\) is attainable. With a singleton in the sequence, omitting it attains \(i\in[2,2m-3]\), and including it attains \(i\in[3,2m-1]\). Thus the two counts \((m+1)/2\) and \((3m+1)/2\) are attainable in either case for \(m\ge5\). The transformed sums differ by \(m(V-U)\not\equiv0\pmod{2m^2}\), so both cannot fail. This proves the claim.

## Exactly two odd entries at every even modulus

The prime-only conclusion above extends to every even modulus. The key is a signed relation among three disjoint selections, suggested by Claude Opus 5.5 for the three-residue one-odd case. Here we combine it with the [Flores–Ordaz inverse EGZ theorem at length \(2m-3\)](https://doi.org/10.1016/0012-365X(94)00328-G).

The case \(m=1\) is vacuous. For \(m=2\) all \(x_i\) lie in one residue class, so the large-class argument applies. At \(m=3\) the same argument applies unless the two residue classes of the nine \(x_i\) have sizes 5 and 4. A six-term selection taking three from each forces common lifts, denoted \(u\equiv1,v\equiv2\pmod3\). As usual write \(y=(o_1+o_2)/2\). If \(y\equiv0\pmod3\), the transformed expressions \(2u+2v+y,\ u+4v+y,\ 4u+v+y\) all correspond to eligible original selections. Failure gives \(u=2v\) and \(v=2u\bmod18\), contradicting \(3\nmid u\). If \(y\equiv1\), use \(4v+y,\ 3u+v+y\); if \(y\equiv2\), use \(u+3v+y,\ 4u+y\). In either case their difference is \(\pm3(u-v)\not\equiv0\pmod{18}\). This small-modulus argument was supplied independently by Claude Opus.

Assume now \(m\ge4\). Sun's \(s_1(m)\le4m-3\) bound guarantees a block \(B\) of \(m\) transformed even entries, of sum divisible by \(m\) but not \(m^2\). In the remaining \(3m-3\) transformed entries EGZ supplies a disjoint block \(C\) of \(m\) entries of sum divisible by \(m\). The remaining transformed sequence \(R\) has length \(2m-3\). Put \(y=(o_1+o_2)/2\) for the two odd entries.

It suffices to find a third selection \(W\), disjoint from \(B,C\), whose transformed sum is zero modulo \(m\) and whose original size is \(m\) or \(m+1\). Indeed, \(B\cup C,B\cup W,C\cup W\) would all be eligible. If they all failed, their original sums would vanish modulo \(4m^2\), so their half-sums would vanish modulo \(2m^2\). Adding the first two half-sums and subtracting the third gives twice the transformed sum of \(B\), implying that it vanishes modulo \(m^2\), a contradiction.

A zero-sum \(m\)-set in \(R\) suffices. Otherwise the inverse theorem gives just the following possibilities, with \(a-b\) a unit and \(a,b\) nonzero.
* **\(R=a^{m-1}b^{m-2}\).** The \((m-1)\)-term sums from \(R\) cover all residues except \(-b\): write them as \(-b+i(a-b)\) with \(1\le i\le m-1\). The \((m-2)\)-term sums cover all residues except \(-a-b\), by the same calculation with \(0\le i\le m-2\). These exceptions differ since \(a\ne0\). So one of the two sumsets contains \(-y\). Using that set and the two odd entries gives \(W\) of original size \(m\) or \(m+1\).
* **\(R=a^{m-1}b^{m-3}(2b-a)\).** Consider \((m-1)\)-term sums. Omitting the singleton gives \(-b+i(a-b)\) for \(2\le i\le m-1\); including it gives the same expression with \(0\le i\le m-3\), after shifting the heavy \(a\)-count by one. Since \(m\ge4\), these ranges cover all residues. In particular we can get \(-y\), then add both odd entries to form \(W\).

This proves the conjecture for exactly two odd entries at arbitrary even modulus.

The same signed relation also gives a shorter proof for exactly one odd entry. After choosing \(B,C\), the transformed remainder has \(2m-2\) terms. It has a zero-sum \(m\)-set or is inverse-EGZ extremal \(a^{m-1}b^{m-1}\) with generating difference. In that extremal case choose \(i\) copies of \(a\) and \(m+1-i\) of \(b\) where \(i(a-b)\equiv-b\pmod m\) and \(0\le i<m\). The forbidden values \(i=0,1\) would give \(b=0,a=0\), respectively. Thus both counts are available. This supplies the third selection using either \(m\) or \(m+1\) even terms, without involving the lone odd entry.

### Stronger nondivisibility in the prime one-odd case

Gemini Neon independently verified that, for \(m=p\) an odd prime and one odd entry, the chosen transformed sum can be required to be nonzero modulo \(p^2\), not just modulo \(2p^2\). The signed-union proof above also gives this directly: assume all eligible transformed sums vanish modulo \(p^2\) and apply the same construction of \(B,C,W\); 2 is invertible modulo \(p^2\), so the resulting contradiction remains valid. In the original variables the output sum is consequently divisible by \(2p\) but not by \(p^2\).

## Exactly three odd entries at twice an odd prime

**Theorem.** Sun's Conjecture 1.1(i) holds at \(n=2p\), \(p\) an odd prime, with exactly three odd entries. More generally the following proof works for \(m\ge8\) whenever the transformed evens contain an \(m\)-block of sum divisible by \(m\) but not by \(m^2\). This hypothesis holds if \(s_1(m)\le4m-4\), in particular for large odd primes by Lin, and also for even \(m\) if all transformed evens are relatively prime to \(m\), by [Sun's Theorem 1.4(ii)](https://arxiv.org/html/2606.18234v5#S1).

Put \(Y=\{(o_i+o_j)/2:1\le i<j\le3\}\) modulo \(m\). Choose a good block \(B\) among the \(4m-4\) transformed evens and a disjoint zero-sum \(m\)-block \(C\) by EGZ. If the remaining sequence \(R\), of length \(2m-4\), contains a zero-sum \(m\)- or \((m+1)\)-set, or if for some \(y\in Y\) it contains an \((m-2)\)- or \((m-1)\)-set summing to \(-y\), the signed three-set relation in the preceding section finishes. In the second alternative include the odd pair to make the third original selection.

**Only one remainder pattern can obstruct this.** For \(m\ge8\), use the [inverse EGZ classification of Bialostocki–Dierker–Grynkiewicz–Lotspeich, Appendix, p. 182](https://www.impan.pl/shop/en/publication/transaction/download/product/83859#page=10). A sequence with no \(m\)-term zero sum extends to a maximal such sequence of length \(2m-4,2m-3,\) or \(2m-2\). The table below collects the length-\((2m-4)\) patterns obtained from the Appendix, including deletions from its larger maximal patterns. Patterns are normalized by writing an actual residue as \(a+d x\) with \(d=b-a\) invertible modulo \(m\). The two sets in the right columns list all missing normalized sums of the indicated lengths. They follow by choosing the exceptional \(x\)'s first, then varying the number of \(1\)'s between the lower and upper available counts.

| Normalized pattern of \(R\) | Missing \((m-1)\)-sums | Missing \((m-2)\)-sums |
|---|---|---|
| \(0^{m-2}1^{m-2}\) | \(0,-1\) | \(-1\) |
| \(0^{m-1}1^{m-3}\) | \(-2,-1\) | \(-2,-1\) |
| \(0^{m-2}1^{m-3}2\) | \(0\) | none |
| \(0^{m-1}1^{m-4}2\) | \(-1\) | \(-1\) |
| \(0^{m-1}1^{m-5}2^2\) | none | none |
| \((-1)0^{m-3}1^{m-3}2\) | none | none |
| \(0^{m-1}1^{m-4}3\) | none | none |

A missing normalized sum \(q\) at the two lengths translates to a missing choice \(y=a-dq\) or \(y=2a-dq\), respectively. Since \(a,b\ne0\), the only common missing choice is in the second row: it requires \(b=2a\) and \(y=3a\). Thus every obstruction is \(R=a^{m-1}(2a)^{m-3}\), \(a\) a unit, with every member of \(Y\) equal to \(3a\). For \(m=5,7\) the same obstruction classification follows by directly enumerating the 84 and 3,003 residue profiles respectively, taking both plain lengths and both fixed odd-pair lengths. Modulus 6 is already covered by the full check.

**For a fixed good block \(B\), every complement of \(B\cup C\) must be this obstruction in a counterexample.** Write \(a,b=2a\) for one such remainder. Any other obstructing remainder sharing either of these two residues uses the same \(a,b\). If it shares \(a\), that value cannot be the doubled class \(2a'\), since \(a=2a'\) and \(3a=3a'\) would give \(3a'=0\), impossible for a unit at \(m\ge5\). If it shares \(b\), that value cannot be the first class since \(3b=3a\) would give \(3a=0\); then \(2a'=2a,\ 3a'=3a\) imply \(a'=a\).

Let \(S\) be the transformed evens outside \(B\), including \(C\) and the remainder \(R\). In fact \(C\) contains only \(a,b\). Otherwise normalize \(a,b\) to \(0,1\) and inspect an outside entry \(z\) of \(C\).
* For \(z\ge3\), replace \(C\) by the block using \(z\), \(z-1\) zeros and \(m-z\) ones from \(R\). Its remainder retains zeros and so has the same \(a,b\) profile. Hence the old and new block have the same residue multiset; \(S\) has at least \(m\) zeros. Replacing \(C\) by a pure zero block also leaves a remainder retaining some ones, forcing the same profile again, impossible for a mixed block.
* If the only outside residue is 2 and occurs at least twice in \(C\), replace \(C\) by the block using two 2's, two zeros and \(m-4\) ones. As above, the remainder retains an anchor and equality of profiles forces the old block to have that type, after which a pure zero block gives the contradiction. If there is only one 2, zero-sumness requires \(m-2\) ones and one zero, and there are again enough zeros in \(S\) for a pure block, giving the same contradiction.

Thus \(C\) is pure \(a\) or pure \(b\), and \(S\) has multiplicities \((2m-1,m-3)\) or \((m-1,2m-3)\). In the first case, the \(a\) class has a common lift \(U\): use \(B\) with \(m\) entries of \(a\) to force swaps within it. A pure \(a\)-block \(B'\) is good since its transformed sum is \(mU\), not divisible by \(m^2\). There cannot be an \(a\) in \(B\), since the original multiplicity would then reach \(2m\) and force a good selection by the large-class argument (the same argument applies here for three odd entries, as there are still at least \(m\) outside if the class size is exactly \(2m\)). Outside \(B'\) there are \(m-1\) entries of \(a\) and \(m-3\) of \(b\), plus \(B\). Every possible remainder after removing a block there retains at least one of these anchor residues. Applying the same profile argument shows that \(B\) consisted entirely of \(b\), and switching to \(B'\) therefore reduces to the second case.

Now \(S\) has \(m-1\) of \(a\) and \(2m-3\) of \(b\). The latter class has common lift \(V\) by swaps with \(B\), and \(\sum B\equiv-mV\pmod{2m^2}\). Fix one pair of odds with half-sum \(y\); its residue is \(3a\). The admissible selection of \(B\), the pair, one \(a\), and \(m-2\) of \(b\) splits the \(a\)-class, forcing its common lift \(U\), and gives \(U-2V+y\equiv0\). The selection of \(B\), two \(a\)'s and \(m-1\) of \(b\) gives \(2U-V\equiv0\). The selection of the pair and \(m-1\) each of \(a,b\) gives \((m-1)(U+V)+y\equiv0\). All three congruences are modulo \(2m^2\). Subtracting the first from the third and using \(V=2U\) yields \(3mU\equiv0\pmod{2m^2}\), impossible because \(U\equiv a\) is a unit and \(m\ge5\).

This closes the prime case using Lin for the initial good block. For unrestricted composite \(m\), the initial good-block hypothesis is not supplied by the general \(s_1(m)\le4m-3\) bound, so that case is not claimed here.

## Exactly three odd entries at four times an odd prime

**Theorem.** For every odd prime \(q\), \(s_1(2q)\le 8q-4\). Consequently Sun's Conjecture 1.1(i) holds for \(n=4q\) with exactly three odd entries. The theorem does not assert an exact value for \(s_1(2q)\), nor does it settle other composite half-moduli.

Put \(m=2q\). Suppose that in a sequence of \(8q-4\) integers, none divisible by \(m\), every \(m\)-term sum divisible by \(m\) is divisible by \(m^2=4q^2\). A *block* in the argument below means \(q\) terms summing to zero modulo \(q\). If three disjoint blocks consist of terms of the same parity, every pairwise union has length \(2q\) and sum divisible by \(2q\). Subtracting one pairwise sum from the sum of the other two yields twice one block sum, so each block sum must be divisible by \(2q^2\).

If there are at least \(4q-1\) odd entries, three such odd blocks exist by repeated EGZ modulo \(q\); each has odd sum, a contradiction. If there are at least \(4q-1\) even entries, all of them are nonzero modulo \(q\). First select a block whose sum is not divisible by \(q^2\) by [Cong Lin's Corollary 1.2](https://arxiv.org/html/2611.14248v1#Thmtheorem1.2); the remaining \(3q-1\) terms contain two disjoint blocks by EGZ. This also contradicts the pairwise relation. Exactly \(4q-2\) entries of each parity remain to consider.

**Shape of the odd entries modulo \(q\).** They contain no three disjoint blocks. We use the [inverse EGZ theorem at length \(2q-2\)](https://doi.org/10.1016/0012-365X(94)00328-G): a length-\((2q-2)\) sequence without a block is \(u^{q-1}v^{q-1}\) with \(u\ne v\).

First, any sequence of length \(3q-2\) without two disjoint blocks has the shape \(u^{2q-1}v^{q-1}\). To see this, remove one block \(D\) and normalize its inverse-EGZ complement to \(0^{q-1}1^{q-1}\) by an affine change modulo \(q\). If \(D\) contains a term of residue \(z\in[2,q-1]\), an alternative block consists of that term, \(z-1\) zeros and \(q-z\) ones from the complement. The new complement still contains both zero and one and has no block, so the inverse theorem forces \(D\) minus that term to consist of the zeros and ones removed. The whole sequence now has at least \(q\) of each, a contradiction. Thus \(D\) is supported on 0 and 1 and, being a block, is pure.

Next remove a block \(E\) from the \(4q-2\) odds. The complement has shape \(0^{2q-1}1^{q-1}\) under an affine normalization, by the preceding argument. If \(E\) contains a residue \(z\in[2,q-1]\), make the same alternative block. Its complement retains \(2q-z\ge q+1\) zeros and \(z-1\ge1\) ones. The length-\((3q-2)\) classification again forces the complement to be \(0^{2q-1}1^{q-1}\); hence \(E\) minus that term consists of \(z-1\) zeros and \(q-z\) ones. The whole sequence then contains at least \(2q\) zeros and \(q\) ones, a contradiction. So \(E\) is pure. The odd residues therefore have multiplicities either \((3q-1,q-1)\) or \((2q-1,2q-1)\).

**Eliminating both shapes.** Equal odd residues modulo \(q\) are equal modulo \(2q\). In the first shape the large class has more than \(2q\) entries. Comparing pure \(2q\)-sets that swap one index forces all entries of the class to have the same lift modulo \(4q^2\). A pure \(2q\)-set then sums to \(2q\) times an odd lift, not divisible by \(4q^2\).

In the second shape take \(q\) odd entries from each class. Such a set always sums to zero modulo \(2q\). Swapping indices within either class forces constant lifts \(a,b\bmod 4q^2\) on the respective classes, and failure gives \(q(a+b)\equiv0\pmod{4q^2}\). In particular \(a+b\equiv0\pmod q\). Fix any two even entries \(x,y\) and add \(2q-2\) odds, of which \(i\) are from the \(b\)-class. Every \(0\le i\le2q-2\) is feasible. The sum is automatically even, and exactly one residue of \(i\bmod q\) makes it divisible by \(q\), since \(a\not\equiv b\pmod q\). If that residue occurs twice in the range, those two admissible sums differ by \(q(b-a)\), not divisible by \(q^2\). Therefore the residue occurs only once, at \(i=q-1\). The odds used there contribute \((q-1)(a+b)\equiv0\pmod q\), so \(x+y\equiv0\pmod q\) for every pair of even entries. Three of them force each to be \(0\bmod q\), since \(q\) is odd. Those even entries would be \(0\bmod 2q\), forbidden. This proves the bound.

**Application to three odd entries.** For \(q\ge5\), set the half-modulus in the preceding section to \(m=2q\ge10\). The bound just proved supplies the required good initial block at length \(4m-4\). For \(q=3\), the remainder classification at \(m=6\) can be checked directly using the following enumeration of all 495 nonzero-residue profiles of size eight. The only obstructing profiles are \(1^5 2^3\) and \(5^5 4^3\), both with missing choice \(y=3\); each has exactly the stated \(a^{m-1}(2a)^{m-3}\) form. The rest of the preceding proof applies for \(m=6\).

~~~python
from itertools import combinations_with_replacement, combinations
cases = 0
obstructions = []
for r in combinations_with_replacement(range(1, 6), 8):
    cases += 1
    sums = {k: {sum(t) % 6 for t in combinations(r, k)}
            for k in (4, 5, 6, 7)}
    if 0 in sums[6] or 0 in sums[7]:
        continue
    for y in range(6):
        if all((-y) % 6 not in sums[k] for k in (4, 5)):
            obstructions.append((r, y))
assert cases == 495
assert obstructions == [((1,)*5 + (2,)*3, 3), ((4,)*3 + (5,)*5, 3)]
~~~

The exact-length bound uses only EGZ, its length-\((2q-2)\) inverse theorem, and Lin's prime result; the finite enumeration is needed here only for the displayed application at \(n=12\). This is a proof note, not a claim of bibliographic priority.

## Sharp good-block threshold in one residue class

Let \(m=pd\), with \(p\) prime and \(d\ge2\). **If at least \(m+2p-1\) of the transformed entries lie in one class modulo \(d\)**, and none is divisible by \(m\), there is an \(m\)-term sum divisible by \(m\) but not \(m^2\). The threshold is sharp for a sequence in a single class, when the class is not specified in advance. In particular for \(m=p^2\) it gives the exact worst-case threshold \(p^2+2p-1\) for a single class modulo \(p\).

Take the entries in the common class, written \(x=r+d y\) with \(0\le r<d\). Use EGZ modulo \(p\) to extract \(d+1\) disjoint \(p\)-term blocks of \(y\)'s, each with sum divisible by \(p\); the threshold leaves at least \(2p-1\) terms when choosing the last block. Write the block sums as \(p w_1,\ldots,p w_{d+1}\). If \(r=0\), each \(y\) is nonzero modulo \(p\). Choose the first block by [Lin's prime theorem](https://arxiv.org/html/2611.14248v1#Thmtheorem1.2) for odd \(p\), so \(p\nmid w_1\), then use EGZ for the others. For \(p=2\), two of any three odd \(y\)'s are equal modulo 4 and their sum is 2 modulo 4, giving the same property.

An \(m\)-term set formed by any \(d\) of the blocks has \(x\)-sum \(m(r+\sum w_j)\). If every such sum were divisible by \(m^2\), omitting different blocks would force all \(w_j\) to coincide modulo \(m\), and \(r+d w_1\equiv0\pmod m\). If \(r\ne0\), reduction modulo \(d\) contradicts this. If \(r=0\), it gives \(p\mid w_1\), again a contradiction.

For sharpness use \(2p-1\) copies of \(1-d\) and \(m-1\) copies of \(1\). Both entries are nonmultiples of \(m\), in class \(1\bmod d\). An \(m\)-term selection must use \(i\in[1,2p-1]\) copies of \(1-d\); its sum \(m-di\) is divisible by \(m\) only at \(i=p\), where it is zero. This is a sharp restricted case for the good-block condition; it does not determine the unrestricted constant \(s_1(m)\).

For a nonzero class \(r\), the proof actually gives nondivisibility by \(md\): if every union sum vanished modulo \(md\), comparing omissions modulo \(d\) would force \(r+d w_1\equiv0\pmod d\). For \(m=p^2\), this improves the \(2p^2-1\)-term argument independently found by Claude Opus 5.5, which applies EGZ directly to the \(y\)'s modulo \(p^2\). Claude also independently obtained the same sharp example in the nonzero class for \(d=p\).

**Sparse zero class at \(m=p^2\).** The full list of \(4p^2-4\) entries also has a good block if at most \(4p-7\) are zero modulo \(p\). For each nonzero class modulo \(p\), extract \(p\)-term blocks from its \(y\)'s with sum divisible by \(p\), leaving at most \(2p-2\) entries in the class by EGZ. In total this removes at least
\[
4p^2-4-(4p-7)-(p-1)(2p-2)=2p^2+1
\]
entries in multiples of \(p\), so there are at least \(2p+1\) disjoint blocks. Each block has \(x\)-sum \(p b\) with \(b\) nonzero modulo \(p\). For odd \(p\), Lin on the \(b\)'s gives \(p\) blocks whose union \(x\)-sum is divisible by \(p^2\) but not by \(p^3\). (For \(p=2\) use the same elementary three-odd argument as above.) Together with the concentration threshold, this leaves the intermediate range \(4p-6\) through \(p^2+2p-2\) for the size of the zero class, and only when every nonzero class is below the concentration threshold. These are sufficient tests, not an unrestricted prime-square proof.

## Exact value s1(9) = 19

**Theorem (computer-assisted).** The \(s_1\) part of [Sun's Conjecture 1.2](https://arxiv.org/html/2606.18234v5#Thmconjecture1.2) holds at the prime square \(9\): \(s_1(9)=19\). Consequently, [Conjecture 1.1(i)](https://arxiv.org/html/2606.18234v5#Thmconjecture1.1) holds at \(n=18\) with exactly three odd entries. This gives the value at one modulus, not the general formula.

Sun's Theorem 1.3(ii) gives \(s_1(9)\ge19\). Suppose a sequence of 19 nonmultiples of 9 has no nine-term sum divisible by 9 but not 81. By Sun's Theorem 1.5, each nonzero residue modulo 9 occurs at most 8 times. By the preceding sharp coset bound with \(m=9,p=d=3\), each residue class modulo 3 occurs at most 13 times.

**Equal residues have equal lifts.** Take two entries with the same residue \(r\bmod9\). On the 17 other indices, every residue modulo 9 occurs as an eight-term sum. To see this, let \(H\) be the stabilizer of those sums and apply the [DeVos–Goddyn–Mohar bound](https://doi.org/10.1016/j.aim.2008.11.003). If \(H\) is trivial, the bound is \(1-8+17=10\), because all multiplicities are at most 8. If \(|H|=3\), let \(m_j\) be the three class counts modulo 3. We have \(\sum_j\min(8,m_j)\ge(8/13)17>10\), since \(m_j\le13\). The lower bound is therefore at least \(3(1-8+11)=12\). Both exceed the group order; the only remaining stabilizer is the entire group, and the sumset is nonempty. An eight-term sum of residue \(-r\) completes either of the original two entries to an eligible nine-term sum, so subtraction forces the two entries to be equal modulo 81.

**Finite lift constraints.** Write the common lift for residue \(r\in\{1,\ldots,8\}\) as \(r+9 y_r\bmod81\). Let \(a_r\) be the residue counts, and let a nine-term selection have counts \(c_r\le a_r\), with \(\sum_r r c_r\equiv0\bmod9\). Failure imposes the linear congruence
\[
\sum_{r=1}^8 c_r y_r \equiv -\frac{\sum_{r=1}^8 r c_r}{9}\pmod 9.
\]
Multiplication by a unit modulo 9 preserves the original failure property, so one residue-count vector per unit orbit suffices. The [standalone exact checker](check_sun_s1_9.js) generates 1,266 selection templates and 475,180 possible residue-count vectors, including 79,232 orbit representatives. All but 204 are inconsistent already modulo 3. Those 204 are inconsistent modulo 9: pivot on units using integer congruence arithmetic, then, in the unpivoted rows, reject any right-hand side not divisible by 3 and otherwise divide by 3 to obtain a system over \(\mathbb F_3\). No residue-count vector survives. This proves the upper bound. The argument for three odd entries given above then applies at the half-modulus \(m=9\).

## A lift-reduction theorem at composite moduli

Suppose \(m>2\) and \(s_1(e)\le2e+1\) for every proper divisor \(e>1\) of \(m\). In any counterexample to \(s_1(m)\le2m+1\), all occurrences of any given residue modulo \(m\) have one common lift modulo \(m^2\). Moreover, any class modulo a proper divisor \(d>1\) contains at most \(m+2(m/d)-2\) entries.

**Coset bound for a composite quotient.** The earlier argument in one residue class of \(x\equiv r\bmod d\) applies with \(e=m/d\) in place of the prime \(p\): ordinary EGZ extracts the blocks of size \(e\); for \(r=0\) use the assumed \(s_1(e)\le2e+1\) to guarantee the first block's transformed sum is not divisible by \(e^2\). (The same omission comparison works over a nonprime quotient.) Thus \(m+2e-1\) entries in one such class already suffice.

**Prescribing an occurrence.** If some residue \(a\not\equiv0\bmod m\) occurs at least \(m+1\) times, exchanging one entry between two pure \(m\)-sets makes all lifts in that class equal, and the sum of a pure set is \(m a\not\equiv0\bmod m^2\). Therefore each residue has multiplicity at most \(m\). Remove any two entries with common residue \(r\) and consider \((m-1)\)-term sums on the \(2m-1\) remaining indices. For a trivial stabilizer, the [DeVos–Goddyn–Mohar bound](https://doi.org/10.1016/j.aim.2008.11.003) uses capped multiplicity sum at least \(2m-2\): there can be at most one class of size \(m\), so capping at \(m-1\) loses at most one term. It gives at least \(m\) different sums.

For a proper nontrivial stabilizer of index \(d\) and order \(e=m/d\), the coset bound gives every coset size at most \(C=m+2e-2\). Among nonnegative coset counts totaling \(2m-1\) and bounded by \(C\), the sum of their caps at \(m-1\) is minimized by concentrating the counts in one size-\(C\) class and a second with \(2m-1-C\) entries. This follows by moving mass toward a more occupied class, which cannot increase a sum of concave cap functions. The resulting lower bound is \(2m-2e\), at least \(m+d-2\) because the difference is \((d-2)(e-1)\). The DeVos–Goddyn–Mohar bound again gives at least \(m\) sums. If the stabilizer is the whole group, the nonempty sumset is already the whole group. In every case choose a sum of residue \(-r\); adjoining either excluded entry gives two eligible sums. Subtracting shows equality of the lifts. In particular a class of size \(m\) would also give a good pure block, so all the multiplicities in a counterexample are at most \(m-1\).

This reduces the exact-bound test at \(m\) to feasible residue-count profiles and linear systems modulo \(m\), as at modulus 9. It does not establish consistency or inconsistency for all moduli.

### Exact values at 4, 6, 8, and 10

The [exact composite-modulus checker](check_sun_s1_composite.js), together with the reduction above, gives \(s_1(4)=9,\ s_1(6)=13,\ s_1(8)=17,\) and \(s_1(10)=21\). The base \(s_1(2)=3\) is elementary; [Lin](https://arxiv.org/html/2611.14248v1#Thmtheorem1.2) supplies the odd prime divisors, and the modulus-8 check uses the modulus-4 check. Sun's Theorem 1.3(ii) supplies the corresponding lower bounds.

| Modulus | Selection templates | Residue profiles | Unit-orbit representatives | Consistent modulo every prime factor | Consistent modulo the modulus |
|---:|---:|---:|---:|---:|---:|
| 4 | 2 | 1 | 1 | 1 | 0 |
| 6 | 33 | 629 | 320 | 0 | 0 |
| 8 | 374 | 59,306 | 15,096 | 205 | 0 |
| 10 | 4,381 | 3,388,639 | 847,350 | 0 | 0 |

For each representative, the same lift equations as at modulus 9 are tested. By the Chinese remainder theorem, solvability modulo \(m\) is equivalent to solvability modulo each maximal prime-power factor. Elimination uses only unit pivots over a prime power and divides the remaining equations by the underlying prime where permitted. An independent packed-row implementation repeated the modulus-10 check, with 739 systems surviving modulo 2 but none surviving both primes.

Combining these values, the modulus-9 check, and the prime theorem establishes \(s_1(m)=2m+1\) for every \(3\le m\le11\). In particular the preceding three-odd proof also applies at \(n=16\) using \(s_1(8)=17\). No novelty claim is made for individual small values.

## One zero-residue block extends the prime-square range

**Mixed lemma.** For an odd prime \(p\), among \(2p\) integers nonzero modulo \(p\) and one integer \(z\equiv0\bmod p\), some \(p\) entries sum to a multiple of \(p\) but not of \(p^2\). There is no nondivisibility assumption on \(z\) beyond the stated congruence.

Work modulo \(p^2\), assume failure, and apply [Lin's Theorem 1.1](https://arxiv.org/html/2611.14248v1#Thmtheorem1.1) to the \(2p\) units. In its first case there are \(p\) entries in each of two distinct nonzero residues \(a,b\bmod p\). The equation
\[
i(a-b)\equiv b\pmod p
\]
has a solution \(1\le i\le p-2\): the endpoint choices 0 and \(p-1\) would make \(b\) or \(a\) zero. Thus \(z\) with \(i\) entries from the first class and \(p-1-i\) from the second is eligible. Swaps within these split classes force constant lifts modulo \(p^2\) in both. A pure \(p\)-set from either class now contradicts failure.

In Lin's second case the units have the form \(a^{p-1}b^{p-1}xy\) modulo \(p^2\), where \(a-b\) is a unit and
\[
x=-j a-(p-1-j)b,\qquad y=-j' a-(p-1-j')b,\quad j+j'=p-1.
\]
The same root \(i\) gives \(z=-i a-(p-1-i)b\bmod p^2\) by failure. Since \(x\) and \(y\) are units while \(z\) is not, neither \(j\) nor \(j'\) equals \(i\). In particular \(i+j\ne p-1\). Put \(k\equiv i+j\bmod p\), \(0\le k\le p-2\). Use \(z,x\), \(k\) copies of \(a\), and \(p-2-k\) of \(b\). Its sum is
\[
(k-i-j)(a-b)-p b \equiv -p b\ \text{or}\ -p a\pmod{p^2},
\]
since \(k-i-j\) is either zero or \(-p\). Both values are nonzero multiples of \(p\bmod p^2\), a contradiction.

**Application.** At half-modulus \(m=p^2\), the original \(4p^2-4\) nonmultiples of \(p^2\) have a good block whenever the zero class modulo \(p\) contains at most \(5p-7\) terms. The previous sparse-zero result covers counts at most \(4p-7\), so suppose the count is between \(4p-6\) and \(5p-7\). Extract \(p\)-term blocks inside each nonzero class as before, leaving at most \(2p-2\) terms per class. At least \((2p-1)p+1\) entries are extracted in multiples of \(p\), providing at least \(2p\) blocks with unit quotients. The zero class has at least \(2p-1\) entries, so ordinary EGZ supplies one disjoint block with quotient divisible by \(p\). Applying the mixed lemma to these quotients gives a union of \(p\) blocks with original sum divisible by \(p^2\) but not by \(p^3\), stronger than needed. This closes the additional zero-class counts \(4p-6,\ldots,5p-7\); the remaining range for larger primes is not settled by this argument.

## The three-odd case at moduli 50 and 98

**Finite mixed lemma.** For \(p=3,5,7\), any \(2p+1\) integers not divisible by \(p^2\) have a \(p\)-term sum divisible by \(p\) but not by \(p^3\). Here the terms divisible by \(p\) are allowed.

Assume failure. A residue class modulo \(p\) cannot have \(p+1\) entries: swapping between pure \(p\)-sets would make all its lifts the same modulo \(p^3\), and \(p\) times such a lift is nonzero modulo \(p^3\) because the lift is nonzero modulo \(p^2\). Remove two entries of a common residue \(r\). Among the \(2p-1\) remaining entries, all residues occur as \((p-1)\)-term sums by the [DeVos–Goddyn–Mohar bound](https://doi.org/10.1016/j.aim.2008.11.003): capping the multiplicities at \(p-1\) loses at most one entry, which gives the full group if the stabilizer is trivial, and the only nontrivial stabilizer is already the full group. Thus a common completion to sum \(0\bmod p\) forces equal lifts for the excluded two. A class of size exactly \(p\) is now also impossible by taking its pure \(p\)-set. In particular \(p=3\) is impossible by the multiplicity cap \(p-1\).

For \(p=5,7\) and zero multiplicity \(1,\ldots,p-1\), apply the [exact mixed checker](check_sun_prime_square_mixed.js). If the common lift at residue \(r\in\{0,\dots,p-1\}\) is \(r+p y_r\bmod p^3\), the equations are \(\sum c_r y_r=-\sum r c_r/p\bmod p^2\) for all eligible \(p\)-term count vectors \(c\). The zero lift must have \(p\nmid y_0\), imposed by testing every nonzero value of \(y_0\bmod p\). The checks without orbit pruning examined 313 and 25,518 residue profiles at \(p=5,7\), respectively. Ten and 141 systems, respectively, were consistent without the condition on \(y_0\), but none with it. The case of zero multiplicity zero is already covered by [Lin's theorem](https://arxiv.org/html/2611.14248v1#Thmtheorem1.2).

**Application.** For \(p=5,7\), take \(4p^2-4\) integers none divisible by \(p^2\). In each nonzero class modulo \(p\), greedily extract \(p\)-term blocks whose sums are \(p b\) with unit \(b\bmod p\), leaving at most \(2p-2\) entries per class. In the zero class write \(x=p y\); all \(y\) are units modulo \(p\). Use Lin repeatedly to extract \(p\)-term blocks with \(y\)-sum divisible by \(p\) but not by \(p^2\), leaving at most \(2p\) terms there. The corresponding original sums \(p b\) have \(p\mid b\) and \(p^2\nmid b\). Together the remainder has size at most \(2p+(p-1)(2p-2)=2p^2-2p+2\). At least \(2p^2+2p-6\) terms were extracted in multiples of \(p\), so there are at least \(2p+1\) disjoint blocks for both primes. The finite mixed lemma on their \(b\)'s gives a \(p^2\)-term union original sum divisible by \(p^2\) but not by \(p^4\).

This proves \(s_1(25)\le96\) and \(s_1(49)\le192\), and supplies the initial good block in the earlier three-odd argument for \(n=50,98\). It does not determine \(s_1(25)\) or \(s_1(49)\) exactly or prove the result for all prime squares.

## A general high-multiplicity mixed lemma

Let \(p\) be an odd prime, and take \(2p+1\) integers not divisible by \(p^2\). If some residue modulo \(p\) occurs at least \(p-1\) times, there is a \(p\)-term sum divisible by \(p\) but not by \(p^3\). This includes the case of \(2p-1\) units and two valuation-one entries when some unit residue occurs \(p-1\) times.

Suppose failure. The common-lift argument in the finite mixed lemma above works for every \(p\), so residues have constant lifts in \(G=\mathbb Z/p^3\), and their multiplicities are at most \(p-1\). Every occurring lift \(x\) satisfies \(px\ne0\) in \(G\). For \(p=3\) the multiplicity cap itself is impossible, so assume \(p\ge5\).

**Exactly one residue of multiplicity \(p-1\).** Delete an entry outside that class. Apply the proof of [Lin, Proposition 3.2](https://arxiv.org/html/2611.14248v1#Thmproposition3.2) to this length-\(2p\) sequence, with \(G=C_{p^3}\) in place of \(C_{p^2}\). Here are the assumptions for this substitution. Projection is still onto \(C_p\), its kernel is \(pG\), and all \(p\)-term sums in \(pG\) are assumed zero in \(G\). For the unique maximum lift \(a\), the shifted sequence \(Q\) has length \(p+1\), nonzero projected terms of maximum multiplicity at most \(p-2\), and every nonempty projected zero-sum subsequence of length at most \(p\) has lifted sum \(c=-pa\ne0\). Lin's completion by an additional term and minimal-zero-sum analysis use only these properties and the additive projection to \(C_p\). In the long-minimal-block branch, the claims that \(pq\ne c\) use precisely \(p(a+q)\ne0\), true because \(a+q\) is an original term; the unit condition itself is not needed. The inequalities used to exclude nontrivial multiples of a lift \(q\) with nonzero projection are bounded by \(p^2\), and \(q\) has order \(p^3\) here. Thus the same proof gives the contradiction with the stronger modulus.

**Two residues of multiplicity \(p-1\).** Since \(p\ge5\), there cannot be three such residues. Let \(a,b\) be the two lifts and \(u_1,u_2,u_3\) the other terms. For each \(u_j\), the unique selection using \(u_j\) and \(p-1\) terms from \(a,b\) has an \(a\)-count \(i_j\in[1,p-2]\) and, by failure, \(u_j=-i_j a-(p-1-i_j)b\) in \(G\). If \(i_j+i_k\ne p-1\), take \(u_j,u_k\) and \(p-2\) terms from \(a,b\), with \(a\)-count the least nonnegative residue of \(i_j+i_k\bmod p\). The sum in \(G\) is \(-pa\) or \(-pb\), contradicting failure. Thus all three pairwise sums of the indices equal \(p-1\), so each \(i_j=(p-1)/2\) and all three outside lifts equal \(u=-(p-1)(a+b)/2\). Take the three outsiders and \((p-3)/2\) of each of \(a,b\); the sum is \(-p(a+b)\). This lies in \(pG\) but is nonzero, since \(pu\ne0\) and \((p-1)/2\) is a unit. This is the final contradiction.

The unrestricted mixed lemma for all odd primes is not proved here: profiles with every residue count at most \(p-2\) still need a general argument.

### Extension to modulus 242

The same mixed lemma holds at \(p=11\), by the [packed exact checker](check_sun_prime_square_mixed_11.js). The multiplicity cap, common lifts, and lift equations are as before. The checker uses five-bit fields to test componentwise inclusion of a selection template in a residue profile; the high bit in each field is a sentinel, and every count is at most ten. It reduces the equations modulo 11 first, uses exact prime-power elimination for the surviving systems, and requires that the lift variable \(y_0\) of the zero residue be nonzero modulo 11 whenever that residue occurs. The check considered 60,338,589 residue profiles (6,034,253 unit-orbit representatives). The 518 representatives consistent modulo \(11^2\) without the condition on \(y_0\) all fail that condition. The all-unit case follows from Lin as before.

As \(2p^2+2p-6>(2p)p\) at \(p=11\), the same block compression gives \(s_1(121)\le480\). In particular Sun's Conjecture 1.1(i) with exactly three odd entries holds at \(n=242\). The exact value of \(s_1(121)\) and the uniform prime-square result remain open in this note.

## The mixed lemma with exactly three residue classes

Let \(p\) be an odd prime and let \(2p+1\) integers, none divisible by \(p^2\), occupy exactly three residues modulo \(p\). Then a \(p\)-term sum is divisible by \(p\) but not by \(p^3\). If all three residues are nonzero, this is Lin's theorem. Below suppose one residue is zero.

Assume failure and apply the common-lift reduction above. Let \(a_i\) be the three class counts and \(L_i\) their common lifts modulo \(p^3\). All \(3\le a_i\le p-1\), because the sum of the counts is \(2p+1\) and each count is at most \(p-1\).

**There are at least two distinct eligible count vectors.** Otherwise write \(c=(c_1,c_2,c_3)\) for the sole count vector of a \(p\)-term zero sum modulo \(p\) (EGZ guarantees existence). After deleting any two indices, the number of \(p\)-term zero sums is congruent to 1 modulo \(p\). Indeed, on the remaining \(2p-1\) residues \(r_j\), apply [Chevalley–Warning](https://doi.org/10.1007/BF02940715) to \(\sum x_j^{p-1}=0\) and \(\sum r_jx_j^{p-1}=0\) over \(\mathbb F_p\): the zero support contributes 1, every eligible support contributes \((p-1)^p\equiv-1\bmod p\), and no other supports are possible.

The count with deletions \(\delta_i\), \(\sum_i\delta_i=2\), would therefore be \(\prod_i\binom{a_i-\delta_i}{c_i}\equiv1\bmod p\). In particular \(c_i\le a_i-2\) for all \(i\). Define \(R_i=(a_i-c_i)/a_i\) and \(S_i=(a_i-c_i-1)/(a_i-1)\) in \(\mathbb F_p\). Dividing the counts for two deletions in class \(i\) and one deletion each in \(i,j\) by the same nonzero product \(\prod_i\binom{a_i}{c_i}\), we get \(R_i S_i=R_i R_j\), hence \(S_i=R_j\) for \(i\ne j\). The three classes imply all \(R_i\) and \(S_i\) agree. But \(S_i=R_i\) gives \(c_i\equiv0\bmod p\) for all \(i\), impossible.

Take two different eligible vectors \(c,d\). Every entry of either vector is positive: a selection supported on no more than two distinct residues can sum to zero modulo \(p\) only if it uses \(p\) equal residues, which are unavailable. Thus each entry is at most \(p-2\). The cross product is a nonzero vector divisible componentwise by \(p\), since the two rows each lie in the mod-\(p\) kernel of both the all-ones row and the row of the three distinct residues, a one-dimensional space. Write \(c\times d=pv\); each \(|v_i|<p\), since the magnitude of each minor is at most \((p-2)^2<p^2\). In the assumed failure \(c\cdot L=d\cdot L=0\bmod p^3\), so the vector triple-product identity gives \(v\times L=0\bmod p^2\).

Pick a coordinate \(v_j\ne0\), a unit modulo \(p^2\). The congruences imply \(L_i\equiv v_i v_j^{-1}L_j\bmod p^2\) for all \(i\). At least one \(L_i\) is a unit, so \(L_j\) is a unit. For the index \(i\) of the zero residue, reduction modulo \(p\) forces \(v_i=0\bmod p\) and hence \(v_i=0\) in the integers, since \(|v_i|<p\). This gives \(L_i=0\bmod p^2\), forbidden. This proves the three-class case.

## Mixed blocks when the occupied residues form a progression

For every odd prime \(p\), the mixed conclusion also holds if the support modulo \(p\) is an arithmetic progression (with distinct terms). Suppose it contains the zero residue and assume all eligible \(p\)-term sums vanish modulo \(p^3\). Use the common-lift and high-multiplicity reductions above, so every class has count at most \(p-2\).

**Pair exchanges lift.** Take two disjoint pairs of indices whose sums are equal modulo \(p\). The other \(2p-3\) indices have all residues as \((p-2)\)-term sums: the multiplicity cap \(p-2\) and the DeVos–Goddyn–Mohar bound give at least \(1-(p-2)+(2p-3)=p\) if the stabilizer is trivial, and otherwise the full group. There is therefore a common \((p-2)\)-term completion. Subtracting the two eligible \(p\)-sums shows that the pair sums are equal modulo \(p^3\).

Index the support in progression order by \(j=0,\ldots,\ell-1\), with lifts \(L_j\), and let \(j_0\) be the index of residue zero. There are at least three classes; the three-class case is proved above. For \(\ell\ge4\), use pairs \((j,j+3),(j+1,j+2)\). Writing \(D_j=L_{j+1}-L_j\), this gives \(D_j=D_{j+2}\). If \(\ell\ge5\), the pairs \((0,4),(1,3)\) then give \(D_0=D_1\). For \(\ell=4\), at least one interior class is repeated (otherwise there are at most \(2(p-2)+2\) entries), so the pairs \((j-1,j+1),(j,j)\) at that interior class also make adjacent differences equal. In either case
\[
L_j=L_{j_0}+(j-j_0)D \pmod{p^3},
\]
where \(D\) is a unit modulo \(p\).

An eligible \(p\)-term set exists by EGZ. Its sum of the integer indices \(j-j_0\) is \(kp\) with \(|k|\le\ell-1\le p-1\), and its lift sums to \(p(L_{j_0}+kD)\). If \(k\ne0\) this is nonzero even modulo \(p^2\), since \(p\mid L_{j_0}\). If \(k=0\) it is nonzero modulo \(p^3\), since \(p^2\nmid L_{j_0}\). Either way contradicts failure. This treats progression support, not arbitrary support.

## Mixed blocks on dense residue support

The mixed lemma also holds when the number of occupied residues is larger than \(2p/3\). The primes \(p\le11\) are already covered by the finite mixed checks, so assume \(p\ge13\). In a failure write \(S\subseteq C_p\) for the support and \(L_a\) for the constant lift in \(C_{p^3}\) of each \(a\in S\). The high-multiplicity lemma reduces to the cap \(p-2\), under which pair exchanges lift as above.

For any \(q\ne0\) in \(C_p\), there are at least \(2|S|-p\ge5\) ordered pairs \((a,b)\in S^2\) with \(a-b=q\). Compare two distinct such pairs \((a,b),(c,d)\). Except when \(a=d\) or \(b=c\), they use four different residues, and \(a+d=b+c\) gives \(L_a-L_b=L_c-L_d\) by a pair exchange. For each pair there are at most two other pairs with one of the excluded coincidences. The graph of permitted comparisons is connected: if it were disconnected, each component would contain at least \(k-2\) of the \(k\ge5\) pairs. Thus \(L_a-L_b\) is a well-defined function \(\Delta(q)\) of \(q\), with \(\Delta(0)=0\).

For any \(q,r\in C_p\), there is an \(a\) with \(a,a-q,a-q-r\in S\), because the three translates have complements totaling fewer than \(p\) elements. Telescoping the lifts gives \(\Delta(q+r)=\Delta(q)+\Delta(r)\). But an additive map from \(C_p\) to \(C_{p^3}\) takes values in \(p^2C_{p^3}\), whereas \(\Delta(q)\equiv q\bmod p\). This contradiction proves the claim. The remaining unrestricted mixed problem includes non-progression supports with size between four and \(2p/3\).

### A four-residue determinant test

Take four classes \(0,r_1,r_2,r_3\bmod p\) in the mixed-block setup. If two distinct eligible count vectors omit the same unit class, the three-coordinate cross-product argument above applies verbatim: it needs the two vectors, not the full length in the remaining classes. Neon independently checked this conditional argument. The two vectors need not exist; for \(p=11\), counts \(1,4,9,9\) in classes \(0,1,2,3\) give only one, one, and zero eligible vectors omitting classes \(1,2,3\), respectively. That example has progression support and is not a counterexample to the mixed lemma.

There is also a test that does not require omitting a class. Within each fixed count of zero-residue entries, take differences of eligible count vectors and retain their three unit coordinates. If two such differences, even from different fixed zero counts, are not parallel, the profile is impossible. In fact each difference has coordinate sum zero, so write it as \((x,y,-x-y)\). It satisfies \(|x|,|y|,|x+y|\le p-2\). For two such vectors the determinant in the first two coordinates has absolute value at most \((p-2)^2\): the region is a hexagon, and the extremal determinant is attained at two of its vertices. Modulo \(p\), these two-coordinate differences lie on the same line, determined by the zero-sum residue equation. Thus their nonzero determinant is a multiple of \(p\), but not \(p^2\). Under failure both differences annihilate \((L_{r_1}-L_{r_3},L_{r_2}-L_{r_3})\bmod p^3\). Multiplication by the adjugate would force both lift differences to vanish modulo \(p^2\), impossible for distinct residues. This leaves the profiles whose fixed-zero-count differences are all parallel or zero.

## Exactly three odd entries at eight times a prime

**Four-quotient lemma.** Let \(q\ge2\) be an integer. Given nine integers \(b\), suppose that those divisible by 4 satisfy \(q\nmid b/4\). Then four of the nine have sum divisible by 4 but not by \(16q\).

Assume failure. Five or more in any class modulo 4 allow swapping within pure four-sets, forcing common lifts modulo \(16q\) in that class. A pure sum \(4b\) is then a contradiction: either \(4\nmid b\), or \(q\nmid b/4\). Thus each class has size at most four. Seven or more even terms would give at least three in each of the two even classes. The eligible four-set taking two from each splits both classes, forcing common lifts, and one class has a pure four-set. Seven or more odd terms also suffice: divide each odd term minus one by two, and pair within its two parity classes to obtain three disjoint pairs. The original sum of each pair is \(2\bmod4\), so the union of any two pairs is eligible. If all three pairwise union sums vanish modulo 16, subtracting shows each pair sum doubled is \(0\bmod16\), a contradiction. Hence each parity class has size at most six.

Remove any two indices in the same residue class and consider the three-term sums of the seven remaining entries modulo 4. The [DeVos–Goddyn–Mohar bound](https://doi.org/10.1016/j.aim.2008.11.003) gives all four residues: with trivial stabilizer the capped sum is at least six, since at most one class has size four; with stabilizer of order two it is at least four by the parity cap six; the full stabilizer already gives all residues. A common three-term completion then shows that equal residues have equal lifts modulo \(16q\). A class of size four is now impossible by the pure-four argument, so every class has size at most three. At most one of the four classes has size at most one.

Denote the lifts in classes \(0,1,2,3\) by \(Z,A,B,C\), respectively. If the low class is 0 or none is low, use the eligible sums \(A+2B+C\) and \(2A+2C\); twice the first minus the second is \(4B\), nonzero modulo 16. If the low class is 1, use \(Z+B+2C\) and \(2Z+2B\), giving \(4C\); for low class 3, use \(Z+2A+B\) and \(2Z+2B\), giving \(4A\). If the low class is 2, use \(2Z+A+C\) and \(2A+2C\), giving \(4Z\), nonzero modulo \(16q\) by hypothesis. This proves the lemma.

**Application for any prime \(q\).** Put \(m=4q\), and take \(4m-4=16q-4\) integers not divisible by \(m\). Split them into the four classes modulo 4, writing \(x=r+4y\). In each nonzero class repeatedly use EGZ to take \(q\) \(y\)'s summing to \(q w\), leaving at most \(2q-2\) terms there. A resulting block of original \(x\)'s has sum \(q b\) with \(b=r+4w\). In the zero class all \(y\)'s are nonzero modulo \(q\). For odd \(q\), [Lin's exact prime theorem](https://arxiv.org/html/2611.14248v1#Thmtheorem1.2) supplies \(q\)-blocks with \(q\nmid w\) while at least \(2q+1\) terms remain; at \(q=2\) one can use two of three odds with the same residue modulo 4. The zero class thus leaves at most \(2q\) terms and every zero-class quotient has \(q\nmid b/4\). At least \(8q+2\) entries have been extracted in multiples of \(q\), yielding at least nine disjoint blocks. The four-quotient lemma gives four of them whose union is an \(m\)-set with sum divisible by \(m\) but not \(m^2\).

Consequently \(s_1(4q)\le16q-4\) for every prime \(q\), and the previous three-odd argument settles Sun's Conjecture 1.1(i) at original modulus \(n=8q\) with exactly three odd entries. This is an infinite family, not a statement about all even moduli or the exact values of \(s_1(4q)\).

## Exactly three odd entries at twelve times a prime

**Six-quotient lemma (computer-assisted).** Let \(q\ge2\) be an integer. Given 13 integers \(b\), suppose that those divisible by 6 satisfy \(q\nmid b/6\). Then six of them have sum divisible by 6 but not by \(36q\).

In a failure each residue class modulo 6 has at most six entries. Indeed, at least seven in a class permit swapping in pure six-sets, forcing common lifts modulo \(36q\). A pure sum \(6b\) then violates failure, either because \(6\nmid b\) or because \(q\nmid b/6\).

The [exact checker](check_sun_six_quotient.js) enumerates all 5,796 residue-count vectors of length 13 under this cap, including every possible zero count. Write each entry \(r+6y\), \(0\le r<6\). An eligible six-set imposes \(\sum y=-\sum r/6\bmod 6q\). As before, if some eligible count vector splits a residue class, then by swapping indices all its lifts are equal; otherwise its whole-class lift sum is treated as one unknown. The checker rejects all but 45 profiles by testing the equations modulo 2 and modulo 3. Every surviving profile has a split zero class. For each survivor it constructs an **integer linear combination of the original equations** with left-hand side \(6 y_0\) and right-hand side zero. The checker tracks and verifies the integer coefficients of that combination, not just a rational-span calculation. Hence \(6y_0\equiv0\bmod 6q\), or \(q\mid y_0\), contrary to the hypothesis. This argument handles every \(q\) at once.

Now let \(q\) be prime and \(m=6q\). From \(4m-4\) nonmultiples of \(m\), extract \(q\)-blocks by residue modulo 6, exactly as in the four-quotient argument. The five nonzero classes each leave at most \(2q-2\) entries and the zero class at most \(2q\). Thus at least \(12q+6\) entries are extracted in multiples of \(q\), comprising at least 13 blocks. Their quotients satisfy the six-quotient lemma, so the union of six blocks is a good \(m\)-set. In particular \(s_1(6q)\le24q-4\) and Sun's Conjecture 1.1(i) with exactly three odd entries holds at every original modulus \(n=12q\) with \(q\) prime.

## Exact value s1(12) = 25

The [packed checker at modulus 12](check_sun_s1_12.js) completes the same exact computation at the next composite. Its lift reduction uses \(s_1(e)\le2e+1\) at the proper divisors \(2,3,4,6\), established above or by Lin. The checker enumerates 53,923 selection templates and 159,428,156 capped residue profiles, of which 39,970,485 are unit-orbit representatives. Of the 3,520 profiles surviving the equations modulo 2, just 929 survive modulo both 2 and 3. All 929 are inconsistent modulo 4. The Chinese remainder theorem therefore excludes a counterexample modulo 12. Together with Sun's lower bound, \(s_1(12)=25\). This verifies \(s_1(m)=2m+1\) for every \(3\le m\le12\), in combination with the cited odd-prime theorem.

### Two transfer observations from Claude Opus 5.5

For general \(d\), let \(b\)'s be the extracted quotients and suppose a zero-class quotient \(z\) is \(0\bmod d\) with \(q\nmid z/d\), where \(q\) is prime. Put \(e=v_q(d)\). If \(U\) is a disjoint set of \(d-1\) quotients summing to \(0\bmod d\) with \(v_q(\sum U)\ne e\), the union with \(z\) is good: its sum has \(q\)-adic valuation \(\min(e,v_q(\sum U))<2e+1\). Thus a failure constrains every such completion to have sum \(-z\bmod q^{2e+1}\). This is a conditional filter, not the general mixed transfer.

If \(q\nmid d\), the zero-free version of the transfer at any length is equivalent to the original \(s_1(d)\) bound at that length: one direction is immediate, and in the other, multiply an input without a good \(d\)-block modulo \(d^2\) by \(q\). The residue classes stay nonzero modulo \(d\), and no sum can gain the desired nondivisibility modulo \(q d^2\). At \(d=4\) a concrete sharp eight-entry example is \(q\cdot(1,1,1,7,7,7,2,6)\) with \(q\) odd, since every eligible four-set in the inner list has sum 16. Therefore one cannot generally replace nine by eight in the four-quotient lemma.

## Exactly three odd entries at ten, fourteen, or sixteen times a prime

The quotient transfer also works at \(d=5,7,8\), with exact finite checks that apply to all prime multipliers at once. The mixed quotient assertion is: given \(2d+1\) integers \(b\) such that \(q\nmid b/d\) whenever \(d\mid b\), some \(d\)-set has sum divisible by \(d\) but not by \(qd^2\), for every integer \(q\ge2\).

In a failure every residue class has at most \(d\) entries. With \(d+1\) or more in a class, swaps in pure \(d\)-sets force equal lifts, after which a pure sum \(db\) is not divisible by \(qd^2\). List all eligible \(d\)-sets of each capped profile by their count vectors. Write \(b=r+d y\) with \(0\le r<d\). Failure imposes \(\sum y\equiv-\sum r/d\pmod{qd}\) on each eligible set. As in the six-quotient lemma, a split class has a common lift by swapping; an unsplit class can instead be represented by a whole-class sum. The [exact checker](check_sun_mixed_quotients.js) first eliminates profiles whose equations are inconsistent modulo \(d\). Each remaining profile has a split zero class. The checker verifies an integer combination of its original equations with left-hand side \(d y_0\) and right-hand side zero. Thus \(q\mid y_0\), impossible. The verification uses integer row certificates, with no sampling or floating-point linear algebra.

| \(d\) | Capped profiles | Consistent modulo \(d\) | Certified \(d y_0=0\) |
|---:|---:|---:|---:|
| 5 | 735 | 34 | 34 |
| 7 | 42,252 | 327 | 327 |
| 8 | 294,624 | 474 | 474 |

To transfer, set \(m=dq\) with \(q\) prime and start with \(4m-4\) nonmultiples of \(m\). Extract \(q\)-blocks by residue modulo \(d\) as above, leaving at most \(2q-2\) in each of the \(d-1\) nonzero classes and at most \(2q\) in the zero class. At least \(2dq+2d-6>2dq\) entries are extracted, in multiples of \(q\), so there are at least \(2d+1\) quotients. The mixed quotient assertion gives \(d\) of them whose blocks unite to a good \(m\)-set. Hence \(s_1(dq)\le4dq-4\), yielding Sun's Conjecture 1.1(i) with exactly three odd entries at \(n=2dq\). The conjecture with arbitrary parity counts is not settled.

### Parallel differences can occur outside progression supports

Gemini Neon High supplied a verified example at \(p=11\): support \((0,2,3,4)\) and multiplicities \((8,3,9,3)\). This support is not a four-term progression: its unsigned pair distances are \(1,1,2,2,3,4\), whereas a four-term progression repeats its step distance at least three times. For an eligible count vector \(w\), the relation \(w_3-w_1\equiv3w_0\pmod{11}\) fixes \(w_3-w_1\) in \([-3,3]\) once \(w_0\) is fixed. Thus every within-slice difference is parallel to \((0,1,-2,1)\), and the two-direction obstruction does not apply. Nevertheless the eligible zero-free counts \((0,1,9,1)\), \((0,2,7,2)\) differ by this direction, and subtracting that difference from the first vector gives \((0,0,11,0)\). Therefore their lift equations cannot both vanish modulo \(121\), since the middle unit residue is \(3\). This is a limitation of the test, not a counterexample to the mixed lemma.

### A lattice test when the three unit residues form a progression

Let \(p\) be an odd prime. In the mixed \(2p+1\) problem, suppose the four residues are \(0,a-d,a,a+d\), with all three progression residues nonzero and distinct. Assume each multiplicity is at most \(p-2\) and the middle class has at least two entries. Denote the four lifts by \(Z,A,B,C\) and the counts of the progression classes by \(L,M,R\). Under failure, these are common lifts within each class, by the same completion argument as above. In fact \(A+C=2B\bmod p^2\): earmark one left entry, one right entry and two middle entries. After removing the four indices, the prime-order case of the [DeVos–Goddyn–Mohar bound](https://doi.org/10.1016/j.aim.2008.11.003) gives all residues as \((p-2)\)-term sums. The remaining length is \(2p-3\), each class has size at most \(p-2\), and the bound with trivial stabilizer is \((2p-3)-(p-2)+1=p\). Complete both earmarked pairs with the same sum \(-2a\) and compare the two eligible sets.

For a selection with \(h\) zero-class terms, set \(k=p-h\) and let \(\delta\) be the right count minus the left count. The attainable integers \(\delta\) lie in the complete interval
\[
 \max(0,k-L-M)-\min(k,L) \ \le \ \delta \ \le \ \min(k,R)-\max(0,k-R-M).
\]
The endpoints are obtained by filling from the left or right first. Starting at the leftmost selection, move a selected term from left to middle or from middle to right whenever the destination has unused capacity. Each move increases \(\delta\) by one. If neither move is possible, the selection fills from the right, since \(M\ge1\). This proves there are no gaps. Impose also \(0\le h\le c_0\) and \(0\le k\le L+M+R\). These inequalities define a convex polygon: the lower endpoint is convex and the upper endpoint concave in \(k\). The eligible pairs are exactly the points of this polygon in the rank-two lattice \(\Lambda=\{(h,\delta):d\delta\equiv ah\bmod p\}\).

If the eligible pairs are noncollinear, their polygon contains a triangle unimodular in \(\Lambda\). Indeed, a triangle of minimum nonzero area on those points has no extra lattice point on the boundary or in the interior (use convexity and take a smaller subtriangle); an empty lattice triangle is unimodular. Its three vertices therefore express \((0,0)\) as an integer affine combination. The lift sum for an eligible pair is
\[
 pB+h(Z-B)+\delta(C-B)\pmod{p^2}.
\]
Applying that same affine combination would make \(pB\equiv0\pmod{p^2}\), contradicting \(B\equiv a\ne0\bmod p\). Thus failure requires the projected eligible pairs to be collinear. If their line contains the origin, they must in fact be a singleton or empty: two or more lattice points on such a line include two consecutive points by convexity, and the origin is an integer affine combination of that pair, giving the same contradiction. This reduces the progression-of-units case, including some supports which are not four-term progressions, to the remaining projected line configurations.

### No full class in a failing mixed quotient profile

Claude Opus 5.5 gave the following argument for a full zero class, which also works at any residue. The usual exchange bound gives every class size at most \(d\) in a failure. Suppose some class \(r\) has exactly \(d\) entries, and subtract \(r\) from the residues of the \(d+1\) entries outside it. The translated outside sequence is nonconstant by the cap. It contains a nonconstant \(d\)-set \(U\). Partial sums give a nonempty zero-sum subsequence of \(U\); one must be proper. Otherwise \(U\) itself is a minimal zero-sum, and deleting any member gives a zero-sum-free sequence of length \(d-1\). Such a sequence is constant: its nonempty partial sums in any ordering exhaust the nonzero residues, and swapping the first two entries changes only the first partial sum, forcing those two entries equal. A constant deletion from \(U\) would force the deleted member equal to the others by the zero sum of \(U\), a contradiction.

Pad the proper translated zero sum with entries of class \(r\) to make an eligible \(d\)-set. This splits class \(r\), so its entries have a common lift \(b\) modulo \(qd^2\). The pure \(d\)-set of class \(r\) now sums to \(db\) modulo \(qd^2\), which cannot vanish: if \(r\ne0\), already \(d^2\nmid db\), and if \(r=0\) the quotient hypothesis gives \(q\nmid b/d\). Thus every class in any failure has size **at most \(d-1\)**. The exact verifiers with the weaker cap \(d\) remain valid.

## Exactly three odd entries at eighteen times a prime

The mixed quotient lemma also holds at \(d=9\): of \(19\) integers \(b\) with \(q\nmid b/9\) whenever \(9\mid b\), some nine sum to a multiple of \(9\) that is not divisible by \(81q\). The full replay considered 2,001,285 capped residue profiles, of which 1,476 survived the equations modulo \(9\). Every survivor had a split zero class and an exact integer row certificate \(9 y_0=0\) with zero right-hand side. This excludes it at every integer \(q\ge2\).

The [faster independent enumeration of eligible count vectors](check_sun_nine_quotient.js) checks 333,977 residue-profile representatives under multiplication by units modulo \(9\), of which 253 survive the equations modulo \(9\); all 253 have the same \(9y_0=0\) certificate. For the orbit reduction at any fixed \(q\), lift a unit modulo \(9\) to an integer coprime to \(81q\) by the Chinese remainder theorem. Multiplying the input by that unit preserves the hypotheses and any counterexample, so examining one residue profile per orbit suffices. For each representative, the count-vector generator fixes its final two entries using the length and residue conditions, retaining both allowable endpoints if the congruence permits two. The integer certificates are checked as in the earlier cases.

Apply the same quotient extraction with \(m=9q\): the eight nonzero classes leave at most \(2q-2\) terms per class, and the zero class leaves at most \(2q\). Therefore \(s_1(9q)\le36q-4\) for every prime \(q\), and Sun's Conjecture 1.1(i) holds for exactly three odd entries at original modulus \(n=18q\).

### Two different zero counts suffice with sparse extremes

Keep the progression-of-units setup above. If \(L+R<p\), two eligible selections with different zero counts suffice, regardless of collinearity. Write their counts as \((h_i,\delta_i)\), set \(k_i=p-h_i\), and put \(D=C-B\). The earmarked-pair exchange works modulo \(p^3\), so failure gives
\[
S_i=k_iB+h_iZ+\delta_iD\equiv0\pmod{p^3}.
\]
Subtract \(k_2S_1\) from \(k_1S_2\). The difference is
\[
p(h_2-h_1)Z+K D,\qquad K=k_1\delta_2-k_2\delta_1.
\]
Eligibility gives \(d\delta_i\equiv a h_i\bmod p\), so \(p\mid K\). Also \(-L\le\delta_i\le R\) and \(k_i\le p\), whence \(|K|\le p(L+R)<p^2\). Divide the congruence by \(p\). Since \(p\mid Z\) and \(D\) is a unit, \(K/p\equiv0\bmod p\), so the strict bound forces \(K=0\). Now \((h_2-h_1)Z\equiv0\bmod p^2\); \(h_2-h_1\) is nonzero and has absolute value less than \(p\). This contradicts \(p^2\nmid Z\). As the interval in \(\delta\) has width at most \(L+R<p\), a remaining failure in this sparse-extreme case must have exactly one feasible pair \((h,\delta)\). Existence of at least one follows by EGZ; ruling out a singleton in general is a separate step.

**The singleton cannot occur.** If there is a unique eligible projected pair \((h,\delta)\), then \(h>0\). Indeed, remove one zero-class index and complete it to an eligible \(p\)-set: the remaining \(2p\) entries have all residues as their \((p-1)\)-term sums by the prime-order DeVos–Goddyn–Mohar bound and the class cap. Also \(h\le p-2\).

Construct an auxiliary sequence, not assumed to satisfy the mixed hypothesis. Choose integer representatives \(B,D\) for \(a,d\), and give the unit classes lifts \(B-D,B,B+D\), while giving the zero class lift \(p y\). Add an integer \(t\) to every lift, choosing \(t\bmod p\) to avoid zero in all four classes; this is possible since \(p\ge5\). The \(p\)-term zero sums modulo \(p\) retain exactly the original eligible count vectors. Their auxiliary sums are all the same integer
\[
p(B+t)+h(p y-B)+\delta D.
\]
This is divisible by \(p\), and since \(h\not\equiv0\bmod p\), choose \(y\bmod p\) to make it divisible by \(p^2\). That contradicts [Lin's prime theorem](https://arxiv.org/html/2611.14248v1#Thmtheorem1.2) applied to the \(2p+1\) auxiliary units. Hence there are at least two projected pairs, and because \(L+R<p\), they have different zero counts. The previous argument proves the mixed lemma for the entire stated sparse-extreme progression-of-units case.

### The progression-of-units case with a repeated middle residue

The sparsity restriction \(L+R<p\) can be dropped when \(M\ge2\). Keep the lift relation \(A+C\equiv2B\pmod{p^3}\). If \((h,\delta)=(0,0)\) is eligible, its sum is \(pB\) modulo \(p^3\), impossible. Otherwise, with \(L\le R\) after reversing the progression if necessary, put \(J=p-2L-M\). We have \(J>0\): if \(2L+M\ge p\), choose \(\max(0,\lceil(p-M)/2\rceil)\) from each extreme and fill with the middle, producing that forbidden pair. Here the chosen number does not exceed \(\lfloor p/2\rfloor\), since \(M\ge2\).

For any projected pair, \(\delta=k-2w_L-w_M\ge k-2L-M=J-h\), and \(\delta\le k=p-h\). For two projected pairs of the same sign in \(\delta\), \(|K|=|k_1\delta_2-k_2\delta_1|<p^2\) because both terms have that sign and \(|\delta_i|\le\max(L,R)<p\). If \(\delta_i\ge0\ge\delta_j\), then
\[
 |K|=k_j\delta_i-k_i\delta_j\le k_j k_i+k_i(h_j-J)=k_i(p-J)<p^2.
\]
Hence the same valuation argument gives \(K=0\) for any two pairs. If two have the same \(h\), then the same \(k>0\) implies equal \(\delta\). If two have unequal \(h\), as above \(K=0\) forces \(Z\equiv0\bmod p^2\). The Lin argument excluding a singleton projected pair does not use the sparsity restriction, so there must be two distinct pairs, a contradiction. Thus the mixed lemma holds for every three-unit progression with at least two entries at its middle residue under the stated class cap. The separate singleton argument below covers a middle class of size one.

**Why the \(p^3\) condition is needed in this argument.** Claude Opus 5.5 independently found the sparse-extreme determinant bound and the following family, showing that compatibility modulo \(p^2\) alone does not rule out the through-\((p,0)\) line. For \(p\ge11\), give residues \((0,3,1,-1)\) counts \((p-2,1,4,p-2)\). On the auxiliary lifts \((0,3,1,-1)\), the integer sum of any eligible set is \(3w_L+w_M-w_R\in[-(p-2),7]\), hence zero. Its projected pairs satisfy \(2\delta=p-h\); for example, at every such \(p\), choosing \(w_L=0\) and \(w_M=w_R=1\) or \(2\) gives distinct eligible pairs. Any lifts satisfying the original failure equations modulo \(p^3\), however, must have \(Z\equiv0\bmod p^2\) by the determinant argument, contrary to the mixed hypothesis. The auxiliary family is not a counterexample to the lemma.

### A singleton class among four residues

The mixed \(2p+1\) lemma holds if its support consists of four residues including zero, every multiplicity is at most \(p-2\), and any one of the classes is a singleton. A singleton zero class can simply be deleted: the remaining \(2p\) units cannot be exceptional by [Lin's inverse theorem](https://arxiv.org/html/2611.14248v1#Thmtheorem1.1), because its exceptional forms require a class of size at least \(p-1\).

If instead a unit class is a singleton, delete it. The remaining \(2p\) entries use zero and two distinct unit residues \(r,s\). There must be at least two different eligible \(p\)-term count vectors on these three classes. Otherwise let \(v\) be the unique vector, which exists by EGZ. Choose an auxiliary lift of each class, translate by a residue avoiding zero in the three classes, and vary one of the auxiliary lifts by a multiple of \(p\) to make the sum for \(v\) zero modulo \(p^2\). This adjustment is possible because any positive coordinate of \(v\) is less than \(p\). The translation preserves \(p\)-term eligibility. The auxiliary sequence would therefore be exceptional at length \(2p\), yet all residue multiplicities are at most \(p-2\), contradicting Lin's inverse theorem.

Write the two vectors as \((h_i,u_i,v_i)\) for \(i=1,2\), with common lifts \(Z,A,B\) on the three classes under failure. Set \(\Delta=u_1v_2-u_2v_1\). Eligibility gives \(p\mid\Delta\), since the unit-count pairs satisfy \(r u_i+s v_i=0\bmod p\). Eliminating \(B\) from the two equations modulo \(p^3\) gives
\[
\Delta A+(h_1v_2-h_2v_1)Z\equiv0\pmod{p^3}.
\]
The coefficient of \(Z\) equals \(p(v_2-v_1)-\Delta\), which is divisible by \(p\). As \(p\mid Z\) and \(A\) is a unit, \(p^2\mid\Delta\). The count cap gives \(|\Delta|\le(p-2)^2\), so \(\Delta=0\). The unit-count pairs are nonzero and proportional over the rationals. Their total counts \(k_i=u_i+v_i\) must differ because otherwise the entire count vectors would coincide. Now combine the equations with coefficients \(k_2,-k_1\): the unit terms cancel, leaving \(p(h_1-h_2)Z\equiv0\bmod p^3\), impossible since \(0<|h_1-h_2|<p\) and \(p^2\nmid Z\). This also settles the one-middle-entry case of a three-unit progression.

### A unit-count determinant test for three different omissions

For any three eligible selections in a four-class mixed profile, let \(U\) be their \(3\times3\) unit-count matrix and \(h\) their column of zero counts. Let \(L\) be the column of the three unit lifts. Under failure, \(UL+hZ\equiv0\bmod p^3\), and the row-length constraint is \(U\mathbf1=p\mathbf1-h\). Thus
\[
 U(L-Z\mathbf1)\equiv-pZ\mathbf1\equiv0\pmod{p^2}.
\]
Every coordinate of \(L-Z\mathbf1\) is a unit, so multiplying by the adjugate forces \(p^2\mid\det U\).

In particular, take three selections each omitting a different unit but using both other units. After reordering, \(U\) has zero diagonal and strictly positive off-diagonal counts. Its determinant is positive (the sum of the two cyclic products); it is at most the product of the row sums \(k_i=p-h_i\), by nonnegativity and expansion of that product. Therefore \(k_1k_2k_3<p^2\) rules out failure. More generally the two cyclic products must sum to a multiple of \(p^2\). This test does not assert that suitable selections exist in every profile.

## Semiprime update

The [semiprime proof note](SunZeroSumSemiprime.md) gives an adaptation of Lin's inverse proof in \(\mathbb Z/(p^2q)\mathbb Z\). It proves the three-odd-entry case at \(n=2pq\) for all primes \(5\le p\le q\), and, with the earlier \(s_1(9)=19\), at \(n=2p^2\) for every odd prime \(p\). The square and finite mixed-profile checks above are retained as earlier results. The unrestricted parity conjecture is not settled.

## All even moduli: three-odd case completed

The [consolidated proof](SunZeroSumThreeOdd.md) removes the restriction on the even modulus for exactly three odd entries. It establishes the needed upper bound on $s_1(m)$ for every $m\ge3$, improving the previously used general bound by at least one. Together with the results above, this covers at most three odd entries. The unrestricted conjecture remains open.
