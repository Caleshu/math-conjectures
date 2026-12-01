# Digital anomalies and high-quality abc triples

Let N=B^k and let x/y=y+x/N, with B≥2 and B^(k−1)≤x<N. The reduction gives a uniform conditional finiteness statement and the following finite exclusions, using a published exhaustive abc catalogue.

- There is no three-digit anomaly in any base through **1,122,462,048**.
- There is no anomaly with k≥4 and B^k≤2^100. For k=4 this rules out every base through 33,554,432.
- For k=3 the same exclusion holds when rad(B)^6≤B^5. This includes every perfect-power base in the range.
- No prime-power base admits an anomaly at any length.

The unrestricted existence question for k≥3 remains open. The catalogue is a published computational input. The arithmetic filter below is exact and standalone.

## The reduced addition equation

Write g=gcd(N,y), u=N/g, v=y/g and w=u−v. Because y²<x<N, we have y<N and w>0. The numbers v,w,u are pairwise coprime and satisfy v+w=u. The defining equation becomes

    x=g²uv²/w,   x/N=gv²/w.

Thus integrality is equivalent to w dividing g². The digit inequalities become gv²<w≤Bgv². In particular w>g and w≤g². Every prime factor of u or w divides N. Since w>1 and u>w, the disjoint prime sets of u and w imply that B has at least two distinct prime factors, so B≥6. This proves the prime-power exclusion. Also v⁴<w follows from gv²<w≤g².

## Quality bounds

Let R=rad(uvw). We have R≤rad(B)v≤Bv. The inequalities imply v<√N/g=u/√N. Therefore

    R < u·N^(1/k−1/2).

Also u=w+v≤g²+v<g²+u/2, so u³<2N². For k≥4 this gives

    R < u·N^(−1/4) < 2^(1/8)·u^(5/8) < u^(2/3).

The last step uses u>8, which follows from N=gu<u² and B≥6. Thus the abc quality log(u)/log(R) exceeds 3/2.

For k=3, equality w=g² is impossible. It would give N=g³+gv, strictly between g³ and (g+1)³, since v²<g, with g≥2. Hence w is a proper divisor of g², so w≤g²/2. Using v<u/2 now gives u<g², and therefore u³<N². With k=3, B>√u. Thus R<u B^(−1/2)<u^(3/4), yielding quality strictly above 4/3. If rad(B)≤B^(5/6), then instead R<rad(B)u/B^(3/2)≤u/B^(2/3)<u^(2/3). This reaches quality above 3/2 in the stated three-digit subfamily. Perfect powers B=C^j with j≥2 have rad(B)≤B^(1/2).

As a consequence, **assuming the classical abc conjecture, only finitely many digital anomalies with k≥3 exist across all bases and all lengths together**. The quality exceeds 4/3 uniformly, so only finitely many cores (v,w,u) occur. For each, the inequality g<w/v² bounds g. For each resulting N=gu, only finitely many pairs (B,k) with B≥2 satisfy B^k=N. This strengthens the quantifier in [Seraj’s Theorem 4.5](https://arxiv.org/html/2512.06056v1#Thmtheorem4.5), which states finiteness at each fixed k≥3. No use of abc is made in the finite exclusions.

## Exact catalogue filter

[Palenstijn’s thesis, Chapter 7](https://ir.cwi.nl/pub/22637/22637B.pdf#page=96) reports that Demeyer exhaustively listed all abc triples with sum c≤2^67 and quality at least 1.4, with the result incorporated into [de Smit’s catalogue](https://pub.math.leidenuniv.nl/~smitbde/abc/index.php?set=2). [NumberDB T62](https://numberdb.org/Abc-triples_of_high_quality) transcribes that catalogue. It has thirteen listed rows above quality 1.5, twelve with c≤2^67. Because u³<2N², N≤2^100 implies u<2^67. For the scoped cases above, the putative triple is therefore in the twelve-row set. As v⁴<w, v is the smaller summand. Only four triples pass that gap filter.

For fixed v,w,u and k, let g_min be the product of the following prime powers. For p^e exactly dividing u, its exponent in g_min is the least nonnegative residue of −e modulo k. For p^e exactly dividing w, its exponent is k·ceil(e/(2k)). These rules follow because gu is a kth power, w divides g², and u and w are coprime. Every permissible g is g_min t^k for a positive integer t. Conversely, all g of that shape satisfy those power and divisibility constraints. If g_min v²≥w, no admissible g exists. Since w>1, a prime factor of w also gives g_min≥2^k. This bounds the finite scan of k by 2^k v²<w. For potential future hits, the remaining necessary and sufficient digit inequalities are g_min t^k v² < w ≤ B₀ g_min t^(k+1) v², where B₀=(u g_min)^(1/k). The construction then gives B=B₀t, y=gv and x=g²uv²/w, with g=gcd(N,y).

The checker tests every possible k≥3 for the four remaining triples and rejects all 69 exponent candidates by the multiplier inequality. It also reconstructs six known anomalies to check the conventions. This proves the finite exclusions above using the catalogue's published exhaustive range. It does not independently reproduce Demeyer's database enumeration. [Runnable checker](./check-digital-anomaly-abc.cjs)

## Three digits through base 1,122,462,048

The unrestricted three-digit case also admits an exact bounded result from the [ABC@home corpus](https://pub.math.leidenuniv.nl/~smitbde/abc/index.php?set=1). It contains all 14,482,065 triples of quality greater than one with c<10^18, as described in [Palenstijn, §7.5](https://ir.cwi.nl/pub/22637/22637B.pdf#page=103). The bound above gives u³<N² and quality greater than 4/3. For a slightly stronger cutoff, use the proof that w≤g²/2, and note v<u^(1/4). For C=10^18, if u≥C then u−v>C−31623 because t−t^(1/4) increases for t≥1. Consequently

    B^6 = u²g² ≥ 2u²(u−v) > 2C²(C−31623).

The integer sixth root of the right-hand bound is 1,122,462,048. For every base through that limit, u<C, so the complete ABC@home scan applies.

The filter read all 14,482,065 triples. The necessary gap v^4<w leaves 344,302. Imposing w|g² with exponents of g at primes of w required to be multiples of three leaves 16,428 satisfying the strict digit bound. Including the exponent constraints at primes of u then leaves **zero** possible multipliers. This is an unconditional, exact finite exclusion based on the published catalogue, not a proof of nonexistence at arbitrary bases. Two replays using different deterministic primality-test base sets produced the same counts; the published checker uses [Sorenson and Webster’s bound](https://arxiv.org/abs/1509.00864).

To reproduce, download `abctriples_below_1018.gz` from the ABC@home page (187,442,951 bytes; SHA-256 `8d40b46d6962aa14b2f4723eafcbaa68644a786a5b35db0d706a22ce51fd912c`), then run:

```sh
c++ -O3 -std=c++17 ResearchNotes/check-digital-anomaly-abc-three.cpp -o scan
gzip -dc abctriples_below_1018.gz | ./scan
```

The checker expects the original sorted two-column `c a` corpus and checks its reported row count. It does not regenerate the ABC@home enumeration. The companion [short checker](./check-digital-anomaly-abc.cjs) reproduces the separate high-quality catalogue result for longer lengths.
