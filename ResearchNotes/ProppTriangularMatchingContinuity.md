# Odd parts of triangular matching numbers are 2-adically continuous

*13 December 2026. The continuity argument is independent of computation. The sharper least-period statement uses a bounded certificate. An independent AI reviewer audited the argument and reproduced the certificate; it has not been formally verified or peer-reviewed.*

## 1. Result and indexing

Let $P(n)$ count perfect matchings of the triangle with rows of $1,2,\ldots,n$ vertices. In row $r$, vertex $i$ is adjacent to its horizontal neighbors and to vertices $i,i+1$ in row $r+1$ when present. Count the empty graph once. With the zero-based indexing of [OEIS A071093](https://oeis.org/A071093), put

$$
A(2m)=P(4m),\qquad A(2m+1)=P(4m+3),\qquad
u(k)=2^{-\lceil k/2\rceil}A(k).
$$

The exponent is the exact valuation, as in the [earlier valuation proof](ProppTriangularMatchingValuation.md). Thus $u$ is the sequence of odd parts. [Propp, *Integers* 23 (2023), A30, §6, printed p. 11](https://math.colgate.edu/~integers/x30/x30.pdf#page=11) suggests 2-adic continuity and gives dependence modulo 16 on the index modulo 16 as an example. A shift from zero-based to one-based term numbering does not change any period. For admissible side length $n$, the zero-based sequence index is $k=\lfloor n/2\rfloor$, and the exponent is $\lfloor(n+1)/4\rfloor=\lceil k/2\rceil=\lfloor(k+1)/2\rfloor$. An eight-term shift corresponds to increasing the side length by sixteen.

**Theorem 1.** Write $f_e(m)=u(2m+e)$ for $e=0,1$. For every $a\ge1$, each $f_e$ agrees modulo $2^a$, for every $m\ge0$, with a rational polynomial of degree at most $17(a-1)$ taking values in $\mathbb Z_2$ on the nonnegative integers. In particular, with $\Delta f(m)=f(m+1)-f(m)$,

$$
v_2(\Delta^j f_e(m))\ \ge\ \lceil j/17\rceil\qquad (j\ge1,\ m\ge0).
\tag{1}
$$

Consequently $u$ extends uniquely and continuously to $\mathbb Z_2$. Without any finite check, $2^{a+4}$ is a period modulo $2^a$ for every $a\ge1$. In fact the extension is locally analytic.

**Theorem 2.** The least positive period of $u$ modulo $2^a$ is

$$
\begin{cases}
1 & a=1,\\
8 & 2\le a\le4,\\
2^{a-1} & a\ge5 .
\end{cases}
$$

In particular the repeating block modulo 16, starting at $k=0$, is
$1,1,3,5,3,5,1,1$. The [verifier](check-propp-a071093-continuity.cpp) supplies the finite assertions used only in §8.

### Proof strategy

Introduce an integral skew matrix $K(z)$ with the physical signs at $z=2$. At $z=0$ the row recurrence factors and its kernel has a simple basis. After removing the mandatory power of $z$, the Pfaffian has **integer** coefficients. This is what permits truncation at any fixed precision.

We compute those coefficients through a boundary of size $n$. Reflection separates the boundary into symmetric and antisymmetric parts. A second formal parameter measures the difference of the remaining skew form from a fixed one invertible modulo 2. At each fixed order we need sums of polynomial weights over ordered indices. Consecutive blocks can share an endpoint. Section 6 proves that the corresponding correction vanishes at the missing endpoint. This gives polynomial agreement all the way to $m=0$.

## 2. A deformation with an integral kernel

Throughout a branch set $n=4m$ or $4m+3$, $h=\lfloor n/2\rfloor$, $d=\lceil n/2\rceil$. Thus $d$ is even. Order the vertices row by row from top to bottom and from left to right. Write $b_r=1-z[r\text{ even}]$, using brackets for indicators. Give $K(z)=K_0+zT$ the entries

| Direction from row $r$ | Entry |
|---|---:|
| horizontal, to the right | $b_r$ |
| down to the same position | $1$ |
| down to the next position | $-b_r$ |

Reverse directions have opposite entries. At $z=2$, $b_r=(-1)^{r-1}$. The clockwise product of directed entries is $+1$ for both types of triangular face. For one upper vertex the factors are $-b_r,-b_{r+1},-1$. For two upper vertices they are $b_r,1,b_r$. For an even cycle alternating between two perfect matchings, the number of strictly interior vertices is even. If it is $v$ and the boundary length is $b$, the triangulated disk has $3v+b-3$ edges off its boundary, an odd number. Multiplying the face products gives directed product $-1$ on the cycle. The ratio of Pfaffian terms under an alternating flip is minus this cycle product, as seen by ordering the cycle vertices consecutively. Hence all perfect matching terms have the same sign.

For each $r\equiv1\bmod4$ use the edges from the last vertex of row $r$ to the last of row $r+1$, and from the first of row $r+1$ to the first of row $r+2$. Pair everything else horizontally within each row. The two edges have opposite signs and cross once in the linear order. Each even row has an even number of horizontal pairs. This term contributes $+1$, so $\operatorname{Pf}K(2)=P(n)$.

We use the usual identities $\operatorname{Pf}(A)^2=\det A$ and $\operatorname{Pf}(S^t A S)=\det(S)\operatorname{Pf}(A)$ for alternating matrices of even size. The latter follows from the alternating multilinear expansion in the columns of $S$. It also reduces the former to two-by-two blocks by eliminating one nonzero pair at a time.

### Interior solutions

Solve the equations of $K(z)$ above the bottom row. Give one free value at the right end of each row. In the equation at $(r,i)$ the coefficient at $(r+1,i)$ is $1$, so the rest of the next row is determined from right to left. Choose $n$ solution columns $X(z)$ whose right-edge values form a lower unit triangular matrix, with the normalization in §4. At $z=0$ take the right-edge values to be the identity. Let $U(z)$ be the bottom row of the solutions, arranged as an $n$ by $n$ matrix, and let $B(z)$ be their bottom-row defect, i.e. the last $n$ rows of $K(z)X(z)$. Then

$$
\det K(z)=\sigma_n\det B(z),\qquad \sigma_n\in\{1,-1\}.
\tag{2}
$$

Indeed, as new coordinates take all interior equation values followed by the $n$ free parameters. The reconstruction has determinant $\pm1$ by the unit recurrence and the unit triangular change on the right edge. In these coordinates the first equations are the identity and the remaining diagonal block is $B$. The sign is constant in $z$.

At $z=0$, let $p_r(s)$ be the length-$s$ prefix of ones in row $r$. Column $s$ vanishes before row $s$ and in rows $r\ge s$ is

$$
X_{0,s}(r)=p_r(s)-p_r(r-s).
\tag{3}
$$

This follows by substitution, or from the generating function in §4. Subscripts on matrices denote coefficients of $z$. Write $\bar s=n+1-s$, let $L$ be the reversal matrix, and let $E$ have columns $e_s+e_{\bar s}$ for $1\le s\le h$, with the additional column $e_d$ when $n$ is odd. Formula (3) gives

$$
B_0=L-I,\qquad LU_0=U_0,\qquad U_0E=E .
\tag{4}
$$

For example $B_0$ follows by taking the next-row difference with the missing row restored, then negating it. The columns $Y=X_0E$ form an integral basis of the kernel of $K_0$, with bottom values $E$.

### The leading sign

Let $C_n$ be the principal submatrix of $K_0$ on all earlier rows and the first $h$ vertices of the bottom row. For **every** $n$, $\operatorname{Pf}C_n=1$. To see this, apply the same kernel construction to side $n-1$. Replace its last $h$ coordinate vectors by those kernel columns. This change has determinant $(-1)^{\binom h2}$ since on the last $h$ positions their values form the reverse identity. The construction (3)–(4) works at every side, including those with an odd number of vertices. The kernel columns pair to zero with the whole previous triangle. Their pairing with the appended $h$ bottom vertices is upper bidiagonal with diagonal $1$ and superdiagonal $-1$ by the two downward signs. In the resulting Pfaffian the $h$ columns must pair with the $h$ new vertices, giving $(-1)^{\binom h2}$ times the determinant of that bidiagonal matrix. The signs cancel, leaving $\operatorname{Pf}C_{n-1}$. Start with the empty Pfaffian.

At an admissible size take the coordinate vectors indexing $C_n$, followed by the columns of $Y$, as a basis. Its determinant is $(-1)^{\binom d2}=(-1)^{d/2}$. At $z=0$ the final $d$ rows and columns of the transformed form vanish. Every Pfaffian term must therefore use at least $d/2$ factors $z$, with equality only if the last $d$ indices pair among themselves. Thus, putting $D=Y^tTY$,

$$
p_n(z)=z^{-d/2}\operatorname{Pf}K(z)\in\mathbb Z[z],\qquad
p_n(0)=(-1)^{d/2}\operatorname{Pf}D .
\tag{5}
$$

Empty determinants and Pfaffians are 1, and empty traces are 0. These conventions include the even branch at $m=0$.

## 3. The leading form and a convenient inverse modulo 2

First consider $\widehat D=X_0^t T X_0$. For $s<t$,

$$
\widehat D_{st}=N(t)+[t\text{ odd}](2s-t+1),\qquad
N(t)=\left\lfloor\frac{n-1}{2}\right\rfloor
       -\left\lfloor\frac{t-1}{2}\right\rfloor .
\tag{6}
$$

Indeed horizontal terms cancel by reflection in the palindromic rows (3). The only other entries of $T$ are $+1$ down to the next position from even rows. For each even $r$ with $t\le r<n$, the overlap of column $s$ in row $r$ with the shifted column $t$ in the next row is

$$
\min(s,t-1)-\min(r-s,t-1)-\min(s,r-t)+\min(r-s,r-t).
$$

Subtract the same expression with $s,t$ exchanged. The first and last minima contribute $1$ and $0$ respectively. The two mixed contributions cancel because $t\le r-s$ iff $s\le r-t$. At $r=t-1$ the contribution is $2s-r$ if $r$ is even. Earlier rows contribute zero. This proves (6).

Now $D=E^t\widehat D E$. Put $H=D\bmod2$. For paired $s<t$ the entry is $N(t)+N(\bar t)$ modulo 2. For a middle singleton $t=d$ it is $N(d)+N(\bar s)$. Hence

* At $n=4m$, every strict upper entry of $H$ equals 1.
* At $n=4m+3$, $H_{st}=t\bmod2$ for $s<t<d$ and $H_{s,d}=m+1+\lfloor s/2\rfloor\bmod2$.

We need an integral alternating $J$ for which

$$
\operatorname{Pf}J=1,\qquad J D\equiv I\pmod2 .
\tag{7}
$$

Here and below $e_i$ in a $d$-dimensional expression denotes the corresponding coordinate column, and $v\wedge w=vw^t-wv^t$.

For the even branch take every strict upper entry of $J$ equal to 1. The Pfaffian is 1 by the first-row expansion, and $H$ is the sum of the identity and the all-ones matrix, with square $I$ in even size over $\mathbb F_2$.

For the odd branch put $g_i=e_i$ for $i<d$ and **$g_d=2e_d$**. Use

$$
\begin{aligned}
J={}&(g_1+g_2)\wedge\left(\sum_{i=2}^{d-1}g_i+\tfrac12g_d\right)\\
 &+\sum_{j=1}^{m}\left(
 g_{2j}\wedge g_{2j+1}+
 (g_{2j}+g_{2j+1})\wedge g_{2j+2}\right).
\end{aligned}
\tag{8}
$$

The factor 2 permits uniform indexing at the middle vertex later. For $m=0$ this is $e_1\wedge e_2$. For $m>0$ subtract row 1 from row 2 and make the matching column operation. This leaves $e_1\wedge\sum_{i=2}^d e_i$ plus the second line of (8). On deleting 1 and $i$, the second line has one matching, pairing successive surviving positions. In fact the triples $(2j,2j+1,2j+2)$ meet only at their even endpoints. From the left and right ends the pairs are forced up to the deleted position, with the edge skipping that position used if it is odd. This matching has weight 2 unless $i=d$, when it has weight 1. Expansion at 1 gives $1+2\sum_{i=2}^{d-1}(-1)^i=1$.

To check the inverse over $\mathbb F_2$ when $m>0$, let $\mathcal W$ be the span of positions $2,\ldots,d-1$. Both $e_1+e_2$ and $\sum_{i=2}^d e_i$ are $H$-orthogonal to $\mathcal W$, and they pair to 1. For the second vector this follows by summing column $i$ over $2,\ldots,d-1$, obtaining $m+1+\lfloor i/2\rfloor$ modulo 2. On $\mathcal W$, the Pfaffian of any even principal submatrix in increasing index order is the product of the parities of the indices in even list positions. Subtracting the second row from the first and doing the same column operation proves the formula by induction. In particular the full Pfaffian on $\mathcal W$ is 1. The inverse entry at $i<j$ is the Pfaffian after deleting $i,j$ (the signs disappear modulo 2). Indeed the matrix of these minors with zero diagonal multiplies the form to the identity by Pfaffian expansion. Off the diagonal one gets a Pfaffian with two repeated rows and columns. It is nonzero exactly for consecutive indices or for two even indices separated by 2. Indeed the surviving indices strictly between the deletions switch list parity and may contain no odd index. This is precisely the second line of (8) modulo 2. The first line supplies the inverse on the orthogonal two-dimensional summand, proving (7).

It follows from (5) and (7) that $p_n(0)$ is odd. Since $p_n$ is integral, $p_n(2)$ is odd and is exactly $f_e(m)$ on the corresponding branch. This also recovers the valuation without a separate hypothesis.

## 4. Polynomial dependence of the two boundary matrices

We use the following class of $n$ by $n$ matrices on each branch. For fixed parities of $i,s$, an entry is a **sum** of polynomials in $n,i,s$, each possibly multiplied by one comparison of either $i$ with $s$ or $\bar i$ with $s$. We allow $<,=,>$ and their unions. Let $\mathcal C_q$ denote this class with total degree at most $q$. The single-comparison condition is important.

**Summation rules.** Left or right multiplication by $I$ or $L$ preserves $\mathcal C_q$. A product of matrices from $\mathcal C_q,\mathcal C_{q'}$ belongs to $\mathcal C_{q+q'+1}$. To see this, expand the entries into summands. The summation index has one cut at $i$ or $\bar i$ and one at $s$ or $\bar s$. Order these two cuts, split off equality and sum on the intervening intervals, separating parities. Their order requires just one of the allowed comparisons. Sums of powers on an interval with fixed endpoint parities are polynomials of degree at most one more, by summing the binomial basis on each progression. The formulas include empty intervals between consecutive cuts by subtraction of equal prefix sums. Likewise the trace of an element of $\mathcal C_q$ is a polynomial in $m$ of degree at most $q+1$. The only additional cut is the middle of the interval, whose position and parity are fixed affine data on either branch. All these rules include $n=0$ with an empty sum.

**Boundary lemma.** There is a unit triangular choice of the right-edge values from §2 for which $U_\ell,B_\ell$ belong to $\mathcal C_{3\ell}$, and their entries are integers.

### The generating function

Use zero-based coordinates $(i,j)$ with row $i+j+1$ and position $i+1$. For seed $s$ let $F=\mathcal F_s(x,y;z)$ generate the entries of the infinite interior solution with monomial $x^iy^j$, and put $f(x)=F(x,0)$, $g(y)=F(0,y)$. Subscripts $\mathrm{ev},\mathrm{od}$ project onto even and odd total degree in the spatial variables. Normalize the right edge by

$$
x(1-x)f(x)+zx^2 f_{\rm od}(x)=x^s(1-x).
\tag{9}
$$

This determines integral coefficients in $\mathbb Z[z]$, starting at $x^{s-1}$ with coefficient 1. The equations are local, so the first $n$ seeds restricted to the first $n$ rows give the required finite solutions.

Define
$$
\mathcal P=(x-y)(1-x)(1-y),\qquad
\mathcal R F=(x^2-y^2-x^2y)F_{\rm od}+yF_{\rm ev}.
$$
Multiply the generating function of the interior equations by $xy$ to obtain
$$
\mathcal P F+z\mathcal R F=x^s(1-x)-
\bigl(y(1-y)g(y)+zy^2 g_{\rm od}(y)-zy g_{\rm ev}(y)\bigr).
\tag{10}
$$
For instance, the unperturbed shifts yield $x-y+y^2-x^2-xy^2+x^2y=\mathcal P$. The horizontal perturbation gives $(x^2-y^2)F_{\rm od}$ before edge corrections. The outgoing and incoming diagonal perturbations give $yF_{\rm ev}-x^2y F_{\rm od}$. Removing the two axial boundary series gives (10).

For this fixed seed write $F_\ell=[z^\ell]F$. Evaluating the numerator at $x=y$ fixes its unknown $y$-term. In particular
$$
F_0=\frac{x^s/(1-y)-y^s/(1-x)}{x-y},\qquad
F_\ell=-\frac{\mathcal R F_{\ell-1}}{\mathcal P}+
\frac{y^s\gamma_\ell(y)}{\mathcal P},\qquad
\gamma_\ell(y)=y^{-s}(\mathcal R F_{\ell-1})(y,y)
\quad(\ell\ge1).
\tag{11}
$$
The first identity gives (3). Every $F_\ell$ has total order at least $s-1$ at the origin because earlier rows vanish. Thus $\gamma_\ell$ is regular at 0. The parity projections act by averaging with the simultaneous negation of $x,y$, using a minus sign for the odd part.

### Pole and degree bounds

Here are the details needed to control the coefficients uniformly even when a seed is close to the boundary. Work at a fixed parity of $s$. A separated term will have the form

$$
s^c\,\frac{x^s\ \text{or}\ y^s}{(x-y)^p}\,a(x)b(y),\qquad p\ge1,
\tag{12}
$$

where the two rational functions have denominators $(1-x^2)^u,(1-y^2)^v$ and polynomial numerators. A rational function's degree at infinity means its numerator degree minus its denominator degree. Write $\alpha,\beta$ for those of $a,b$. We will use

$$
\alpha,\beta\le p-1,\qquad \alpha+\beta\le p-2 .
\tag{13}
$$

The terms of $F_0$ have $p=1$, $c=0$, $u+v=1$ and satisfy (13). In applying $-\mathcal R/\mathcal P$ once, split the numerator into monomials and expand the parity projections. This raises $p$ by 1, raises $u+v$ by at most 2, and preserves (13), since the numerator multipliers have individual degrees at most 2 and total degree at most 3, while $(1-x)(1-y)$ is added to the denominator.

We claim that $\gamma_j$ is a polynomial in $s$ on the chosen parity and that its coefficient of $s^c$ is rational in $y$, regular at 0, of degree at infinity at most 1, with denominator dividing $(1-y^2)^{3j-1-c}$. Only $c\le3j-1$ occur. To verify the claim inductively, expand (11) up to $F_{j-1}$. Contributions starting from $F_0$ have $p=j$ and $c+u+v\le 2j-1$. Those starting from the source $y^s\gamma_i/\mathcal P$ for $1\le i<j$ have $p=j-i$ and

$$
c+u+v\le 3i-1+2(j-i).
$$

This source satisfies (13) at $p=1$ because the coefficient of $\gamma_i$ has degree at infinity at most 1. All bounds apply termwise after splitting any polynomial numerators.

To evaluate $y^{-s}\mathcal R F_{j-1}$ at $x=y$, set $x=wy$ and take the constant Laurent coefficient at $w=1$. The sum is regular there by (11) or by cancellation in (10). More explicitly, the numerator over the common denominator vanishes to the required order along $x=y$ as a formal series at the origin, so also after clearing the polynomial denominators. For a term with pole factor $(w-1)^{-p}$ this operation uses $p$ derivatives. Each derivative can increase the degree in $s$ by at most one when it hits $w^s$, or increase the pole exponent at $y=\pm1$ by at most one when it hits a denominator. Together these costs increase by at most $p$. Either source estimate above now gives $c+\text{pole exponent}\le3j-1$. The factor $y^{-p}$ can temporarily introduce a pole at $y=0$. All negative powers cancel because $\gamma_j$ is regular there for every positive $s$ of the chosen parity and their coefficients are polynomials in $s$. Finally (13) gives degree at infinity at most $(p-2)+3-p=1$ after removing $y^s$. Differentiating in $w$ at 1 preserves that bound, since the leading denominator coefficients at infinity are nonzero there once $(w-1)^{-p}$ has been set aside. This proves the claim.

Consequently $F_\ell$ is a sum of (12) satisfying (13) and

$$
c+u+v+p-2\le 3\ell.
\tag{14}
$$

In fact propagation from $F_0$ has $p=\ell+1$, $c+u+v\le 2\ell+1$. Propagation from the $i$-th source has $p=\ell-i+1$, $c+u+v\le 3i-1+2(\ell-i+1)$.

### Coefficient extraction, including the first rows

For $I,J\ge0$ with $I+J\ge s-1$, expand $(x-y)^{-p}$ in $y/x$. Although the individual terms may have poles at $x=y$, the sum is the original series, and extraction in $\mathbb Q((x))[[y]]$ is valid. Omitting the factor $s^c$, a term with $x^s$ contributes

$$
\sum_{k\ge0}\binom{k+p-1}{p-1} a_{I-s+p+k} b_{J-k},
\tag{15}
$$

where $a_t,b_t$ are Taylor coefficients and zero for $t<0$. For $y^s$ the subscripts are $I+p+k,J-s-k$. Split $a,b$ into a polynomial part and a proper fraction. On nonnegative arguments a proper fraction contributes a polynomial on each parity of degree at most $u-1$ or $v-1$ respectively, by partial fractions at $1,-1$. A polynomial part contributes individual point masses at exponents $\le p-1$ by (13). Two such masses cannot contribute simultaneously, since their exponents sum to at most $p-2$ while $I+J-s+p\ge p-1$.

In (15), for two proper fractions use $0\le k\le J$ if $I\ge s$ and $s-I-p\le k\le J$ if $I<s$. The latter lower endpoint can be negative, but it is at least $1-p$, and the binomial polynomial vanishes at $1-p,\ldots,-1$. If $a$ supplies a mass at $d_0$, the only candidate is $k=s-I-p+d_0$. It is absent for $I\ge s$, and otherwise lies between $1-p$ and $J$. If $b$ supplies a mass at $d_0$, use $k=J-d_0\ge1-p$. Then the other index $I+J-s+p-d_0$ is nonnegative. Thus only the comparison of $I$ with $s$ is needed.

For the $y^s$ term the sum is empty when $J<s$. Otherwise use $0\le k\le J-s$. A mass from $a$ cannot contribute, and a mass from $b$ at $d_0$ gives $k=J-s-d_0\ge1-p$ with nonnegative other index. Again the same binomial zeros handle the extension. Only the comparison of $J$ with $s$ is needed here.

The degree cost for the two proper fractions is $c+(u-1)+(v-1)+(p-1)+1$, including summation. A single mass removes both a proper fraction and the summation, giving at most the same bound $c+u+v+p-2$. After fixing parities all interval sums have polynomial endpoints as above. Finally

$$
\begin{aligned}
U_{is}&=[x^{i-1}y^{n-i}]\mathcal F_s,\\
B_{is}&=-[x^{i-1}y^{n+1-i}]\mathcal F_s
       +b_n[x^iy^{n-i}]\mathcal F_s .
\end{aligned}
\tag{16}
$$

The latter follows by negating the contribution of the missing next row. Each extraction satisfies $I+J\ge s-1$. The cuts at $i-1$ or $i$ against $s$ are $i\le s$ or $i<s$, and those at $n-i$ or $n+1-i$ are $\bar i\le s$ or $\bar i<s$. Equations (14)–(16) prove the boundary lemma. Integrality follows directly from (9) and the row recurrence.

## 5. A skew form on the symmetric boundary

Put $\Pi_\pm=(I\pm L)/2$ and, working over formal power series over $\mathbb Q$, define

$$
W=\Pi_-B+\Pi_+U,\quad V=W W_0^{-1}-I,\quad
C=\Pi_+ B W^{-1}\Pi_+,\quad R=z^{-1}E^t C E .
\tag{17}
$$

The constant term of $W$ acts by the identity on symmetric inputs and has antisymmetric component $-2I$ on antisymmetric inputs. In fact (4) gives

$$
W_0=L-I+U_0,\quad W_0^{-1}=(L+U_0)/2,\quad
\det W_0=(-2)^h,\quad W_0^{-1}E=E .
\tag{18}
$$

For symmetric data $q$, the solution with seed vector $W^{-1}q$ has symmetric bottom value component $q$ and symmetric defect $Cq$. This follows by applying $\Pi_+$ and $\Pi_-$ to (17). For symmetric $q,q'$ the pairing of their two full solutions under $K(z)$ is therefore $q^t Cq'$, as only the bottom rows of the second defect remain and that defect is symmetric. Thus $C$ is skew, and $C_0=0$ since $\Pi_+B_0=0$. Differentiating this pairing at $z=0$ on the columns of $E$ yields $R_0=D$, because the leading solutions $Y$ are in the kernel of $K_0$.

The antisymmetric output of $B W^{-1}$ is exactly the antisymmetric input, and its symmetric-to-symmetric block is $C$ on the symmetric space. In the basis $E$ the latter has matrix $(E^tE)^{-1}zR$. Since $\det(E^tE)=2^h$, this proves

$$
\det B=\det W\cdot z^d\det R/2^h.
\tag{19}
$$

Comparing the nonzero leading coefficients in (2), (5) and (19) gives $\sigma_n=(-1)^h$. Take the formal square root with constant term 1 in

$$
G(z)=\sqrt{\det(I+V(z))}.
$$

The same identities, including the sign in (5), give

$$
p_n(z)=G(z)(-1)^{d/2}\operatorname{Pf}R(z).
\tag{20}
$$

Only the polynomial $p_n$ will be evaluated at 2. No convergence of either factor on the right at 2 is required.

### Bounds for the two factors

For $i\ge1$, $V_i=W_i W_0^{-1}$ lies in $\mathcal C_{3i+1}$ by §4. Its entries have valuation at least $-2$ by (17)–(18). For a matrix $M$ of positive formal order we use

$$
\sqrt{\det(I+M)}
=\exp\left(\frac12\sum_{r\ge1}\frac{(-1)^{r+1}}r
       \operatorname{tr}(M^r)\right).
\tag{21}
$$

This formal identity follows, for example, by differentiating with an extra scalar multiplying $M$ and comparing the constant terms. A trace of $r$ positive-order factors of $V$ of total order $c$ has degree at most $3c+2r$ in $m$, including matrix products and the trace sum. It follows from (21) that

$$
\deg_m G_c\le5c,\qquad v_2(G_c)\ge-4c .
\tag{22}
$$

For the valuation, first expand $\det(I+V)-1$. Its coefficient of order $c$ has valuation at least $-2c$ since it involves at most $c$ positive-order factors. In the scalar binomial expansion of the square root, $v_2\binom{1/2}{j}\ge-2j$, and only $j\le c$ contributes.

For $R_\ell$ expand $W^{-1}=W_0^{-1}(I+V)^{-1}$ in (17). Before the two factors $E^t,E$ the terms are, up to signs,

$$
B_i W_0^{-1} W_{j_1} W_0^{-1}\cdots W_{j_r} W_0^{-1},
\qquad i+\sum j_s=\ell+1,\quad i,j_s\ge1 .
\tag{23}
$$

Here $E^tB_0=0$, and the final $W_0^{-1}$ disappears against $E$. Thus the matrix between $E^t,E$ is in $\mathcal C_{3(\ell+1)+2r}$ and has entries of valuation at least $-2r$, using $r$ factors each of $W_{j_s}$ and $W_0^{-1}$ and $r\le\ell$. After summing the terms at fixed order we may replace the intervening matrix by its skew part $(M-M^t)/2$ without changing $R_\ell$. Transposition preserves the class, and we use the valuation bound from **before** this replacement.

In summary $v_2(R_\ell)\ge-2\ell$ entrywise, and we have

$$
R_\ell=E^t M_\ell E,\qquad M_\ell^t=-M_\ell,\qquad
M_\ell\in\mathcal C_{\delta_\ell},\qquad
\delta_0=1,\quad \delta_\ell=5\ell+3\ \ (\ell\ge1).
\tag{24}
$$

For $\ell=0$ the improved degree uses $M_0=\widehat D$ from (6).

## 6. Traces at the middle and the endpoints

We prove that for $r\ge1$ and $b=\ell_1+\cdots+\ell_r$,

$$
\operatorname{tr}(J R_{\ell_1} J R_{\ell_2}\cdots J R_{\ell_r})
\quad\text{is a polynomial in }m\text{ of degree at most }3r+7b
\quad\text{for every }m\ge0 .
\tag{25}
$$

For the even branch the trace has at most $2r$ indices. Arrange the $2m$ possible positions in pairs $(2j-1,2j)$ for $1\le j\le m$. Fix the slot in each pair and the weak order of the pair labels. All comparisons in $J$ and in $E^t M_\ell E$ are then determined, including those involving a reflected index. The remaining weight is polynomial of degree at most

$$
\sum_i\delta_{\ell_i}\le r+7b.
\tag{26}
$$

Summing over at most $2r$ distinct ordered labels costs at most $2r$ more degrees. This follows by summing the smallest label first from 1 up to one less than the next, with final upper bound $m$. These sums are polynomial even for $m=0$.

For the odd branch (8) introduces neighboring positions. We give the endpoint argument in detail.

### Folding the entries

For $0\le x\le2m+1$ put $v_x=g_{d-x}$. In particular $v_0=2e_d$. For $\ell\ge0$ put $S_\ell(x,y)=v_x^tR_\ell v_y$. By (24),

$$
S_\ell(x,y)=
\sum_{\epsilon,\eta\in\{-1,1\}}
(M_\ell)_{d+\epsilon x,d+\eta y}.
\tag{27}
$$

This remains literal at zero, since $E v_0=2e_d$ in the full boundary. The matrix is skew in $x,y$. For fixed parities of $x,y$, (27) on $x>y\ge0$ is a single polynomial of degree at most $\delta_\ell$ in $m,x,y$. Indeed each comparison is between $\pm x$ and $\pm y$, and its outcome for $x>y$ holds unchanged when $y=0$. The same statement holds for $y>x\ge0$.

For even $x,y$, the strict-order polynomial on $x>y$ vanishes when evaluated at $x=y=0$, for every $m$. To see this, consider each summand type in the single-comparison definition of $\mathcal C_{\delta_\ell}$. At zero its polynomial factor is independent of both signs in (27). In either strict order there are two positive and two negative differences among the four signed comparisons, and no equalities. Therefore the two strict-order polynomials take the same value at $(0,0)$. By skewness they are negatives there. The skew identity extends as a polynomial identity because the triples of even $x>y\ge0$ and $2m+1\ge x$ form a polynomial uniqueness set, as is seen by varying $m$, then $x$, then $y$ through infinite sets. This proves the vanishing. In particular, agreement at zero holds for the comparison against the fixed endpoint $v_0$ even when the other coordinate drops to 0.

### Summing over consecutive blocks

In (8) the three coordinates for block $j$ become

$$
2l,\quad 2l-1,\quad 2l-2,\qquad l=m+1-j,\quad 1\le l\le m .
$$

The first wedge uses a fixed vector $v_{2m+1}+v_{2m}$ and a sum of $v_{2l},v_{2l-1}$ over $1\le l\le m$ together with $v_0/2$. Regard $2m+1,2m$ as two slots of a fixed last block at label $m+1$. The other fixed endpoint is 0. Each occurrence of $J$ therefore uses at most one free label. Expand the wedges into outer products. Each trace summand is a product of entries (27), times a constant, connecting one slot of each outer product to a slot of the next.

Fix the slots and the weak order of all free labels. For distinct labels $l<l'$ a coordinate in the lower block is strictly smaller than a coordinate in the higher one, except for the possible equality $2l=2l'-2$ when $l'=l+1$. The same rule includes the fixed last block. Inside a block the comparisons are already fixed. A comparison with 0 always uses its strict polynomial when the other slot can be positive, by the vanishing just proved. Two identical coordinates give zero by skewness.

For an exceptional pair of slots, use the strict-order polynomial, plus a correction supported on $l'=l+1$ equal to the negative of that polynomial at the coincident coordinate $2l$. The correction's polynomial factor vanishes at $l=0$ by (27) and the even-coordinate vanishing. This step also handles the last block if $m=0$.

To sum, expand all such corrections and let the distinct free labels be $1\le l_1<\cdots<l_t\le m$, with $l_{t+1}=m+1$. A required adjacency between nonconsecutive labels makes the term zero. Otherwise sum successively from the smallest label up. If the index $l_i$ is not forced to equal $l_{i+1}-1$, use the ordinary polynomial sum on $1,\ldots,l_{i+1}-1$. If it is forced, substitute $l_{i+1}-1$. This substitution is valid even when $l_{i+1}=1$, since the associated correction factor vanishes at $l_i=0$ and did not involve any earlier labels. That is exactly the value of the empty sum. Both operations preserve polynomial dependence, increasing the degree by at most one per label. There are at most $r$ labels in this branch, and (26) applies to the weight. This proves (25) in both branches, including all initial sizes.

## 7. Uniform truncation and the continuous extension

The identity (7) lets us take care of the Pfaffian sign and its precision simultaneously. Set

$$
Q(z,t)=(-1)^{d/2}
 \operatorname{Pf}\bigl(J^{-1}+t(R(z)-J^{-1})\bigr).
$$

Because $J$ is integral with Pfaffian 1 its inverse is integral. Also $\operatorname{Pf}(J^{-1})=(-1)^{d/2}/\operatorname{Pf}J$, by applying the change of basis $J^{-1}$ to $J$. Thus $Q(z,0)=1$ and

$$
Q(z,t)^2=\det(I+t(JR(z)-I)),\qquad
p_n(z)=G(z)Q(z,1).
\tag{28}
$$

The first identity determines the square root formally in $t$, and $Q$ is a polynomial in $t$ at each fixed size. Write $Q_{b,k}=[z^bt^k]Q$. Then

$$
\deg_m Q_{b,k}\le 3k+7b,\qquad v_2(Q_{b,k})\ge k-3b .
\tag{29}
$$

For the degree use (21) with $M=t(JR-I)$. At $t$-order $k$, expand the identity terms in each trace. Across the product of traces there are at most $k$ factors $JR_\ell$, of total $z$-order $b$. A trace consisting entirely of identity terms contributes the dimension $d$, of degree 1, and consumes at least one power of $t$. Thus (25) gives the first bound, including the empty product at $k=0$.

For the valuation use the Pfaffian definition instead. The coefficient of $t^k$ takes $k$ factors from $R-J^{-1}$, with the others integral. At most $b$ of these $k$ factors have positive $z$-order. Together those of positive order have valuation at least $-2b$ by (24). Every order-zero difference is even by (7). This proves the second bound.

We can now truncate **in the original integral polynomial** $p_n(2)$ modulo $2^a$. Keep only $z$-orders $b+c\le a-1$, where $b$ comes from $Q$ and $c$ from $G$. At each such order the contribution

$$
2^{b+c}G_c Q_{b,k}
$$

has valuation at least $k-2b-3c$ by (22) and (29). It therefore suffices to keep $k\le a-1+2b+3c$. This is a fixed finite list for each $a$, independent of $m$. Each retained term is a rational polynomial in $m$ of degree at most

$$
5c+3k+7b\ \le\ 3(a-1)+13b+14c\ \le\ 17(a-1).
$$

Their sum agrees with the odd part modulo $2^a$ on the entire branch. In particular the sum takes values in $\mathbb Z_2$ there, even if an individual summand has a denominator divisible by 2. This proves the polynomial assertion in Theorem 1.

For $j\ge1$ use $a=\lceil j/17\rceil$. The degree is strictly below $j$, so taking $j$ forward differences proves (1) at every starting point. An explicit extension is

$$
u(2x+e)=\sum_{j\ge0}(\Delta^j f_e)(0)\binom{x}{j}
\qquad(x\in\mathbb Z_2).
\tag{30}
$$

The binomial polynomials are $\mathbb Z_2$-valued by continuity from the nonnegative integers. Bound (1) gives uniform convergence, and ordinary binomial inversion recovers the sequence on nonnegative arguments. The two parity classes are open and closed. Thus (30) defines a continuous extension, unique by density.

For an explicit period observe that $\lceil j/17\rceil\ge\lfloor\log_2 j\rfloor-3$. Indeed, at $j=2^t$ this is immediate through $t=5$ and $2^t\ge17(t-3)$ for $t\ge6$. Vandermonde gives

$$
\binom{x+2^s}{j}-\binom{x}{j}
=\sum_{i=1}^{\min(j,2^s)}\binom{2^s}{i}\binom{x}{j-i}.
$$

Since $\binom{2^s}{i}=(2^s/i)\binom{2^s-1}{i-1}$, each summand has valuation at least $s-\lfloor\log_2 j\rfloor$. Together with (1), taking $s=a+3$ gives a period $2^{a+3}$ on each branch, hence $2^{a+4}$ on the original index.

**Local analyticity.** For $1\le j\le32$ the coefficient of $\Delta^j$ in $(1+\Delta)^{32}-1$ has valuation at least $(32-j)/17$. At $j<16$ it has valuation at least 2, at $16\le j<32$ at least 1, and the coefficient at $j=32$ equals 1. Expanding the $i$-th power of this difference operator and using (1) shows that $\Delta^i$ of the function $x\mapsto f_e(32x+r)$ at zero has valuation at least $\lceil32i/17\rceil$ for $0\le r<32$. In the corresponding binomial series the ordinary polynomial coefficients of the $i$-th term have valuation at least $\lceil32i/17\rceil-v_2(i!)$, which tends to infinity. Summing these polynomials therefore gives a power series with coefficients tending to zero in $\mathbb Z_2$, convergent on $\mathbb Z_2$. This describes $u$ analytically on every residue class modulo 64.

## 8. Least periods by a bounded certificate

Only this section uses numerical checks. All bounds on the range checked follow from Theorem 1.

For $e=0,1$ and $r=0,1,2,3$ put $g_{e,r}(x)=f_e(4x+r)$ and $d_i(e,r)=\Delta^i g_{e,r}(0)$. In terms of the unit-step difference on $f_e$, a step of four has difference operator

$$
4\Delta+6\Delta^2+4\Delta^3+\Delta^4 .
$$

In its $i$-th power each contribution of degree $j$ in $\Delta$ has coefficient of valuation at least $(4i-j)/17$, since each of the four summands meets this bound for one factor. Using (1) at $r$ gives

$$
v_2(d_i(e,r))\ge\lceil 4i/17\rceil.
\tag{31}
$$

For $i\ge39$ this is at least $5+\lfloor\log_2 i\rfloor$. Check first $39\le i<64$, then the left endpoint of each dyadic interval starting at 64, where the linear lower bound doubles while the required bound increases by one.

### Finite inputs and how to reproduce them

The [standard C++17 verifier](check-propp-a071093-continuity.cpp) works as follows.

1. Compute the signed Pfaffian directly for $0\le m\le17$ in both branches. These 36 values verify
   $f_0(m)\equiv1+m(m+1)$ and $f_1(m)\equiv1\pmod4$.
   By Theorem 1 at $a=2$, subtracting the indicated polynomial leaves degree at most 17 modulo 4. All its Newton coefficients vanish modulo 4 by these first 18 values per branch. Thus both congruences hold for all $m$.
2. Compute the bottom defect $B(2)$ by the row recurrence for $0\le m\le155$ on both branches. For this calculation one may simply prescribe the identity at the right edge, since changing from (9) has determinant 1. For each pair $s,\bar s$ with $s<\bar s$, replace column $\bar s$ by the sum of the two columns divided by 2, and halve the middle column if present. The divisions are exact by (4) modulo 2. The resulting determinant multiplied by $(-1)^h$ is $u(2m+e)^2$, by (2) and (19). Arithmetic starts modulo 4096, leaving 2048 for the square. The sign modulo 4 from step 1 then determines the odd root modulo 1024, since for two odd integers congruent modulo 4 their sum has valuation 1. This step also agrees with all 36 direct Pfaffians modulo 1024.
3. On each of the eight progressions there are 39 values, sufficient for orders 1 through 38. The table gives valuations at the first three orders, with $\ge10$ meaning zero modulo 1024. Every order from 4 through 38 vanishes modulo 1024 on every progression.

| $e$ | $r$ | $v_2(d_1)$ | $v_2(d_2)$ | $v_2(d_3)$ |
|---:|---:|---:|---:|---:|
| 0 | 0 | 4 | 5 | 8 |
| 0 | 1 | 6 | 5 | 8 |
| 0 | 2 | $\ge10$ | 5 | 8 |
| 0 | 3 | 4 | 5 | 8 |
| 1 | 0 | 4 | 5 | 9 |
| 1 | 1 | 4 | 5 | $\ge10$ |
| 1 | 2 | 8 | 5 | $\ge10$ |
| 1 | 3 | 6 | 5 | 9 |

For the first step the direct alternating elimination moves an odd pivot pair to the front with its permutation sign, multiplies by its pivot, and takes the alternating Schur complement. When there is no odd pair, all remaining entries are even, and dividing the remaining form by two removes one factor of two per remaining pair. The code verifies the valuation and that only one halving is needed. The determinant in step 2 uses only odd pivots. No division by a nonunit is performed on a residue lacking the needed extra bit.

Run from the repository root with a C++17 compiler.

~~~sh
workdir=$(mktemp -d)
c++ -std=c++17 -O3 ResearchNotes/check-propp-a071093-continuity.cpp -o "$workdir/check"
"$workdir/check"
~~~

The program checks all 304 differences, 36 signed comparisons, and the first 13 published counts at its working precision. Its largest side is 623. The published counts are a cross-check only.

An optional [independent Python check](check-propp-a071093-formal.py) tests the formal identities in §§2–7 with exact rational arithmetic. Run it with `python3 -B ResearchNotes/check-propp-a071093-formal.py`. It compares the first five coefficients of $p_n(z)$ on sides $3,4,7,8,11,12$ with a matching recursion that gives weight $z-1$ to each changed edge and weight 1 to the others. These are the edge ratios to the physical matrix, whose matching terms all have positive sign. For example, the coefficients for side 12 are $-49,315,-159,393,-15894$. This check is separate from the finite inputs to Theorem 2.

### From these checks to every shift

The table and (31) prove, for every progression,

$$
v_2(d_1)\ge4,\qquad v_2(d_2)=5,\qquad
v_2(d_i)\ge5+\lfloor\log_2 i\rfloor\quad(i\ge3).
\tag{32}
$$

Expand $g_{e,r}(x)$ in the binomial basis with coefficients $d_i$. For $s\ge0$, in the difference under $x\mapsto x+2^s$ all terms of order $i\ge3$ vanish modulo $2^{s+5}$, by Vandermonde and the binomial valuation bound used in §7. The first two orders give

$$
\frac{g_{e,r}(x+2^s)-g_{e,r}(x)}{2^{s+4}}
\equiv
\frac{d_1}{16}+\frac{d_2}{32}(2x+2^s-1)
\pmod2 .
\tag{33}
$$

In particular the quotient is integral and a shift of $8\cdot2^s$ in the original index is a period modulo $2^{s+4}$. For $s=0$ the quotient is odd on $(e,r)=(0,0)$. For every $s\ge1$ it is odd on $(e,r)=(0,1)$. Thus each of these shifts fails one precision higher.

For $a\ge5$ take $s=a-4$ for the period and $s=a-5$ to exclude its half. For $2\le a\le4$ period 8 holds by $s=0$, and period 4 fails already modulo 4 by $u(0)=1$, $u(4)=9251$. The least positive period divides every period by the Euclidean algorithm on shifts, so excluding the half of a power of two proves minimality. The first eight values modulo 16 give the block in Theorem 2. This proves the stated periods for every index, including the empty graph.

## Sources and scope

* [James Propp, *Some 2-Adic Conjectures Concerning Polyomino Tilings of Aztec Diamonds*, §6](https://math.colgate.edu/~integers/x30/x30.pdf#page=11) gives the continuity observation for this sequence. The earlier [*Enumeration of Matchings: Problems and Progress*, p. 278](https://faculty.uml.edu/jpropp/matchings.pdf#page=24) discusses the enumeration and valuation in connection with Problem 18.
* [OEIS A071093](https://oeis.org/A071093) gives the indexing and comparison data. The [repository valuation argument](ProppTriangularMatchingValuation.md) and [earlier modular checks](ProppTriangularMatchingOddPart.md) provide the starting orientation and binary kernel information. The [ordered sums used for the doubled-diagonal square](ProppAztecConjecture4FullProof.md) motivated the polynomial approach here.
* [Henry Cohn, *2-adic behavior of numbers of domino tilings*](https://arxiv.org/abs/math/0008222) treats the square domino problem. A search by sequence number, graph and problem description, and 2-adic terminology on 13 December 2026 did not locate a prior proof for the triangular odd parts. Priority has not been established.
