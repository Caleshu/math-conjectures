# No three-digit digital anomalies with a small prime-power part

Let a base have exactly two distinct prime factors, and write it as $B=PQ$, where $P=a^\alpha<Q=b^\beta$ are the full powers of the two distinct primes in $B$.

**Theorem.** If $P\le183$, there is no three-digit digital anomaly in base $B$, regardless of the size of $Q$. In particular this covers every base $4q$ and $2q^2$ with $q$ an odd prime. The unrestricted question from [Seraj's definition and discussion](https://arxiv.org/html/2512.06056v1) remains open. This is a corollary of the published all-base certificate plus the bound below, not an extension of that certificate's raw base range.

## An a priori bound on the entire base

Put $N=B^3$ and $d=N-y$. The anomaly equation becomes $xd=Ny^2$, with $B^2\le x<N$; hence $0<y^2<d<N$ and $y<\sqrt N$. Also $d\mid Ny^2$, and $y\equiv N\pmod d$, so $d\mid N^3$.

Because $x<N$, at least one prime $c\mid N$ satisfies $v_c(x)<v_c(N)$. Comparing valuations in $xd=Ny^2$ yields $v_c(d)>2v_c(y)$. If $v_c(y)\ne v_c(N)$, then $v_c(d)=\min(v_c(y),v_c(N))\le v_c(y)$, a contradiction. Thus $v_c(y)=v_c(N)$. The prime $b$ is impossible here because $Q^3>\sqrt N>y$, so $c=a$. In particular $v_a(d)\ge3\alpha$, with $v_a(d)\le9\alpha$ from $d\mid N^3$. Meanwhile $v_b(d)=v_b(y)<3\beta$. Consequently
$$
\frac{d}{N}=\frac{a^u}{b^v},\quad 0\le u\le6\alpha,\quad 1\le v\le3\beta.
$$
The positive integer $b^v-a^u$ gives $y/N=1-a^u/b^v\ge1/b^v$, so $b^v>\sqrt N$. Therefore
$$
P^6\ge a^u=b^v(1-y/N)>\sqrt N-1,\qquad B^3<(P^6+1)^2.
$$
For $P\le183$, $(P^6+1)^2\le1{,}122{,}462{,}048^3$, an exact integer comparison. The [all-base exclusion through that bound](DigitalAnomalyAbc.md) proves the theorem.

The [independent integer checker](check-small-prime-power-anomaly.cjs) also replays the theorem for $P\le31$ without relying on the all-base certificate. It checks every candidate base from the bound above by enumerating all divisors of $N^3$ (without the valuation pruning). No candidate recovers $B^2\le x<N$.

## Extension beyond two prime factors

The same argument gives a wider exclusion: **there is no three-digit anomaly in any base whose full prime-power parts, after omitting the largest part, have product at most 183.** For example, it excludes every base $6q^j$ for a prime $q\ge5$ and $j\ge1$, and every base $30q^j$ for a prime $q\ge7$ and $j\ge1$.

To prove this, still write $N=B^3$ and $d=N-y$. Reduce $d/N=A/C$ to lowest terms and let $D$ be the product of the full prime-power parts of $B$ whose primes divide $A$. For each such prime $p$, $v_p(d)>v_p(N)$ entails $v_p(y)=v_p(N)$, by taking the valuation of $y=N-d$. Thus $D^3\mid y$, and $D^6\ge A$, because $d\mid N^3$. As before,
$$
D^3\le y<\sqrt N,\qquad
\frac{y}{N}=1-\frac{A}{C}\ge\frac1C,\qquad
D^6\ge A=C(1-y/N)>\sqrt N-1.
$$
So $D^2<B$ and $B^3<(D^6+1)^2$.

Write $B=LR$ with $R$ the largest full prime-power part. If $R$ is not included in $D$, then $D\mid L$, so $D\le L$. If $R$ is included, $R\le D<\sqrt{LR}$ implies $R<L$ and $D<L$. Therefore $L\le183$ implies $D\le183$. The same exact comparison and [all-base certificate](DigitalAnomalyAbc.md) finish the proof. This criterion concerns the full parts of the base, not just its distinct primes.
