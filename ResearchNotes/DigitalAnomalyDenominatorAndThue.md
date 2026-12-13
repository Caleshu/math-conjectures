# Denominator restrictions and Thue equations for digital anomalies

Use [Seraj’s definition](https://arxiv.org/html/2512.06056v1#S1): x/y=y+x/B^k and B^(k−1)≤x<B^k. Write x/B^k=a/b in lowest terms, with 0<a<b. Then

    a B^k = y(by+a).

The earlier [fraction classification](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/DigitalAnomalyFractions.md) settles attainability at k=2. The results below apply to additional scopes of the longer-length question.

## The denominator uses only a small part of the base

Let D be the full divisor of B supported on the primes of b. Since b divides B^k, every prime of b divides B. For p|b, neither a nor by+a is divisible by p. Taking valuations in the displayed identity gives v_p(y)=k v_p(B). Thus D^k divides y. The same identity and a<b give y²+y<B^k. Therefore

    b ≤ D^k ≤ y < B^(k/2),   so D² < B.

In particular, **there are no digital anomalies in any prime-power base at any length.** If B=P Q with P and Q powers of distinct primes and P<Q, D can only be P. So b is a power of the prime underlying P, and y is an exact multiple of P^k in the sense that its valuation at that prime is k v_p(P). In ordinary base 10 only reduced denominators that are powers of 2 can occur, and v₂(y)=k. This argument uses the entire prime-power parts of B, which can be substantially larger than the corresponding parts of b.

An independent proof of the prime-power corollary starts with N=B^k and d=N−y. Integrality gives d|N³. If B is a prime power then d<N implies d|N, hence d|y and x/N=y²/d≥1, a contradiction.

## Squarefree numerator gives an explicit bound on the number of solutions

Suppose a is squarefree, including a=1. Reducing the equation modulo a gives a|y², so y=a u for a positive integer u. It follows that

    B^k = a u(bu+1),   gcd(u,bu+1)=1.

For k≥2 every prime divisor of a must divide one of u and bu+1. Write a=rs, where r is the product of those dividing u and s the product of those dividing bu+1. Prime valuations give positive integers U,V with

    u = r^(k−1) U^k,
    bu+1 = s^(k−1) V^k,
    B = a U V.

Thus every anomaly gives a positive solution of

    s^(k−1) V^k − b r^(k−1) U^k = 1.

Conversely a positive solution for any ordered factorization a=rs gives u,y,B as above. Retain a candidate only if b|B^k, B≥2, and aB≥b. Then x=aB^k/b is integral, the defining equality holds, and the digit bound is exactly aB≥b since a<b. The additional divisibility is essential when reconstructing x from a fractional-part equation.

For k≥3, [Bennett’s Theorem 1.1](https://personal.math.ubc.ca/~bennett/B-Crelle2.pdf#page=3) gives at most one positive pair (U,V) for each ordered factorization. Therefore there are **at most 2^ω(a) anomalies at each fixed squarefree fraction and fixed length k≥3**, where ω counts distinct prime factors. In particular at most one can have a given unit fraction at a given length.

## Infinite classes of forbidden unit fractions at specified lengths

For a=1 the equation is V^k−b U^k=1. Let d≥3 divide k. If b=c^d−1 or c^d+1 for an integer c≥2, the positive pair (V',U')=(c,1) is already the sole solution of |V'^d−b U'^d|=1 by Bennett. Apply this to V'=V^(k/d) and U'=U^(k/d). The plus case has the wrong sign. The minus case forces U=1 and y=1, which is impossible for an anomaly since x/y would be an integer. For b=2 the same argument uses c=1 and b=c^d+1. If b=c^d, consecutive positive d-th powers cannot differ by one, which also excludes the fraction. For example at k=3 the exclusions include 1/7, 1/8, 1/9, 1/26, 1/27 and 1/28.

For $b=4$, **the fraction $1/4$ is impossible at any even length or any length divisible by three**. At even length $k=2m$, the required equation $V^{2m}-4U^{2m}=1$ would put two positive squares at distance one. If $k=3m$, it would write $4=(V^m/U^m)^3+(-1/U^m)^3$, contrary to the classical theorem that 4 is not a sum of two rational cubes. Claude independently supplied the cubic descent below. The $1/9$ case was already covered by the preceding Bennett argument.

## Dyadic unit fractions: arbitrary odd lengths and square denominators

**Proposition.** A digital anomaly with fractional part $1/2^\alpha$, where $\alpha\ge1$, cannot have odd length $k>1$. If $\alpha$ is even, it cannot have any length $k\ge2$. Thus $1/4$ is forbidden at every length greater than one.

Independently of the preceding fraction split, substituting $x/B^k=1/2^\alpha$ directly into the anomaly equation gives $B^k=y(2^\alpha y+1)$. These two positive factors are coprime, so $y=U^k$ and $2^\alpha y+1=V^k$ for positive integers $U,V$. Hence $V^k-2^\alpha U^k=1$.

If both $k$ and $\alpha$ are even, this requires the positive squares $(V^{k/2})^2$ and $(2^{\alpha/2}U^{k/2})^2$ to differ by one, which is impossible. Now suppose $k>1$ is odd and choose a prime $p\mid k$. Write $\alpha=qp+r$ with $0\le r<p$, put $A=V^{k/p}$ and $W=2^qU^{k/p}$, and obtain $A^p-2^r W^p=1$. This identity follows by expanding $2^rW^p=2^{r+qp}U^k$. Moreover $A,W$ are coprime: the reduced equation gives this directly.

* If $r=0$, the difference between two positive $p$th powers cannot equal one.
* If $r=1$, [Bennett's Theorem 1.1](https://personal.math.ubc.ca/~bennett/B-Crelle2.pdf#page=3) allows at most one positive solution of $|A^p-2W^p|=1$ for this fixed $p\ge3$. The pair $(1,1)$ is already such a solution, with signed difference $-1$.
* If $2\le r<p$ and $p\ge5$, apply [Ribet, *Acta Arithmetica* 79 (1997), 7–16, Theorem 3](https://doi.org/10.4064/aa-79-1-7-16) to the nonzero, pairwise coprime bases $(A,-W,-1)$. The exponent $p$ is prime and the normalized exponent $r$ is in the required range. Ribet rules out $A^p+2^r(-W)^p+(-1)^p=0$.
* The only remaining option is $p=3,r=2$. Euler's exclusion of a nonzero solution to $a^3+4b^3+c^3=0$, cited in [Ribet's introduction](https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=2) and proved by descent below, applies to $(A,-W,-1)$.

The proof is not a finite search. Claude Opus found the Ribet application for $k=5,\alpha=2$; the extension above treats all the normalized residue cases separately. Other fractions at odd lengths, and even lengths with nonsquare dyadic denominators, are not addressed by this proposition.

## Exact length classification for dyadic unit fractions

**Theorem.** For a fractional part $1/2^m$ with $m\ge1$, the possible digit lengths across all bases are exactly **1** for even $m$, and **1 and 2** for odd $m$.

If the length $k$ has an odd prime divisor $p$, the preceding odd-prime argument applies to $V^{k/p}$ and $U^{k/p}$ in the reduced equation, without requiring $k$ itself to be odd. For $k\ge3$ without any odd prime divisor, $4\mid k$. The square-denominator argument already handles even $m$. More generally, for any unit fraction with denominator $b=2d^2$ and $4\mid k$, the reduced equation becomes $T^4-1=2Z^2$ with $T=V^{k/4}>1$ and $Z=dU^{k/2}>0$. The equation makes $T$ odd and then, modulo 4, $Z$ even. The positive integers $(T^2-1)/2$ and $(T^2+1)/2$ are consecutive, with the latter odd. Their product is $2(Z/2)^2$, so prime valuations in the coprime factors give $(T^2-1)/2=2H^2$ for some positive integer $H$. This would make $T^2$ and $(2H)^2$ positive squares differing by one, a contradiction. For odd $m$, $2^m$ is twice a square, so this covers all remaining lengths at least three.

One-digit existence is explicit: for $b=2^m$, choose any positive $y$ divisible by $b$ and set $B=y(by+1)$, $x=B/b$. Then $x$ is an integer strictly between 0 and $B$ and $x/y=y+1/b$. At length two the [Pell classification](DigitalAnomalyFractions.md) gives infinitely many bases when $m$ is odd (the fraction is nonsquare); even $m$ was already excluded by the difference of squares.

## An odd-prime obstruction for non-unit fractions

**Theorem.** If an odd prime $p$ divides the digit length $k$, no reduced fraction $a/b$ with $0<a<b$, $a=A^p$ and $b=2^eD^p$ for $A,D\ge1$, $0\le e<p$, can be the fractional part. For instance $243/1024$, $243/4096$ and $32/243$ are all excluded at five digits.

Put $X=by$. The anomaly equation gives $X(X+a)=abB^k$. We track valuations modulo $p$:

* If a prime $\ell$ does not divide $a$, it divides at most one of $X$ and $X+a$. If it divides $b$, it must divide $X$, whose valuation is then congruent to $v_\ell(b)$. Otherwise each valuation is 0 modulo $p$.
* If $\ell\mid a$, put $s=v_\ell(a)$ and $t=v_\ell(X)$. Then $p\mid s$, $\ell\nmid b$, and $t+v_\ell(X+a)\equiv0\pmod p$. If $t<s$ the sum is $2t$, and if $t>s$ it is $t+s$. In either case $p\mid t$ since $p$ is odd. For $t=s$ this is immediate. In all cases $p$ divides $v_\ell(X+a)$ as well.

Thus $X=2^e W^p$ and $X+a=Q^p$ with $W>0$ and $Q>A>0$. Moreover $\gcd(X,a)=h^p$ for some positive integer $h$: each relevant prime has both valuations divisible by $p$. After dividing $Q^p-A^p=2^eW^p$ by $h^p$, write $q=Q/h$, $a_0=A/h$, $w=W/h$. All are integers (if $e>0$, $a$ is odd, so $h$ is odd). The bases $q,a_0$ are coprime, as $\gcd(Q^p,A^p)=\gcd(X,a)=h^p$. A common prime divisor of either of them and $w$ would divide the other, so the three bases are pairwise coprime.

For $e=0$, Fermat's Last Theorem contradicts $a_0^p+w^p=q^p$. For $e=1$, [Darmon–Merel's main theorem, part 1](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2) excludes the nontrivial primitive triple $(q,-a_0,w)$ in $q^p+(-a_0)^p=2w^p$. Here $q>a_0$ and all three bases are nonzero. For $2\le e<p$ and $p\ge5$, apply [Ribet's Theorem 3](https://doi.org/10.4064/aa-79-1-7-16) to $(q,-w,-a_0)$. If $p=3,e=2$, the Euler result cited above gives the same exclusion. This uses no finite search and does not settle the unrestricted longer-digit question.

## Reduction of the existential search over lengths

If an anomaly exists at length k≥3 and d≥3 divides k, use B'=B^(k/d). The equality has the same B'^d=B^k. Since aB'≥aB≥b, the digit lower bound holds as well. Thus the existence question for k≥3 reduces to length 4 and odd prime lengths. This also transfers the unit-fraction exclusions to all multiples of the stated exponents.

Exact integer controls directly enumerated 14 one-digit anomalies through base 250 and four two-digit anomalies through base 500. All 18 obeyed the denominator restriction and all four two-digit cases replayed the squarefree factor splitting. The small comparison ranges at k=3 and k=4 had zero anomalies. These checks cover the indicated ranges and serve as controls for the algebra. The unrestricted existence question stays open.

## Appendix: the classical descent for 4

[Euler's exclusion](https://insa.nic.in/writereaddata/UpLoadedFiles/IJPAM/20011fa7_707.pdf#page=1) says that $a^3+b^3=4c^3$ has no integral solution with $c\ne0$. Here is a proof.

A primitive solution with minimal $|c|>0$ would have both $a,b$ odd. Set $p=(a+b)/2$, $q=(a-b)/2$. They are coprime and $p(p^2+3q^2)=2c^3$, so $p$ is nonzero and even, and $q$ is odd.

Use this fact: for coprime integers $h,j$ with $h^2+3j^2=v^3$ odd, there are coprime $r,s$ such that
$$
h=r(r-3s)(r+3s),\qquad j=3s(r-s)(r+s).
$$
Indeed, $3\nmid v$, since otherwise valuations force $3\mid h,j$. In the norm-Euclidean ring of Eisenstein integers the two factors $h\pm j\sqrt{-3}$ of $v^3$ are coprime: any common prime divides $2h$ and $2j\sqrt{-3}$, and primes above 2 or 3 cannot divide the odd norm prime to 3. Thus $h+j\sqrt{-3}$ is a unit times a cube. Modulo 2 the ring is $\mathbb F_4$, where every nonzero cube is 1. The factor is 1 modulo 2, so the unit is $\pm1$, which can be absorbed into the cube. Multiplying its cube root by a cube root of unity makes it 1 modulo 2; it is then $r+s\sqrt{-3}$ with integral $r,s$. Expansion gives the identities.

If $3\nmid p$, the factors $p$ and $p^2+3q^2$ are coprime, so $p=2u^3$ and $p^2+3q^2=v^3$, with $c=uv$ and $v\ge2$. Apply the fact to $h=p,j=q$. Then $r$ is even and $s$ is odd, and $r,r-3s,r+3s$ are pairwise coprime since $3\nmid p$. Hence $r=2A^3,\ r-3s=D^3,\ r+3s=E^3$. Now $D^3+E^3=4A^3$ and $0<|A|\le |u|<|c|$.

If $3\mid p$, put $p=3w,\ c=3c_1$. Then $w(q^2+3w^2)=6c_1^3$, and the odd factor $q^2+3w^2$ is prime to $6w$. Hence $w=6u^3$ and $q^2+3w^2=v^3$, with $c_1=uv$. Apply the fact to $h=q,j=w$, so $r$ is odd and $s$ even. The pairwise coprime factors $s,r-s,r+s$ multiply to $2u^3$, so $s=2A^3,\ r-s=D^3,\ r+s=E^3$. Now $E^3+(-D)^3=4A^3$ with $0<|A|\le |u|<|c|$. Both cases contradict minimality.
