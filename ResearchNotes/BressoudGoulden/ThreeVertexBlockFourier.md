# A Fourier proof for the three-vertex transitive block

**Theorem.** For $x\to A\to B\to x$ with both blocks transitive, $|A|=a\ge7$, $|B|=3$, and all letters doubled except $x$, write $n=a+3$, $M=n^2$, $s^2=2n^3/9+n^2/3-11n/36$. For the coefficients $c_r$ of the tournamented major-index polynomial $F$, extended by zero, the first difference $c_{M+h}-c_{M+h+1}$ is nonpositive for $h+1/2\le-.4s$ and nonnegative for $h+1/2\ge .4s$. Also $2c_{M+h}>c_{M+h-1}+c_{M+h+1}$ for $|h|\le .4s$. Thus $F$ is unimodal.

The [two-block theorem](TransitiveSingletonBlocks.md) already establishes unimodality in this family via an exact finite computation and an eventual theorem. Here the proof is purely analytic, with a stronger central curvature conclusion. The Fourier argument was produced by GPT-6.3 Astra and independently audited. The unrestricted conjecture remains open.

## Decomposition and moments

Put $z=q^2$, $E_k=\prod_{r=1}^k[2r]_q$, $O_m=\prod_{r=1}^m[2r-1]_q$. In the last-letter recurrence, let $i$ letters of $A$ and $j$ of $B$ be deleted before $x$, retaining $u=a-i$ and $\ell=3-j$. Write $k=i+j$ and $m=n-k$. Then $F=\sum_{m,j}P_{mj}$, where the sum is over feasible indices and
$$
P_{mj}=q^{2u+j+2i\ell}[n]_z! E_k O_m {a\brack i}_z{3\brack j}_z .
$$
The ordinary deletion factors give $(E_n/E_m)O_m$. Both deleted and retained sets of ordinary letters are internally transitive, so summing over their two orders gives $[k]_z![m]_z!$. Choosing which letters are deleted gives the two Gaussians (the cross terms within blocks are the subset inversion statistic). Arcs from deleted $A$ to retained $B$ add $2i\ell$ and those involving $x$ add $2u+j$. Use $(E_n/E_m)[k]_z![m]_z!=[n]_z!E_k$.

Each summand is symmetric unimodal. If $k\ge1$, $E_k=(1+q)^k[k]_z!$ supplies a $1+q$, which repeats each coefficient of the symmetric unimodal product in $z$ twice. The remaining $q$-factors are symmetric unimodal, and products have this property by decomposing each factor into centered intervals. For $k=0$ the unshifted polynomial is the product of the Gaussians with top indices $2,4,\ldots,2n$ and lower index 2.

Normalize the mixture by $P_{mj}(1)/F(1)$. Then $m$ has weights proportional to $\binom{2m}{m}/4^m$ for $0\le m\le n$; conditional on $m$, $j$ is hypergeometric for $k$ selections from $n$ with three marked items. Summing degrees gives center $M+D$ where $D=n-6+3k/2-aj$. The variance is $V=s^2(1-\rho)$, with
$$
s^2\rho=m(2m+1)/12+L/3,\qquad
L=km(n+1)-iu(a+1)-4j\ell=3iu+(n+1)(i\ell+uj)+aj\ell.
$$
Here $s^2$ is the variance of $[n]_z!E_n$; the first subtraction replaces $E_m$ by $O_m$ and the second replaces the Gaussian with top $n$, lower $k$, by those with top $a,3$ and lower $i,j$. The variance of a Gaussian with top $v$ and lower $w$ in the variable $q^2$ is $w(v-w)(v+1)/3$ by the product formula.

Differentiating $(1-t)^{-1/2}$ before taking partial sums gives $\mathbb Em=n/3$, $\mathbb E[m(m-1)]=n(n-1)/5$. Also $\mathbb E(j\mid m)=3k/n$ and $\operatorname{Var}(j\mid m)=3akm/[n^2(n-1)]$. In the Gaussian Vandermonde splitting the component centers change by $-n$ for each unit change of $j$ (with $k$ fixed, in $q$-degree). Thus the conditional mean of $L/3$ is $n^2\operatorname{Var}(j\mid m)$ by the law of total variance. Substitution gives
$$
\mathbb ED=0,\quad \mathbb ED^2=(6n^2-57n+144)/10,\quad
s^2\mathbb E\rho=13n^2/30-23n/20.
$$
Directly $15/2-2n\le D\le (5n-21)/2$, and $(5n-21)^2/(4n^3)\le125/567<2/9$ for $n\ge10$, giving $|D|<s$. Also $L\le3a(n+1)$: equivalently $3iu+aj\ell\le(n+1)(ij+u\ell)$. For $j=0,3$ this is immediate from $i,u\le a$, and for $j=1,2$ the sides are respectively at most $3a^2/4+2a$ and at least $a(n+1)$. Thus $s^2\rho\le7n^2/6-23n/12-3$. These bounds give
$$
\mathbb ED^2/s^2\le .08,\qquad 0\le\rho\le 3/8,\qquad\mathbb E\rho\le .13.
$$
For the first inequality, with $w=n-14$, the difference times 225 is $330+17w+39w^2+4w^3>0$ for $w\ge-4$. For the other two upper bounds expand the differences as polynomials in $n-10$ with nonnegative coefficients.

## Fourier inversion

Let $G(y)=e^{-y^2/2}$, $C=\sqrt{\pi/2}$, and $Z_p(y)=\operatorname{sinc}(y/2s)^p e^{-iMy/s}F(e^{iy/s})/F(1)$ on $0\le y\le\pi s$, zero otherwise, for $p=1,2$. Fourier inversion writes the scaled first difference $\pi s^2(c_{M+h}-c_{M+h+1})/F(1)$ as the integral of $y\operatorname{Im}(e^{iy(h+1/2)/s}\overline{Z_1})$, and the scaled negative second difference $\pi s^3(2c_{M+h}-c_{M+h-1}-c_{M+h+1})/F(1)$ as the integral of $y^2\operatorname{Re}(e^{iyh/s}\overline{Z_2})$. Replacing $Z_p$ by $G$ gives $Cx e^{-x^2/2}$ and $C(1-x^2)e^{-x^2/2}$, where $x$ is $(h+1/2)/s$ and $h/s$, respectively. Thus it suffices that
$$
\int_0^\infty y|Z_1-G|\,dy<.40,\qquad
\int_0^\infty y^2|Z_2-G|\,dy<.74 C .
$$
Indeed for $.4\le |x|\le1$ the first Gaussian expression has magnitude $>.46$, and for $|x|\le.4$ the second is $>.77C$. For $|h+1/2|>s$ the first-difference signs already hold by summand unimodality and $|D|<s$.

### Main frequencies

Set $U=\pi s/n>4.9$, $t=y/s$, $f_r(t)=\operatorname{sinc}(rt/2)/\operatorname{sinc}(t/2)$, $g_r(t)=\operatorname{sinc}(rt)/\operatorname{sinc}(t)$ and $K=\prod_{r=1}^n g_rf_{2r}$. For $0\le t<\pi/n$ the centered summand characteristic function $\phi_{mj}$ satisfies $\phi_{mj}\ge g_3K$. To see this, the ratio of the split Gaussians to the Gaussian with top $n$, lower $k$, is the Gaussian with top 3, lower $j$, times the ratio
$$
[k]_z^{\underline j}[m]_z^{\underline\ell}/[n]_z^{\underline 3},
$$
where the underlines denote falling products. The three numerator indices in decreasing order are at most $n,n-1,n-2$ since they are chosen from lists of lengths $k,m$ with $k+m=n$. Since $g_r$ decreases with $r$, the normalized centered ratio is at least 1; the top-3 Gaussian contributes either 1 or $g_3$. The change from $E_m$ to $O_m$ only increases the centered product.

The sine product gives $-\log\operatorname{sinc}(v)=\sum_{d\ge1}\zeta(2d)v^{2d}/(d\pi^{2d})$ for $|v|<\pi$. Hence $0\le B_{mj,p}:=\operatorname{sinc}(t/2)^p\phi_{mj}(t)\le e^{-(1-\rho)y^2/2}$ up to $U$: the higher terms in the normalized uniform factors and Gaussian ratios can only decrease their value (larger sinc argument in the numerator). For $v\le2$, the terms after $v^2/6$ sum to at most $v^4/[180(1-4/\pi^2)]$. Applying this to $\operatorname{sinc}(t/2)^p g_3K$ bounds its negative log above by $y^2/2+.006y^2+.008y^4$ for $y\le\sqrt{10}$, since $2s/n>\sqrt{10}$. More explicitly the quadratic excess in $t$ is $(8/6+p/24)t^2$ and the quartic bound is $(2\sum r^4+81+p/16)t^4/[180(1-4/\pi^2)]$. Use $2\sum r^4+82\le.51n^5$ and $s^2\ge n^3(2/9+.30/n)$; $n(2/9+.30/n)^2$ increases for $n\ge10$.

With $Z_p^0=Z_p\mathbf1_{[0,U]}$ use $Z_p=\mathbb E(e^{iDy/s}B_{mj,p})$ on the first lobe and $|\mathbb E e^{iDy/s}-1|\le .04 y^2$ by centering. Adding and subtracting $G\mathbb Ee^{iDy/s}$ and using $1-e^{-v}\le v$ gives
$$
|Z_p^0-G|\le .04y^2G+\mathbb E[e^{-(1-\rho)y^2/2}-G]+G(.006y^2+.008y^4+\mathbf1_{y>\sqrt{10}}).
$$
The $y$-weighted integral is bounded by $.08+(8/5)(.13)+.012+.064+e^{-5}<.371$. The $y^2$-weighted integral divided by $C$ is bounded by
$$
.12+.13((8/5)^{3/2}-1)/(3/8)+.018+.120+
(\sqrt{10}+1/\sqrt{10})e^{-5}/C <.64 .
$$
These use the chord bounds on the convex variance terms on $0\le\rho\le3/8$, and integration by parts for the Gaussian tail.

### Tail frequencies

The remaining $y^2$-weighted integral is bounded for either $p$ by the maximum of $s^3\int_{\pi/n}^\pi t^2 H_n(t)Q_{km}(t)\,dt$ over $k+m=n$, where $H_n=\prod_{r=1}^n|g_r|$ and $Q_{km}=\prod_{r=1}^k|f_{2r}|\prod_{r=1}^m|f_{2r-1}|$. We discarded the two normalized Gaussians and the finite-difference sinc. With $\alpha=\pi/n$ and $C_n=6(n/3)^{n-3}/n!$, on $[\alpha,\pi/2]$,
$$
H_n(t)\le C_n(\sin\alpha/\sin t)^{n-3},
$$
by bounding the first three factors by 1 and using $\sin\alpha\ge3/n$. Set $J_n=\int_1^{n/2}v^2(\sin\alpha/\sin(\alpha v))^{n-3}\,dv<.52$. Split at $2,n/3$. On the first interval $t\cot t\ge\cos(\pi/5)>11/14$ and on the second $t\cot t>.6$, where $t=\alpha v$. Integrating the power bounds gives $<.33$ and $\le 2^{-5.5}8/1.2<.148$. On the last use $\sin(\alpha v)\ge\sqrt3/2$ to obtain at most $(n^3/24)(3.63/n)^{n-3}<.036$, decreasing for $n\ge10$. Also $U^3C_n<1$ and $n^2U^3C_n<100$: at $n=10$ use $U<5$ and $C_{10}<.0076$, and the latter sequence has successive ratio at most $(1+1/n)^{n+1/2}/3<1$ from the decrease of $s^2/n^3$.

* On $[\alpha,\pi/2]$ the uniform lengths in $Q_{km}$ are distinct, so the $r$th smallest length $d$ is at least $r$. For $dt\le2\pi$ use the quadratic sine bound $\exp(-(r^2-1)\pi^2/(24n^2))$. Otherwise use $1/(d\sin(t/2))\le1/2$, which is stronger since $r\le n$. Multiplying the bounds gives $Q_{km}<.22$ (the summed exponent is smallest at $n=10$), so this contribution is $<.22\cdot .52=.1144$.
* For $t=\pi-v$ with $\alpha\le v\le\pi/2$, $H_n(\pi-v)=H_n(v)$ and $Q_{km}\le (1/\sqrt2)^k(\sqrt2)^m/[k!(2m-1)!!]<10^{-5}$. The bound for ten factors peaks at $k=m=5$ by the successive ratio; additional factors can be discarded before applying the bound. Since $t^2\le \pi^2$, the contribution is $<10^{-5}n^2 U^3 C_n J_n<.00052$.
* If $0\le v\le\alpha$, an even length $2r$ contributes at most $\sin(v/2)<.16$ from $|\sin(rv)|\le r\sin v$. An odd length contributes at most $\sec(v/2)/(2r-1)$. Use $\sec(\pi/(2n))^n\le1.2$ (the log of this power decreases with $n$). For ten factors the bound $.16^k/(2m-1)!!$ peaks at $(k,m)=(7,3)$ by the ratio. Retain ten factors, including at least three odd ones if available, so each extra factor after taking out the common secant bound is $\le.16$. This contribution is at most $n^2U^3\cdot1.2 \cdot .16^7\cdot .16^{n-10}/15<.003$, again by the base $n=10$ and monotonic decrease.

Total tail error is $<.12$ with weight $y^2$, and $<.12/U$ with weight $y$. Thus the required two bounds follow from $.371+.12/4.9<.40$ and $.64C+.12<.74C$. This proves the signs and strict central concavity. In the intervening range the differences increase, since every comparison of consecutive differences there is covered by the central bound. This yields unimodality.

As an independent check, direct integer coefficient recurrence verified the stronger sign and concavity conclusions for every $10\le n\le80$. That computation is not used in the proof.
