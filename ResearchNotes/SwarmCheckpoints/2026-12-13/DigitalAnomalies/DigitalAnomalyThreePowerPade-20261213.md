# Digital anomalies in bases with two prime divisors

Research draft, 13 December 2026

**Three digits.** Let $\ell\ne 3$ be any prime and let $h\ge1$. The base $3^h\ell$ has no three-digit digital anomaly. This includes both orders of the two prime-power parts. For the same length the exclusion also holds for $3^h\ell^2$ when $\ell^2>3^h$.

The theorem is unconditional. Its proof below uses a Padé approximation with different numerator and denominator degrees and a short exact calculation. The calculation covers a finite initial segment of four inequalities in exponents. The estimates prove the entire remaining range. No bound on $\ell$ or $h$ is assumed.

**All lengths $k\ge3$.** If $p$ and $q$ are consecutive primes, then no base $p^a q^b$ admits an anomaly, for any $a,b\ge1$. Section 11 proves the stronger statement in which $q$ is either prime immediately adjacent to $p^r$ for some positive integer $r$. It uses Laurent's logarithmic bound, Dusart's prime interval and an exact certificate for the finite remainder. Section 6 also shows that a fixed two-prime base admits at most one anomaly over all lengths $k\ge3$.

**Further results.** Other consequences include exclusions for $2^h\ell$ at length three when $\ell>2^h$, for $3^h\ell$ at lengths five and six when $\ell>3^h$, and for sufficiently close prime-power parts at every length $k\ge3$. For each fixed prime $q$ we bound the **number** of possible companion primes simultaneously over all lengths and both base exponents. At length three, among all $q^h\ell$ with $q$ fixed and $\ell$ prime, at most three primes $\ell$ can work. For $q=2$ at most one can work. The number of possible two-prime bases up to $Z$ is $O(Z^{4/15})$ across all these choices. The general two-prime question and the full squarefree semiprime case at length three remain unresolved here.

## 1. A reversible test for every length

[Seraj, Definition 1.1](https://arxiv.org/html/2512.06056v1#S1) asks for positive integers $x,y$ with
$$
\frac{x}{y}=y+\frac{x}{B^k},\qquad B^{k-1}\le x<B^k.
$$
Throughout take $k\ge3$ and $B=PQ$ with $P=p^a>Q=q^b$, $a,b\ge1$, for distinct primes $p,q$.

**Criterion.** An anomaly is equivalent to an integer pair $i,j$ satisfying
$$
\frac{2ak}{3}<i\le ak,\qquad bk<j\le 2bk,\qquad \gcd(i,j)=1,
$$
$$
v=p^i-q^j>0,\qquad p^{ak-i}v^2<q^{j-bk}\le Bp^{ak-i}v^2. \tag{1}
$$
In particular $v^4<q^j$.

To see this, use the reduction in [the Lab's abc note](DigitalAnomalyAbc.md). Write $N=B^k$, $g=\gcd(N,y)$, $u=N/g$, $v=y/g$, $w=u-v$. Since $y^2<x<N$, these last three are positive and pairwise coprime. Direct substitution gives
$$
x=\frac{g^2uv^2}{w},\qquad \frac{x}{N}=\frac{gv^2}{w}.
$$
Integrality and the digit condition are precisely $w\mid g^2$ and $gv^2<w\le Bgv^2$. Thus $w>g$, $w\le g^2$ and $v^4<w$. The coprime numbers $u>w>1$ divide $N$ and $N^2$ respectively. Each uses one of the two primes, with the full part of $N$ at the prime of $w$ dividing $g$. The inequalities $u>w>g$ force the larger base part to support $u$, in agreement with [the denominator restriction](DigitalAnomalyDenominatorAndThue.md). Therefore
$$
u=p^i,\qquad w=q^j,\qquad g=p^{ak-i}q^{bk}.
$$
We have $j>bk$ and $j\le 2bk$. If $i\le 2ak/3$ then $g\ge p^{i/2}q^{bk}>q^{j/2}q^{bk}\ge w$, impossible. A common divisor $d\ge2$ of $i,j$ would force $v$ to exceed $\sqrt w$ by the spacing between consecutive $d$th powers. This proves necessity. Conversely (1) and the exponent bounds give $w\mid g^2$ and the digit condition. Taking $y=gv$ and $x=g^2uv^2/w$ gives the original equality since $x/y-x/N=gv(u-v)/w=y$.

At $k=3$ this leaves $2a+1\le i\le3a$ and $3b+1\le j\le6b$. For $a=b=1$ one recovers [the semiprime test](DigitalAnomalySemiprimeBases.md) with $i=3$, $j=4,5$ and $v^2<q^{j-3}$. The upper inequality in (1) is then automatic since $q^{j-4}\le p$.

There is a useful length reduction when the base exponents are free. If $d\ge3$ divides $k$, the same $x,y$ work at length $d$ in base $B^{k/d}$ because the denominator $B^k$ is unchanged and $B^{k-k/d}\le B^{k-1}$. This preserves the two underlying primes. Thus for existence across all bases with two prime divisors it suffices to consider length four and odd prime lengths.

## 2. Power gaps that suffice

The following lemma is proved in Sections 3–5. Write $X\ge1$ and $J\ge3$ for integers.

**Gap lemma.** For each row, every solution of $0<|X^d-q^J|^c<q^J$ is listed.

| $q$ | $d$ | $c$ | $(J,X,X^d-q^J)$ |
|---:|---:|---:|:---|
| 2 | 3 | 4 | $(7,5,-3)$ |
| 3 | 3 | 4 | none |
| 3 | 5 | 4 | none |
| 3 | 2 | 8 | none |

**Proof of the main theorem from the lemma.** If $\ell>3^h$ with length three, then $i=3$ and $\ell^3-3^j=v$. The second row excludes this. If $\ell<3^h$ then $w=\ell^j$ with $j=4,5,6$. For $j=5,6$ apply the fifth-power or cube row with $q=3$ to $w$, using $v^4<w<u=3^i$. For $j=4$ we have $v^2<\ell$ by (1), so $v^8<\ell^4<u$. Apply the square row to $X=\ell^2$. For $P=\ell^2>3^h$ the only exponents $i$ are $5,6$, again excluded.

The same proof applies when $Q=3^h$ and $ak\in\{3,5,6\}$. The only additional case is $ak=5,i=4$. Here $g=p3^{bk}\ge p\sqrt w$ and $p>w^{1/4}$, so $v^2<w^{1/4}$ and the square row applies to $X=p^2$. More generally whenever one prime is $3$, an exponent on the other prime divisible by $3$ or $5$ is impossible.

A consequence with both base exponents free is worth recording. Suppose $Q=q^b$ with $q=2$ or $3$, $3\mid ak$ and $(P/Q)^k\le pq$. If $ak-i\ge1$ then
$$
(P/Q)^k=p^{ak-i}q^{j-bk}(1+v/w)>pq,
$$
so $i=ak$ and the positive cube gap is impossible. For $q=3$ one can replace $3\mid ak$ by $5\mid ak$ as well. For $k=3$ this excludes $P/Q\le(pq)^{1/3}$ whenever $q=2$ or $3$, with arbitrary $a,b$.

For $P=\ell>2^h=Q$ at length three we need a **positive** value of $\ell^3-2^j$, opposite to the sign of the only exception. Indeed $5^3-2^7=-3$ has $u<w$ in this orientation and cannot yield a positive $y$. At length four we have $i=3$ or $4$. The cube row covers $i=3$. For $i=4$, [Bauer and Bennett, Corollary 1.7 and table (1.18)](https://personal.math.ubc.ca/~bennett/BaB.pdf#page=7) give $|X^2-2^j|>2^{0.26j}$ for nonzero gaps apart from the listed exceptions at $j=3,15$. Here $j\ge5$, and the exception at $15$ is $181^2-2^{15}=-7$ with the wrong sign. Taking $X=\ell^2$ excludes this case too.

## 3. An approximation with controlled denominators

Let $0<\alpha=r/d<1$, and let $m\ge l\ge0$ be integers. For $|z|<1$ put
$$
F(z)=(1-z)^{-\alpha},\quad C=\binom{m+l}l,\quad
Q_{m,l}(z)=\sum_{s=0}^l\binom{m+\alpha}{s}\binom{l-\alpha}{l-s}(1-z)^s.
$$
In the approximation argument write $Q=Q_{m,l}$ and let $P=P_{m,l}$ be the truncation of $QF$ through degree $m$. These local letters $P,Q$ denote polynomials. Vandermonde's identity gives
$$
[z^s]Q=(-1)^s\binom{m+l-s}{m}\binom{m+\alpha}{s}.
$$
The defining sum has positive weights adding to $C$, so for real $|z|<1$,
$$
0<Q(z)\le C\max(1,1-z)^l. \tag{2}
$$
Use the probability measure $d\mu=t^{\alpha-1}(1-t)^{-\alpha}dt/\mathrm{B}(\alpha,1-\alpha)$ on $(0,1)$. Its moments give $F(z)=\int_0^1(1-tz)^{-1}d\mu$. We claim
$$
QF-P=z^{m+l+1}\int_0^1\frac{t^{m+1}(1-t)^l}{(1-tz)^{l+1}}d\mu. \tag{3}
$$
Indeed $R(t)=t^lQ(1/t)$ satisfies, by the product rule,
$$
t^{m-l+\alpha}(1-t)^{-\alpha}R(t)
=\frac{(-1)^l}{l!}\left(\frac{d}{dt}\right)^l
[t^{m+\alpha}(1-t)^{l-\alpha}].
$$
The tail after degree $m$ of $QF$ is $z^{m+1}\int_0^1 t^{m+1-l}R(t)(1-tz)^{-1}d\mu$. Integrate by parts $l$ times. At each endpoint all boundary terms vanish since $m\ge l$ and $0<\alpha<1$. This gives (3). As $Ct^m(1-t)^l\le1$, it follows that
$$
|QF-P|\le\frac{|z|^{m+l+1}}{C\min(1,1-z)^{l+1}}. \tag{4}
$$
The coefficient at degree $m+l+1$ is strictly positive. Consequently the determinant $PQ'-P'Q$ for the pairs $(m,l)$ and $(m-1,l)$ with $m>l$, or $(m,l)$ and $(m,l-1)$ with $l>0$, is a nonzero constant times $z^{m+l}$. Its degree is at most $m+l$, and its first nonzero term there follows from (3) and $Q(0),Q'(0)>0$, where the prime denotes the neighboring pair. In particular both linear forms built from the two pairs cannot vanish at the same nonzero real $z$.

The coefficients at degree $s$ in either $P$ or $Q$ have denominators dividing
$$
d^s\prod_{\lambda\mid d,\ \lambda\ {\rm prime}}\lambda^{\nu_\lambda(s!)}
\ \Bigm|\ D_d(s):=d^s\prod_{\lambda\mid d,\ \lambda\ {\rm prime}}\lambda^{\lfloor s/(\lambda-1)\rfloor}\le d^{2s}. \tag{5}
$$
For a generalized binomial with denominator $d$, the numerator after multiplying through by $d^s s!$ is a product of $s$ terms in an arithmetic progression of step $\pm d$. For every $\lambda\nmid d$ it contains at least $\lfloor s/\lambda^a\rfloor$ factors divisible by $\lambda^a$ for each $a\ge1$. This cancels the $\lambda$-part of $s!$. Apply this to the coefficient formula for $Q$ and to the series of $F$. Convolution preserves the bound because $t!(s-t)!\mid s!$. The final estimate follows from Legendre's formula. In particular $D_d(s)\mid D_d(s+1)$.

## 4. Reducing the gap lemma to finitely many exponents

Take the indicated constants. The approximation is centered at $z=1-t^d/q^e$.

| $q$ | $d$ | $c$ | $e$ | $t$ | $z$ | $M$ | $L$ | $W$ | $n_0$ |
|---:|---:|---:|---:|---:|:---|---:|---:|:---|---:|
| 2 | 3 | 4 | 7 | 5 | $3/128$ | 8 | 3 | $3^4\cdot128^3$ | 35 |
| 3 | 3 | 4 | 2 | 2 | $1/9$ | 18 | 8 | $3^{28}$ | 35 |
| 3 | 5 | 4 | 3 | 2 | $-5/27$ | 20 | 12 | $5^5\cdot27^{12}$ | 24 |
| 3 | 2 | 8 | 15 | 3788 | $-37/3^{15}$ | 23 | 8 | $4^{23}\cdot3^{120}$ | 225 |

Suppose $0<|X^d-q^J|^c<q^J$. If $d\mid J$ the nearest unequal $d$th power is already at distance at least $(q^{J/d})^{d-1}$, impossible. Since $d$ is prime in the table and $\gcd(e,d)=1$, write $J=dn+er$ with $1\le r<d$. Set $\alpha=r/d$, $T=q^{J/d}=q^n t^r F(z)$, $\gamma=d(1-1/c)-1$. Factoring the difference of $d$th powers gives $|X-T|<T^{-\gamma}$ for either sign of the gap.

Let $h=\lfloor n/n_0\rfloor$, and first suppose $h\ge50$. Put $m=Mh$, $l=Lh$. For both pairs $(m,l)$ and $(m-1,l)$,
$$
I=W^h\left(Q(z)X-q^n t^rP(z)\right)
$$
is an integer. Here are the denominator checks from (5).

* For $z=3/128$ the cost at degree $s$ divides $3^{\lfloor s/2\rfloor}128^s$. We have $s\le8h$ and $2^n$ covers $128^{5h}$ on the $P$ side.
* For $z=1/9$ the cost divides $3^{3s+\lfloor s/2\rfloor}$, at most $3^{28h}$ on the $Q$ side and $3^{63h}$ on the $P$ side.
* For $z=-5/27$ the cost divides $5^{\lfloor s/4\rfloor}27^s$. We have $s\le20h$ and $3^n$ covers $27^{8h}$ on the $P$ side.
* For $z=-37/3^{15}$ the cost divides $4^s3^{15s}$. Here $s\le23h$ and $3^n$ covers $3^{225h}$ on the $P$ side.

At least one of the two integers is nonzero by the determinant in Section 3. Write $S=M+L$ and $C_*=S^S/(M^M L^L)$. The binomial mass with parameters $Sh,L/S$ has a mode at $Lh$. Its mass there lies between $1/(Sh+1)$ and $1$, so
$$
C_*^h/(Sh+1)\le\binom{Sh}{Lh}\le C_*^h.
$$
For the neighboring pair the binomial coefficient is $M/S$ times as large, hence at least half as large. Put $\beta=\min(1,1-z)$ and $\rho=\max(1,1-z)$. Splitting the linear form as $Q(X-T)+q^n t^r(QF-P)$ and using (2) and (4) gives
$$
|I|\le A_0^h+K(Sh+1)Y_0^h,
$$
$$
A_0=\frac{WC_*\rho^L}{q^{\gamma n_0}},\qquad
Y_0=\frac{Wq^{n_0}|z|^S}{C_*\beta^L},\qquad
K=\frac{2q^{n_0-1}t^{d-1}}{\beta}.
$$
Here $n_0h\le n\le n_0(h+1)-1$ and the smaller error order is $Sh$. The exact comparisons below show $A_0^c<3^{-c}$, $Y_0<1/3$ and $K(50S+1)Y_0^{50}<1/2$ in every row. Both terms decrease for $h\ge50$. This makes $|I|<1$ for both integers, a contradiction.

It remains only to check
$$
3\le J<50dn_0+(d-1)e,\qquad d\nmid J. \tag{6}
$$
Indeed larger $J$ force $n\ge50n_0$. For each exponent it suffices to check the two integers bracketing $q^{J/d}$.

## 5. Exact checker

Run the following block with ordinary Python 3. An integer Newton iteration starts above the root and verifies the bracket. Descending by $d$ in $J$ divides the real root by $q$, and $\lfloor\lfloor t\rfloor/q\rfloor=\lfloor t/q\rfloor$. The bit-length guard skips a gap only when its $c$th power is certainly larger than $q^J$.

```python
from fractions import Fraction as F
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O to keep exact checks enabled")

def iroot(a,d):
    n = 1 << ((a.bit_length()+d-1)//d)
    while True:
        b = ((d-1)*n + a//n**(d-1))//d
        if b >= n:
            assert n**d <= a < (n+1)**d
            return n
        n=b

def verify(q,d,e,t,M,L,W,n0,c=4):
    z = 1-F(t**d,q**e)
    assert abs(z)<1 and z and gcd(e,d)==1
    C = F((M+L)**(M+L), M**M*L**L)
    Xc = (W*C*max(1,1-z)**L)**c / q**(((c-1)*d-c)*n0)
    Y = W*q**n0 * abs(z)**(M+L)/(C*min(1,1-z)**L)
    K = F(2*q**(n0-1)*t**(d-1), min(1,1-z))
    assert Xc < F(1,3**c) and Y < F(1,3)
    assert K*((M+L)*50+1)*Y**50 < F(1,2)
    stop=d*n0*50+(d-1)*e
    hits=[]
    count=0
    for r in range(1,d):
        J=stop-1-(stop-1-r)%d
        A=q**J
        a=iroot(A,d)
        for j in range(J,2,-d):
            count+=1
            for x in [a,a+1]:
                gap=x**d - A
                if c*(abs(gap).bit_length()-1) >= A.bit_length(): continue
                if 0<gap**c<A: hits.append((j,x,gap))
            a//=q
            A//=q**d
    print(q,d,stop,count,hits)
    assert hits==([(7,5,-3)] if (q,d)==(2,3) else [])

verify(2,3,7,5,8,3,3**4*128**3,35)
verify(3,3,2,2,18,8,3**28,35)
verify(3,5,3,2,20,12,5**5*27**12,24)
verify(3,2,15,3788,23,8,4**23*3**120,225,8)
```

The columns are $q,d$, the exclusive cutoff in (6), the number of exponents tested, and the exceptional triples.

```
2 3 5264 3507 [(7, 5, -3)]
3 3 5254 3500 []
3 5 6012 4807 []
3 2 22515 11256 []
```

## 6. Restrictions at all lengths

These results apply to arbitrary distinct primes $p,q$. All logarithms are natural unless explicitly subscripted.

### One possible exponent pair for a fixed pair of primes

The gap in (1) satisfies $v<\sqrt u/4$. For $g\ge16$ this follows from $gv^2<w<u$. Otherwise $g=p^{ak-i}q^{bk}<16$ forces $q=2,bk=3,g=8$. Then $v^2<g$ and $v$ odd force $v=1$, and $u>w\ge16$.

[Bennett, *Differences between perfect powers*, Theorem 1.1](https://personal.math.ubc.ca/~bennett/BeCool.pdf#page=1) gives at most one pair of positive exponents with
$$
0<|p^i-q^j|<\tfrac14\max(p^{i/2},q^{j/2}).
$$
Fixing the two primes thus fixes the only possible exponent pair and its orientation, if any, even as the exponents in the base vary. For a fixed $B$ the digit test becomes
$$
B^k<uw/v^2\le B^{k+1}.
$$
This determines at most one $k$, and reconstruction determines $x,y$. In particular a two-prime base admits **at most one** anomaly of length at least three.

### An exponent bound and exclusions near equal parts

Put $H_t=\max(1,\log t)$, $\theta_t=H_t/\log t$. Write $\Lambda=i\log p-j\log q=\log(u/w)>0$. Then
$$
\Lambda<2\sinh(\Lambda/2)=\frac{v}{\sqrt{uw}}<\frac1{\sqrt{gu}}=B^{-k/2}.
$$
[Laurent, *Linear forms in two logarithms and interpolation determinants II*, Corollary 2, Table 1](https://www.impan.pl/shop/en/publication/transaction/download/product/82485#page=4) with rational degree one, $m=10$ and logarithmic heights $H_p,H_q$ gives
$$
\log\Lambda\ge-25.2 H_pH_q\max(10,\log b'+0.38)^2,\quad
b'=i/H_q+j/H_p.
$$
The primes are multiplicatively independent and their real logarithms are positive. Let $T=k\log B/(2H_pH_q)$. Since $w<u<N$,
$b'<2(\theta_p+\theta_q)T<5T$, as at most one prime equals 2. Hence $T<2520$. Indeed at $2520$ we have $\log(5T)+0.38<10$ and $25.2\max(10,\log(5T)+0.38)^2/T$ decreases thereafter. Thus
$$
k\log B<5040 H_pH_q,\qquad \log u<3360 H_pH_q+1/8. \tag{7}
$$
For the second estimate use $w^3<u^2g^2=N^2$ and $\Lambda<v/w<w^{-3/4}\le1/8$ since $w\ge16$.

Set $\delta=\log(P/Q)$. We have
$$
k\delta=(ak-i)\log p+(j-bk)\log q+\Lambda>\log q.
$$
Combining this with (7) and $\log B=2a\log p-\delta$ yields
$$
\delta>\frac{2a}{5040\theta_p\theta_q+1/\log p}
\ge \frac{2a\log2}{5041}>\frac{a}{3637}.
$$
When both primes are odd the last bound improves to $a/2521$. In particular $1<P/Q\le1+1/3637$ excludes every length $k\ge3$.

### An exclusion depending only on the prime divisors

Suppose distinct primes $t,t'$ admit positive integers $r,s$ with $r\le2$ and
$$
\max(t^r,(t')^s)\le(1+1/5000)\min(t^r,(t')^s).
$$
Then **no** base with precisely those prime divisors has an anomaly at any $k\ge3$, irrespective of its base exponents. Indeed the smaller integer in the display is at least $5000$, so $t\ge\sqrt{5000}$. Denote the corresponding gap exponents by $I,J$, with $I$ on $t$. Both are at least three by Section 1. Since $u<2w$, we get $w>t^3/2$ and $\Lambda<w^{-3/4}<0.001$. By (7),
$$
I/\log t'<3360/\log2+1/(8(\log2)^2)<4850.
$$
The integer $Jr-Is$ cannot vanish since $\gcd(I,J)=1$ and $I>r$. Taking the determinant of the two linear forms gives
$$
\log t'\le I|r\log t-s\log t'|+r\Lambda
<0.97\log t'+0.002,
$$
impossible. Even $r=s=1$ yields infinitely many pairs by the prime number theorem.

## 7. How many primes can accompany a fixed prime?

**Theorem.** For any fixed prime $q$, at most
$$
\pi(3360 H_q+1)+210
$$
distinct primes $p\ne q$ can occur with it in a two-prime base admitting an anomaly at any $k\ge3$. Here $\pi(t)$ counts primes up to $t$. This bounds the number of partners, without identifying them or bounding their sizes.

In this section $q$ may be on either side of the power gap. First count only odd partners $p$. Write $p^D,q^j$ for the two powers. By (7), $3\le D<3360H_q+1$, since $\log p>1$. Choose an odd prime divisor $d$ of $D$, or choose $d=4$ if $D$ is a power of two. With $x=p^{D/d}$ we have
$$
0<|x^d-q^j|<q^{j/4},\qquad j\ge3,\quad \gcd(j,d)=1. \tag{8}
$$
The smaller of the two powers satisfies the stronger bound in Section 1. We will show that for fixed $d\ge3$ at most twenty distinct odd prime bases of $x$ can occur in (8), and at most one if $d\ge34$.

For a given $j$, at most one positive integer $x$ is possible. Indeed with $A=q^j\ge8$ the spacing of consecutive candidate powers is at least $d(A/2)^{(d-1)/d}>2A^{1/4}$. Compare two solutions $x_1,x_2$ with **different underlying primes**, $j_1<j_2$ and $A=q^{j_1}\ge64$. Put
$$
\theta=j_2/j_1,\qquad U=\theta/d,\qquad
j_2=rj_1+dN,\qquad 1\le r<d,\qquad \tau=r/d .
$$
The congruence defining $r$ is solvable by coprimality, and $N=j_1(U-\tau)$ may have either sign. Write $x_i^d=q^{j_i}(1+e_i)$. Then
$$
|e_1|<A^{-3/4}<1/20,\qquad |e_2|<(3/5)A^{-3/4}
$$
since $q^{-3/4}\le2^{-3/4}<3/5$.

**Separation from below.** We claim $\theta>d/2$. Suppose $U\le1/2$. For $0<\lambda\le1$ and $|e|<1/20$ the mean value theorem gives $|(1+e)^\lambda-1|\le(20/19)\lambda |e|$. If $\tau\le3/4$, the two integers
$$
q^{\max(-N,0)}x_2,\qquad q^{\max(N,0)}x_1^r
$$
are both close to $A^{\max(U,\tau)}$. Their difference in absolute value is strictly less than
$$
(20/19)(\tau+3/(5d))A^{\max(U,\tau)-3/4}\le1.
$$
Equality of the two integers contradicts their different underlying primes, each distinct from $q$. If $\tau>3/4$, compare $x_1^{d-r}x_2$ to $q^{N+j_1}=A^{U+1-\tau}$. The relative error of the product is at most
$$
(20/19)\left((1-\tau)(21/20)+3/(5d)\right)A^{-3/4}<A^{-3/4}.
$$
Here $0<U+1-\tau<3/4$, again forcing equality of integers with different prime divisors. This proves the claim.

**Separation from above for large $A$.** If $A\ge(16d^4)^8$, then $\theta<18d$. Otherwise $U\ge18$. Set $h=\lfloor U-\tau\rfloor\ge17$, $z=-e_1$, $\alpha=\tau$. Now
$$
T=q^N x_1^r F(z)=A^U,\qquad
|x_2-T|<A^{-(3d/4-1)U}
$$
by factoring the gap at $j_2$. In Section 3 use pairs $(2h,h)$ and $(2h-1,h)$. At least one of the integers
$$
I=D_d(2h)A^h(Qx_2-q^N x_1^rP)
$$
is nonzero. Indeed the denominator of $z$ divides $A$ and $N\ge h j_1$, so $q^N$ absorbs the extra powers of $A$ on the $P$ side. By (2)–(5),
$$
D_d(2h)\le d^{4h},\quad Q\le16^h,\quad
|QF-P|\le2^{h+1}A^{-9h/4},\quad q^N x_1^r<2A^U .
$$
Since $h\le U<h+2$ and $h\ge17$,
$$
|I|\le(16d^4)^h A^{-h/4}+4(2d^4)^h A^{U-5h/4}
\le(16d^4)^h A^{-h/4}+4(2d^4)^h A^{-h/8}<1.
$$
This proves the upper separation.

Select one exponent $j$ per partner and order them. There are at most three with $j<6$. Those with $j\ge6$ and $q^j<(16d^4)^8$ satisfy $j<32+32\log_2 d$. There are at most seven such exponents by lower separation, since $6(d/2)^7>32+32\log_2 d$ for $d\ge3$. In the remaining range there are at most ten by both separations, since $(d/2)^{10}>18d$ for $d\ge3$. Both numerical comparisons hold at $3$ and their left-to-right ratios increase thereafter. This gives twenty in total.

**Large $d$.** For $d\ge34$ an odd prime power $x_1$ ensures $A>3^d/2>(8d^2)^4$ (check $34$ and use monotonicity). Thus $U>1/2$. Put $S=\max(U,\tau)\le2U$ and $m=\lceil4S\rceil\le10U$. Use $(m,m)$ and $(m,m-1)$, with the same $T,z,\alpha$ as above. At least one integer
$$
I=D_d(m) A^m q^{\max(-N,0)}(Qx_2-q^N x_1^rP)
$$
is nonzero. By $Q\le8^m$, $|QF-P|\le2^{m+1} A^{-3m/2}$, and $q^{\max(-N,0)}A^U=A^S$, we get
$$
|I|\le(8d^2)^m A^{m+S-3dU/4}+4(2d^2)^m A^{S-m/2}.
$$
Here $m+S\le12U$, so the first exponent of $A$ is at most $-m$, and the second is at most $-m/4$. Since $m\ge3$ and $A>(8d^2)^4$, the sum is less than one. This rules out a second partner.

Finally, there are ten odd primes below $34$, and also the choice $4$. The remaining choices are primes at least $37$. Adding one possible partner $2$ gives $11\cdot20+\pi(3360H_q+1)-11+1$ as asserted.

## 8. Two consequences for squarefree semiprimes

Here $B=pq$ with $p>q$ prime and $k=3$. Section 1 reduces this to $j=4,5$. Put $c=j/3$. Then
$$
0<p-q^c=\frac{v}{p^2+pq^c+q^{2c}}<\tfrac13 q^{-(j+9)/6}. \tag{9}
$$

### A direct exclusion near a cube

If $q\ge64$ and some positive integer $t$ satisfies
$$
|q-t^3|\le\tfrac23 q^{1/3},
$$
then there is no anomaly, for any $p$. The case $j=4$ alone is excluded in the wider range $|q-t^3|\le(2/3)q^{5/12}$. These statements require no assertion on the distribution of primes near cubes.

Write $r=j-3$, $\alpha=r/3$, $z=1-t^3/q$. In either case $|z|\le(2/3)q^{-(6+r)/12}<1/16$. In Section 3 take $(m,l)=(2,1)$, so
$$
Q=3-(2+\alpha)z,\quad P=3+(2\alpha-2)z-z^2/9.
$$
The number $I=9q(Qp-qt^rP)$ is an integer. Since $q^c=qt^r F(z)$, (9) and the positive remainder of order four in (3) give $I>0$ for either sign of $z$. By (2), (4) and (9),
$$
I<9(1+|z|)q^{-(j+3)/6}
+\frac{3(1+|z|)}{(1-|z|)^2}q^{2+r/3}|z|^4
\le \frac{9\cdot17}{16\cdot64^{7/6}}
+\frac{3(17/16)}{(15/16)^2}(2/3)^4<1.
$$
This is impossible.

### An unbounded exponent on the smaller prime

The cube exclusion also extends well beyond squarefree bases. Suppose $k=3$, $P=p^a>Q=q^b$, and
$$
q\ge2^{32},\qquad 0<|q-t^3|\le\tfrac35 q^{1/3}
$$
for some integer $t\ge1$. Then an anomaly cannot have $3\mid i$ in (1). In particular **every** $B=pq^b$ with $p>q^b$ and such a $q$ is excluded, with no restriction on $b$.

Indeed write $X=p^{i/3}$, $j=3n+r$ with $n\ge1$ and $r=1,2$, $\alpha=r/3$, $z=1-t^3/q$. Then $T=q^{j/3}=q^n t^r F(z)$ and
$$
0<X-T<\frac13 q^{-5j/12}.
$$
This follows by factoring $X^3-q^j=v<q^{j/4}$. For even $n$ the bound $j\le6b$ implies $b\ge n/2+1$. Using $v^2<q^{j-3b}$ gives the improvement
$$
0<X-T<\tfrac13 q^{-j/6-3b/2}\le\tfrac13 q^{-5n/4-r/6-3/2}. \tag{9a}
$$

Take $(m,l)=(2n,n)$ in Section 3 and put $C_n=\binom{3n}n$. By (5), $D=27^n/3$ clears the coefficient denominators, since $\nu_3((2n)!)<n$. Hence $I=Dq^n(QX-q^nt^r P)$ is an integer. Set $\rho=\max(1,1-z)\le1.01$, $\beta=\min(1,1-z)\ge0.99$. By (2), (4) and $C_n\le8^n$, the two parts of $|I|$ are bounded by
$$
D q^n Q(X-T)\le\frac19(216\rho q^{-1/4})^n q^{-5r/12},
$$
$$
Dq^{2n}t^r|QF-P|
\le R_n:=\frac{27^n(3/5)^{3n+1}\rho}{3 C_n\beta^{n+1}}q^{(r-2)/3}.
$$
The first bound is less than $1/100$. The second is less than $1/2$ by substituting $C_n=3,15,84,495$ for $n=1,2,3,4$ and using $C_{n+1}/C_n\ge6$ thereafter, so its ratio is at most $27(3/5)^3/(6\cdot0.99)<1$. This forces $I=0$.

For odd $n$ this is impossible by (3), since $3n+1$ is even and both parts of the linear form are positive. For even $n$ take also $(m',l')=(2n+1,n+1)$. The determinant with the first pair is a nonzero multiple of $z^{3n+1}$ by the same leading-term and degree argument as in Section 3. Use the integer multiplier $3\cdot27^n q^{n+1}$ for this pair. By (9a) and $\binom{3n+2}{n+1}\le4\cdot8^n$, the first part is at most
$$
4\rho(216\rho q^{-1/4})^n q^{-r/6-1/2}<1/100 .
$$
The second part is at most $R_n\cdot9q|z|^2/\beta<1/100$ since $|z|\le(3/5)q^{-2/3}$. Thus the second integer also vanishes, contrary to the determinant. This proves the extension.

### Counting possible exceptions without a base search

The number of integer pairs $(p,q)$ with $X\le q\le2X$ satisfying (9) is
$$
O(X^{28/45})\quad(j=4),\qquad O(X^{31/45})\quad(j=5).
$$
Neither integer needs to be prime here. Thus the number of squarefree semiprime bases $B\le Z$ admitting a three-digit anomaly is $O(Z^{4/15})$, since $q<Z^{3/(j+3)}$ and summing over dyadic intervals gives exponents $4/15$ and $31/120$, respectively. In particular the set of smaller primes for which the semiprime question can have a positive answer has relative density zero among primes.

Here is a determinant proof. Put $\mu=(j+3)/2$, so $p=q^c(1+O(X^{-\mu}))$. For sufficiently large $X$, at most one $p$ is possible per $q$. Take the first $n$ monomials from the indicated row and write their weights $e_i$ by assigning weight $1$ to $q$ and $c$ to $p$.

| $j$ | monomials | weights |
|---:|:---|:---|
| 4 | $1,q,p,q^2,qp,p^2$ | $0,1,4/3,2,7/3,8/3$ |
| 5 | $1,q,p,q^2,qp,q^3$ | $0,1,5/3,2,8/3,3$ |

Let $L_n=n(n-1)/2$ and $\beta_n=1-(e_1+\cdots+e_n)/L_n$. The parameters are
$$
\begin{array}{c|cccc}
j&\beta_3\text{ (starting bound)}&\beta_4&\beta_5&\beta_6\\ \hline
4&0&5/18&1/3&17/45\\
5&0&2/9&4/15&14/45
\end{array}
$$
where we set $\beta_3=0$ just to start the induction. In both rows $(n-1)(1-\beta_{n-1})<\mu$ for $n=4,5,6$.

Inductively an interval of length $c_n X^{\beta_n}$ in $[X,2X]$ contains $O(1)$ hits for some constant $c_n>0$. This is immediate for $n=3$. Otherwise, from enough hits in such an interval choose $n$ with successive $q$ values separated by at least $c_{n-1} X^{\beta_{n-1}}$ by discarding at most a bounded number after each choice. Let $\Delta$ be the integer determinant with these rows and the first $n$ monomial columns. Divide column $i$ by $X^{e_i}$ and put $t_a=q_a/X$. Entries now equal $t_a^{e_i}+O(X^{-\mu})$.

Replace row $s+1$ by the divided difference at $t_1,\ldots,t_{s+1}$ of the original normalized rows for $0\le s<n$. This triangular change divides the determinant by $\prod_{a<b}(t_b-t_a)$. The error in each entry becomes $O(X^{-\mu+s(1-\beta_{n-1})})=o(1)$ by the divided-difference formula. The smooth part is
$$
\binom{e_i}{s} t_1^{e_i-s}+o(1)
$$
uniformly by the mean value theorem for divided differences, since the interval shrinks in the $t$ coordinate. The limiting determinant is
$$
t_1^{\sum e_i-L_n}\frac{\prod_{i<h}(e_h-e_i)}{\prod_{s=0}^{n-1}s!},
$$
bounded above and away from zero for $1\le t_1\le2$. Therefore for large $X$,
$$
0<|\Delta|\ll X^{\sum e_i}(c_n X^{\beta_n-1})^{L_n}=c_n^{L_n},
$$
with the upper constant independent of $c_n\le1$ once the previous step is fixed. Choosing $c_n$ small contradicts integrality. This completes the induction. Cover $[X,2X]$ by $O(X^{1-\beta_6})$ such intervals to get the two counts.

## 9. The same count across all lengths and base exponents

**Theorem.** The number of bases $B\le Z$ with exactly two prime divisors admitting an anomaly at some $k\ge3$ is $O(Z^{4/15})$. This estimate uses Laurent's bound and the determinant argument. It does not use any form of abc.

Order the underlying primes as $s<t$, irrespective of the order of their full parts in $B$, and denote the two powers by $s^J,t^I$. We have $I,J\ge3$, $\gcd(I,J)=1$ and
$$
0<|s^J-t^I|<\min(s^J,t^I)^{1/4}.
$$
Necessarily $J>I$, since otherwise $t^I-s^J\ge(s+1)^I-s^I>s^{J/4}$. Write $c=J/I$. Factoring the gap gives
$$
t=s^c(1+O(s^{-\mu})),\qquad \mu=3J/4,
$$
with absolute constant one. When $J=4$ we have $I=3$. The exponent three must be $i$ in (1), and $j=4$ forces $k=3,b=1$. Then $a=1$, so (9) improves $\mu$ to $7/2$.

By (7) both exponents $I,J$ are $O(\log Z)$ uniformly, since dividing by the logarithm of the corresponding prime leaves at most a constant times the other prime's $H$ value. For fixed $s,I,J$ there is at most one $t$ by the consecutive-power spacing in Section 7. There are at most $O((\log Z)^2)$ choices for the base exponents. Thus $s\le(2Z)^{1/4}$ contributes $O(Z^{1/4}(\log Z)^4)=O(Z^{4/15})$. This includes $c\ge3$, since $st\le Z$ and $t>s^c/2$.

In the rest of the proof $1<c<3$, $s>(2Z)^{1/4}$, $s<(2Z)^{1/(1+c)}$, and only a bounded number of base exponent pairs are possible. Work on $s\in[X,2X]$ with $X\gg Z^{1/4}$.

* For $4\le J\le8$ use the six monomials $1,s,t,s^2,st,t^2$ in Section 8. Their weights $0,1,c,2,1+c,2c$ are distinct since the reduced denominator of $c$ is $I\ge3$. Take $\beta_3=0$, $\beta_4=1-(3+c)/6$, $\beta_5=1-(4+2c)/10$ and $\beta_6=1-4(1+c)/15$. These are positive after the starting step since $c\le8/3$. The three needed comparisons are $3<\mu$, $2+2c/3<\mu$ and $2+c<\mu$. For $J=4$ use $\mu=7/2$ and $c=4/3$. For $J\ge5$ use $c\le J/3$ and $2+J/3<3J/4$. The count per interval is $O(X^{4(1+c)/15})$, giving $O(Z^{4/15})$ upon summing the geometric series for each of these finitely many $I,J$.
* For $J\ge9$ append $s^3$ as the seventh monomial. Its weight is distinct from the others, again since $I\ge3$. Here $\mu\ge27/4>6$, so apply the determinant proof directly to seven points, using integer spacing instead of the induction. Take $\beta_7=1-(7+4c)/21>0$. The estimate is uniform. Each separation of distinct weights is at least $1/I\gg1/\log X$ by (7) and $X\gg Z^{1/4}$. Thus the absolute main determinant after divided differences is $\gg(\log X)^{-21}$. The divided errors are $O(X^{-3/4})$ and the smooth Taylor errors are $O(X^{\beta_7-1})$, uniformly since all weights lie in $[0,6]$. Both are negligible, and the upper constant remains bounded. This gives $O(X^{(7+4c)/21})$ possibilities per interval. Now
$$
\frac{7+4c}{21(1+c)}\le\frac{11}{42}<\frac4{15}.
$$
Summing dyadic intervals and all $O((\log Z)^2)$ exponent pairs gives $O(Z^{11/42}(\log Z)^2)=O(Z^{4/15})$.

This counts possible bases even when their lengths vary. The argument gives no cutoff after which all exceptions disappear.

## 10. Three possible companion primes for a single free exponent

**Theorem.** Fix a prime $q$. Among all bases $q^h\ell$ with $h\ge1$ and prime $\ell\ne q$, at most three distinct values of $\ell$ can admit a three-digit anomaly. For $q=2$ at most one is possible. For $q=3$ Section 2 rules out every one.

The result counts distinct primes, not values of $h$. By (1), all possibilities occur in these four rows, writing $A=q^J$ for the power of the fixed prime.

| order of parts | variable power | necessary gap |
|:---|:---|:---|
| $\ell>q^h$ | $\ell^3$ | $0<(\ell^3-A)$ and $(\ell^3-A)^4<A$ |
| $\ell<q^h$ | $\ell^4$ | $0<A-\ell^4<\ell^{1/2}$ |
| $\ell<q^h$ | $\ell^5$ | $0<A-\ell^5<\ell$ |
| $\ell<q^h$ | $\ell^6$ | $0<A-\ell^6<\ell^{3/2}$ |

In each row $J\ge3$ is coprime to the exponent on $\ell$. The finite part of the checker below excludes $A\le2^{60}$ for all rows. In the first row $J\ge4$ and only the next cube is relevant. In each other row with exponent $d$ the test is $(A-\ell^d)^2<\ell^{d-3}$. For $J\le d$ fix $\ell$ and take the next $J$th power. For $J>d$ fix $q$ and take the previous $d$th power. Monotonicity proves sufficiency of these checks. The checker even permits composite bases of the powers.

Group the first and fourth rows as cubes by taking $x=\ell$ and $x=\ell^2$, respectively. For the other two take $x=\ell$. There are now three cases
$$
0<|x^d-A|<A^{1-\delta},\qquad
(d,\delta)=(3,3/4),\ (4,7/8),\ (5,4/5). \tag{10}
$$
The grouping preserves coprimality $\gcd(J,d)=1$. We show each case contributes at most one underlying prime $\ell$.

Suppose two different primes occur in one case. As in Section 7 the exponents cannot coincide. Write $J_1<J_2$, $A=q^{J_1}>2^{60}$, $U=J_2/(dJ_1)$, $J_2=rJ_1+dN$, $\tau=r/d$. Then $\gcd(r,d)=1$. The lower separation proof in Section 7 gives the slightly sharper starting bounds
$$
U>3/4\quad(\tau\le3/4),\qquad
U>\tau-1/4\quad(\tau>3/4).
$$
Indeed its first comparison works whenever $\max(U,\tau)\le3/4$, and its second whenever $U+1-\tau\le3/4$. Put $z=1-x_1^d/A$ and $\alpha=\tau$. We have
$$
|z|<A^{-\delta},\quad T=q^N x_1^r F(z)=A^U,\quad
|x_2-T|<A^{-(d\delta-1)U},\quad q^N x_1^r<2A^U. \tag{11}
$$

### Large ratios

First assume $U\ge11$. For $d=3$ use $h_0=\lfloor U-\tau\rfloor\ge10$ and the same two pairs as in Section 7 with $h=h_0$. Now $D_3(2h_0)=27^{h_0}$ and $\binom{3h_0}{h_0}\ge3^{h_0}$ by writing the product of the factors $(2h_0+s)/s$ for $1\le s\le h_0$. The neighboring binomial is at least half as large. Applying (2)–(5) and (11) to the nonzero integer of Section 7 gives
$$
|I|\le432^{h_0}A^{-h_0/4}+8\cdot18^{h_0} A^{U-5h_0/4}
\le432^{h_0} A^{-h_0/4}+8\cdot18^{h_0} A^{-h_0/12}<1,
$$
where $U<h_0+5/3$.

For $d=4,5$ take $m=\lceil2U\rceil\le2.1U$ and the pairs $(m,m)$ and $(m,m-1)$. Here $N>0$ and $D_d(m)\le8^m$. At least one integer $I=D_d(m)A^m(Qx_2-q^N x_1^rP)$ is nonzero. Using $Q\le8^m$ and (4) with minimum order $2m$ gives
$$
|I|\le64^m A^{m-(d\delta-1)U}+4\cdot16^m A^{U+(1-2\delta)m}
\le64^m A^{-m/6}+4\cdot16^m A^{-m/10}<1.
$$

### Bounded ratios, arbitrarily large exponents

For $U\le11$ we use a single Padé pair at a time. Let $1\le m\le24$, $0\le l\le m$, $D=D_d(m)$, $C=\binom{m+l}l$, $S=\max(l+U,m+\tau)$. The following expression is an integer by (5), because the multiplier on $P$ includes at least $A^m$ after accounting for $q^N$.
$$
I=D A^l q^{\max((m-l)J_1-N,0)}(Qx_2-q^N x_1^rP).
$$
It cannot vanish. The prime $\ell_1$ underlying $x_1$ exceeds $120$ since $\ell_1^6\ge x_1^d>A/2$. Modulo $\ell_1$ the $P$ term vanishes and $z\equiv1$, so $Q(z)\equiv\binom{l-\tau}l\ne0$. All factors $da-r$ for $1\le a\le l$ are at most $120$ and the denominator is invertible. The other multiplier factors and $x_2$ are also units modulo $\ell_1$.

Here $|z|<2^{-45}$, so (2)–(4) give $Q\le2C$ and $|QF-P|\le2|z|^{m+l+1}/C$. Since the multiplier outside the parentheses is $DA^{S-U}$, we have
$$
|I|\le 2DC A^{S-d\delta U}+\frac{4D}C A^{S-\delta(m+l+1)}.
$$
Choose $a,b\ge0$ with $2^{60a}>4DC$, $2^{60b}>8D/C$. It suffices that
$$
S+a\le d\delta U,\qquad S+b\le\delta(m+l+1). \tag{12}
$$
The checker covers the required intervals of $U$ by these linear inequalities, supplemented only by the following two intervals for $(d,r)=(3,2)$.

For these two intervals $N>0$. Put $z'=1-A/x_1^3$, $G=(1-z')^{2/3}$. Then $T=q^N x_1^2 G$ and $|z'|<2 A^{-3/4}$. The binomial series of $G$ has coefficients of absolute value at most one.

* For $3/4\le U\le9/10$, take $P=1-2z'/3$. We have $|G-P|\le2|z'|^2$. The integer $I=3x_1(x_2-q^N x_1^2P)$ is $-2q^N A$ modulo $\ell_1$, hence nonzero. But
$$
|I|\le6A^{1/3-5U/4}+48A^{U-7/6}<1.
$$
* For $7/6\le U\le4/3$, take $Q=3-4z'/3$ and $P=3-10z'/3+5(z')^2/9$. Multiplication of the series gives $|QG-P|\le6|z'|^4$ since terms through degree three cancel. The integer $I=9x_1^4(Qx_2-q^N x_1^2P)$ is $-5q^N A^2$ modulo $\ell_1$, hence nonzero. But
$$
|I|\le108A^{4/3-5U/4}+3456A^{U-5/3}<1.
$$

This proves the three-prime bound.

### The sole remaining dyadic alternative

If $q=2$ the cube row of Section 2 rules out both the first and last possibilities in the table. Its only negative exception has $x=5$, which is not a square. The fourth-power row would give $0<2^J-(\ell^2)^2<2^{J/8}$. The square estimate of Bauer and Bennett cited in Section 2 excludes this, since the only positive exception in this direction would require $\ell^2=181$.

Thus $q=2$ leaves **at most one** possible odd prime $\ell$ and one possible $J$ over all $h$. Indeed $0<v=2^J-\ell^5<\ell$ determines at most one $J$ for each $\ell$. If such a pair exists, its full set of admissible $h$ is exactly
$$
3h\ge J,\qquad 2^{3h-J}v^2<\ell^2.
$$
In fact $2^h>\ell$ is then automatic and the other digit inequality is $\ell\le2^{4h-J}v^2$, also automatic. The reconstruction in Section 1 gives the original equation. This equivalence leaves the existence of the close fifth power undecided.

### Exact checks for this section

The first loop below yields counts $37651,37478,10086,1509$, with no exceptions. The second covers all eight reduced pairs $(d,r)$. Its interval endpoints are rational. Integer bit lengths supply the strictly sufficient choices of $a,b$ in (12). For each pair the checker takes the union starting at the specified lower bound and verifies that it reaches $11$.

```python
from math import gcd
if not __debug__:
    raise RuntimeError("Run without -O")

def root(n,d):
    hi=1<<((n.bit_length()+d-1)//d)
    lo=1
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid**d<=n:lo=mid
        else:hi=mid
    return lo
for d in (3,4,5,6):
    found=[]
    count=0
    for j in range(3,61):
        if gcd(j,d)>1:continue
        if d==3:
            for q in range(2,root(2**60,j)+1):
                A=q**j
                x=root(A,3)+1
                count+=1
                if (x**3-A)**4<A:
                    found.append((d,j,q,x,A-x**d))
        elif j<=d:
            for x in range(2,root(2**60,d)+1):
                q=root(x**d,j)+1
                A=q**j
                count+=1
                if A<=2**60 and (A-x**d)**2 < x**(d-3):
                    found.append((d,j,q,x,A-x**d))
        else:
            for q in range(2,root(2**60,j)+1):
                A=q**j
                x=root(A-1,d)
                count+=1
                if (A-x**d)**2 < x**(d-3):
                    found.append((d,j,q,x,A-x**d))
    print(d,count,found)
    assert not found

from fractions import Fraction as F
from math import comb,gcd

def cover(d,r):
    tau = F(r,d)
    delta = {3:F(3,4),4:F(7,8),5:F(4,5)}[d]
    start = F(3,4) if tau<=F(3,4) else tau-F(1,4)
    intervals=[]
    if (d,r)==(3,2):
        intervals.extend([(start,F(9,10)),(F(7,6),F(4,3))])
    for m in range(1,25):
        D = {3:3**(m+m//2),4:8**m,5:5**(m+m//4)}[d]
        for l in range(m+1):
            C=comb(m+l,l)
            a=F((4*D*C).bit_length(),60)
            b=F((8*D//C).bit_length(),60)
            left=max((l+a)/(d*delta-1), (m+tau+a)/(d*delta))
            right=delta*(m+l+1)-l-b
            if left<right and m+tau<right+l:
                intervals.append((left,right))
    end=start
    for left,right in sorted(intervals):
        if left<=end:
            end=max(end,right)
    print(d,r,start,end)
    assert end>=11

for d in (3,4,5):
    for r in range(1,d):
        if gcd(d,r)==1:cover(d,r)
```

## 11. Consecutive prime divisors at every length

**Theorem.** If $p$ is prime and $q$ is the prime immediately below or immediately above $p^r$ for any integer $r\ge1$, then $p^a q^b$ has no anomaly at any length $k\ge3$ for any $a,b\ge1$ with $p\ne q$. The case $r=1$ covers **every pair of consecutive prime divisors**.

For the unbounded part, put $T=p^r\ge2^{21}$. By [Dusart, Proposition 6.8](https://arxiv.org/pdf/1002.0442#page=8), for $x>396738$ there is a prime in $(x,x(1+1/(25\log^2 x))]$. At both $x=T$ and $x=T/(1+1/5000)$ we have $25\log^2 x>5000$. Thus the next prime is less than $T(1+1/5000)$ and the previous prime exceeds $T/(1+1/5000)$. Section 6 applies with the exponent one on $q$ and exponent $r$ on $p$.

For $T<2^{21}$ a sieve through $2^{22}-1$ suffices, as the checker verifies a prime beyond the cutoff. It checks both neighbors of each prime power, uses Section 6 whenever the ratio is close enough, and reduces the remaining cases to $5823$ distinct unordered prime pairs. The following certificate treats **all exponents and all lengths** for these pairs.

Relabel a pair as $p<q<2^{22}$, with gap exponents $I$ on $q$ and $J$ on $p$. By (7), $I,J\le M=100000$, since $H_t/\log t\le1/\log2$ and $H_t<22\log2$ here. The checker produces a coprime pair $a,b$ satisfying
$$
M<b\le 2^{40},\qquad |b\log q-a\log p|<\frac{\log p}{2M}. \tag{13}
$$
The Euclidean algorithm merely finds the integers. The final strict inequality is checked independently of any approximation theorem. Since $I<b$, the integer $Ia-Jb$ is nonzero. Thus
$$
\log p\le I|b\log q-a\log p|+b|I\log q-J\log p|
<\tfrac12\log p+b\Lambda .
$$
This gives $\Lambda>2^{-42}$. Section 6 gives $\Lambda<w^{-3/4}$, hence $w<2^{56}$ and $u<2^{57}$. The final integer loop checks just those powers below $2^{57}$ with both exponents at least three and the exponent on the smaller power at least four, as required by Section 1. It excludes $v^4<w$ in every case.

For the rigorous logarithms set $S=2^{96}$. With $t=a/b\in[0,1/3]$ the function *unit* evaluates the first forty terms of $2S\sum_{j\ge0} t^{2j+1}/(2j+1)$ by Horner's rule, rounding down. Each inner step introduces less than two units of error and contracts the earlier error by at most $1/9$. The final multiplication by $t$ and rounding leave error less than $1+(1/3)2/(1-1/9)$. The omitted tail is at most $2S(1/3)^{81}/(1-1/9)<1$. Thus *unit* underestimates $S\log((1+t)/(1-t))$ by less than three. Writing $n=2^d(n/2^d)$ with $1\le n/2^d<2$ gives $0\le S\log n-\mathrm{scaled}(n)<100$ for the entire range. This proves the error allowance in (13).

```python
from bisect import bisect_left, bisect_right
from functools import lru_cache
from math import gcd, isqrt
if not __debug__:
    raise RuntimeError("Run without -O")
L=2**21
cap=2*L
S=2**96
M=100000
def unit(a,b):
    assert 0<=3*a<=b
    v=0
    for i in range(79,0,-2):
        v=2*S//i+v*a*a//(b*b)
    return v*a//b
log2S=unit(1,3)
@lru_cache(None)
def scaled(n):
    r=n.bit_length()-1
    return r*log2S+unit(n-2**r,n+2**r)
def prove(p,q):
    B,A=scaled(p),scaled(q)
    m,n=A,B
    h,a=0,1
    k,b=1,0
    while b<3*M:
        c,m,n=m//n,n,m%n
        h,a=a,h+c*a
        k,b=b,k+c*b
    assert M<b<=2**40 and gcd(a,b)==1
    assert 2*M*(abs(b*A-a*B)+100*(a+b))<B
    x=p**3
    while x<2**57:
        y=q**3
        while y<2**57:
            if (x<y and x>p**3) or (y<x and y>q**3):
                assert (x-y)**4>=min(x,y), (p,q,x,y)
            y*=q
        x*=p
    return b
flags=bytearray([1])*cap
for i in range(2,isqrt(cap-1)+1):
    if flags[i]:
        flags[i*i:cap:i]=bytes(len(range(i*i,cap,i)))
primes=[p for p in range(2,cap) if flags[p]]
assert primes[-1]>L
small=set()
analytic=0
centers=0
for p in primes:
    if p>=L: break
    t=p
    while t<L:
        centers+=1
        i=bisect_left(primes,t)
        j=bisect_right(primes,t)
        for q in primes[max(0,i-1):i]+[primes[j]]:
            if p==q: continue
            if 5000*abs(t-q)<=min(t,q):
                analytic+=1
            else:
                small.add(tuple(sorted((p,q))))
        t*=p
print("centers",centers,"direct analytic cases",analytic,"remaining distinct pairs",len(small))
print("largest denominator",max(prove(p,q) for p,q in sorted(small)))
```

The output is $155920$ centers, $300352$ ordered neighbor checks settled by the ratio test, and $5823$ distinct remaining pairs. The largest denominator $b$ used in (13) is $18837628828$. All the final integer comparisons pass.

## 12. Scope and context

[Seraj's preprint](https://arxiv.org/abs/2512.06056) has one version listed as of 13 December 2026. [Theorem 4.5 and the ensuing discussion](https://arxiv.org/html/2512.06056v1#S4) give conditional finiteness at each fixed $k\ge3$ and state a separate conjecture at $k=2$. I found no direct later resolution of the two-prime existence question in the sources consulted.

For earlier power-gap methods see [Bauer and Bennett on the cubic Ramanujan–Nagell equation](https://personal.math.ubc.ca/~bennett/BaBe-RamNagCubic.pdf#page=4), which already gives a stronger dyadic cube estimate, and [their generalized square case](https://personal.math.ubc.ca/~bennett/BaB.pdf#page=7), which also suffices for the ternary square row. [Beukers and Stewart](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/1-s2.0-s0022314x09002534-main.pdf#page=1) discuss the wider problem of neighboring powers. No claim of priority is made.

The [11 December 2026 abc manuscript](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/README.md) reports classical and effective forms. [Sutherland's verification report](https://math.mit.edu/~drew/abc/) records passing checks for those two formal challenges and distinguishes checking the statements from checking their interpretation. If one invokes the stated abc bound, the uniform quality inequality $\operatorname{rad}(uvw)<u^{3/4}$ in [the Lab's note](DigitalAnomalyAbc.md) gives finiteness across all bases and lengths. The resulting general height bound is far too large to decide the existence question by this computation. None of the proofs above relies on this recent work.

No anomaly witness was found. The sole power-gap exception in Section 5 fails the required orientation. The main exclusions are unbounded in the base parameters, while (1) still leaves the general variable-prime gaps, including $0<p^3-q^4<\sqrt q$ and $0<p^3-q^5<q$ for larger prime $p$ and smaller prime $q$.
