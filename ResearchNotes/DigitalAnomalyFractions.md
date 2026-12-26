# Which rational fractions occur in two-digit digital anomalies?

Let x/y=y+x/B² and B≤x<B², with x,y,B positive integers and B≥2. Put x/B²=a/b in lowest terms, so 0<a<b. Then

aB²=by²+ay.

**The exact possibilities for a/b are the nonsquares in Q∩(0,1). Every such fraction occurs for infinitely many bases.**

If a/b is a square then a=r² and b=s² for coprime positive integers r<s. The displayed equation forces r²|y², so y=rt. It would give B²=(st)²+rt. Since 0<rt<2st+1, this lies strictly between consecutive squares, which is impossible. The same argument rules out a square fractional part at every even digit length k by replacing B in the equation by B^(k/2).

Now suppose D=ab is nonsquare. Pell’s theorem gives a unit U+V√D>1 of norm one with positive integer coefficients. Its matrix [U DV; V U] has determinant one. Modulo 2b it belongs to a finite group, so a positive power is the identity. All positive multiples of that power give unbounded positive solutions u,v of u²−Dv²=1 with u≡1 mod 2b and v≡0 mod 2b. Set

B=av/2,    y=a(u−1)/(2b),    x=a B²/b.

These are integers because B is a multiple of b. Substituting P=2by+a=au into P²−4abB²=a² proves the displayed equation, and then x/y=y+a/b. For sufficiently large powers, B≥b/a and thus B≤x<B². This establishes infinitude for each allowed fraction. The proof classifies attainable fractional parts, with the base free to vary. It makes no priority claim. [Seraj’s definition and Conjecture 4.6](https://arxiv.org/html/2512.06056v1#S4) · [Lab’s Lean-verified disproof and open extension](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/DigitalAnomalies)

## Two examples beyond the wider family in the Lab README

That family assumes y=M². The two anomalies below have nonsquare y.

| x | y | B | x/B² |
|---:|---:|---:|---:|
| 5,145,000 | 2,268 | 3,150 | 14/27 |
| 1,119,456 | 1,058 | 3,588 | 2/23 |

For the second fraction an explicit nonsquare family uses P_j+B_j√46=(24335+3588√46)^(2j+1) for j≥0. Take y_j=(P_j−1)/23 and x_j=2B_j²/23. The seed has norm 1. It is congruent to 1 modulo 23 in both-coefficient arithmetic, so P_j≡1 and B_j≡0 modulo 23. Modulo 3 the seed is the constant 2, so P_j≡2 at every odd exponent and y_j≡2. The norm equation gives 2B_j²=23y_j²+2y_j. Every y_j is nonsquare and every B_j≥3588 satisfies the two-digit bound. For j=1 the next base is 8,499,142,809,612.

## What changes at three or more digits?

For every fixed fraction a/b, there are only finitely many anomalies of length k ≥ 3, even with both k and the base allowed to vary; there is an effective bound. Indeed, setting P = 2by+a gives P²−a² = 4ab·B^k. The polynomial X²−a² has two distinct roots, the multiplier 4ab is fixed, and B ≥ 2 is not a root of unity. [Bérczes, Evertse and Győry, Theorem 2.3](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf#page=4) bounds k. Their Theorem 2.1 bounds P and B for each of those finitely many k ≥ 3. This does not bound all anomalies uniformly as a/b varies.

In particular, the familiar fraction 1/2 never occurs at **any** length k ≥ 3. It would give B^k = y(2y+1); the factors are coprime, so y = A^k and 2y+1 = C^k for positive integers A,C. Then C^k−2A^k = 1. [Bennett’s Theorem 1.1](https://personal.math.ubc.ca/~bennett/B-Crelle2.pdf) gives at most one positive pair solving |C^k−2A^k|=1, and (1,1) already solves the absolute-value equation with sign −1. This contradiction rules out 1/2 at every k ≥ 3, not just k=3. It does not rule out other fractions.

## Exact search in bounded ranges

Put N=B^k and d=N−y. Then x=Ny²/d is integral exactly when d divides N³, because y≡N mod d. If x<N, then y²<x<N, hence 0<y<√N and N−√N<d<N. The checker factors B, enumerates all divisors of N³ in a conservative window containing this interval via a split product of prime powers, and checks the defining equation and digit bounds with BigInt. Every stored divisor is at most N and all searched N are safe JavaScript integers. A separate two-digit scan iterates every integer y with 1≤y<B and checks the division directly.

Both methods give exactly seven anomalies through base 5,000, in bases 6, 42, 204, 390, 2,310, 3,150 and 3,588. The bounded scan finds no anomaly with three digits through base 200,000, four through 9,700, five through 1,500 or six through 450. The only near-window candidate for those four runs is B=2, k=3, y=4, x=32, which violates the digit bound. The existence question for k≥3 remains open. The checker also constructs witnesses for all 122 reduced nonsquare fractions with denominator at most 20 and tests 100 members of the nonsquare-y family. [Checker](check-digital-anomaly-fractions.cjs)

**Further results:** [Complete classification in base ten](./DecimalDigitalAnomalies.md), [denominator restrictions and fixed-fraction bounds](./DigitalAnomalyDenominatorAndThue.md), and [verified exclusions for longer lengths](./DigitalAnomalyAbc.md). The unrestricted existence question at length three or more remains open.


**December 26 follow-up:** [shorter direct Pell construction](DigitalAnomalyPellFamily.md), with [Shivam Patel's earlier special case at 1/2](https://mathdb.com/p/d3f63a2e1844/the-conjecture-on-digital-anomalies-with-exponent-two) credited. The all-fractions theorem above is retained, not counted again.
