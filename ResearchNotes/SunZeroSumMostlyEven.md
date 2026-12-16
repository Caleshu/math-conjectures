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
