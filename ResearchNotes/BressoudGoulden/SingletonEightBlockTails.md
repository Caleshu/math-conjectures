# A uniform tail bound for singleton tournamented major index

For a tournament \(T\) on \(n\) distinct letters, let \(a_k\) count the orders whose tournamented major index is \(k\), and let \(s\) be the smallest score. Then
\[
a_{s+j}\le a_{s+j+1}\qquad (0\le j<6\lfloor n/8\rfloor).
\]
The reflected upper-tail inequalities hold by reversal. This is a tail theorem at every size, with an exact finite verification on blocks of size eight. It does not settle the middle coefficients, repeated multiplicities, or the full Bressoud–Goulden major-index conjecture.

When each letter appears once, each two-letter subword contributes 0 or 1 according to the orientation of the pair. The score is therefore the number of backward arcs in the order. Partition the word positions into \(\lfloor n/8\rfloor\) consecutive blocks of eight. Partition all orders into classes by their letter sets in those blocks and by the exact ordered list of unused letters. All cross-block scores and the score within the unused letters are fixed in each class. The class polynomial is thus a monomial times the product of the backward-arc polynomials of the induced eight-vertex tournaments.

For every eight-vertex tournament, that polynomial is symmetric unimodal about 14 and starts at a degree at most 8. The companion checker verifies both assertions on all 6,880 tournaments in [Brendan McKay's complete eight-vertex catalogue](https://users.cecs.anu.edu.au/~bdm/data/digraphs.html#tournaments). Products of symmetric unimodal nonnegative polynomials are symmetric unimodal: each factor is a nonnegative sum of intervals with a common center, and the convolution of two centered intervals is symmetric unimodal. The center of each class is therefore at least \(6\lfloor n/8\rfloor\) above that class's minimum, which is at least \(s\). The class contributes a nonnegative difference at every claimed comparison, including before its support starts. Summing proves the result.

The finite recurrence is \(F_S(q)=\sum_{v\in S}q^{|N^+(v)\cap(S\setminus\{v\})|}F_{S\setminus\{v\}}(q)\), from appending \(v\), with \(F_\varnothing=1\). The audit uses integer counts, checks the total \(8!\), and finds 66 catalogue tournaments whose first nonzero coefficient is at 8. The input SHA-256 is 26203e97cc710e14aa64a426512618add39b9f42f7a619dcf3058c35df15b37a.

Run from the repository root:

```sh
curl -fsSL https://users.cecs.anu.edu.au/~bdm/data/tourn8.txt | node ResearchNotes/BressoudGoulden/check-singleton-eight-blocks.mjs
```

This extends the range of the earlier [singleton tail result](TailMonotonicity.md) for large \(n\), without replacing its separate swap argument or its strict inequalities. No Lean or priority claim.
