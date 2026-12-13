# An explicit all-orientation comparison when every letter is a singleton

Research draft, 2026-12-13. The cutoff is deliberately coarse. Its purpose is to remove the unspecified constants for this part of the problem and give an angular inequality at every order, including small orders.

**Theorem.** For any tournament \(T\) on \(n\) vertices write \(W_T(q)\) for the sum of \(q^{\#\text{forward arcs}}\) over total orders. If \(n+2h\ge10^{900}\), \(h\ge0\) an integer, then \((1+q)^h W_T(q)\) is symmetric unimodal. In particular this gives a numerical bound for all singleton words in the [major-index question](https://github.com/1337isnot1337/solved-conjectures/issues/1263).

This is partial. The very large finite interval is unresolved by this proof. The lab's [SparseLimit](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/SparseLimit.md) and [SingletonLocalLimit](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/SingletonLocalLimit.md) give the qualitative Gaussian replacement and local limit, including a stronger qualitative rate of decay in frequency. The [eventual theorem](https://github.com/1337isnot1337/solved-conjectures/blob/8360bb8f976c56f9083ef4798b5fa5d17529650c/research/bressoud-goulden/eventual.md) of Cinna Davis gives eventual unimodality even for mixed profiles. Here a positive angular range, an energy bound, a quantitative Gaussian replacement, and a paired descent give explicit constants. No priority claim.

Run **check_singleton.py** using Python 3.10 or later without optimization. The certificate uses rational bounds. Its small orientation checks are independent audits of identities, not a finite enumeration premise.

## 1. The angular sign and a potential for deletion

Let \(A_{ij}=1\) for \(i\to j\), \(-1\) for \(j\to i\), and \(A_{ii}=0\). Write \(d=A\mathbf1\), \(H=\sum d_i^2\), \(D=\binom n2\), \(W=D+H\). The forward count centered at \(D/2\) has variance \(\sigma^2=W/12\) and characteristic function
\(\phi_T(t)=e^{-itD/2}W_T(e^{it})/n!\), real by reversal.

For distinct \(x_1,\ldots,x_n\),
\[
 W_T(q)=\sum_{\tau\in S_n}\prod_{i\to j}
 \frac{x_{\tau(i)}-q x_{\tau(j)}}{x_{\tau(i)}-x_{\tau(j)}}.
\]
Indeed, clear the common oriented Vandermonde. The numerator is alternating of precisely Vandermonde degree, so the quotient is constant in the \(x_i\). Sending the variables to successively separated scales gives the order sum since each ratio tends to \(q\) or 1. Use \(x_j=e^{2\pi i j/n}\). Each centered ratio is
\[
 \frac{\sin(\pi(\tau(i)-\tau(j))/n-t/2)}{\sin(\pi(\tau(i)-\tau(j))/n)},
\]
where the permutation inside the parentheses is the index assignment. Hence
\[
 \boxed{\phi_T(t)\ge0\qquad(|t|\le 2\pi/n).}
\]
Taking the geometric mean over assignments even gives the lower bound \((\sin(nt/2)/(n\sin(t/2)))^{n/2}\) on that range. To see this, opposite cyclic separations give factors with both signs of \(t/2\) equally often. Apply the sine product over separations \(1,\ldots,n-1\), using continuity at zero.

Let \(L=65536,\ p=128\). On this same angular range,
\[
 \phi_T(t)\le (1+Wt^2/L)^{-p}.
\]
This follows by induction from the average of first- and last-position deletion,
\(\phi_T=n^{-1}\sum_i\cos(td_i/2)\phi_{T-i}\).
Child characteristic functions are nonnegative here. Thus replace the cosines by \(c_i=\max(0,\cos(td_i/2))\). For the change in energy,
\[
 \Delta_i=W-W_{T-i}^{\rm energy}=d_i^2-2(Ad)_i,\qquad
 \sum\Delta_i=3H,\qquad \sum\Delta_i^2\le9n^2 H.
\]
Here the child energy denotes its edge count plus its sum of squared imbalances. These follow by \(d'_j=d_j+A_{ij}\), skew symmetry, and \(\|A\|_{\rm op}\le n\). Also \(|\Delta_i|\le3n^2\).

Write \(v_i=t^2\Delta_i/(L+t^2W)\), \(|v_i|\le\delta=120/L\), and \(C=p(p+1)(1-\delta)^{-p-2}/2\). Taylor's bound gives
\[
 \sum (1-v_i)^{-p}\le n+(3p/L+360C/L^2)t^2H.
\]
The cost of replacing 1 by \(c_i\) in that sum is at least \((1+\delta)^{-p}t^2H/40\), since \(1-c_i\ge t^2d_i^2/40\) for \(|td_i|\le2\pi\). The positive coefficient in the Taylor bound is below \(0.007\), and the subtraction coefficient exceeds \(0.019\). This proves the induction including \(H=0\). The empty and one-vertex cases need no estimate.

## 2. All frequencies, with explicit constants

We show for \(0<|t|\le\pi\), \(n\ge2\),
\[
 |\phi_T(t)|\le (10^{10}/(\sigma |t|))^{64}.
 \tag{1}
\]
For \(|t|\le2\pi/n\) this follows from Section 1 and \(W=12\sigma^2\). For \(|t|\ge\pi/2\), exchange the members within each disjoint pair of adjacent positions. The resulting bound \(\cos(t/2)^{\lfloor n/2\rfloor}\le e^{-n/10}\) suffices since \(\sigma|t|\le4n^{3/2}\). Values \(n<12\) also follow from the trivial bound of 1.

In the intermediate range use \(t>0\) by symmetry. Put \(b=\lfloor2\pi/t\rfloor\) and \(K=\lceil n/b\rceil\). Split the positions into \(K\) consecutive blocks as equal as possible. All sizes are between 3 and \(b\), \(K\le n/3\), and
\[
 2K\le nt\le2\pi K.
\]
Indeed \(b\ge4,\ b\ge3\pi/(2t)\), and \(nt>2\pi\). Condition on the unordered sets filling each block. Cross scores are fixed, so the modulus is bounded by the expected product of the block moduli. Apply Section 1 on every block. Reserve half the exponent, 64, for the deterministic part. Each \(D_Bt^2/L\le2\pi^2/L<1\) and \(\sum_B D_B\ge n^2/(3K)\), so these factors cost at most \(e^{-K/1600}\) by \(\log(1+x)\ge x/2\) on \([0,1]\).

Put \(\rho=\sqrt H/n\). For each vertex \(i\), let \(B(i)\) be its block and \(p_i=(|B(i)|-1)/(n-1)\ge1/(3K)\). Conditional on the block size, \(Z_i=d_i^{B(i)}-p_i d_i\) is a centered sample sum of at most \(n/K\) signs without replacement. Thus
\(\Pr(|Z_i|>v)\le2 e^{-Kv^2/(2n)}\)
by [Hoeffding's sampling comparison](https://doi.org/10.1080/01621459.1963.10500830). Integration and Jensen's inequality yield
\(\mathbb E e^{K\sum Z_i^2/(4n^2)}\le3\).
Consequently, except for probability at most \(3e^{-\rho^2/(144K)}\), we have \(\sum Z_i^2\le H/(36K^2)\), giving \(\sum H_B\ge H/(36K^2)\) by the norm triangle inequality. Multiplying the remaining factors and using \(\prod(1+x_i)\ge1+\sum x_i\) gives
\[
 |\phi_T(t)|\le e^{-K/1600}\big((1+\rho^2/600000)^{-64}
                                 +3e^{-\rho^2/(144K)}\big).
\]
Finally \(\sigma t\le2K\sqrt{\rho^2+1/2}\). For the first term use \((\rho^2+1/2)^{32}(1+\rho^2/600000)^{-64}\le600000^{32}\). For the second use \((\rho^2+1/2)^{32}e^{-\rho^2/(144K)}\le(4609K)^{32}\), by elementary maximization. The maxima of \(K^a e^{-K/1600}\) for \(a=64,96\) give (1).

## 3. A finite Gaussian replacement with no kernel truncation error

Let \(P\) be the probability law in the theorem, with \(h\) extra fair Bernoulli variables. Its standard deviation is \(S=(\sigma^2+h/4)^{1/2}\). Assume \(n\ge2\) and \(n+2h\ge10^{900}\), so \(S\ge10^{449}\) and \(n\le5S\). Write \(r=n/S\) and let \(\psi(u)\) be the characteristic function of the centered law divided in scale by \(S\). For \(0<|u|\le\pi S\),
\[
 |\psi(u)|\le(2\cdot10^{10}/|u|)^{64}.
 \tag{2}
\]
If \(\sigma^2\ge S^2/2\) use (1). Otherwise \(|\cos(u/(2S))|^h\le e^{-u^2/4}\).

Represent the order by independent uniform clocks \(U_i\) on \([0,1]\), reading the largest first. The centered score before adding the extra Bernoulli variables is
\[
 \sum_i d_i L_0(U_i)+\sum_{i<j} A_{ij} K_0(U_i,U_j),
 \quad L_0(x)=x-1/2,\quad
 K_0(x,y)=\tfrac12\operatorname{sgn}(x-y)-(x-y).
\]
The kernel is centered in each variable. Both functions have squared norm \(1/12\), giving the variance used in Section 1 by orthogonality. For fixed \(x\), \(K_0(x,U)\) is uniform on \([-1/2,1/2]\).

Let \(J=\{i: |d_i|>S^{3/4}\}\), so \(|J|\le12\sqrt S\). Delete the kernel terms meeting \(J\). This costs at most \(\sqrt5 |u| S^{-1/4}\) in the characteristic function by orthogonality. Keep their linear terms as independent uniforms of half-widths \(b_i=|d_i|/(2S)\le r/2\). On the \(m=n-|J|\) other vertices replace each random evaluation \(f\mapsto f(U_i)\) on mean-zero functions by an independent isonormal Gaussian \(G_i(f)\). This means a centered Gaussian linear process with covariance \(\langle f,g\rangle_{L^2}\), realized by independent standard normals in an orthonormal basis. Bilinear kernel integrals exist by \(L^2\) approximation. Replace the extra Bernoulli variables by centered normals of the same variance too.

Here are details of the replacement error. For a vertex being replaced, its centered contribution given the other coordinates has matching conditional first and second moments before and after replacement. Its unconditional second moment is \(\gamma_i=(d_i^2+m-1)/(12S^2)\). With the original evaluation, condition on \(U_i=x\). Each other vertex contributes independently either a centered uniform or a Gaussian of fixed variance \(1/(12S^2)\), with law independent of \(x\). Adding the linear term therefore gives fourth moment at most \(3\gamma_i^2\). After replacement the fourth moment is at most \(9\gamma_i^2\), since conditional Gaussian fourth moment is three times the squared variance and \((\int f^2)^2\le\int f^4\). This reasoning applies to random \(L^2\) functions formed by the finitely many other coordinates, by Fubini and the finite fourth moments just bounded. The analogous bounds hold for each extra coin with \(\gamma=1/(4S^2)\). The sum of all these \(\gamma\)'s is at most 2, and each is at most \(S^{-1/2}\). Cauchy–Schwarz for the third absolute moments and second-order Taylor expansion now give the following bound for the proxy characteristic function \(\Psi\):
\[
 |\psi(u)-\Psi(u)|\le (3|u|+2|u|^3)S^{-1/4}.
 \tag{3}
\]

## 4. Sign of the proxy integral

In the basis \(s_k(x)=\sqrt2\sin(2\pi kx),\ c_k(x)=\sqrt2\cos(2\pi kx)\) for \(k\ge1\),
\[
 K_0(x,y)=\sum_{k\ge1}\frac{s_k(x)c_k(y)-c_k(x)s_k(y)}{2\pi k}
\]
in \(L^2\), and \(L_0\) uses only sine coordinates. Condition on the Gaussian cosine coordinates. Then
\[
 \Psi(u)=\prod_{i\in J}\operatorname{sinc}(b_i u)\ \mathbb E e^{-V u^2/2},\qquad
 V=\lambda+\|\ell+B G\|^2.
\]
Here \(\lambda=h/(4S^2)\), \(\ell\) is the fixed sine coefficient vector of the retained ordinary linear terms, \(B\) is block diagonal with blocks \(A_{\bar J}/(2\pi k S)\), and \(G\) denotes independent Gaussian cosine coordinates. The squared norm converges in expectation. Put \(w=\sum_{i\in J} b_i^2/3,\ \nu=\mathbb E V\). Then
\[
 1-5S^{-1/2}\le w+\nu\le1,\qquad
 \mathbb E V^2\le3\nu^2,\qquad
 \operatorname{tr}(BB^*)=m(m-1)/(24S^2).
\]
Use the fourth-moment bound for a Gaussian norm for the middle inequality, or expand the squared sum of squares and use Cauchy–Schwarz on each pair.

Let \(U=10^{12}\). We claim uniformly for \(0\le a\le r\) that
\[
 \int_0^U u^2\operatorname{sinc}(a u)\Psi(u)\,du>10^{-37}.
 \tag{4}
\]

**Case \(r\ge1\) or \(w\le1/2\).** First the integral past \(U\) is negligible. For \(u\ge U\), completing Gaussian squares gives
\[
 \mathbb E e^{-V u^2/2}\le
 \prod_{k\ge1}\det\left(I+\frac{u^2 A_{\bar J}^{\mathsf T} A_{\bar J}}{4\pi^2 k^2 S^2}\right)^{-1/2}
 \exp\left(-\frac{u^2(\lambda+\|\ell\|^2)}{2(1+u^2 r^2/24)}\right).
\]
This uses \(\|B\|_{\rm op}^2\le\operatorname{tr}(BB^*)\) and follows first with finitely many blocks, then by convergence. When \(r>u^{-1/2}\), \(m(m-1)\ge n^2/8\). Indeed either \(J\) is empty or \(n>S^{3/4}\) and at most \(12\sqrt S\) vertices were removed. Keep the first 32 determinants, bounding each determinant below by 1 plus the trace of the added matrix. This gives an upper bound \((600/\sqrt u)^{32}\). When \(r\le u^{-1/2}\), we must have \(w\le1/2\), so \(\lambda+\|\ell\|^2=\nu-\operatorname{tr}(BB^*)\ge0.4\) and the exponential is at most \(e^{-u/10}\). The absolute tail after multiplication by \(u^2\) is less than \(10^{-65}\).

Interpret \(\operatorname{sinc}(b u)\) as the characteristic function along one axis of a uniform direction in three dimensions multiplied by \(b\). Let \(Z\) sum the independent vectors of lengths \(a\) and \(b_i\). For a fixed \(V>0\), the full radial integral is
\[
 \int_0^\infty u^2 e^{-Vu^2/2}\operatorname{sinc}(a u)
                 \prod_{i\in J}\operatorname{sinc}(b_i u)\,du
 =\sqrt{\pi/2}\,V^{-3/2}\mathbb E_Z e^{-|Z|^2/(2V)}.
\]
This is the three-dimensional Gaussian Fourier integral in polar coordinates. Its average over \(V\) is justified by the absolute bound just established. In particular every conditional integral is nonnegative. By the second-moment inequality and Markov's inequality,
\(\Pr(3\nu/4\le V\le20)\ge1/48-3/400>1/80\).
On this event Jensen's inequality bounds the last expectation below by
\(\exp(-(a^2+3w)/(2V))\).
If \(r\ge1\), then \(n\ge S\) so \(\nu\ge m(m-1)/(24S^2)\ge r^2/25\). If \(r<1\), then \(\nu\ge0.49\) here. In either case the exponent is at least \(-67\). The integral before removing the tail thus exceeds \(1/(80\cdot100\cdot3^{67})>10^{-36}\).

**Case \(r<1,\ w>1/2\).** Here \(a\le1\), \(b_i\le1/2\). All the sinc factors are nonnegative through \(u=\pi\). On \([0,2]\), Jensen and \(\operatorname{sinc}(x)\ge e^{-x^2/5}\) for \(0\le x\le\pi/2\) bound the integrand below by
\(u^2(1-u^2/6)e^{-3u^2/5}\).
Its integral exceeds \(1/2\) by the odd Taylor polynomial of order 5 in \(3u^2/5\) for the exponential. On \([\pi,2\pi]\), a negative contribution needs \(\operatorname{sinc}(a u)<0\), with absolute value at most \(1/\pi\). The uniform factors have product at most \(e^{-w u^2/2}\le e^{-u^2/4}\) by Euler's product. For \(u\ge2\pi\) put \(v=u/2\). For \(0\le t\le v\),
\(|\operatorname{sinc}(t)|\le v^{-t^2/v^2}\):
use the Gaussian upper bound below \(\pi\), and the decrease of \(\log(t)/t^2\) thereafter. The product therefore costs at most \((2/u)^{12 w}\le(2/u)^6\). The total possible subtraction is at most
\[
 (2+4/\pi^2)e^{-\pi^2/4}+\frac8{3\pi^3}<0.30.
\]
This proves (4).

## 5. First differences and descent at fixed \(n+2h\)

Write \(x=k+1/2-\mu\), \(\mu\) the center, and \(a=x/S\). For \(0<x\le n\), Fourier inversion and symmetry give
\[
 \frac{\pi S^3}{x}(P(k)-P(k+1))=
 \int_0^{\pi S} u^2\operatorname{sinc}(a u)\operatorname{sinc}(u/(2S))\psi(u)\,du.
\]
The tail above \(U\) costs less than \(10^{-70}\) by (2). The change on \([0,U]\) in replacing this integrand by that of (4) is at most
\(3U^6 S^{-1/4}+U^5/S^2<10^{-39}\)
by (3) and \(1-\operatorname{sinc}(v)\le v^2/6\). Hence these bonds have the required strict sign.

Induct on \(n\) at fixed \(n+2h\). For \(n=0,1\) only a binomial remains. Otherwise condition on the unordered first two vertices of the order. Their two orders contribute precisely one additional \(1+q\), a common cross shift, and the polynomial on the other \(n-2\) vertices. The new center is displaced by \((d_i+d_j)/2\), at most \(n-2\) in absolute value. Thus every right bond with \(x>n\) is on the right in every child at the same fixed total parameter. Induction proves the weak sign there. Reversal supplies the other half. This proves the theorem.

## What is still needed

The angular identity and the first potential bound in Section 1 are exact for all orders. They do not imply positivity of the whole signed integral on their own. For example, in the transitive case the centered characteristic function is negative between its first two distinct positive zeros (for \(n\ge4\)). The numerical loss comes in controlling the high-frequency contribution and transferring the positive integral through (3). Any finite-size improvement has to control those errors or replace that comparison. A contraction of a pair as a single weighted vertex would require another lemma, since even a three-object comparison after contraction can fail, as recorded on issue #1263.
