# A product estimate on the common variance scale

Appendix to [the moment comparison](MomentWindow.md). The low-frequency expansion and the use of a binomial coefficient on a circle build on [Davis's effective Fourier estimates](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective-fourier.md). We use the smaller variance scale, a fourth power sum, a circular average in the binomial bound, and a bound relative to the variance of **each** rectangle at high frequencies.

Let \(N\ge191,\ s>0,\ G=12s^2/N^2\ge64\). Suppose \(P\) is a translated product of Gaussian rectangles, divided by its value at 1, with mean \(\mu\) and variance \(r s^2,\ r\ge1\). Omit constant factors. Every side sum is at most \(N-1\). Let \(p_r(x)=r^{-1/2}e^{-x^2/(2r)}\). Then
\[
 \left|\sqrt{2\pi}s^{j+1}\Delta^jP(k)-
 p_r^{(j)}((k-j/2-\mu)/s)\right|<
 \begin{cases}0.007& j=1,\\ 0.018& j=2.\end{cases}
 \tag{1}
\]
This gives (6) of the parent note by taking the negative of both differences and averaging.

## Low frequencies

For a rectangle of sides \(1\le h\le w\), write \(B=h+w,\ g=hw(B+1)/12,\ \rho=hw/B,\ a=B(B+1)/N^2,\ G_i=12g/N^2=\rho a\). The centered characteristic function is
\[
 \Psi(t)=\prod_{j=1}^h\operatorname{sinc}((w+j)t/2)/\operatorname{sinc}(jt/2).
\]
As in [part I](EffectiveRectangles.md), until \(Bt=2\pi\) for \(t\ge0\) we have \(0\le\Psi(t)\le e^{-gt^2/2}\) by Euler's sine product. On \(Nt\le\sqrt6\) we also have
\[
 -\log\Psi(t)-gt^2/2
 \le \frac{12gN^2t^4}{2880(1-6/(4\pi^2))}.
 \tag{2}
\]
Indeed the quartic coefficient of \(-\log\operatorname{sinc}(x/2)\) is \(1/2880\). In each logarithm from Euler's product use
\((c^\ell-d^\ell)/\ell\le(c^2-d^2)c^{\ell-2}/2\)
for \(0\le d\le c\le6/(4\pi^2),\ \ell\ge2\), by integration. Finally
\(\sum_{j=1}^h((w+j)^4-j^4)=12g(B^2-hw+B)\le12gN^2\).

Set \(u=st,\ y=Nt,\ L=\sum G_i=rG\), and let \(\Phi\) denote the product of centered characteristic functions. As in part I, the absolute integration cost over positive \(u\) has prefactor \(\sqrt{2/\pi}<0.8\) after the scaling of (1), with weight \(u^j\). Through \(u=\sqrt{G/2}\) the characteristic error is bounded by
\[
 (0.06 r/G) u^4 e^{-r u^2/2}
\]
by (2). The lattice sinc multiplier costs at most \(u^2 e^{-r u^2/2}/(G N^2)\). Extending both bounds to infinity gives integrated cost at most
\(0.06 c_j/G+3/(G N^2)\)
with \(c_1=6.4,\ c_2=15\), by Gaussian moments and \(r\ge1\). From \(\sqrt{G/2}\) through \(t=2\pi/N\) use the normal upper bound on \(\Phi\), and also pay for the normal tail to infinity. Their combined cost is below \(2\cdot10^{-6}\), by integrating \(u^2e^{-u^2/2}\) from \(\sqrt{32}\) by parts.

## Frequencies \(2\pi\le y\le\pi N\)

We prove
\[
 |\Phi(t)|\le e^{-0.52 L}\max(1,y/(90L))^{-0.15L}.
 \tag{3}
\]
It suffices to prove this with \(G_i\) instead of \(L\) in both exponents for each individual factor, keeping \(L\) in the denominator. For \(Bt\le2\pi\), the exponent \(g t^2/2=G_i y^2/24\) suffices.

Suppose now \(Bt\ge2\pi\). Let \(f\) be the modulus of the mean phase on \(B\) consecutive integers. Then \(f\le\pi/(Bt)\le1/2\). If \(B\ge16\), then \(f\le0.26\). Indeed for \(Bt\ge4\pi\) use the preceding bound, and for \(x=Bt/2\in[\pi,2\pi]\) use \(|\operatorname{sinc} x|\le1/4\) and \(\operatorname{sinc}(x/B)\ge1-(\pi/8)^2/6\). The first inequality follows from \(|\sin x|\le x-\pi\) up to \(x=4\) and \(|\sin x|\le1\) thereafter.

If \(B<35,\ \rho<4\), the random-pair argument of part I gives \(|\Psi|\le\sqrt{(1+f^2)/2}<0.8\) using just one pair. This suffices because
\[
 4(35/N)^2(0.52+0.15\log^+(\pi N/5760))<0.2.
\]
The left side is decreasing for \(N\ge191\), and \(\log^+ u=\max(\log u,0)\).

In all other cases we first prove
\[
                        |\Psi|\le e^{-0.52\rho}.
 \tag{4}
\]
If \(\rho\ge4\), then \(B\ge16\). Use the subset-sum description, taking \(p=h/B\). The coefficient of \(z^h\) in \(\prod_{j=1}^B(1-p+p z e^{ijt})\) has modulus \(|\Psi|\) times the binomial mass at its mean \(h\). By Stirling's inequalities, using \(1/(12k)\) as upper log remainder at \(k!\), the reciprocal of that mass is at most \(\sqrt{2\pi\rho}\,e^{1/(12\rho)}\). On the circle \(z=e^{iv}\) the product modulus is at most
\(\exp(-\rho+\rho f\cos(v+\alpha))\)
for a fixed phase \(\alpha\), by \(1-x\le e^{-x}\) on each squared factor. Taking the average gives
\[
 |\Psi|\le\sqrt{2\pi\rho}\,e^{1/(12\rho)-\rho}
       \min\{e^{(\rho f)^2/4},e^{\rho f}\}.
\]
The quadratic bound uses the series \(\sum_{k\ge0}(x/2)^{2k}/(k!)^2\) for the mean of \(e^{x\cos v}\). Through \(4\le\rho\le12\), use convexity of
\(\log(2\pi\rho)/(2\rho)+1/(12\rho^2)+0.26^2\rho/4\);
the values at both ends are below \(0.48\). For \(\rho\ge12\) replace the last term by \(0.26\) and use decrease of the first two terms.

If \(\rho<4,\ B\ge35\), then \(h\le4\) since \(h(1-h/B)\) increases through \(B/2\). Use the cycle expansion of [DominantLetter, Section 2](DominantLetter.md) with interval length \(W=w+1\). Each fixed point has modulus at most \(1/(W\sin(\pi/B))<0.4\), since \(B/W\le35/32\). In general, if the fixed point modulus is at most \(v\le1\) with \(v>0\), the same calculation as in [ShortReduction, Section 1](ShortReduction.md) gives
\[
 |\Psi|\le\big(v+(h-1)/(2Wv)\big)^h .
 \tag{5}
\]
Use \(v=0.4,\ W\ge32\) to obtain (4).

Finally take \(z=y/(90L)>1\). If \(0.52+0.15\log z\le0.52/a\), (4) suffices. Otherwise
\(\log z>3(1/a-1)\ge-3\log a\).
We have \(B\ge16\) in the cases using (4), and
\[
 Bt\ge90 z G_i B/N\ge90 z\rho\,a^{3/2}/\sqrt{17/16}>16,
\]
using \(\rho\ge1/2\). Each fixed point has modulus at most \(2\pi/(Bt)\le\sqrt{\pi h/(Bt)}\). Use (5) with \(v=\sqrt{\pi h/(Bt)}\) when this is at most one. In fact \(4\pi h/(Bt)\le (28/90)z^{-1/2}<1\), by \(h\le2\rho\) and the preceding lower bound. Thus
\[
 |\Psi|\le(4\pi h/(Bt))^{h/2}
 \le ((28/90)z^{-1/2})^{h/2}
 \le e^{-0.52 G_i} z^{-0.15 G_i},
\]
since \(28e^{1.04}<90\). This proves (3).

To integrate (3), set \(U=90L\sqrt{G/12}\). The remaining cost is at most
\[
 0.8\, e^{-0.52L} U^{j+1}
 \left(\frac1{j+1}+\frac1{0.15L-j-1}\right).
\]
This decreases with \(L\ge64\) after replacing \(G\) by \(L\). At \(64\) the bounds are below \(10^{-6}\) and \(0.0033\), respectively. Adding the low and intermediate costs proves (1). The rational arithmetic is included in **check_moment_window.py**.
