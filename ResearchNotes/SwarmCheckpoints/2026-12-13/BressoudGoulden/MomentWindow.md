# A third moment formula and a finite common slope comparison

Research draft, 2026-12-13. The [unimodality problem for tournamented major index](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open in this work. This gives a sufficient condition. It is independent of orientation and permits unequal multiplicities and singletons. I make no priority claim.

Use the [Bressoud–Goulden formula](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15) and the notation of the [effective theorem](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective.md) of Cinna Davis. We give a different comparison step and sharpen the Fourier estimates. The exact third moment below applies even when none of the sufficient numerical hypotheses hold.

Let \(N=\sum_i a_i\) for positive counts \(a_i\), and put
\[
 D=\sum_{i<j} a_i a_j,\qquad V_0=(N^3-\sum_i a_i^3)/36+D/12.
\]
To compute \(m\), delete species in order of nondecreasing multiplicity. At each step let \(S\) be the mass before deletion and \(a\) the count being deleted. Add \((a-1)(S-a)S/12\) to \(m\), starting from zero. Thus \(m\) is the minimum retained variance from the Gaussian factors over complete orders. Indeed the decrement of \(V_0\) differs from that summand by \((S^2-a^2)/12\), and \(\sum S^2\) is largest for increasing deletion by adjacent swaps.

**Theorem.** Define \(G=12m/N^2\). The major-index polynomial \(F\) is unimodal whenever
\[
                    G\ge64,\qquad V_0\le 2.1m .
 \tag{1}
\]
In the cited notation these tests are \(HQ\ge64,\ Q\ge10/21\), with \(H=12V_0/N^2\) and \(Q=m/V_0\). The published tests are \(HQ^2\ge144,\ HQ^6\ge324(1-Q)^2\). The latter can apply for smaller \(Q\). For instance (1) covers 100 singleton letters and 300 letters of count three in an arbitrary tournament, with \(G=809991/5000,\ V_0/m=556382/269997\), so the first published test fails. Neither minimum-variance method suffices for all profiles. In particular the minimum can vanish.

If all counts are at least two, \(m\ge(V_0-D/12)/2\) because \(a-1\ge a/2\) and \(\sum a(S-a)=D\). Thus it suffices that \(H\ge128.5\), by \(D/N^2\le1/2\). The earlier effective sufficient value for this class was 5300. With \(M=\max a_i\), we have \(H\ge (N-M)(1+M/N)/3\) by \(\sum a_i^3\le M^2 N\). Consequently:

* Any counterexample having no singleton satisfies \(N-M\le385\).
* Combining with [the dominant-letter theorem](DominantLetter.md), such a counterexample has \(M/N<64/65\) and \(N<385.5/(1-(64/65)^2)\), hence \(N\le12625\).

These bounds do not assert a finite verification of the remaining cases. The accompanying **check_moment_window.py** is an arithmetic and identity checker. Run it with Python 3.10 or later, without optimization, in this folder.

## 1. The shifted third moment

Use \(A_{ij}=1\) for \(i\to j\), \(-1\) for \(j\to i\), \(A_{ii}=0\). At any current profile of mass \(S\) put
\[
 d_i=\sum_j A_{ij}a_j,\quad e_i=d_i/2,\quad
 L=\sum_{C\ {\rm cyclic}}\frac{2a_C}{s_C},
 \qquad a_C=\prod_{i\in C}a_i,\quad s_C=\sum_{i\in C}a_i,
\]
with one term per unordered directed triangle. Put \(\ell_i=L-L_{-i}\), \(h_i=(S^2-a_i^2)/12,\ v_i=h_i-\ell_i\). By the lab's [variance formula](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/Equidistribution.md) and the recurrence, or the calculation in [part III](EffectiveLaw.md), the mean is \(D/2\) and variance \(V_0-L\). Deleting \(i\) with probability \(a_i/S\) gives the translate of the child by \(\sum_{i\to j}a_j\), multiplied by the Gaussian rectangle \(G(a_i-1,S-a_i)\) in the notation of [part I](EffectiveRectangles.md). Retain all previously acquired rectangles. The conditional mean then increases by \(e_i\) and the variance decreases by \(v_i\). We have
\(\mathbb E e_i=0,\ \mathbb E e_i^2=\mathbb E v_i,\ 0\le\ell_i\le6h_i\).
These are expectations over the next choice. The bound on \(\ell_i\) uses a pair of opposite incidences at \(i\) for every triangle through it.

Say \(j\) is mixed at \(C\) if \(j\notin C\) and both signs occur among \(A_{ij}\), \(i\in C\). Then
\[
 \boxed{\mathbb E(e_i^3-3e_i v_i)
 =\frac3S\sum_{C\ {\rm cyclic}}\sum_{j\ {\rm mixed\ at}\ C}
 a_C a_j\,\frac{\sum_{i\in C}a_i A_{ij}}{s_C}.}
 \tag{2}
\]
To prove this, expand \(8\sum a_i(e_i^3-3e_i h_i)=\sum a_i(d_i^3+a_i^2 d_i)\). Terms involving only two indices cancel by skew symmetry. Terms in the cube involving exactly two distinct neighbors also cancel, interchanging the center and the neighbor of exponent one. On four distinct vertices the coefficient of their weight product is six times the sum of the four products of outgoing signs, one at each vertex. This sum is zero in the transitive and strongly connected cases, whose outdegree multisets are respectively \((0,1,2,3)\) and \((1,1,2,2)\). It is \(-4A_{ij}\) in the other case, a directed triangle \(C\) with a homogeneous outside vertex \(j\), \(i\in C\). Meanwhile
\[
 24\sum_i a_i e_i\ell_i
 =24\sum_{C\ {\rm cyclic}}\frac{a_C}{s_C}
        \sum_{j\notin C}a_j\sum_{i\in C}a_i A_{ij}.
\]
The homogeneous terms cancel exactly. This gives (2) and the bound
\[
 |\mathbb E(e_i^3-3e_i v_i)|\le(3S/2)\mathbb E\ell_i ,
 \tag{3}
\]
using \(S\mathbb E\ell_i=2\sum_C a_C\).

In particular the centered third moment of the full statistic \(X\) is
\[
 \mathbb E(X-D/2)^3=
 3\sum_{C\ {\rm cyclic}}\sum_{j\ {\rm mixed\ at}\ C}
 \frac{a_C a_j}{s_C+a_j}\,
 \frac{\sum_{i\in C}a_i A_{ij}}{s_C}.
 \tag{4}
\]
Indeed each retained rectangle is symmetric. The third moment recursion adds (2) to the expected child third moment by centering about the parent. Each fixed quadruple survives a deletion with probability \(1-(s_C+a_j)/S\), proving (4) by induction. Both (2) and (4) take zero skew for the transitive tournament as a special case. They do not imply a centered mode.

## 2. Gaussian comparisons with a random remaining shift

Fix \(s=\sqrt m\) throughout every deletion and write \(u=x/s\), with \(x\) centered at the current conditional mean. At any prefix look at the remaining random choices, through to a complete order. Let \(E_*\) be the sum of their mean displacements and \(v_*\) the final total rectangle variance. Introduce an independent standard normal \(Z_0\) and define
\[
 Z=E_*/s+\sqrt{v_*/m-1}\ Z_0.
\]
This is real by the minimum defining \(m\). It keeps the dependence between shifts and widths. Let \(V\) be the true variance at the prefix, including retained factors, \(R=V/m-1\), and \(\lambda=L/m\) for its remaining profile. Then
\[
 \mathbb E Z=0,\quad \mathbb E Z^2=R,\qquad
 0\le R,\lambda,\quad R+\lambda\le1.1.
 \tag{5}
\]
The last inequality follows because the transitive variance plus acquired variances only decreases. The comparison density in units of \(s\) is that of \(Z\) plus a further independent standard normal. We multiply its derivatives by \(\sqrt{2\pi}\), and use the sign convention
\[
 g(u)=\mathbb E[(u-Z)e^{-(u-Z)^2/2}],\qquad
 g'(u)=\mathbb E[(1-(u-Z)^2)e^{-(u-Z)^2/2}].
\]
Thus \(g\) is the scaled negative derivative. We will use [the rectangle estimate](MomentRectangles.md). For a normalized conditional law \(P\) with mean \(\mu\) it gives
\[
 \begin{aligned}
 d_k&=\sqrt{2\pi}\,s^2(P(k-1)-P(k)),&
 |d_k-g((k-1/2-\mu)/s)|&<0.007,\\
 &&|s(d_{k+1}-d_k)-g'((k-\mu)/s)|&<0.018.
 \end{aligned}
 \tag{6}
\]
Indeed, given the full order the comparison is to the normal with that order's own variance, then averaged. This is exactly the convolution defining \(g\).

A single Fourier value of \(Z\) suffices for the rest of the proof. For \(b=\pi/2\),
\[
 \mathbb E\cos(bZ)\ge
 e^{-b^2 R/2}-\frac{b^3}{2}\sqrt{3/G}\,\lambda
 -\frac{b^4}{G}\left(R/2+13\lambda/8\right).
 \tag{7}
\]
To see this, telescope the conditional approximation
\(\exp(ib E_{\rm so\ far}/s-b^2(V_{\rm current}/m-1)/2)\)
as in the effective theorem. Each endpoint variance is at least \(m\) by conditioning to the end. Write \(z=e_i/s,\ d=v_i/m\) at the next step. The multiplier change through order three, subtracting 1, is
\[
 ib z+\tfrac12 b^2(d-z^2)+\tfrac16 i b^3(3zd-z^3).
\]
After multiplying by the old approximation, the remaining error is at most
\(b^4(z^4/24+|d|z^2/4+d^2/8)\).
Expand the variance factor to first order with both endpoint moduli at most one. For its linear term expand the phase through degree one, and for its constant term through degree three.

The first two terms cancel in conditional expectation. The cubic term summed in absolute conditional expectation is bounded by the second term on the right of (7), by (3) and \(\sum\ell_i/m=\lambda\) on every continuation. Also \(\mathbb E\sum z^2\le R\), since the true terminal variance is at least \(m\). Use \(z^2\le3/G,\ h_i/m\le1/G,\ \ell_i/m\le6/G\), and \(\mathbb E\sum h_i/m\le R+\lambda\). Thus the expectations of the sums of \(z^4,|d|z^2,d^2\) are at most \(3R/G,(R+3\lambda)/G,(R+7\lambda)/G\), respectively. These prove (7), since the terminal approximation has expectation \(\mathbb E e^{ibZ}\).

## 3. The signed comparisons

For every real \(y\),
\[
 y e^{-y^2/2}\ge y-0.46 y^2.
\]
This is immediate at \(y\le0\), for \(0\le y\le0.9\) by \(e^{-t}\ge1-t\), and at \(y\ge2.2\). The rational checker verifies \(e^{-y^2/2}\ge1-0.46 y\) on the intervening intervals of length \(1/1000\), bounding the exponential from below at the right endpoint by its alternating Taylor polynomial of degree 15. Consequently by (5)
\[
 g(u)\ge u-0.46(u^2+1.1)>0.028\qquad(0.95\le u\le1.2).
 \tag{8}
\]
Use \(-Z\) for the opposite side. This gives both strict signs by (6).

For the central comparison put \(a=e^{-1/2}-0.38\pi/4\), so \(0.307<a<0.309\). For \(|u|\le1\) and any real \(z\), we claim
\[
 (1+u^2-z^2)e^{-(u-z)^2/2}
 \ \ge\ a(1-z^2)+0.38\cos(\pi z/2).
 \tag{9}
\]
Take \(z\ge0\) by reflecting both arguments. As a function of \(u\), the derivative on the left is \((u+z)(1-(u-z)^2)e^{-(u-z)^2/2}\). For \(z\ge1\) a lower bound even on the whole line is \(2(1-z)e^{-1/2}\), reached at \(u=z-1\). Put \(t=z-1\ge0\). The right side minus this lower bound is
\(-a t^2+0.38(bt-\sin(bt))\le0\),
using \(w-\sin w\le w^2/\pi\) for \(w\ge0\). For this last inequality the ratio \((w-\sin w)/w^2\) increases through \(\pi\), then decreases through \(2\pi\), by differentiation and \(\tan x\ge x\) on \([0,\pi/2)\). Above \(2\pi\) use \((w+1)/w^2\).

For \(0\le z\le1\), the right side is at most \(2(1-z)e^{-1/2}-a(1-z)^2\), by \(\sin(b(1-z))\le b(1-z)\). At the potential minimum \(u=z-1\) this suffices. The other possible minima are \(u=-1\) and \(u=-z\) for the latter only when \(z\le1/2\), since \(u=1\) costs at least as much as \(-1\). The checker verifies these by bounding \((2-z^2)e^{-(z+1)^2/2}\) and \(e^{-2z^2}\) below on intervals of length \(1/1000\), with the same Taylor polynomial. The upper bound used on each such interval is \(1.214(1-z)-0.307(1-z)^2\) at its left endpoint. This proves (9).

The factor on the left of (9) is the integrand of \(g'(u)+2u g(u)\). Equations (5), (7), and (9) give
\[
 g'(u)+2u g(u)\ge a(1-R)+0.38\mathbb E\cos(b Z)>0.046
 \qquad (|u|\le1).
 \tag{10}
\]
For the last numerical inequality substitute \(R\le1.1-\lambda,\ G\ge64\), and use \(e^{-b^2R/2}\ge e^{-1.1 b^2/2}\). Even bounding the quartic \(R/2\) by \(0.55\), the coefficient of \(\lambda\) is positive. The checker uses \(3.14<\pi<22/7\).

At a site \(u=(k-\mu)/s,\ |u|\le1\), the average of \(g(u\pm1/(2s))\) differs from \(g(u)\) by at most \(1/(2s^2)\) by \(\|g''\|_\infty\le4\). Here \(s\ge191\sqrt{64/12}\) since \(G\le N/3+1/2\). Thus (6), (10) give
\[
              (s+u)d_{k+1}>(s-u)d_k.
\]
Both multipliers are positive. This comparison suffices even when \(g'\) itself has unfavorable sign. A decline through a mode cannot be followed by a rise in this interval.

Finally use backward induction through the prefix tree. Terminal products are symmetric unimodal. Use (8) on the band \(0.95\le |u|\le1.2\). Farther out, each child displacement in the same units is at most \(\sqrt{3/G}<0.25\), so every child lies on the same side beyond \(0.95\). This proves the two outer signs. The intervening consecutive bonds at the root obey the tilted comparison above, proving unimodality.
