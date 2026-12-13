# Effective comparison, part I. Rectangles

This is one of the technical appendices to [the unrestricted finite reduction](EffectiveReduction.md). All polynomials in these appendices are divided by their value at one when used as probability laws. Write
\[
 G(h,w)={h+w\brack h}_q,\quad b=h+w,\quad V=hw(b+1)/12
\]
where \(1\le h\le w\). Omit constant factors. Write \(\phi\) for a centered characteristic function and \(\Delta^j P(k)=[q^k](1-q)^jP(q)\). We use unnormalized coordinates for means and standard deviations. The elementary estimates below are included to specify every large constant in the reduction. They follow the interval sampling and logarithmic estimates of the lab's [central shape notes](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/CentralUnimodality.md) and [Cinna Davis's effective work](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective.md).

## One rectangle

For \(x=b|t|\le1\) the characteristic function is positive and
\[
 -Vt^2/2-24Vb^2 t^4\le\log\phi(t)\le -Vt^2/2.
 \tag{1}
\]
Indeed \(\phi=\prod_{l=1}^h\operatorname{sinc}((w+l)t/2)/\operatorname{sinc}(lt/2)\). In \(-\log\operatorname{sinc}(u)\) the nonquadratic remainder is increasing on \([0,\pi/2]\) and at most \(u^4/135\) by Euler's sine product. Use \(hb^2/24\le V\le h b^2\).

For \(x\ge1,\ |t|\le\pi\),
\[
 |\phi(t)|\le e^{-10^{-6}h}.
 \tag{2}
\]
To see this, use the sum of a uniform \(h\)-subset of \(b\) consecutive integers up to translation. Draw \(h\) ordered disjoint random pairs successively without replacement, then choose one endpoint independently in every pair. The conditional modulus is a product of \(|\cos(t(y-z)/2)|\). The mean phase on the full interval has modulus at most \(0.98\). For \(1\le x\le2\pi\) use
\[
 |\operatorname{sinc}(x/2)|/\operatorname{sinc}(x/(2b))
 \le\operatorname{sinc}(x/2)/\operatorname{sinc}(x/4)
 =\cos(x/4)\le\cos(1/4).
\]
For \(x\ge2\pi\) use \(\pi/x\). Throughout the first \(\max(1,\lfloor h/1000\rfloor)\) draws at most \(0.001 b\) points have been removed, so the remaining mean phase has modulus at most \(0.99\). On distinct random points from the remaining set, \(\mathbb E\cos(t(y-z))\le0.99^2\) by expanding the squared modulus. Thus the expected absolute half-angle cosine is at most \(\sqrt{(1+0.99^2)/2}<0.997\) at every one of these draws. There are at least \(h/2000\) such draws. Iterating conditional expectation proves (2).

For \(x\ge(100h)^4\), use the permutation-cycle expansion in [DominantLetter, Section 2](DominantLetter.md). A cycle deficit \(d\) occurs with probability at most \(h^{2d}/(w+1)^d\), since a permutation of deficit \(d\) is a product of \(d\) transpositions. It supplies at least \((h-2d)_+\) fixed points. Each fixed point gives an interval of modulus at most \(2\pi/x\). Using \(w+1\ge x/(2\pi)\) for the probability gives
\[
 |\phi(t)|\le\sum_{d=0}^{h-1}(7h^2/x)^d (7/x)^{(h-2d)_+}
 \le h x^{-h/4}\le x^{-h/8}.
\]

It follows on the full lattice frequency range that
\[
 |\phi(t)|\le (1+10^{-1000}Vt^2)^{-p},
 \quad p=\begin{cases}8& h\ge256,\\1/64&h<256.\end{cases}
 \tag{3}
\]
For the intermediate interval \(1\le x\le(100h)^4\), use \(p\log(1+10^{-1000}100^8h^9)\le10^{-6}h\). Up to \(h=10^{20}\) use \(\log(1+y)\le y\), and above that use \(88\log h\le10^{-6}h\). In the final interval use \(1+10^{-1000}Vt^2\le x^3\) and \(3p\le h/8\).

## Products

We call a product admissible here if it is assembled from rectangles of smaller side at least 256 and groups of arbitrary rectangles in which the largest individual variance is at most \(1/512\) of the group variance. Either kind of factor may be absent. For the total standard deviation \(\sigma>0\), (3) implies
\[
 |\phi(t)|\le(1+10^{-1003}\sigma^2t^2)^{-8}.
 \tag{4}
\]
In a group of variance \(v\), for each constituent variance \(u\) use
\(\log(1+c u)\ge(512u/v)\log(1+c v/512)\)
by concavity. Then multiply the estimates, using \(\prod(1+x_i)\ge1+\sum x_i\).

If \(P\) is such a product, \(B\ge10^{20}\), and \(\lambda=\max b_i/\sigma\le10^{-50000} B^{-1000}\), then, for \(j=1,2\),
\[
 \sup_k \left|\sigma^{j+1}\Delta^j P(k)-
 \varphi^{(j)}((k-j/2-\mu)/\sigma)\right|<B^{-1},
 \qquad \varphi(y)=e^{-y^2/2}/\sqrt{2\pi}.
 \tag{5}
\]
For clarity, throughout the reduction a comparison of this form uses Fourier inversion with \(u=\sigma t\). The multiplier after centering on the bond or the second-difference site is \((-iu)^j\operatorname{sinc}(u/(2\sigma))^j\). The loss from replacing the sinc power by 1 is at most \(u^2/(12\sigma^2)\). Integrate absolute errors over \(u>0\) with prefactor \(1/\pi\). Through \(U=10^{1000}B^{10}\), (1) gives characteristic error at most \(24\lambda^2 u^4\). Thus the total low cost is at most \(100\lambda^2 U^7\). Above \(U\), (4) and the Gaussian each cost at most \(10^{8024}U^{-13}\). The sum is smaller than stated. These inequalities use very large safety margins.
