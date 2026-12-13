# Two exceptions in an all-singleton tournament

Let $n$ be the number of ordinary vertices. They induce a transitive tournament, and each of the two other vertices beats at most two ordinary vertices, at arbitrary ranks. The inter-exception edge is arbitrary. Each vertex occurs once, so the tournamented major index on permutations is the backward-arc count, up to reversal. Reversing each permutation also proves symmetry of the coefficient sequence, about $H=\binom{n+2}{2}/2$.

**Result.** The sequence is unimodal for $n\ge50$, and also for $0\le n\le24$ by the accompanying exact check. The intermediate range $25\le n\le49$ is not certified here. Neither this family nor the full Bressoud–Goulden conjecture is claimed solved. See the [public problem discussion](https://github.com/1337isnot1337/solved-conjectures/issues/1263) for the larger non-effective eventual theorem and the different all-order result with just one exceptional vertex. Astra 6.3 developed the analytic argument and exact reduction; MathResearchLab checked them and ran the finite computation.

## A sharper comparison with the transitive baseline

Let $p_j$ be the normalized coefficient sequence of the $q$-factorial of order $j$. Set $N=n+2$, $p=p_N$, $S^2=N(N-1)(2N+5)/72$, $G(z)=e^{-z^2/2}$, and $c_*=1/\sqrt{2\pi}$. Write $Df(k)=f(k)-f(k-1)$. Start with the transitive order where the exceptional vertices are at the bottom, with their actual mutual edge. The tournament differs by $m\le4$ edge reversals.

Condition on the order of the two exceptions, the sizes $(a,b,c)$ of the ordinary blocks separated by them, and which ordinary ranks go in each block. The internal score has law $A=p_a*p_b*p_c$, and the baseline and actual scores have respective laws $A$ shifted by integers $Z$ and $Z+\sum_{e=1}^m\sigma_e$, with $\sigma_e=\pm1$. The sizes are uniform over weak compositions of $n$. For fixed sizes and exceptional order, averaging the baseline over the rank allocations gives $p_n$ shifted by $b+2c+\epsilon$, with $\epsilon\in\{0,1\}$ the mutual edge's contribution. This is the cancellation between the random rank allocation's Gaussian multinomial and the three internal factorials.

Write $F$ for the actual distribution. If $p^{(e)}$ is the distribution with just edge $e$ reversed, then
$$
\left\|D^r\left(F-p-\sum_e(p^{(e)}-p)\right)\right\|_\infty
\le 6\,\mathbb E\|D^{r+2}A\|_\infty .
$$
Indeed for the shift operator $T_\sigma$, telescope $T_{\sum\sigma_e}-I$ and subtract $\sum(T_{\sigma_e}-I)$. The remainder is the sum of $(T_{\sum_{j<i}\sigma_j}-I)(T_{\sigma_i}-I)$; its bound uses at most $\binom m2\le6$ second differences. This calculation holds for each allocation before averaging.

For an edge spanning $\ell$ rank steps in the total order, define $p^-_\ell$ by omitting the normalized factors of lengths $\ell,\ell+1$ from $p$. Its exact correction is $-(1-q)^2K_\ell p^-_\ell$, where
$$
K_\ell(q)=\frac{\sum_{g=1}^\ell(\ell+1-g)q^{\ell-g}[2g-2]_q}{\ell(\ell+1)},\qquad K_\ell(1)=\frac{\ell-1}{3}.
$$
For the proof, restrict to the interval of consecutive ranks with the two endpoints as extremes. When their positions differ by $g$, their two possible orders contribute powers $\ell-g$ and $\ell+g-1$ before reversal, versus $\ell-g+1$ and $\ell+g-2$ after reversal. Their difference supplies the corresponding signed second difference. The internal orders of the remaining ranks and the allocation outside this rank interval supply the omitted-factor product by the usual multinomial factorization. Thus, using $\ell-1\le n$,
$$
\|D^r(F-p)\|_\infty\le6\mathbb E\|D^{r+2}A\|_\infty+\frac{4n}{3}\max_\ell\|D^{r+2}p^-_\ell\|_\infty. \tag{1}
$$

## Quantitative factorial estimates

For $f=A$ or $p^-_\ell$, with standard deviation $s$, the bounds for $n\ge50$ are $\|D^3f\|_\infty\le1.61c_*/s^4$ and $\|D^4f\|_\infty\le3.03c_*/s^5$. For $A$ the scaled order-0 and order-2 errors from the Gaussian are at most $.026$ and $.13$: compare $s^{r+1}D^rA(k)/c_*$ to $G^{(r)}((k-r/2-\mu)/s)$ with $r=0,2$ and $\mu$ the center. For the baseline $p$ the corresponding errors for $r=0,1,2$ are $.012,.025,.13$. The order-1 error for $p$, at centered argument $-x$, is also bounded by $.13|x|$.

Here are explicit estimates for those Fourier bounds. Write $L$ for the largest full factorial length in a block product, or $n+2$ for an omitted-factor product. For the baseline take $L=N$. With $U=2\pi s/L$, the centered characteristic function is the product of $\sin(jt/2)/(j\sin(t/2))$ over the uniform factors, with $12s^2=\sum(j^2-1)$. On the first lobe $0\le u=st\le U$ its value is between 0 and $G(u)$. The block products have $s\ge20$ and $L^2/s^2\le1.2$: use the variance formula, the lower bound $36s^2\ge a^3+b^3+c^3$, and $z^3+(1-z)^3/4\ge3z^2/5$ for $z\in[1/3,1]$ (the cubic's minimum after subtraction is positive). For one full factorial of length $N\ge52$, $L^2/S^2\le36/52$. For the omitted factors $36s^2\ge n^3$, as the smallest variance is attained by removing the two largest factors. In all cases $U^2\ge32.8$.

For $0\le u\le4$, the sine-product logarithmic series gives a nonnegative excess over $u^2/2$ bounded by
$$
\frac{(L^2+2)u^4}{240s^2}\left(1+\frac{2\rho}{3(1-\rho)}\right),\qquad
\rho=\frac{L^2u^2}{4\pi^2s^2}.
$$
Indeed in the fourth-order term $j^4-1\le(L^2+1)(j^2-1)$, and for bounding all terms together one may use $\sum j^4\le(L^2+2)\sum(j^2-1)$ and the geometric series, since there are at most three length-1 factors and a full block of length at least 17. For $r\ge3$ in the log series, $\zeta(2r)/r\le\zeta(4)/3$. This gives absolute characteristic-function error at most $C u^4G(u)$ with $C=.0083$ for the blocks and $.0037$ for the baseline.

For the tail $U\le u\le\pi s$, the Gaussian-normalized weighted integral $\sqrt{2/\pi}\int u^4|\phi(u/s)|\,du$ is $<.02$. To verify it, put $v=Lt/(2\pi)$ and $w_j=(j^2-1)/L^2$. For $t\le1.5$, each absolute uniform factor is at most $\exp[-(\pi^2/6)\min(v^2w_j,.8)]$. Before the factor's first zero this is the quadratic sine-series bound; after it use $|\operatorname{sinc}(z)|\le.24$ for $z\ge\pi$ and $\operatorname{sinc}(t/2)\ge1-.75^2/6$. The sinc bound follows from $1/z$ for $z\ge25/6$ and the tangent line to $\sin(z-\pi)$ at $z-\pi=\pi/3$ otherwise. The ratio $\sum \min(v^2w_j,.8)/\sum w_j$ is at least $.8$, $1.28$, $1.65$ for $v\ge1$, $v\ge1.5$, $v\ge3$ respectively. For the latter two bounds use the largest block (shorter initial segments increase the ratio); an increasing-function lower integral for the numerator and the sum of squares for the denominator give
$$
\frac{.8-2(.8)^{3/2}/(3v)-v^2/L^2}{1/3+1/(2L)}.
$$
This exceeds the respective constants for $L\ge17$. For two omitted factors subtract $1.6/L$ from the numerator and use $L\ge52$; both constants still hold. Since $1.5L/(2\pi)\le U^2/4$, the three $v$ ranges up to this last endpoint contribute in total at most
$$
.16 U^5[(1.5^5-1)e^{-.4U^2}+3^5e^{-.64U^2}+(U^2/4)^5e^{-.825U^2}]<.015.
$$
The expression decreases for $U^2\ge32.8$. If $t\ge1.5$, at least $n-9$ factors have length at least 4 and magnitude below $.37$, so the remainder is at most $.16 n^{15/2}(.37)^{n-9}<.00001$.

Under Fourier inversion the order-$r$ difference multiplier after scaling is $(iu)^r\operatorname{sinc}(u/(2s))^r$. Gaussian moments plus the tail bound give the third- and fourth-difference estimates. For $r=0,1,2$, the scaled error is at most
$$
C\,\mathbb E|Z_0|^{r+4}+
\mathbb E[|Z_0|^r\mathbf1_{|Z_0|>4}]+.02/U^{4-r}
+\frac{r}{24s^2}\mathbb E|Z_0|^{r+2}
$$
for a standard normal $Z_0$. Substituting the bounds above gives the stated constants. For the relative order-1 estimate, the error integral has a sine factor; bounding it by $|xu|$ gives $|x|$ times the order-2 bound.

## Central region and tails

Write $R=S/s_A$. The composition averages obey $\mathbb E R^5\le140$, $\mathbb E R^4\le53$. To verify this, set $u=(a,b,c)/n$, $r^2=\sum(u_i-1/3)^2$; expansion gives $\sum u_i^3\ge1/9+5r^2/6$ (if the deviations' cubic sum is negative, write them as $-w,v,w-v$, with $0\le w\le1/3$). Use $36S^2\le1.157n^3$, and bound the lattice average of $(1/9+5r^2/6)^{-5/2}$ by its plane integral times $2e^{7\sqrt6/100}/\sqrt3$: centered fundamental parallelograms have radius $\le\sqrt6/(2n)$ and the log-gradient is bounded by 7. The resulting bound including the prefactor $1.157^{5/2}$ is below 140; the fourth moment follows by power mean. Also $(S/s_{p^-_\ell})^5\le1.5$. Thus (1) gives $\|D^2(F-p)\|_\infty\le.71c_*/S^3$ and $\|D(F-p)\|_\infty\le.17c_*/S^2$.

With $d=H+1/2-k$ and $x=d/S$, the antisymmetry of the first difference gives $|D(F-p)(k)|\le d\|D^2(F-p)\|_\infty$. For $0\le x\le.5$ the relative Gaussian bound gives positivity since $e^{-1/8}-.13-.71>0$. For $.5\le x\le1.9$, use $xG(x)>.31$ and the absolute error bounds $.025+.17$.

For the tails, every block distribution satisfies $D^2 A(j+i)\ge-1.4 A(j)/s_A^2$ for $1\le i\le8$. To see this, products of discrete uniform factors have second-difference signs in the order positive, negative, positive, allowing zeros. Induct by convolution with a length-$b$ uniform: the new second difference is $(Df(j)-Df(j-b))/b$, and on the left side the nonnegative first difference of $f$ increases and then decreases. Comparison of its translates (before, astride, and after its peak) gives only one possible positive-to-negative transition, with nonpositive sign when straddling the symmetry center. Reflect to get the other half. The Gaussian second-difference bound makes the second difference positive at a grid point in standardized coordinates $[1.2,1.25]$, and similarly on the opposite side, so outside $|z|\le1.25$ there is no negative curvature to bound. Inside this band, using $s_A\ge20$ and $z=(j+i-1-\mu)/s_A$, it suffices that
$$
(1-v^2)G(v)+.13\le1.4(G(v+.35)-.026),\quad v=|z|\le1.25 .
$$
After division by $G(v)$ the left side with both error terms moved left is at most $1.1664-.86688v^2$ by $e^{v^2/2}\le1+.8v^2$. The right side is at least $1.31425-.49v$, strictly larger by completing the square.

For fixed $w=b+2c$, the conditional average of $R^2$ is at most 8.5. From the variance formula $R^2\le10/(1+6r^2)$, and with $z=|w-n|/n$ we have $r^2=z^2/2+3(b/n-1/3)^2/2$. If $z\ge1/4$ this suffices directly. Otherwise $b/n$ is a grid of spacing $\Delta=2/n$ with $M\Delta\ge.75$. For the unimodal function $1/(1+9(v-1/3)^2)$, bound the grid average by the largest centered interval integral divided by $M\Delta$ plus $1/M$. This is at most $\arctan(1.125)/1.125+.04/.75<.85$.

For each allocation compare its actual shift to the largest possible shift $4$. Summing the local curvature bound over $0\le4-\delta\le8$, then averaging over rank allocations and using the conditional estimate at fixed $w$, gives
$$
DF(k)\ge Dp(k-4)-95.2\,p(k-4)/S^2.
$$
The baseline is log-concave, hence $Dp(j)/p(j)$ decreases on its support. At $j=\lfloor H+1/2-1.9S\rfloor$, the Gaussian order-0 and order-1 bounds give $SDp(j)/p(j)>.280/.180>1.55$, using $S>63$ and $x\in[1.9,1.916]$. The same lower ratio holds farther left, and $1.55S>95.2$. This proves left-tail monotonicity. Together with the central estimates and symmetry, it proves the cutoff $n\ge50$.

## Exact small sizes and the remaining range

Orient the mutual edge $x\to y$ by naming the exceptions. For a fixed choice of rank marks, use the backward-arc deletion recurrence $P_T=\sum_v q^{d^-(v)}P_{T-v}$, obtained by conditioning on the first vertex. A rank $i$, in ascending arrow order and starting at 0, contributes shift $i$ plus the number of exceptions beating it. A run of $g$ unmarked ranks starting at $i$ has a common deletion child, so its multiplier is $q^i[g]_q$. Deleting $x$ or $y$ shifts by $n-\#X$ or $n-\#Y+1$, where $X,Y$ are their sets of outneighbors in the ordinary order. Deleting a vertex closes the gap in the ordinary ranks. On the first differences the run multiplier becomes $q^i(1-q^g)$. Symmetry lets the checker store only the lower half.

The [exact checker](check-two-singleton-exceptions.cpp) verifies every ordered pair of sets of at most two ranks, including overlap, for every $0\le n\le24$. Every first difference through the center is nonnegative, and every reconstructed mass equals $(n+2)!$. Independent direct permutation enumeration agrees coefficientwise with the deletion recurrence for all 191 rank-set pairs at $n\le4$. The logged finite checks are in [the receipt](two-singleton-exceptions-receipt.txt). For the remaining $25\le n\le49$ the same recurrence can be used with wider integers and memory-aware storage; the full range has not been run.
