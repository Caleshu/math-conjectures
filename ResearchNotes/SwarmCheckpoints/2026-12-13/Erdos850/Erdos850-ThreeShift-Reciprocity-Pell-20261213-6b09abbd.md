# Erdős #850 · Three matching shifts

**Research draft, 13 December 2026. The full question remains unresolved here.**

For a positive integer $t$ let $\operatorname{rad}(t)=\prod_{p\mid t}p$. The [question](https://www.erdosproblems.com/latex/850) is whether positive integers $x<y$ can satisfy

$$
\operatorname{rad}(x+i)=\operatorname{rad}(y+i)\qquad (i=0,1,2).
\tag{1}
$$

The proofs below restrict hypothetical solutions at arbitrary heights. In particular, at least six primes must occur in the union of the three supports. The greatest common divisors of the exponent changes in distinct coordinates must be pairwise coprime. In at least one coordinate the two exponent vectors are linearly independent modulo 2. In the coordinatewise-divisible case, the integer $1+2M/g$ defined below needs at least three distinct prime factors. Whenever two of the ratios $(y+i)/(x+i)$ are integers, their difference must have at least two distinct odd prime factors. The proof of this last restriction includes a finite calculation on exponents and polynomial roots. These are necessary conditions. They do not show the remaining cases are empty. No priority claim is made.

## 1. Exact formulation and elementary preliminaries

Write $d=y-x$, $r_i=\operatorname{rad}(x+i)$, $S_i=\{p:p\mid r_i\}$ and $R=\operatorname{lcm}(r_0,r_1,r_2)$. In a solution every $p\in S_i$ divides $d$, so $R\mid d$. Adjacent supports are disjoint. The only possible overlap is $2\in S_0\cap S_2$ when $x$ is even. The Chinese remainder theorem gives the unique common class $z\equiv-i\bmod r_i$ modulo $R$. A pair in that class must also have *no extra primes*.

An equivalent construction uses $g_i=\gcd(x+i,y+i)$ and the reduced ratios $A_i/B_i=(y+i)/(x+i)$. For each $i$ choose coprime $A_i>B_i\ge1$, and put $t_i=A_i-B_i$. The exact remaining requirements are

$$
 t_i\mid d,\qquad g_i=d/t_i,\qquad
 \operatorname{rad}(A_iB_i)\mid g_i,\qquad
 g_{i+1}B_{i+1}-g_iB_i=1\quad (i=0,1\text{ in the last condition}).
\tag{2}
$$

Indeed these yield $x+i=g_i B_i$ and $y+i=g_i A_i$. The support condition in (2) makes their radicals equal. Conversely each prime of $A_iB_i$ divides $g_i$ by (1). In particular the full integer condition retains the ordering and the common difference.

We will use the following elementary facts about powers of a common integer $c\ge2$, with $1\le r<s$.

* If $c^r-1$ and $c^s-1$ have the same prime support, then $s=2r$ and $c^r+1$ is a power of two.
* If $c^r+1$ and $c^s+1$ have the same prime support, then $(c^r,c^s)=(2,8)$.

**Proof.** Put $t=\gcd(r,s)$, $z=c^t$, $k=s/t$. In the minus case all primes of $z^k-1$ divide $z-1$ by the gcd identity. For an odd prime $\ell\mid k$, all primes of $(z^\ell-1)/(z-1)$ would divide $z-1$. Reducing the sum modulo each of those primes shows the only possible prime is $\ell$, and the binomial expansion at $1$ gives valuation one there. The sum exceeds $\ell$. Hence $k$ is a power of two. Then $z+1$ must be a power of two, and $4\mid k$ is impossible since $z$ is odd and $z^2+1\equiv2\bmod8$ exceeds 2. Thus $k=2$ and $r=t$.

In the plus case $c^s+1$ has an odd prime divisor. This is immediate for even $c$. For odd $c$ and even $s$ reduce modulo 8, and for odd $c$ and odd $s>1$ use the odd factor $(c^s+1)/(c+1)>1$. For an odd prime common to the two entries, the order of $c$ modulo that prime divides $2t$ but divides neither $r$ nor $s$. Hence $r/t,s/t$ are odd. Bézout's identity now gives $c^t\equiv-1$ at every common prime. Choose an odd prime $\ell\mid k$ and set $w=z^{k/\ell}$. All primes of the odd integer $(w^\ell+1)/(w+1)$ divide $w+1$. The same argument at $-1$ makes this integer $\ell$. For $\ell=3$ this forces $w=2$, and for $\ell\ge5$ the quotient exceeds $2^{\ell-2}>\ell$. Hence $z=2$, $k=3$, $r/t=1$. $\square$

In (1) no coordinate can be a pair of powers of a common base. For $i=0,1$ use the plus case with the next coordinate. The pair $(2,8)$ fails at shift two, and $x+1=2$ would force $x=1$, which forces $y=1$. For $i=2$ use the minus case. With $z=x+2$ this gives $y+2=z^2$ and $z+1$ a power of two. Then $x=z-2$ is odd and every prime of $x$ would divide $z^2-2\equiv2\bmod x$, impossible. Consequently each $r_i$ has at least two prime factors and each $g_i$ is at least 6. This also recovers the common-base exclusion in [Chowdhury, §2](https://github.com/saajidchowdhury/erdos-850/blob/6a8d9b11e92fa9b4fd4666a0f19117096a27a1bf/paper.tex) without needing a primitive-divisor theorem.

### A constraint on the growth of exponents

For each shift let $h_i$ be the least positive integer with $y+i\mid (x+i)^{h_i}$. It exists by (1) and is at least 2. Write
$$
 g=\gcd(x,x+2),\qquad G=\operatorname{lcm}(g_0,g_1,g_2)
 =g_0g_1g_2/g,\qquad M=d/G.
$$
Here $M$ is integral since all $g_i\mid d$. This extends the divisible-case multiplier of §4. The formula for $G$ uses coprimality at adjacent shifts and $\gcd(g_0,g_2)=g$.

**Proposition.** Every solution satisfies
$$
 \frac1{h_0}+\frac1{h_1}+\frac1{h_2}<1.
$$
Indeed $y+i\mid g_i^{h_i}$ by taking valuations at every prime. If $y+i=g_i^{h_i}$ then $A_i=g_i^{h_i-1}$ contains every prime of $g_i$, so $B_i=1$ by (2). This contradicts the common-base exclusion. Thus $g_i^{h_i}\ge 2(y+i)$ and
$$
 (2y)^{\sum_i 1/h_i}\le \prod_i g_i=g d/M<2y.
$$
In particular at least two coordinates have an exponent more than twice its old value, and at least one has an exponent more than three times its old value. If the sorted triple of $h_i$ starts with $2,3$, the last entry is at least 7.

### A normal form retaining all the denominators

Put $m=x+1$, $n=y+1$, $N=B_0B_1B_2$, $P=A_0A_1A_2$. Then
$$
 \frac{d}{m^3-m}=\frac{M}{gN},\qquad
 \frac{d}{n^3-n}=\frac{M}{gP},\qquad \gcd(M,NP)=1.
$$
For the gcd assertion, a prime dividing some $A_i B_i$ has unequal valuations at that shift. Its valuation in $d$ is their minimum, which is already its valuation in $g_i$, so it cannot divide $M$.

Define the integers
$$
 H=N+2M/g,\quad K=gN-M,\qquad
 H'=P-2M/g,\quad K'=gP+M.
$$
We have $H'>0$ because $gP=y(y+1)(y+2)/G>2d/G$. Also $K\ne0$, since $K=0$ would give $n=m^3$. For the product of *odd* prime factors write $\operatorname{rad}_{o}$. Then
$$
\begin{array}{ll}
 \operatorname{rad}_{o}(A_0A_2)\mid H,&
 \operatorname{rad}(A_1)\mid |K|,\\
 \operatorname{rad}_{o}(B_0B_2)\mid H',&
 \operatorname{rad}(B_1)\mid K'.
\end{array}
\tag{5}
$$
Indeed
$$
 A_0B_1B_2=N+M m(m+1)/g,\qquad
 A_2B_0B_1=N+M m(m-1)/g,\qquad
 g A_1B_0B_2=K+M m^2.
$$
For odd endpoint primes use $m\equiv1$ or $m\equiv-1$. For a middle prime use $m\equiv0$. Interchanging the blocks replaces $M$ by $-M$ and swaps $A_i,B_i$ and $P,N$. Omitting 2 from the endpoint assertion matters when the even endpoints swap their residues modulo 4.

In particular, for fixed positive $M,N$ all the primes in any $A_i,B_i$ lie in the prime support of $2NH|K|$. In this formulation the residues of $m$ are prescribed by (2), the $B_i$ are an ordered factorization of $N$, and the middle equation is quadratic with an $S$-unit on the left. A useful valuation condition follows even with denominators. If $A_1>|K|$, some prime $p\mid A_1$ has $v_p(A_1)>v_p(K)$. This prime divides $m$, divides neither $M$ nor $gB_0 B_2$, and
$$
 v_p(K)=2v_p(m).
$$
Otherwise the two terms on the right of the middle equation have unequal valuations, giving a valuation no larger than $v_p(K)$ on the left. The inequality $A_1>|K|$ is essential for this argument.


### Keeping prime powers in the restriction

For $i=0,2$ put $J_0=x+3$, $J_2=x-1$ and
$$
 T_i=\gcd\big(A_i,(g_i/g)J_i\big),\qquad T_1=\gcd(A_1,g_1^2).
$$
Then
$$
 T_0 T_2\mid H,\qquad T_1\mid |K|.
$$
The analogous statement holds for $B_i,H',K'$ with $y$ in place of $x$ in the $J_i$. More precisely, for $p\mid A_i$ put $u=v_p(A_i)$ and
$$
 (\ell,h)=
 \begin{cases}
 (v_p((g_i/g)J_i),v_p(H)) & i=0,2,\\
 (2v_p(g_1),v_p(K)) & i=1.
 \end{cases}
$$
Then $h\ge\min(u,\ell)$, with equality unless $u=\ell$. In particular $u>\ell$ forces $h=\ell$.

To see this, the three exact identities are
$$
 \begin{aligned}
 g_1g_2 H&=g_0B_0^2(x+3)+2A_0,\\
 (g_0g_2/g)K&=g_1^2B_1^3-A_1,\\
 g_0g_1 H&=g_2B_2^2(x-1)+2A_2.
 \end{aligned}
$$
For example $x^2(x+3)+2y=m^3-m+2d$. At every relevant odd prime take valuations directly, using $\gcd(A_i,B_i)=1$ and the disjointness of odd supports. This also works at 2 for the middle. If $2\mid A_i$ at an endpoint, that endpoint has gained a factor of 2. The opposite upper endpoint has valuation one, so the corresponding opposite $g_j$ has valuation one. Divide the endpoint identity through by 2 and use $g=2$. The two endpoint $A_i$ are coprime because they cannot both gain a factor of 2. This proves the stated product divisibility.

For example, if $n^2\ge m^3$ then necessarily $u>\ell$ for at least one prime at an endpoint. Indeed
$$
 \frac{H}{A_0 A_2}=\frac{m^3-3m+2n}{g_1(n^2-1)}<1
$$
since $g_1\ge6$. If every endpoint $u$ were at most $\ell$ then $A_0 A_2=T_0 T_2\mid H$, a contradiction. Except at 3 the term $J_i$ is a unit at every odd $p\mid A_i$, because $\gcd(x+i,J_i)\mid3$.
## 2. Quadratic reciprocity and six distinct primes

Write $(a/b)$ for the Jacobi symbol when $b$ is positive odd. We only need congruences modulo every prime of the denominator. Prime powers cause no difficulty because the symbol is a product of Legendre symbols with multiplicity.

### Odd starts

**Lemma.** Even just the matches at 0 and 2 imply $x\equiv y\bmod8$ for odd $x,y$.

Indeed $\gcd(x,y+2)=1$, and
$$
 \left(\frac{x}{y+2}\right)=\left(\frac{-2}{y+2}\right),
 \qquad
 \left(\frac{y+2}{x}\right)=\left(\frac{2}{x}\right).
$$
Thus
$$
 \left(\frac{-2}{y+2}\right)\left(\frac2x\right)
 =(-1)^{((x-1)/2)((y+1)/2)}.
$$
The swapped identity also holds. For $x$ congruent respectively to $1,3,5,7\bmod8$, the first identity allows $y$ in $\{1,7\},\{1,3\},\{3,5\},\{5,7\}$ respectively. Imposing the swapped identity leaves only the diagonal. $\square$

### Even starts

If $x\equiv y\bmod4$, then dividing both endpoint columns by two preserves the two radical matches, including the prime 2. This is the [doubling criterion](https://github.com/saajidchowdhury/erdos-850/blob/6a8d9b11e92fa9b4fd4666a0f19117096a27a1bf/notes/2026-08-26-even-coordinate-divisibility.md). The endpoint with valuation one at 2 must have at least two odd prime factors. Otherwise its halved entries are odd powers of a single prime, say $p^r,p^s$, with $r<s$. At the left endpoint the plus case in §1 gives a contradiction. At the right endpoint the minus case gives $z=p^r$, $p^s=z^2$ and $z+1$ a power of two. But $2z-1$ and $2z^2-1$ are coprime since
$$
 2(2z^2-1)-(2z+1)(2z-1)=-1.
$$
Their radicals cannot match.

It remains to treat $x\not\equiv y\bmod4$. Relabel the two centers $x+1,y+1$ as $m\equiv1\bmod4$ and $n\equiv3\bmod4$ **without assuming an order**. Write
$$
 m-1=2^a A,\quad m+1=2B,\quad
 n-1=2C,\quad n+1=2^b D,
$$
with $a,b\ge2$ and $A,B,C,D$ odd. The supports of $A,C$ agree, as do those of $B,D$ and those of $m,n$.

**Lemma.** Necessarily
$$
 m\equiv1\bmod8,\quad n\equiv7\bmod8,\quad
 A\equiv3\bmod4,\quad D\equiv1\bmod4.
\tag{3}
$$

**Proof.** Since $(m/C)=1$ and $m\equiv1\bmod4$, reciprocity gives $(C/m)=1$. At each prime of $m$, we have $2C=n-1\equiv-1$. Thus $(2/m)=1$. Similarly $(n/B)=(-1/B)$ and $n\equiv3\bmod4$ imply $(B/n)=1$. As $2B=m+1$, this gives $(2/n)=1$. These identities give the first two congruences in (3), hence $a,b\ge3$.

Now $(n/A)=1$, so $(A/n)=(-1/A)$. Also $(A/n)=(-1/n)(2/n)^a=-1$. Hence $A\equiv3\bmod4$. Finally $(m/D)=(-1/D)$, whereas $(D/m)=(2/m)^b=1$. Since $m\equiv1\bmod4$ the last two symbols agree, giving $D\equiv1\bmod4$. $\square$

**Theorem.** For even starts satisfying (1), at least one endpoint has at least two distinct odd prime factors. In either parity $\omega(R)\ge6$ and $R\ge30030$.

**Proof.** The equal-residue case was proved above. In the other case suppose that both endpoints have only one odd prime apiece. By §1 they each have at least one. With distinct odd primes $p,q$ write $A=p^r$, $C=p^s$, $B=q^u$, $D=q^v$, all exponents positive. Thus
$$
 q^u-1=2^{a-1}p^r,\qquad p^s+1=2^{b-1}q^v.
\tag{4}
$$
By (3), $p^r\equiv3\bmod4$, $p^s\equiv3\bmod4$ and $q^v\equiv1\bmod4$. So $p\equiv3\bmod4$ and $r,s$ are odd.

Suppose $s>1$. No proper divisor $t$ of $s$ can have $q\mid p^t+1$. Otherwise the odd quotient
$$
 \frac{p^s+1}{p^t+1}
$$
is a power of $q$ by (4) and equals $q^{v_q(s/t)}\le s/t$ by lifting the exponent. This is impossible since $(w^j+1)/(w+1)>j$ for $w\ge3$ and odd $j\ge3$ (use $w^{j-2}(w-1)>j$). Taking $t=1$ shows $p+1$ is a power of two. Every divisor $t>1$ of $s$ gives an odd factor $(p^t+1)/(p+1)>1$ of $p^s+1$, necessarily divisible by $q$. Thus $s$ is prime. The order of $p$ modulo $q$ is $2s$, since it divides $2s$ and divides neither $s$ nor 2. Now $s\mid q-1\mid q^u-1$ yields $s=p$. The quotient $(p^p+1)/(p+1)$ is odd, so equals $q^v$. Its $p$ alternating terms are each $1\bmod4$, making it $3\bmod4$, a contradiction.

Suppose $s=1$. Then $p\ge4q-1>q+1$, so $q-1$ is a power of two by (4). If $u$ is odd, the odd part $p^r$ of $q^u-1$ is $(q^u-1)/(q-1)\equiv1\bmod q$. But $p\equiv-1\bmod q$ and $r$ is odd. If $u$ is even, $q+1$ must also be a power of two. Hence $q=3$. If $4\mid u$ then $5\mid3^u-1$, contradicting $p\ge11$. Otherwise $u=2j$ with $j$ odd. For $j=1$ the number $3^u-1=8$ has no odd prime factor. For $j>1$ both $3^j-1$ and $3^j+1$ have odd factors greater than one, since they are respectively $2,4\bmod8$ and exceed 4. Their gcd is 2, contradicting (4). This exhausts both possible orders of $m,n$.

For even starts the three supports therefore contribute at least $3+2+2-1=6$ distinct primes. For odd starts the three supports are disjoint, each of size at least two. The product bound follows from $2\cdot3\cdot5\cdot7\cdot11\cdot13=30030$. $\square$

## 3. Coprime exponents of the three reduced ratios

For each coordinate define
$$
 e_i=\gcd_{p\mid r_i}\big|v_p(y+i)-v_p(x+i)\big|.
$$
Some valuation changes, so $e_i>0$. Equivalently $e_i$ is the greatest exponent for which $A_i/B_i$ is a rational power of that exponent.

**Theorem.** In (1) the $e_i$ are pairwise coprime.

### A Pell obstruction for squares

For $1<a<b$ and $h\in\{1,2\}$ suppose that
$$
 \operatorname{rad}\big(b(b+h)\big)\mid \operatorname{rad}\big(a(a+h)\big).
$$
Then $b(b+h)/(a(a+h))$ cannot be a rational square. In fact the proof also works for $a=1$.

Suppose otherwise. Set $P=2a/h+1$, $Q=2b/h+1$. Then $P,Q$ are integers with $1<P<Q$. The identity $P^2-1=(2/h)^2a(a+h)$ and its counterpart for $Q$ give
$$
 P^2-1=F u^2,\quad Q^2-1=F v^2,\quad
 \operatorname{rad}(Q^2-1)\mid\operatorname{rad}(P^2-1)
$$
for a common positive squarefree $F>1$ and positive integers $u,v$. Indeed $P^2-1$ lies strictly between consecutive squares.

In the multiplicative group generated by $P+u\sqrt F$ and $Q+v\sqrt F$, let $W>1$ be the smallest such element. All elements have norm one and lie in $\mathbb Z[\sqrt F]$, including the inverses. There are only finitely many in a bounded interval $[1,H]$, since the integer coefficient is $(W'+1/W')/2$ for an element $W'$. Dividing any element greater than one by a suitable power of $W$ shows that it is a power of $W$. In particular $Q+v\sqrt F=W^j$ with $j\ge2$.

Choose a prime $\ell\mid j$ and write $W^{j/\ell}=Z+w\sqrt F$ with $Z\ge2$. For every prime $p\mid Q^2-1$ either $p\mid F$ or $p$ divides both $u$ and $v$. In the latter case $p$ divides the $\sqrt F$ coefficient of every group element, by closure under multiplication and inversion. Hence each $p\mid Q^2-1$ divides $Z^2-1=Fw^2$.

Let $U_0=0$, $U_1=1$, $U_{k+1}=2Z U_k-U_{k-1}$. Raising $Z+w\sqrt F$ to the $\ell$-th power gives
$$
 Q^2-1=(Z^2-1)U_\ell^2.
$$
For $\ell=2$, any prime of $Z$ divides $U_2=2Z$ but cannot divide $Z^2-1$. For odd $\ell$, every prime $p\mid U_\ell$ divides $Z^2-1$, giving $U_\ell\equiv\ell Z^{\ell-1}\bmod p$ by the recurrence. Thus the only possible prime is $\ell$. Yet, for $k=(\ell-1)/2\ge1$,
$$
 U_\ell=(U_{k+1}-U_k)(U_{k+1}+U_k).
$$
This follows by multiplying the powers of $Z+w\sqrt F$ or by the addition formula $U_{r+s}=U_r U_{s+1}-U_{r-1}U_s$. The consecutive $U$'s are coprime, of opposite parity, and $U_{k+1}-U_k>1$ by the recurrence. The factors displayed are thus coprime odd integers greater than one. Contradiction. $\square$

### Higher powers

Fix $i<j$. A common factor 2 of $e_i,e_j$ would contradict the Pell obstruction with $a=x+i$, $b=y+i$, $h=j-i$. If a prime $\ell\ge3$ divides both, then $A_i,B_i,A_j,B_j$ are all $\ell$-th powers. Their positive $\ell$-th roots give two distinct positive solutions $(U,V)$ of
$$
 |g_j U^\ell-g_i V^\ell|=j-i\le2.
$$
This contradicts [Bennett, Pink and Rábai, Theorem 1.4, p. 243](https://personal.math.ubc.ca/~bennett/BePiRa-PMD-2013.pdf#page=3). In their list for right side at most 3, the only possible exceptional coefficient pairs, in either order, are $(1,2),(1,3),(2,5)$. This includes their residual set $T_3$. Here both coefficients are at least 6. Equivalently, if an endpoint pair has common factor 2 in both coefficients, divide through by 2 first, leaving coefficients at least 3 and right side 1. The two solutions are primitive as any nontrivial common factor of $U,V$ would have $\ell$-th power dividing 1 or 2. This proves the theorem. $\square$

## 4. An obstruction for all divisible multipliers with few endpoint primes

Suppose $x+i\mid y+i$ for all three $i$. Put $m=x+1$, $g=\gcd(x,x+2)$, $M=d/\operatorname{lcm}(x,x+1,x+2)$ and $c_i=(y+i)/(x+i)$. Thus $g\in\{1,2\}$ and $M$ is a positive integer. We have
$$
 c_0=1+M m(m+1)/g,\quad
 c_1=1+M(m^2-1)/g,\quad
 c_2=1+M m(m-1)/g.
$$
In particular all three are $1\bmod M$ since $g=2$ only for odd $m$. The endpoint multipliers are coprime. An odd common prime would divide both $m-1$ and $m+1$. A common 2 is impossible for even $m$ and is excluded for odd $m$ because one of $(m-1)/2,(m+1)/2$ is even.

**Theorem.** If $H=1+2M/g$, then $\omega(H)\ge3$.

Every odd prime of $c_0$ or $c_2$ divides $H$, by respectively substituting $m\equiv1$ or $-1$ into its defining formula. If an endpoint multiplier is even, $g=2$ and $M$ is odd, so $2\mid H$ too. Both multipliers exceed one and are coprime, so $H$ needs at least two primes. This already excludes $M=1$.

If $H=p^r q^s$ with distinct primes and positive $r,s$, then, after labeling, $c_0=p^\alpha$, $c_2=q^\beta$. By §3, $\gcd(\alpha,\beta)=1$. The orders of $p^r$ and $q^s$ modulo $M$ divide $\alpha,\beta$ respectively. Since $H\equiv1\bmod M$, these residues are inverses, so their orders are equal, hence both one. But then
$$
 1+2M/g=p^r q^s\ \ge\ (M+1)^2>1+2M/g .
$$
This is impossible. $\square$

The same argument works if $c_0=P^\alpha,c_2=Q^\beta$ with composite bases and $H=P^r Q^s$ with $r,s>0$. The exponents $\alpha,\beta$ still divide $e_0,e_2$. It does not handle different exponent patterns across the prime factors of the bases.


### A restriction involving squares in different rows

**Theorem.** In any solution there is a shift $i$ for which none of $x+i$, $y+i$ and $(y+i)/(x+i)$ is a square in $\mathbb Q$. Equivalently the two vectors of prime exponents in that row are linearly independent modulo 2.

In fact if $i,j,k$ are distinct indices in $\{0,1,2\}$, the two products $(x+i)(y+j)$ and $(x+k)(y+k)$ cannot both be squares.

**Proof.** Assume both products are squares. Write
$$
 x+i=T a^2,\quad y+j=T b^2,\quad
 x+k=D u^2,\quad y+k=D v^2
$$
with $D,T$ positive squarefree. By the support matches, $T$ divides both $x+i$ and $x+j$, hence $T=1$ except possibly $T=2$ when $k=1$. The two numbers $D u^2,D v^2$ have the same primes. In particular any prime in their support either divides $D$ or divides both $u,v$.

If $T=2$, then $D$ is odd, and the two elements $a\sqrt2+u\sqrt D$, $b\sqrt2+v\sqrt D$ have opposite norms $+1,-1$ for the operation that changes the sign of $\sqrt D$ and preserves $\sqrt2$. For $D=1$ use instead $u+a\sqrt2,v+b\sqrt2$ with ordinary conjugation in $\mathbb Q(\sqrt2)$. For $D>1$ the group generated by the two elements lies in
$$
 \mathbb Z[\sqrt{2D}]\ \cup\
 (\sqrt2\,\mathbb Z+\sqrt D\,\mathbb Z)
$$
and the square of every element lies in the first summand. As in the Pell argument, the positive group is cyclic since a bounded element at least 1 has bounded conjugate and hence bounded integer coefficients. A generator has norm $-1$. The element of norm $+1$ must be an even power, impossible since each original element belongs to the second set and neither to the first. For $D=1$ the two original elements are odd and even powers of the same generator, respectively, in some order. At any prime $q\mid u$ we have $q\mid v$, and $q$ is odd because the middle entries are odd. Both elements reduce to nonzero pure multiples of $\sqrt2$ modulo $q$. Raising each to the other's exponent yields the same element, yet one reduction is a nonzero scalar and the other a nonzero pure multiple of $\sqrt2$. This is impossible in $\mathbb F_q[Z]/(Z^2-2)$.

Suppose $T=1$. We have $D>1$ because positive squares cannot differ by 1 or 2. If $k=1$, the elements $a+u\sqrt D,b+v\sqrt D$ have opposite norms. Their positive group has a generator of norm $-1$ by the preceding argument. Its element of norm $+1$ among these two must be a square $(P+Q\sqrt D)^2$, with $P,Q\ge1$. Its second coefficient is $2PQ$. Any prime dividing $P$ must then divide $D$ or both $u,v$. In the latter case it divides $Q$ by closure under multiplication and inversion. Both possibilities contradict $P^2-DQ^2=\pm1$. Thus $P=1$, forcing $D=2,Q=1$ and one of the middle entries to be 8, excluded by §1.

If $k=0$ or $2$, relabel the two pairs without regard to order so that
$$
 a^2-Du^2=\varepsilon,\qquad b^2-Dv^2=2\varepsilon,
 \qquad \varepsilon=\pm1 .
$$
Now
$$
 U=a+u\sqrt D,\qquad V=b^2-\varepsilon+bv\sqrt D
$$
have norms $\varepsilon$ and 1. In their group every prime of $D u^2$ divides $D$ or divides the second coefficient of every element. Write $U=W^l,V=W^j$ with $W>1$ a generator and $l,j\ge1$.

If $\varepsilon=-1$, then $j$ is even. Put $W^{j/2}=P+Q\sqrt D$ and let its norm be $e=\pm1$. Then $b^2+1=2P^2-e$. If $e=-1$ this gives $b^2=2P^2$. If $e=1$, then $b^2=2DQ^2$, giving $D=2$, $b=2Q$ and $v=P$. Now any prime of $P$ divides $D$ or $Q$, contradicting $P^2-DQ^2=1$ and $P>1$.

If $\varepsilon=1$, then $W=P+Q\sqrt D$ has norm 1. The Pell obstruction above forces $l=1$, since otherwise $P<a$, $\operatorname{rad}(a^2-1)\mid\operatorname{rad}(P^2-1)$ and $(a^2-1)/(P^2-1)$ is a square. Also $j$ must be odd, since an even exponent would give $b^2-1=2Z^2-1$ for an integer $Z$.

Write $T_s(a)$ for the real coefficient of $U^s$, so $T_s$ is the Chebyshev polynomial, with $T_0=1,T_1=X$ and $T_{s+1}=2X T_s-T_{s-1}$. Then $b^2-2=T_j(a)-1$ has the same primes as $a^2-1$. At any odd prime of $a+1$, $T_j(a)-1\equiv-2$, so $a+1$ is a power of two. If an odd prime $\ell=2h+1$ divides $j$, then
$$
 T_\ell(a)-1=(a-1) E(a)^2\mid T_j(a)-1,\qquad
 E(X)=1+2\sum_{s=1}^h T_s(X).
$$
The identity follows from the geometric sum $\sum_{s=-h}^{h}U^s$, and the divisibility from $T_{rs}=T_r\circ T_s$ and $T_r(1)=1$. All primes of the odd integer $E(a)>\ell$ divide $a-1$, hence divide $E(1)=\ell$. For $\ell\ge5$ the derivative $E'(1)=2\sum_{s=1}^h s^2=h(h+1)\ell/3$ is a multiple of $\ell$, since $T_s'(1)=s^2$ by the recurrence. Thus $E(a)\equiv\ell\bmod\ell^2$, impossible. For $\ell=3$, $E(a)=2a+1$ is $7\bmod8$ because $a+1$ is a power of two at least 4. This is impossible for a power of 3. Hence $j=1$ and $b^2=a+1$ is a power of two, again excluded by §1. This is precisely the square pattern of the standard Benelux family when its power of two has even exponent.

Finally at most one lower entry is a square and at most one upper entry is a square. At most one ratio is a square by the Pell obstruction. If all three rows had a square of one of the indicated kinds, these would be a lower entry, an upper entry and a ratio in three distinct rows. Their indices would give the two square products just ruled out. $\square$
### Neighboring moduli

Still in the divisible case put $L_0=M(x+2)/g$, $L_1=Mx/g$ and $W=2M(x+1)/g$. Each of
$$
 L_0-1,\ L_0+1,\ L_1-1,\ L_1+1,\ W-1,\ W+1
$$
has at least two distinct prime factors.

Indeed $H\ge30$ gives $M/g\ge29/2$, and $x\ge6$. For $i=0,1$ put $t=x+i$. Then
$$
 c_i=1+L_i(t+1),\qquad c_{i+1}=1+L_i t.
$$
Reducing at primes of $c_i$ and $c_{i+1}$ respectively gives $\operatorname{rad}(c_i)\mid L_i+1$ and $\operatorname{rad}(c_{i+1})\mid L_i-1$. If $L_i+1=p^j$, the order of $p$ modulo $L_i$ is exactly $j$ by size. Thus $c_i$, a power of $p$ greater than $L_i+1$ and congruent to 1, is at least $(L_i+1)^2$. This contradicts $L_i>t+2$. If $L_i-1=p^j$, the order is $2j$ since $p^j\equiv-1$ and no smaller positive exponent can give either sign. Hence $c_{i+1}\ge(L_i-1)^2$, also impossible.

Likewise $\operatorname{rad}(c_0)\mid W+1$ and $\operatorname{rad}(c_2)\mid W-1$ because $c_0-c_2=W$ and each multiplier is 1 at primes of the other. For $g=2$, apply the same argument with $t=x/2$ and $L=W$.

For $g=1$ a stronger statement holds, requiring only odd starts, the two endpoint matches, and divisibility at both endpoints. Then $W=2d/(x(x+2))$ is integral and $16\mid W$ by §2. Both endpoint multipliers are $1+W/2\bmod W$ since $x$ is odd. This residue has order two and differs from $-1$. If $W-1=p^j$, the subgroup generated by $p\bmod W$ already contains $-1$ as its unique element of order two, excluding $c_2$. If $W+1=p^j$, the order of $p$ is $j$, and an element of order two would require $j$ even. The only candidate then has least positive representative $p^{j/2}=\sqrt{W+1}<1+W/2$, excluding $c_0$. $\square$


## 5. Differences of integral ratios

Assume two adjacent divisibilities, allowing a denominator in the remaining coordinate. Write $X=x+i$, $Y=y+i$ for the first of the two, $i\in\{0,1\}$, and set
$$
 a=Y/X,\qquad b=(Y+1)/(X+1),\qquad k=a-b.
$$
Then $k\ge1$, $a=1+k(X+1)$, $b=1+kX$, $d=kX(X+1)$ and
$$
 \operatorname{rad}(a)\mid k+1,\qquad\operatorname{rad}(b)\mid k-1.
$$
This is the two-divisibility reduction in [Chowdhury, §3](https://github.com/saajidchowdhury/erdos-850/blob/6a8d9b11e92fa9b4fd4666a0f19117096a27a1bf/paper.tex). Here $k=1$ would give $Y+1=(X+1)^2$, $k=2$ forces $b=1$, and $k=3$ would make $a,b$ both even. For $k=4$ the equation $5^u-3^v=4$ forces $u$ even modulo 3 and then $3^v\equiv5\bmod8$. Thus $k\ge5$.


### No difference of two integral multipliers can be a prime power

**Theorem.** If two of the three ratios $(y+i)/(x+i)$ in (1) are integers, their positive difference has at least two distinct prime factors.

For the two endpoints, the difference is $W=2d/(x(x+2))$. If $x$ is even, every prime of the odd middle entry $x+1$ divides $W$ since it divides $d$ and divides neither endpoint. If $x$ is odd the same holds, including 2. In each case there are at least two such primes.

For adjacent integral ratios use $X,Y,a,b,k$ as above and let $U,V$ be the missing entries. Then
$$
 d=k(U+\sigma)(U+2\sigma),\quad
 \sigma=\begin{cases}1&U=x,\\-1&U=x+2.\end{cases}
$$
In particular $\gcd(U,V)\mid2k$. If $k$ is a power of two, $U$ has at most one prime, impossible. If $k$ is a power of an odd prime $p$, both $U$ and $V$ have precisely the prime factors 2 and $p$. If $v_2(U)=1$ the other even endpoint is a multiple of 4 and $4\mid d$, so $v_2(V)=1$ as well. This contradicts the equal-residue result of §2. Hence $4\mid U$, which forces $v_2(d)=v_2(V)=1$. As $V>U$, the exponent of $p$ increases. Therefore $v_p(U)=v_p(d)=v_p(k)$, giving
$$
 U=2kB,\quad V=2kA,\qquad B=2^\beta>1,\quad A=p^\alpha .
$$
We finish by proving that this last pattern is impossible even for $k=2^b p^j$ with $b\ge0$, $j\ge1$, $k\ge5$. In this proof $b$ in the exponent of 2 denotes $v_2(k)$.

From the formula for $d$ and the ratio $C$ at the opposite endpoint,
$$
 A=2k^2 B^2+3\sigma kB+B+1,\qquad
 C=\frac{V+2\sigma}{U+2\sigma}=1+k(2kB+\sigma).
\tag{6}
$$
We have $p\mid B+1$ and $p^\alpha\equiv1\bmod B$. Every odd prime $q\mid C$ divides $U+2\sigma$ by (1), whence $kB\equiv-\sigma$ and $k\equiv\sigma\bmod q$ by (6). Thus $q\mid B+1$ and $q\mid A+1$ by also using $V+2\sigma$. In particular $p\ne q$.

Put $J=2^{v_2(\alpha)}$. If $q$ exists, then $p^\alpha\equiv-1\bmod q$, so the order of $p$ modulo $q$ has 2-part $2J$ and $q\ge2J+1$. As $pq\le B+1$ and $p\ge3$, we have $B/J>2$. But $2^\beta\mid p^\alpha-1$ implies $p\equiv\pm1\bmod (B/J)$ by the 2-adic lifting formula (or by factoring the difference of powers repeatedly). Hence
$$
 pq\ \ge\ (B/J-1)(2J+1)>B+1,
$$
where $B/J$ is a power of 2 at least 4. This is impossible.

Thus $C$ is a power of 2. For even $k$ it is odd and greater than 1, a contradiction. For odd $k=p^j$ we have $k\mid A$ by (6) and $A>k$, so $k\mid B+1$. Hence $B\ge4$ since $k\ge5$. Also $C>2B$ would imply $2B\mid C$, so $2B\mid1+\sigma k$. This contradicts $0<|1+\sigma k|\le B+2<2B$. This proves the theorem. $\square$


### Exactly two adjacent divisibilities require two odd primes in the difference

**Theorem.** Suppose the two adjacent ratios are integral and the third is nonintegral. Then $k$ has at least two **odd** prime factors.

By the previous theorem the only case to consider is $k=2^b p^j$ for $b,j\ge1$ and an odd prime $p$. Continue to use $U,V,\sigma$ as in (6). The missing endpoint has precisely the prime factors $2,p$ since $\gcd(U,V)\mid2k$. Also $4\mid d$, so $4\mid U,V$ by the equal-residue case of §2. Both valuations at the missing endpoint must change, one in each direction, because $V>U$ and $U\nmid V$. Hence $\gcd(U,V)=2k$, since $v_2(d)=b+1$ and $v_p(d)=j$. Writing $U=2kB$, $V=2kA$ with $A,B$ coprime, the case $A=p^\alpha,B=2^\beta$ was excluded in the proof of (6). It remains to exclude
$$
 A=2^\alpha,\quad B=p^\beta,\quad T=2^b,\quad
 r=j+\beta,\quad u=kB=T p^r.
$$
Thus $k\ge5$, $u\ge15$, and
$$
 2^\alpha=2u^2+3\sigma u+B+1.
\tag{7}
$$
The proof that (7) has no such solutions uses one published estimate for linear forms in logarithms and an exact finite calculation on a fixed algebraic number.

**Step 1.** We have $\alpha=2d_0$ even. Indeed, $|3\sigma u+B+1|<4u-2$ and is nonzero, so the right side of (7) cannot be twice a square, by the gaps to $2(u\pm1)^2$. Put $w=2^{d_0}$. Then
$$
 u<w<2u,\quad |w-\sqrt2\,u|<2,\quad
 w^2\equiv 1\bmod B,\qquad T\mid B+1.
$$
The size bounds follow from (7), $B\le u/5$ and $u\ge15$. The last congruence uses $T\mid w$. In particular $p\equiv-1\bmod T$. For odd $\beta$ use the odd quotient $(p^\beta+1)/(p+1)$, and for even $\beta$ the divisibility forces $T=2$.

**Step 2.** We claim $r\le2519$. Put $l=\alpha-2b-1>0$ and
$$
 \Lambda=l\log 2-2r\log p=
 \log\left(1+\frac{3\sigma u+B+1}{2u^2}\right).
$$
Then $0<|\Lambda|<2/u\le p^{-r}$, using $|\log(1+z)|\le |z|/(1-|z|)$ and the bounds on $u,B$. Apply [Laurent, Corollary 2 and Table 1, p. 328](https://www.impan.pl/shop/en/publication/transaction/download/product/82485#page=4) to the multiplicatively independent positive rationals $2,p$ with $D=1$, $\log A_1=1$, $\log A_2=\log p$, $m=10$, $C_2=25.2$. The parameter $b'=l/\log p+2r$ is less than $5.5r$, by the displayed formula for $\Lambda$, $\log 2>2/3$ and $r\log p>2$. Hence
$$
 r<25.2\max\{\log(5.5r)+0.38,10\}^2 .
$$
At $r=2520$ the right side equals 2520 and its ratio to $r$ decreases thereafter. This proves the claim.

**Step 3.** We next bound $d_0$ independent of $p$. Let
$$
 h=\left\lfloor\frac{r-1}{\beta}\right\rfloor,\quad Q=4^h,\quad
 F(Z)=Q\sum_{i=0}^h\binom{1/2}{i}Z^i .
$$
Here $1\le h\le2518$ and $F$ has integer coefficients, since for $i\ge1$ the absolute value of $4^i\binom{1/2}{i}$ is twice the $(i-1)$st Catalan number. Also $F(-1)=\binom{2h}{h}\le Q$ by the alternating binomial sum, and $|F(B)|\le Q B^h$ for $B\ge3$ by induction on the unscaled sum (every nonconstant coefficient has absolute value at most $1/2$).

The truncated binomial identity gives $F(B)^2\equiv Q^2(1+B)\bmod p^r$ since $(h+1)\beta\ge r$. By (7), $w^2\equiv1+B\bmod p^r$. As $p$ is odd and $p\nmid F(B)$, the entire prime power divides one of $Qw\pm F(B)$. For the appropriate sign define
$$
 Z_0=(Qw\pm F(B))/p^r\in\mathbb Z.
$$
Then
$$
 |Z_0-QT\sqrt2|<2Q/p,\qquad
 Z_0\equiv \pm F(-1)\bmod T ,
$$
where the signs need not agree. The first estimate follows from $r-h\beta\ge1$ and $2+B^h<2B^h$. The second uses $p\equiv-1\bmod T$, $T\mid w$ and $B\equiv-1\bmod T$.

Write $\|z\|$ for distance to the nearest integer. We obtain $\|Q\sqrt2\|<2Q/T$, while $\|Q\sqrt2\|>1/(3Q)$ by taking the difference of the two integer squares $2Q^2$ and the square of the nearest integer to $Q\sqrt2$. Thus $T<6Q^2$ and $b<4h+3$. In particular $QT=2^{2h+b}$ with $2h+b<15111$.

**Step 4.** Two reproducible digit checks suffice. In the leading 1 and first 16,000 fractional binary digits of $\sqrt2$ there is no run of 16 equal digits. In the leading 1 and first 13,000,000 fractional binary digits there is no run of 24 zeroes. These are checks on the binary expansion of the integer $\lfloor\sqrt{2^{2N+1}}\rfloor$ at the respective lengths $N$. The companion program performs them by exact integer arithmetic.

The first check implies $\|QT\sqrt2\|>2^{-16}$, so $p<2^{2h+17}$. Thus
$$
 d_0<1+b+r(2h+17)<12{,}738{,}584.
$$
Completing the square in (7) gives
$$
 0<2^{d_0+1}\sqrt2-(4u+3\sigma)
 =\frac{8B-1}{2^{d_0+1}\sqrt2+4u+3\sigma}<\frac2k<1.
$$
Indeed the denominator exceeds $4u$. By the second digit check this fractional part exceeds $2^{-24}$, so $k<2^{25}$.

Finally $w^2\equiv1\bmod B$ implies $w\equiv s\bmod B$ for some $s=\pm1$ since $B$ is an odd prime power. Then
$$
 \frac1{3k}<\|k\sqrt2\|\le \left|k\sqrt2-\frac{w-s}{B}\right|<\frac3B.
$$
Consequently $B<9k$, $u<9\cdot 2^{50}$ and $w<2u<2^{55}$. This leaves $1\le d_0\le54$. For each exponent, put $L=\lfloor\sqrt{8\cdot 4^{d_0}}\rfloor$. The only possible values are $u=(L-3\sigma)/4$, $B=(8\cdot4^{d_0}-L^2+1)/8$. The checker finds no integer pair with $u\ge15$, $B>1$, $B\mid u$ and $u\ge5B$ for either sign. This proves the theorem. $\square$



### A broader power-of-two exclusion for $M=1$

There is a shorter independent route for (7) that also covers unrestricted $k$ when the denominator is an odd prime power. It uses [Bauer and Bennett, Table (1.18) and Corollary 1.7, pp. 215–216](https://personal.math.ubc.ca/~bennett/BaB.pdf#page=7). For positive integers $L,n_0>1$ with $L^2+D=2^{n_0}$, $D\ne0$, they give $|D|>2^{0.26 n_0}$ except for $(n_0,D)=(3,-1),(15,7)$. The table entry used here is $1.48$.

Assume the adjacent ratios are integral, the missing one is not, $M=1$, and the starts are even. Now $U=2kB$, $V=2kA$ follow simply from $d=kX(X+1)$ and $g=2$ in the definition of $M$. In (6) we no longer assume $k$ has only one odd prime. Put $u=kB$.

* If $A=2^\alpha$, then $\alpha=2d_0$ as in (7) and $w=2^{d_0}$ satisfies $w^2\equiv1\bmod B$. If $w\equiv\pm1\bmod B$, in particular if $B$ is an odd prime power, we have $B<9k$ by the last estimate in Step 4. Then
  $$
  (4u+3\sigma)^2+8B-1=2^{\alpha+3}.
  $$
* If $B=2^\beta$ and the opposite endpoint multiplier $C$ in (6) is a power of 2, then $2B\mid C$ since $C>2B$. Hence $2B\mid1+\sigma k$, so $k\ge2B-1>B$. We have
  $$
  (4u+\sigma)^2+8B-1=8BC,
  $$
  also a power of 2.

In either case $D=8B-1>7$, $B<9k$ and $L=4u+c$ with $c\in\{-3,-1,1,3\}$. Thus $L>3u$ and
$$
 2^{0.26 n_0}<8B-1<24\sqrt u<16\cdot 2^{n_0/4}.
$$
This forces $n_0<400$. Also $8B-1<2L+1$, so $L=\lfloor\sqrt{2^{n_0}}\rfloor$. The checker verifies that for $2\le n_0<400$ the recovered values $B=(2^{n_0}-L^2+1)/8$ and $u=(L-c)/4$ never satisfy all of $B,u$ integral, $B>1$, $B\mid u$, $u\ge5B$. Thus neither case can occur.

In particular, if $B=2^\beta$ then $A$ cannot be a prime power $p^\alpha$. Indeed $p\mid U=2kB$ forces $p\mid k$ as $p$ is odd, so $p\mid B+1$. The order argument following (6) excludes any odd prime of $C$, and the second case above excludes a power of 2. If $A$ is a power of 2, $B$ must contain odd prime powers taking both signs in $w^2\equiv1\bmod B$.

### When the difference has just one odd prime in the divisible case

Suppose $k=2^b p^j$ with $b,j\ge1$ and all three ratios integral. As above the missing endpoint $U$ is divisible by 4 and has exactly the primes $2,p$. Here $M=2k/U$ because $g=2$. The ratio $A=V/U$ is coprime to $M$ and supported on $\{2,p\}$. As $M=1$ was excluded in §4, exactly one of the two primes gains exponent. We show it cannot be $p$.

Suppose $A=p^\alpha$ and $M=2^q$ with $\alpha,q>0$. Write $U=2u$, $u=2^a p^t$ with $a,t\ge1$. Then
$$
 p^\alpha=1+M(2u^2+3\sigma u+1),\qquad
 v_2(p^\alpha-1)=q,\quad p^t\mid M+1.
$$
The divisibility follows because $p^\alpha>u$. Let $J=2^{v_2(\alpha)}$. If $M>J$, then $p\equiv\pm1\bmod (M/J)$ and $(M+1)/p$ has the same residue. Both factors exceed 1 by §4, so $M+1\ge (M/J-1)^2$. In either case $M\le J^2+2J<(\alpha+1)^2$.

Use Laurent's estimate above with
$$
 \Lambda=(\alpha-2t)\log p-(q+1+2a)\log2
   =\log\left(1+\frac{3\sigma u+1+1/M}{2u^2}\right).
$$
Here $u\ge6$, $\alpha>2t$, $0<|\Lambda|<3/u$ and $b'=(\alpha-2t)+(q+1+2a)/\log p<3\alpha$. The last inequality follows using $\log2>2/3$, $\log p>1$, and $|\Lambda|<1/2$. As $p^\alpha<3M u^2$, it follows that
$$
 \alpha<50.4\,\max\{\log(3\alpha)+0.38,10\}^2
       +\log\big(27(\alpha+1)^2\big).
$$
At $\alpha=8192$ the right side is less than 5600, and its ratio to $\alpha$ decreases thereafter. Thus $\alpha<8192$, giving $q\le25$.

In this range the only $q$ with $\omega(2^q+1)\ge3$ are $14,15,18,21,22,24,25$. At $q=14$ the number $|K|=16382=2\cdot8191$ is squarefree, contradicting the middle valuation condition in §1 since $A_1>|K|$. For each remaining $q$ and each $p\mid 2^q+1$, the checker verifies
$$
 q-\max\{v_2(p-1),v_2(p+1)\}\ge13.
$$
Therefore $v_2(\alpha)\ge13$ by lifting, contradicting $\alpha<8192$.

Consequently if $k$ has only one odd prime factor, all three ratios must be integral, the missing endpoint must gain **only** a power of two, and $M$ must be a positive power of the odd prime $p$.

### The remaining odd-prime multiplier

We now rule out the other possibility, $A=2^\alpha$, $M=p^\gamma$, with $U=2u$ and $u=T p^t$, $T=2^b$, $b,t,\gamma\ge1$. In this paragraph $b$ is again the exponent of 2 in $k=Mu$. The equation for the missing endpoint becomes
$$
 2^\alpha=f(p),\qquad
 f(P)=1+P^\gamma(TP^t+\sigma)(2TP^t+\sigma).
 \tag{8}
$$
We will first reduce (8) to bounded choices of the exponents, then verify the remaining root conditions. No range of starts is needed.

Since $3\mid M(u+\sigma)(2u+\sigma)$, $\alpha$ is even. Indeed either $p=3$ or $u\equiv\pm1\bmod3$. Put $w=2^{\alpha/2}$. Since $u\ge6$,
$$
 M u^2<w^2<3M u^2,\qquad v_2(M+1)=b.
$$
For the valuation use $w^2=M+1+3\sigma M u+2M u^2$. If $\gamma$ were even then $b=1$ and every odd prime of $M+1$ would be 1 modulo 4. But the other endpoint multiplier $1+M u(2u+\sigma)$ is 3 modulo 4 and all its primes divide $M+1$ by (5). Thus $\gamma$ is odd, and $b=v_2(p+1)$.

**Bounds from size and logarithms.** Since $p^\gamma\mid w^2-1$ it divides one of $w\pm1$, giving $p^{\gamma/2}<2T p^t<3p^{t+1}$, using $u\ge6$ and $T\le p+1$. Thus $\gamma\le2t+3$. For $l=\alpha-2b-1>0$ put
$$
 \Lambda=l\log2-(2t+\gamma)\log p
 =\log\left(1+\frac{3\sigma u+1+1/M}{2u^2}\right).
$$
As before $0<|\Lambda|<3/u$. Here $b'=l/\log p+(2t+\gamma)<10t+9$, using $|\Lambda|<1/2$ and $\log2>2/3$. The same estimate of Laurent gives
$$
 t<1+25.2\max\{\log(10t+9)+0.38,10\}^2.
$$
At $t=3000$ the right side is less than 2900, and its derivative is less than 1 thereafter. Thus $t\le2999$.

**An approximation at the odd prime.** Write
$$
 s=(\gamma-1)/2,\quad r=t+s,\quad
 h=\left\lfloor\frac{r-1}{\gamma}\right\rfloor,\quad
 \rho=r-h\gamma,\quad j_*=\min(\gamma-\rho,s+1).
$$
Then $1\le\rho\le\gamma$. With $Q=4^h$ and $F(X)=Q\sum_{i=0}^h\binom{1/2}{i}X^i$ as in Step 3 above (allow $h=0$), we have
$$
 Q^2w^2-F(M)^2\equiv0\bmod p^{r+j_*}.
$$
This uses $(h+1)\gamma=r+\gamma-\rho$ and $t+\gamma=r+s+1$. As $p\nmid Qw$, for a suitable sign $e=\pm1$ the integer
$$
 Z=(Qw-eF(M))/p^r
$$
is divisible by $p^{j_*}$. From $|w-u\sqrt{2M}|<2\sqrt M$ and $|F(M)|\le Q M^h$ we get
$$
 |Z-QT\sqrt{2p}|<Q(p^{-\rho}+2p^{1/2-t}),\qquad 0<Z<3QT\sqrt p.
$$
Define $S=Z^2-2pQ^2T^2\ne0$, and $\Delta=1$ if $\rho<\gamma$, 0 otherwise. Then $p^\Delta\mid S$.

**When $h=0$.** Here $\rho=t+s$ and $|S|<15T/p^{t-1}$. Hence $p^{t-2+\Delta}<20$ by $T\le4p/3$. In particular $t\le4$, and $p<20$ unless $t=1$ or $t=2$ with $\Delta=0$.

For $t=\gamma=1$ we have $Z=(w-e)/p$, $Z\equiv e\bmod T$ and
$$
 2eZ+p Z^2=1+3\sigma T p+2T^2p^2.
$$
Thus $L=(2eZ-1)/p$ is integral and congruent to $-1$ modulo $T$. If $p\ge196$, then $|L|<6T/\sqrt p+1/p<T/2$, forcing $L=-1$. But then $Z=e(1-p)/2\equiv e(1-T/2)\bmod T$ by $p\equiv T-1\bmod 2T$, a contradiction.

For the other exceptions $\gamma=3$ or $5$, and $p<15T$. Put $z=(p+1)/T\le15$ and $\delta=\sigma(-1)^t$. Expanding $f(-1+Tz)$ modulo $T^2$ gives $\gamma z\equiv3\delta\bmod T$, so $T\le78$ unless $\gamma z=3\delta$. In fact $\gamma=5$ only arises for $t=1$, when $j_*=2$ and $p^2\le Z<3T\sqrt p$ forces $p<16$. For $\gamma=3$ we have $T\le48$ unless $z=\delta=1$. In this last case
$$
 f(-1+T)\equiv(3t+4)T^2\bmod T^3.
$$
Since $T^3\mid w^2$ by its size, $T\le3t+4\le10$. Thus throughout $h=0$ it suffices to try odd integers $3\le p<720$, checking (8) by exact powers.

**When $h\ge1$.** We have $t-\rho=h\gamma-s\ge1$. Hence $|S|<15Q^2T/p^{\rho-1/2}$ and
$$
 E=2\rho-1+2\Delta,\qquad F_*=2j_*-1,\qquad
 p^E<2^{8h+8+2b},\qquad p^{F_*}<2^{4h+4+2b}.
 \tag{9}
$$
The last bound follows from $p^{j_*}\le Z$. If $\gamma\ge3$ then $E\ge3$, and (9) gives $\log_2 p< 2t+3+b$ since $h\le t/3+1/2$.

For $\gamma=1$ the latter bound needs an extra argument. Here $t\ge2$, $h=t-1$, $r=t$. Put
$$
 c=2Q\binom{1/2}{t},\qquad c'=8Q\binom{1/2}{t+1}.
$$
These are signed Catalan numbers with $|c|,|c'|\le Q$. Expanding $e w$ as the square root of $1+p+3\sigma T p^{t+1}+2T^2p^{2t+1}$ congruent to 1 modulo $p$ gives
$$
 8eZ\equiv4c+p(c'+12\sigma QT)\bmod p^2.
$$
Indeed square the truncated series through degree $t+1$ modulo $p^{t+2}$ and use uniqueness of the square root with residue 1. Consequently $L=(2eZ-c)/p$ is integral and $4L\equiv c'+12\sigma QT\bmod p$. If $p\ge32QT$ then $p\ge256$ and $4|L|<24QT/\sqrt p+4Q/p<2QT$. The difference $4L-c'-12\sigma QT$ is nonzero with absolute value below $p$, impossible. Thus $p<32QT=2^{2t+3+b}$ also in this case.

**A bound on $b$ and the finite root test.** Let $U_*$ be $2t+3+b$, taking the minimum also with
$$
 \left\lceil\frac{8h+8+2b}{E}\right\rceil,\qquad
 \left\lceil\frac{4h+4+2b}{F_*}\right\rceil
$$
if $\gamma\ge3$ (omit the last if $F_*\le0$). Thus $p<2^{U_*}$ and $U_*\ge b$ since $p\ge T-1$. Write $J=\lceil U_*/b\rceil$ and let $B_*$ be the binary length of $16(t+1)\gamma^2$. We claim
$$
 b\le2+(J+1)B_* .
 \tag{10}
$$

To prove this, use the formal power series $R(X)=1+\sum_{i\ge1}c_i X^i$ satisfying
$$
 R^\gamma(1-XR^t)(1-2XR^t)=1.
$$
The recursion for $c_i$ has linear term $\gamma c_i$, giving existence and uniqueness over $\mathbb Q$. It also gives $\gamma^{2i-1} c_i\in\mathbb Z$ by induction. Indeed the terms of total index $i$ other than the linear term in $R^\gamma$ use at least two positive indices, and the terms from the other two powers of $R$ have total index at most $i-1$.

We have $0<c_i\le(16(t+1))^i$. Iterate
$$
 R\longmapsto(1-XR^t)^{-1/\gamma}(1-2XR^t)^{-1/\gamma}
$$
from 1. Coefficients are nonnegative and stabilize through degree $i$ after $i$ iterations. Each positive degree has a positive contribution already from the constant coefficient of the argument. At $X_0=1/(16(t+1))$, if $R\le1+1/(t+1)$ then $X_0R^t<3X_0$, so the new value is bounded by $(1-9X_0)^{-1}\le1+1/(t+1)$. This proves the coefficient bound by positivity.

Suppose (10) fails. Then $b\ge8$ and
$$
 (J+2)b\le4b+2t+3<(2t+1)(b-1)+2b<\alpha,
$$
by $t\ge2$ and $p\ge T-1$. With $\delta=\sigma(-1)^t$ and $R_i$ the truncation through degree $i$, we have for $i=J,J+1$
$$
 p\equiv-R_i(-\delta T)\bmod T^{i+1}.
$$
Indeed both are odd roots of $f$ modulo $T^{i+1}$ by (8) and the power series equation. The denominators are odd, and the odd root is unique since $f'$ is odd at odd arguments. Starting from 1 modulo 2, exactly one of the two lifts gives a root at each next power of two.

Put $D=\gamma^{2(J+1)}$. All $D c_i$ for $0\le i\le J+1$ (with $c_0=1$) are positive integers below $T/4$ by the coefficient bound and the assumed failure of (10). Since $p<T^J$, the integer $D(p+R_J(-\delta T))$ has absolute value below $T^{J+1}$ by a geometric sum. Thus it vanishes. The congruence with $i=J+1$ would give $T\mid D c_{J+1}$, a contradiction.

For fixed $t,\gamma$, the loop in $b$ can stop as soon as $U_*<b$ or (10) fails. In the former case the offending upper bound has slope less than one before rounding, since a slope of at least one cannot give a value below $b$. In the latter case $J$ is nonincreasing in $b$, by $\lceil\lceil z\rceil/b\rceil=\lceil z/b\rceil$ for integral $b\ge1$ and the positive intercepts of the unrounded bounds.

The C++ companion uses (9) with $\log_2 p>3/2$ as a further necessary test when $\gamma\ge3$. It uses
$$
 n_* = U_* + \begin{cases}0&t<34,\\32&t\ge34.\end{cases}
$$
The bound $n_*\le \tfrac32(2t+\gamma)+2b<\alpha$ follows from $U_*\le2t+3+b$, $t\ge2$, and is checked separately in the program. For each sign compute the unique odd residue of $f(P)=0\bmod 2^{n_*}$ by Newton lifting. Each lift doubles the number of valid bits up to the target, and the program checks the final substitution. Since $p<2^{U_*}$, this leaves at most one integer $p$ to test. The checker first verifies $p\ge3$ and $b=v_2(p+1)$. For large integers it can reject by the additional necessary congruence $2^a\mid f(p)$ with $a=\min((2t+\gamma)d'+2b,2d'+64)$, $d'=\lfloor\log_2 p\rfloor$. In all other surviving cases it evaluates (8) exactly and counts the set bits. No primality testing is needed.

The four runs gave the following totals. All roots in the table include both signs. The final column counts residues sent to the testing routine before checking the valuation of $p+1$.

| $t$ | Direct checks for $h=0$ | Lifted roots | Maximum $b$ for lifts | Maximum $n_*$ | Residues below $2^{U_*}$ |
|---|---:|---:|---:|---:|---:|
| 1 through 1000 | 8616 | 904604 | 184 | 2219 | 5079 |
| 1001 through 2000 | 0 | 1864232 | 266 | 4301 | 1235 |
| 2001 through 2500 | 0 | 1202164 | 306 | 5341 | 537 |
| 2501 through 2999 | 0 | 1359752 | 333 | 6366 | 508 |

None passed the test for (8). This finishes the remaining case. Thus **for any two adjacent integral ratios their difference must have at least two distinct odd prime factors**. $\square$


### If the endpoint ratios are integral, their difference has two odd primes

**Theorem.** Suppose $x\mid y$ and $x+2\mid y+2$. Then the difference between these two integer ratios has at least two distinct odd prime factors, whether or not $x+1\mid y+1$.

For even starts the two primes from $x+1$ already suffice. For odd starts use $m=x+1$, $n=y+1$ and put $\lambda=d/(m^2-1)$. The endpoints are coprime, so $\lambda$ is integral. Also $8\mid\lambda$ by §2. The difference between the ratios is $2\lambda$. The endpoint ratios, with $\sigma\in\{-1,1\}$, are
$$
 C_\sigma=\frac{n+\sigma}{m+\sigma}=1+\lambda(m-\sigma).
$$
If $\lambda$ has at most one odd prime factor, §1 forces
$$
 \lambda=2^b p^j,\qquad m=2^a p^t,\quad
 n=2^{a'}p^{t'}
$$
with $p$ odd prime and all displayed exponents positive. Indeed every prime of $m$ divides $d$ and is coprime to $m^2-1$.

**The nonintegral middle ratio.** Opposite changes in the two valuations give $\gcd(m,n)=\lambda$. Set $m=\lambda B$, $n=\lambda A$, so that $A=m^2+B-1$.

If $B=2^\beta$ and $A=p^\alpha$, then $p\mid B-1$ and $\beta\ge2$. Since $p^\alpha\equiv-1\bmod B$, $\alpha$ is odd and $p\equiv-1\bmod B$ by factoring the sum of odd powers. Thus $p=B-1$, and $A=m^2+p$ has valuation one at $p$ despite exceeding $p$, impossible.

If $B=p^\beta$ and $A=2^\alpha$, then $m^2<A<(m+1)^2$, so $\alpha$ is odd and at least 3. For any prime $q\mid C_\sigma$ we have $q$ odd, $m\equiv n\equiv-\sigma\bmod q$ and
$$
 2\lambda\equiv\sigma,\qquad B\equiv A\equiv-2\bmod q.
$$
In particular $2^{\alpha-1}\equiv-1\bmod q$. Write $o_q(z)$ for the multiplicative order of $z$ modulo $q$ and $h=1+v_2(\alpha-1)\ge2$. Then
$$
 v_2(o_q(2))=h,\qquad v_2(o_q(p))=h+v_2(\beta),
$$
by $p^\beta\equiv2^\alpha$ and oddness of $\alpha$. But $p^j\equiv\sigma 2^{-b-1}$, whose order has 2-part at most $2^h$. Hence $j=2^{v_2(\beta)}j_0$ with $j_0$ integral. Writing $\beta=2^{v_2(\beta)}\beta_0$ and raising $2\lambda\equiv\sigma$ to the odd exponent $\beta_0$ gives
$$
 2^{(b+1)\beta_0+\alpha j_0}\equiv\sigma\bmod q.
$$
The fixed exponent on the left would have to be divisible by $2^h$ for $\sigma=1$ and have valuation $h-1$ for $\sigma=-1$. Both multipliers exceed 1, so both signs occur. This is impossible.

**The integral middle ratio.** Set $A=n/m$ and $M=\lambda/m$. Then $A=1+M(m^2-1)$, with $M$ integral and $M>1$ by §4. Since $A,M$ are coprime and have no primes outside $\{2,p\}$, each is a power of one of these two primes. In either case $A=w^2$ for a positive integer $w>m$.

* If $M=p^\gamma$ and $A=2^\alpha$, then $3\mid M(m^2-1)$ (use $p=3$ or $3\nmid m$). Thus $\alpha$ is even.
* If $M=2^\gamma$ and $A=p^\alpha$, we have $p^{2t}\mid M-1$ since $A>m^2$. In particular $\gamma\ge4$. The congruence $p^\alpha\equiv1\bmod M$ with odd $\alpha$ would force $p\equiv1\bmod M$, impossible as $p^2\le M-1$.

In fact $\gamma$ must be odd in both cases. If $\gamma$ is even and $M$ is odd, then $M\mid w^2-1$ implies $M\le w+1$, since $M$ is an odd prime power. Yet $(m\sqrt M)^2-w^2=M-1$ would be at least $2w+1$. If $\gamma$ is even and $M$ is even, $M/2$ divides one of $w-1,w+1$, so $M-1\le 2w+1$. Equality would force $m\sqrt M=w+1=M/2$, impossible since $p\mid m$.

Suppose first $M=p^\gamma$ with $\gamma$ odd. Since $w$ is a power of two greater than $m$, $D=(M-1)/2^{2a}$ is an odd positive integer and $z=w/2^a$ is even. We obtain two representations by a norm,
$$
 z^2+D=p^{\gamma+2t},\qquad 1+2^{2a}D=p^\gamma.
$$
Here $D\ne1$ since otherwise $z^2=p^{\gamma+2t}-1$ has an odd factor greater than one from the sum of an odd number of powers of $p$. Put $H^2=-D$. Choose $\tau=\pm1$ so $z\equiv1/(\tau 2^a)\bmod p$, possible by the norm equations. The two elements $z+H$, $1+\tau 2^a H$ are proportional modulo $p$ and both have zero norm modulo $p$. Raising to powers $\gamma$ and $\gamma+2t$, respectively, gives elements of equal norm $p^{\gamma(\gamma+2t)}$ still proportional modulo $p$ with both coefficients nonzero there. Indeed if an element $s+vH$ has zero norm modulo $p$, its square is $2s(s+vH)$ modulo $p$.

For clarity, if $s+vH$ and $l+hH$ are the resulting elements of common norm $N$, then $(hs-vl)(hs+vl)=(h^2-v^2)N$. The second factor is a unit at $p$, so $N\mid hs-vl$. Also $N\mid sl+Dvh$ by multiplying by $h$ and using the norm of $l+hH$. Thus the quotient lies in $\mathbb Z[H]$ and has norm 1, so equals $\pm1$. This is impossible modulo 2 since $(z+H)^\gamma$ reduces to $H$, while $(1+\tau 2^a H)^{\gamma+2t}$ reduces to 1 in the free rank-two ring.

Finally suppose $M=2^\gamma$ with $\gamma$ odd. Put $D=(M-1)/p^{2t}$ and $z=w/p^t$. Now $D\equiv7\bmod8$, $p\mid z$ since $w>m$ is a power of $p$, and
$$
 z^2+D=2^{\gamma+2a},\qquad 1+p^{2t}D=2^\gamma .
$$
Put $H^2=-D$. In $\mathbb Z[(1+H)/2]$, choose signs so $z\equiv\tau p^t\equiv 1\bmod4$ with $\tau=\pm1$. Then $(z+H)/2$ and $(1+\tau p^tH)/2$ both reduce modulo 2 to the idempotent $(1+H)/2$. Their norms are $2^{\gamma+2a-2}$ and $2^{\gamma-2}$. Raising them to the opposite exponents makes their norms equal while preserving the same nonzero reduction. The even-prime norm calculation at the end of this section shows that the resulting powers differ at most by a sign. But modulo $p$ the first power has zero real coefficient, since $\gamma-2$ is odd and $p\mid z$, whereas the second is a nonzero scalar. This contradiction completes the proof. $\square$

### A prime power next to the difference

**Proposition.** Suppose $t=k+\varepsilon$ is a prime power, with $\varepsilon\in\{1,-1\}$. The corresponding multiplier ($a$ for $+1$ and $b$ for $-1$) is $t^r$, with $r\ge2$ and $r$ even in the second case. Necessarily
$$
 r\not\equiv2\bmod6.
$$
Denote the input at that multiplier by $W$, and write the missing input and output as $U=W+\varepsilon c$ and $V=t^r W+\varepsilon c$ with $c\in\{2,-1\}$. Put $\delta=r+c-1$. Then
$$
 \gcd(U,V)\mid2\delta.
$$
In fact $\delta$ must be divisible by either two distinct odd primes or by 4 and an odd prime. In particular $\delta\ge12$, so $r\ge11$ for $c=2$ and $r\ge14$ for $c=-1$.

**Proof.** If $t=p^j$, the order of $p$ modulo $k$ is $j$ or $2j$ according to the sign. No smaller positive exponent than $j$ can reach either sign since $p^{j-1}\le(k+1)/2<k-1$. The corresponding multiplier is a power of $p$ congruent to 1 modulo $k$, greater than $t$. This proves the assertions about $t^r$.

Write $z=1+\varepsilon k=\varepsilon t$ and $S=1+z+\cdots+z^{r-1}$. Thus $z^r=t^r$, $W=\varepsilon(S-1)$ and the other multiplier is
$$
 P=z^r-z+1,\qquad\operatorname{rad}(P)\mid\gcd(|z-2|,2^r-1).
$$
Indeed its primes divide $|z-2|$ by the two-divisibility reduction. If $r\equiv2\bmod6$, then $z^2-z+1\mid P$ since $z^6\equiv1\bmod (z^2-z+1)$. Its only possible prime would be 3, by substituting $z\equiv2$ at any such prime. But $v_3(z^2-z+1)\le1$ by writing $z=-1+3j$ when $3\mid z^2-z+1$. The factor exceeds 3, a contradiction.

Since $U$ is either $X-1$ or $X+2$, $\gcd(U,X(X+1))\mid2$. Hence
$$
 \gcd(U,V)=\gcd(U,kX(X+1))\mid 2\gcd(U,k)=2\gcd(\delta,k)
$$
by $U=\varepsilon(S+c-1)\equiv\varepsilon\delta\bmod k$.

If $4\mid\delta$, at least one odd prime is necessary by §1. Suppose $4\nmid\delta$. If $U$ is odd we need two odd primes by §1. If $U$ is even we claim $v_2(U)=v_2(V)=1$. For odd $k$ we have $4\mid t$ and $4\mid W$ since $t$ is an even prime power at least 4. Thus $c=2$ and the claim follows. For even $k$ we have $2\mid\delta$, so $\delta\equiv2\bmod4$ and $r\equiv1$ or $0\bmod4$. Hence
$$
 S\equiv r+\varepsilon k\binom r2\equiv r\bmod4,
$$
and $V-U=kX(X+1)\equiv0\bmod4$. This proves the claim. By the equal-residue case of §2 this endpoint must have at least two odd primes. All its odd primes divide $\delta$. $\square$

### A norm obstruction even without the missing shift

**Lemma.** If $k\ge5$, $k+1$ is a prime power and the two adjacent matches hold with integral $a,b$, then $b$ cannot be a square. Consequently $k+1,k-1$ cannot both be prime powers.

Suppose $k+1=t=p^j$, $a=t^r$, $b=u^2$. We have $u^2+k=t^r$ and $u$ is odd since $t^r-t+1$ is odd. If $t^r$ were a square, consecutive squares ending at $t^r$ would be separated by $2t^{r/2}-1>k$. Thus both $r$ and $j$ are odd.

Let $H^2=-k$. For odd $p$ choose the sign of $u$ so $u\equiv1\bmod p$. Write $(1+H)^r=v+wH$. Both $v$ and $w$ are $2^{r-1}\bmod p$ since $H^2\equiv1\bmod p$. Equality of the norms gives
$$
 (wu-v)(wu+v)=(w^2-1)t^r.
$$
As $p\nmid wu+v$, it follows that $t^r\mid wu-v$. Thus $(u+H)(v-wH)/t^r$ lies in $\mathbb Z[H]$ since its real numerator $uv+kw$ is also divisible by $t^r$ (use $u^2+k=t^r$). It has norm one, so $u+H=\pm(1+H)^r$.

For $p=2$ we have $j\ge3$. Choose $u\equiv1\bmod4$ by its sign and put $\beta=(1+H)/2$, $\alpha=(u+H)/2$ in $\mathbb Z[\beta]$. We have $\beta^2=\beta-2^{j-2}$. Set $F=j-2$, $L=jr-2$, both odd. The elements $\alpha^F=s+v\beta$, $\beta^L=w+h\beta$ have equal norm $2^{FL}$ and both reduce to $\beta$ modulo 2. Here $s,w$ are even and $v,h$ odd. Using $N(s+v\beta)=s^2+sv+2^Fv^2$ gives
$$
 (hs-vw)(hs+vw+hv)=(h^2-v^2)2^{FL}.
$$
The second factor is odd, so $2^{FL}\mid hs-vw$. The coefficient of $\beta$ in $\alpha^F\overline{\beta^L}$ is thus a multiple of $2^{FL}$. The constant coefficient is as well, by subtracting a suitable multiple of $N(\beta^L)$ after multiplying by the odd $h$. Explicitly it is $sw+sh+2^Fvh$, and $h(sw+sh+2^Fvh)-vN(\beta^L)=(hs-vw)(w+h)$. The quotient $\alpha^F/\beta^L$ is therefore in $\mathbb Z[\beta]$ and has norm one. Since $k\ge7$, the only possibilities are $\pm1$.

Finally take any prime $q\mid u$. It is odd and divides $k-1$. Work coefficientwise in $\mathbb F_q[H]/(H^2+1)$, where $H^2=-k$ reduces to $-1$. In either case above the left side, $u+H$ or $\alpha^F$, has zero real coefficient. The right side is up to sign a power of two times an odd power of $1+H$ (negative powers of 2 are allowed). Its real coefficient is nonzero because $(1+H)^2=2H$ there. Contradiction. If $k-1$ were also a prime power, the order argument already used would make $b$ a square. $\square$
## 6. The conditional result and the December releases

A hypothetical pair gives a coprime positive sum
$$
 1+y(y+2)=(y+1)^2,\qquad
 \operatorname{rad}\big(y(y+2)(y+1)^2\big)=R\mid d<y.
$$
Thus $c=(y+1)^2>R^2$. Even the special assertion $c\le R^2$ on these triples would suffice.

[Shorey and Tijdeman, §9, equations (21)–(22) and Theorem 9.1](https://arxiv.org/pdf/1612.05438#page=13) assume Baker's explicit conjecture. For a coprime positive sum $a+b=c$ with $R=\operatorname{rad}(abc)$ and $\omega=\omega(abc)$ this says
$$
 c<\frac65 R\,\frac{(\log R)^\omega}{\omega!}.
$$
They invoke Laishram and Shorey's consequence $c<R^{7/4}$. The contradiction for (1) is valid under that hypothesis.

The classical statement instead allows $c\le K_\epsilon R^{1+\epsilon}$ for each $\epsilon>0$. Taking $0<\epsilon<1$ would give $y^{1-\epsilon}<K_\epsilon$, hence finiteness. Equivalently, the exceptional-triples version with $\epsilon=1$ makes the set of possible $c$ finite. Neither inference establishes that the set is empty.

The [December 7 announcement and statements-only archive](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/alpoge-statements.pdf) attributed to Alpöge and a collaborator must be distinguished from the separate [December 12 OpenAI release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md). Statements alone supply no proof. For the latter release I inspected the following at commit 0a7d702ba75d.

* The [December 11 manuscript, Theorem A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L124-L138) gives $c\le\max\{T_6(10^{15}(1+\lceil1/\epsilon\rceil)),R^{1+\epsilon}\}$ with $T_0(t)=t$ and $T_{j+1}(t)=2^{T_j(t)}$. At $\epsilon=1$ this leaves $c\le T_6(2\cdot10^{15})$.
* The [classical Lean statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean) includes finiteness and the unspecified multiplier. The [effective Lean declarations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean) have their own [constants](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Statement.lean). An algorithm to compute the least multiplier does not supply its numerical value without further work.
* The sharper direct specialization uses the checked statement [Effective.log_radical_bound](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/EffectiveABC.lean#L15-L59). Set $\eta=64000/128001$, $s=2^{128001}$, $k=2^{s^{50}}$, and $T=2^{k^3}$. Here $0<\eta<1/2$ and $\lceil64000/\eta\rceil=128001$, the least possible integer in the indicated open range. If $\log c\ge T$, the statement implies $\log R>(1-\eta)\log c>\tfrac12\log c$. In (1) we have $\log R<\log(y+1)=\tfrac12\log c$, a contradiction. Hence a witness must satisfy
  $$
  y+1<\exp(T/2).
  $$
  The linked comparator file specifies what was checked. Its proof placeholders are part of the comparison target. The proof code is in the OAI directory linked above.
* The [independent MIT-hosted verification report](https://math.mit.edu/~drew/abc/) records passing checks for ClassicalABC and EffectiveABC. The comparator mismatch it reports concerns MinimalFourTermException, a different statement. This is a report of external checks of the Lean declarations. I did not rebuild the formalizations or verify the entire written proofs. Neither the manuscript bound nor the checked statements supply the uniform numerical inequality used in Theorem 9.1.

## 7. Known examples and the limits of the computation

The standard Benelux family has $u=2^k-2$, $v=2^k u$ for $k\ge2$. At shift two $u+2$ is a power of two, whereas $v+2=2(2^{k-1}u+1)$ has an odd factor greater than one. For the doubled pair $(2u,2v)$ put $z=u+1$. Then $v+1=z^2$ and the middle entries are $2z-1,2z^2-1$, coprime by the identity in §2. This excludes every member of the doubled family, even though its two endpoints match. For $(75,1215)$ the third entries $77,1217$ are coprime. For its double $(150,2430)$ the middle entries $151,2431$ are coprime.

[Chowdhury's coverage ledger](https://github.com/saajidchowdhury/erdos-850/blob/6a8d9b11e92fa9b4fd4666a0f19117096a27a1bf/certificates/coverage.md) reports no solution for $y\le5{,}876{,}736{,}000{,}002$ and separately none for $2\le x\le1{,}455{,}010{,}000{,}000$ and $y\le10^{38}$. The separate island above the latter prefix does not fill its gap. The [paper](https://github.com/saajidchowdhury/erdos-850/blob/6a8d9b11e92fa9b4fd4666a0f19117096a27a1bf/paper.tex) also reports the exclusion $M\le300$ for the divisible case. A separate [November computational draft](https://research.muzz.in/erdos-woods/) reports that no $y\le10^{19}$ even satisfies $\operatorname{rad}(y(y+1)(y+2))<y$ after correcting its even-case factor and bounded radical routine. These coverage statements are credited to their sources. I did not rerun those scans.

The Python companion checker tests the residue table, signed polynomial and norm identities, elementary recurrences, and exact two-shift examples, including the 36 pairs in the [gap-two catalogue](https://github.com/saajidchowdhury/erdos-850/blob/6a8d9b11e92fa9b4fd4666a0f19117096a27a1bf/hits/gaptwo.csv). For the proof of §5 it also verifies the two binary digit bounds and exhausts 54 possible exponents for (7). The SHA-256 of the 13,000,001 ASCII digits, including the leading 1 with no binary point or newline, is `8cf41f54903fa9ade53e7cf4d5f031158e2c78fd25316a19b1edc8651adb5245`. I obtained the same digits separately with GMP integer square root. The checker does not search an interval of starts or partners. Run it with Python 3.10 or later, with assertions enabled.

The additional C++17 checker verifies the last odd-prime multiplier case of §5. It uses GMP and GMPXX with an unsigned long of at least 64 bits, with assertions enabled. Compile and run locally, with header and library paths adjusted for the local installation if needed.

```sh
c++ -O3 -std=c++17 Erdos850-ThreeShift-Reciprocity-Pell-20261213-6b09abbd.cpp -lgmpxx -lgmp -o check850
./check850
```

Two optional integer arguments give the inclusive range of $t$ for separate runs. The four ranges in §5 together check all 5,330,752 roots and 8,616 small cases. SHA-256 of the source used for those runs is `97c7a156367c3a460cc8495afc0f5fb36124b053f8cd101b0fd810e9a9c278b9`.

## 8. Remaining gap

The simultaneous support and unit conditions (2) are still unbounded by any *usable* universal search limit here. In particular, the residual case with six or more primes, pairwise coprime exponent changes and several nontrivial denominators is not covered by the divisible-case obstruction. Even in that case of divisibility, $H$ may have many prime factors. I have neither a fully factored witness nor an unconditional nonexistence proof.
