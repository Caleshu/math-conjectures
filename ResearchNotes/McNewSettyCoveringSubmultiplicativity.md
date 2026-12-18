# Submultiplicativity of McNew–Setty's covering function

This proves [Conjecture 4.4 of Nathan McNew and Jai Setty, *On the densities of covering numbers and abundant numbers*](https://arxiv.org/html/2507.23041#S4) for all coprime positive integers. The proof is by the Chinese remainder theorem and uniform estimates for the parts of mixed residue classes that survive the prime-modulus classes.

**Theorem.** Let $r(k)$ be the greatest number of residues modulo $k$ that can be covered by choosing one residue class for every divisor $d>1$ of $k$, and put $c(k)=1+r(k)/k$. If $\gcd(m,n)=1$, then $c(mn)\le c(m)c(n)$. The inequality is strict when $m,n>1$.

## CRT reduction

Write $a_k=r(k)/k$, and define
$
w_k=\sum_{\substack{d\mid k\\d>1}}\frac1d
       \prod_{\substack{p\mid k\\p\nmid d}}(1-1/p),
\qquad t_k=\sum_{\substack{d\mid k\\d>1}}\frac1d,
$
with products over primes. For any placement of the classes for $k$, the part of any class modulo $d$ left uncovered by the placement has density at most $d^{-1}\prod_{p\mid k,\ p\nmid d}(1-1/p)$. In fact, it must avoid the selected class for every prime $p\mid k$ not dividing $d$, and these prime conditions are mutually independent and independent of the class modulo $d$ by CRT.

Put $A=a_m$, $B=a_n$ and consider an arbitrary placement modulo $mn$. In the CRT product, the classes whose moduli divide either $m$ or $n$ alone are complete rows or columns. If they have densities $x\le A$, $y\le B$ separately, together they cover $x+y-xy\le A+B-AB$, by monotonicity on the unit square. Each mixed class modulo $de$, $d\mid m,\ e\mid n,\ d,e>1$, is a rectangle. The surviving part in each coordinate satisfies the preceding prime bound. The union bound over the mixed rectangles gives
$
a_{mn}\le A+B-AB+w_m w_n. \tag{1}
$
The mixed classes may choose different residues in the same coordinate; the argument uses a uniform bound for each rectangle.

## Two uniform bounds

For $u=a_k$, we claim
$
w_k\le \frac{u(2-u)}{2(1-u)}\quad(u<1),\qquad
w_k\le\frac{5u-1}{2}\quad(u\ge21/50). \tag{2}
$
Put $t=t_k$. Independently choosing each residue class uniformly leaves an expected proportion $\prod_{d\mid k,\ d>1}(1-1/d)\le e^{-t}$ uncovered. Hence $u\ge1-e^{-t}$. For $u<1$ we have $w_k\le t\le-\log(1-u)$; integrating the chord bound for the convex function $1/(1-x)$ on $[0,u]$ proves the first bound.

For the second bound, let $x_p=\sum_{j=1}^{v_p(k)}p^{-j}$ for $p\mid k$. Define
$
K=\prod_{p\mid k}(1+x_p-1/p),\qquad D=\prod_{p\mid k}(1-1/p).
$
Expansion gives $w_k=K-D$, and $1+t=\prod_{p\mid k}(1+x_p)$. In particular,
$
D(1+t)=\prod_{p\mid k}(1-p^{-v_p(k)-1})\ge\frac{1}{\zeta(2)}>\frac35.
$
For the other product, $1+x_p-1/p\le 1+1/[p(p-1)] = (1+p^{-3})/(1-p^{-2})$, so
$
K\le\frac{\zeta(2)\zeta(3)}{\zeta(6)}<1.95.
$
Here and below decimals are exact rationals. The last strict bound follows from $\zeta(2)<1.646,\ \zeta(3)<1.203,\ \zeta(6)>1+2^{-6}$, using sums through $25$ and $10$ with an integral tail for the first two inequalities.

There is also $K\le 1.2+0.3t$. Indeed, the ratio $(1+x-1/p)/(1+x)^{2/5}$ is increasing for $x\ge0$ by differentiation, so it attains its maximum on the range at $x=1/(p-1)$. For $p=3$ this maximum is at most $1$ by $(7/6)^5<(3/2)^2$. For $p\ge5$, use
$
5\log(1+1/[p(p-1)])\le5/[p(p-1)]\le2/p\le2\log(p/(p-1)).
$
The last inequality follows by integrating $1/(1-x)\ge1$ from $0$ to $1/p$. At $p=2$ the maximum is $(3/2)/2^{2/5}>1$. These inequalities give $K\le (3/2)((1+t)/2)^{2/5}$, even if $2\nmid k$. The tangent at $t=1$ gives the stated linear bound.

Combining,
$
w_k\le\min\{t,\ 1.2+0.3t-0.6/(1+t),\ 1.95-0.6/(1+t)\}. \tag{3}
$
Assume $u\ge0.42$. If $t\le0.55$, then $w_k\le0.55\le(5u-1)/2$. Otherwise it suffices to show $w_k\le F(t)=2-(5/2)e^{-t}$, since $u\ge1-e^{-t}$. The endpoint estimates $F(0.55)\ge0.55,\ F(1.35)\ge1.35,\ F(2.5)\ge43/24,\ F(4)\ge1.95$ follow by bounding $e^t$ below by its sum through degree $7$. Specifically these sums exceed $50/29,\ 50/13,\ 12,\ 50$, respectively.

* On $[0.55,1.35]$, concavity of $F(t)-t$ proves $F(t)\ge t$.
* On $[1.35,4]$, $G(t)=F(t)+0.6/(1+t)$ is concave: $G''(t)=-(5/2)e^{-t}+1.2/(1+t)^3<0$. Indeed, $e^t\le(1+t)^3$ for $0\le t\le4$ by concavity of $3\log(1+t)-t$ and the endpoint inequality $e^4<5^3$ (already $e<3$). The displayed bounds give $G(1.35)\ge1.605$, $G(2.5)\ge1.95$, and $G(4)\ge1.95$. Compare chords to get $G(t)\ge1.2+0.3t$ on $[1.35,2.5]$ and $G(t)\ge1.95$ on $[2.5,4]$.
* On $[4,\infty)$, $F$ is increasing and $F(4)\ge1.95$.

In each range (3) now gives $w_k\le F(t)$. This completes (2).

## Conclusion

If a factor is $1$, equality is immediate. Otherwise $A,B>0$; assume $A\ge B$. If $A+B+AB>1$, then $a_{mn}\le1<A+B+AB$. In the remaining case $A+B+AB\le1$, both $A,B<1$ and $B\le(1-A)/(1+A)$. Let $g(u)=(2-u)/(2(1-u))$, increasing on $[0,1)$. If $A\le0.42$, (2) gives $w_m w_n\le AB(79/58)^2<2AB$. If $A>0.42$, it gives
$
w_m w_n\le \frac{5A-1}{2}\,B\,g\!\left(\frac{1-A}{1+A}\right)
=\frac{B(5A-1)(1+3A)}{8A}
=2AB-\frac{B(1-A)^2}{8A}<2AB.
$
Applying (1) proves $a_{mn}<A+B+AB$, hence $c(mn)<c(m)c(n)$ for nontrivial coprime factors. Equivalently, $r(mn)\le nr(m)+mr(n)+r(m)r(n)$, strictly for $m,n>1$.

## Increasing the exponent of a prime already present

The coprimality hypothesis in Conjecture 4.4 excludes a basic case: multiplying \(m\) by a power of a prime that already divides \(m\). There is a stronger, additive bound for this case. Write \(m=p^a q\) with \(a\ge1\), \(\gcd(p,q)=1\), and let \(b\ge1\). Then
\[
0\le c(mp^b)-c(m)
 \le \frac{K(q)}{p^a}\frac{1-p^{-b}}{p-1}
 < c(p^b)-1,\qquad
K(q)=\prod_{\ell\mid q,\ \ell\text{ prime}}
 \left(1+\sum_{j=2}^{v_\ell(q)}\ell^{-j}\right).
\]
In particular \(c(mp^b)<c(m)c(p^b)\) in this noncoprime setting. This does not assert unrestricted submultiplicativity for two arbitrary noncoprime integers.

To see this, consider any placement for \(mp^b\). Its classes with moduli dividing \(m\) cover density at most \(r(m)/m\). We can include one class for every such modulus, since adding classes cannot lower coverage. Each new modulus has the form \(p^{a+h}d\) for \(1\le h\le b\) and \(d\mid q\). Any part of its chosen class not already covered must at least avoid the chosen prime-modulus classes for all primes \(\ell\mid q\) with \(\ell\nmid d\). These conditions are independent of the new class and of each other, by CRT. The union bound therefore gives an extra density at most
\[
\sum_{h=1}^{b}p^{-a-h}\sum_{d\mid q}\frac{1}{d}
     \prod_{\ell\mid q,\ \ell\nmid d}(1-1/\ell)
 =p^{-a}\frac{1-p^{-b}}{p-1}K(q).
\]
The last identity follows by factoring the divisor sum, including the constant term \(1-1/\ell\) and the exponent-one term \(1/\ell\). The estimate \(K(q)<1.95\) was proved above, so \(K(q)/p^a<1\). For the power \(p^b\) alone, \(c(p^b)-1=\sum_{h=1}^{b}p^{-h}\) by counting the disjoint classes with first nonzero digit equal to one. Finally \(c(mp^b)\ge c(m)\) by using a maximal placement for \(m\) unchanged at the larger period.

## Exact value after adjoining a sufficiently large prime power

The same grid yields an exact formula in a different direction: fix any positive integer \(m\) and adjoin a prime power \(p^a\), with \(p\nmid m\), \(a\ge1\), and \(p>\tau(m)\). For a choice of one residue class modulo each divisor \(d>1\) of \(m\), let \(U\subseteq\mathbb Z/m\mathbb Z\) be its covered set. For every \(d\mid m\), including \(1\), put
\[
s_d(U)=\max_{b\bmod d}|\{x\notin U:x\equiv b\pmod d\}|,
\qquad S(U)=\sum_{d\mid m}s_d(U).
\]
Then
\[
r(mp^a)=\max_U\left[p^a|U|+\frac{p^a-1}{p-1}S(U)\right].
\]
The maximum ranges over placements for \(m\) alone; it does not require enumerating placements for the larger modulus.

To prove the formula, fix \(U\) and apply CRT to \(m\) and \(p^a\). The moduli dividing \(m\) cover \(p^a|U|\) residues. Every other modulus has the form \(dp^j\), \(d\mid m\), \(1\le j\le a\); its extra contribution is at most \(s_d(U)p^{a-j}\). To attain all these bounds simultaneously, associate the \(\tau(m)\) divisors \(d\) with distinct nonzero digits \(b_d\in\{1,\ldots,p-1\}\). For the modulus \(dp^j\), use the residue modulo \(d\) attaining \(s_d(U)\) in the first CRT coordinate and the class \(b_dp^{j-1}\bmod p^j\) in the second. The latter classes have disjoint supports in \(\mathbb Z/p^a\mathbb Z\): they specify the position and value of the first nonzero base-\(p\) digit, reading from the units digit. Thus the extra contributions do not overlap.

If \(p\ge1+\sigma(m)\) (still with \(p\nmid m\)), define \(S_*(m)=\max_{|U|=r(m)}S(U)\) over such placements. Since \(S(U)\le\sum_{d\mid m}m/d=\sigma(m)\), the entire second term is strictly less than \(p^a\); a loss of even one covered residue in \(U\) cannot pay. Hence
\[
r(mp^a)=p^a r(m)+\frac{p^a-1}{p-1}S_*(m)
\quad\text{and}\quad
\lim_{a\to\infty}\frac{r(mp^a)}{mp^a}
=\frac{r(m)}m+\frac{S_*(m)}{m(p-1)}.
\]

For example, \(r(10)=7\). In a maximizing placement, the classes modulo \(2,5\) cover six residues and the class modulo \(10\) adds one. The three uncovered residues have the same parity and are distinct modulo \(5\). Thus \(S_*(10)=3+3+1+1=8\). Every placement covers at least six residues and contains a whole parity class. For \(|U|=6\) the score is \(S(U)=4+4+1+1=10\). The gain of two units in \(S\) cannot offset a loss of \(p^a\). Consequently \(r(10p^a)=7p^a+8(p^a-1)/(p-1)\) for all primes \(p\ge7\); for instance, \(r(70)=57\).

This uses disjoint prime-power classes to address arbitrary \(m\). For almost-covering \(m\), the one-row reduction is already in McNew–Setty, Lemma 4.9 and equation (12); the first-nonzero-digit arrangement at the almost-covering threshold is used in their proof of Theorem 4.6. This extension does not constitute a second conjecture resolution.

## Closed forms for several prime factors

Write \(N=\prod_{i=1}^k p_i^{a_i}\) with distinct primes \(p_i\) and \(a_i\ge1\). Put
\[
A_i=\sum_{j=1}^{a_i}p_i^{-j},\qquad
B_t=\sum_{j=1}^t(-1)^{j+1}{t\brace j},
\]
where \({t\brace j}\) counts partitions of a \(t\)-element set into \(j\) nonempty blocks. Suppose each \(p_i>k\), or \(p_i=k\) with \(a_i=1\). [Chengyi Fang, Theorem 2 (Nov. 29, 2026)](https://hexagonmath.org/2611.01337v1) already proves the exact value below, in a more general theorem for divisor-closed families. This section records an independent rediscovery and gives his work priority. The signed expression is the one in [McNew–Setty, equation (10)](https://arxiv.org/html/2507.23041#S4.SS2); its optimality here follows from Fang's exclusive construction and the Shearer ratio comparison, not from the unrestricted Lemma 4.10, which [Asim Gokalp showed is false as stated](https://aixiv.online/abs/2611.03226).
\[
\frac{r(N)}{N}=\sum_{\varnothing\ne I\subseteq\{1,\dots,k\}}B_{|I|}\prod_{i\in I}A_i.
\]
In particular, for two distinct odd prime powers the fraction is \(A_1+A_2\), with no restriction on the exponents or relative sizes of the primes. For three distinct odd primes, allowing \(3\) to the first power only, the fraction is \(A_1+A_2+A_3-A_1A_2A_3\).

In Fang's construction, call the set of prime indices dividing a modulus its *support*. Fix a cyclic order of the \(k\) indices. For each support \(I\) and \(i\in I\), let \(s_I(i)\) be the next member of \(I\) in that order, using \(s_I(i)=i\) for a singleton. Choose \(k\) distinct nonzero base-\(p_i\) digits in coordinate \(i\), indexed by the possible successors. For a divisor with support \(I\) and \(p_i\)-exponent \(j_i>0\), choose the residue class specifying \(j_i-1\) leading zero digits from the units end followed by the tag for \(s_I(i)\). If \(p_i=k\) and \(a_i=1\), use all \(k\) residue classes modulo \(p_i\), including zero, as tags instead.

Distinct intersecting supports must have different successors at some shared index. Otherwise, starting at any common index and repeatedly taking its successor would tour both supports in exactly the same cycle, forcing equality. The corresponding residue classes are therefore disjoint. Distinct moduli with the same support also give disjoint classes because their exponents differ at some prime, forcing different positions of the first nonzero digit there. If a family of moduli is pairwise coprime, its intersection has density equal to the product of the reciprocals of the moduli, by CRT. Thus ordinary inclusion–exclusion on the constructed classes has exactly the pairwise-coprime terms in the formula. Grouping by the union of their supports gives the displayed formula: a partition into \(j\) blocks corresponds to \(j\) mutually coprime moduli, and summing the choices of each prime exponent contributes \(A_i\). In particular, \(r(45)=29\), \(r(385)=166\), and \(r(5005)=2519\) (for \(5005=5\cdot7\cdot11\cdot13\)).

**Why the exclusive construction is optimal.** This is the Shearer ratio argument in [Fang, §4](https://hexagonmath.org/pdf/2611.01337v1); see also [Schroeder's companion](https://michaelschroeder.ai/research/Erdos278/companion). For a set \(T\) of moduli, write \(Z(T)\) for the uncovered density in the exclusive construction and \(H(T)\) for the uncovered density for any other assignment. Inclusion–exclusion gives \(Z(T)\) as the signed sum over pairwise coprime subsets of \(T\). Each \(Z(T)\) is positive. Indeed, in coordinates with \(p_i>k\), choose residue zero, which meets none of their tags. There is at most one remaining coordinate, with \(p_i=k\) and \(a_i=1\); choose a residue there different from its singleton tag. This point avoids every constructed class.

For \(d\in T\), put \(T'=T\setminus\{d\}\) and let \(U\subseteq T'\) be the moduli coprime to \(d\). The signed sum gives \(Z(T)=Z(T')-Z(U)/d\). For an arbitrary assignment, adding the class modulo \(d\) removes from the uncovered part of \(T'\) at most \(H(U)/d\): the class is independent of the joint avoidance of classes in \(U\), by CRT. Thus \(H(T)\ge H(T')-H(U)/d\). Induct on \(|T|\) to prove \(H(T)/H(T')\ge Z(T)/Z(T')>0\). The smaller-set comparisons multiply along a chain from \(U\) to \(T'\) to give \(H(T')/H(U)\ge Z(T')/Z(U)\) (with both empty-set densities one). Substituting gives
\[
\frac{H(T)}{H(T')}\ge 1-\frac{H(U)}{dH(T')}
  \ge 1-\frac{Z(U)}{dZ(T')}=\frac{Z(T)}{Z(T')}.
\]
Multiplying along a full chain proves \(H(T)\ge Z(T)\), as required. Fang's Theorem 1 also resolves the repeated-prime-three case \(3^a q^b r^c\) for distinct other primes \(q,r\ge5\).

For the remaining two-prime case, let \(p\) be odd, \(a,b\ge1\), and \(G=1+p+\cdots+p^{a-1}\). Then
\[
r(2^b p^a)=2^bp^a-\max\{0,\ p^a-(b+1)G\}.
\]
The \(b\) pure power-of-two classes cover at most \(2^b-1\) rows. The \(b+1\) divisors of the form \(2^j p^h\) at level \(h\) contribute at most \((b+1)p^{a-h}\) points in any one uncovered row. Replacing the pure power-of-two classes by an almost-covering that leaves this particular row preserves everything already covered; [McNew–Setty's Lemma 4.9](https://arxiv.org/html/2507.23041#S4.SS1) gives the same reduction. If \(b+1\le p-1\), assign a different nonzero digit in base \(p\) to each \(j\), use the corresponding first-nonzero-digit classes at all levels, and align them to the remaining row. This attains the sum of individual capacities. If \(b+1\ge p\), the \(p\) classes \(2^j p\) for \(j=0,\ldots,p-1\) fill all \(p\) residues in the remaining row at the first level, the classical [Sun covering construction](https://arxiv.org/abs/math/0601017). The threshold case \(b+1=p-1\) is the almost-covering family already in McNew–Setty's Theorem 4.6. This records the closed form and its relation to the prior constructions, not a new claim about their priority.

*Provenance: the CRT-weight proof was found in a GPT‑6.3 Astra research run. The argument and all numerical inequalities were independently checked, including the boundary $A+B+AB=1$. The two prime-power extensions were derived in no-credit follow-ups. The general complementary-Bell attainment and its cyclic tags were independently rediscovered in a follow-up and are prior results of Fang, as credited above. The correction to the upper-bound source does not affect the Conjecture 4.4 proof in the first part of this note. These are written proofs, not Lean formalizations.*
