# Effective comparison, part IV. Signs and the bounded minority

Use the parameters of [part III](EffectiveLaw.md):
\[
 A\ge10^6,\quad B=10^{A^{10}},\quad K=B^{10000},\quad T(A)=10^{K^{1000}}.
\]
For the normalized major enumerator \(F\) on \(N\ge T(A)\) tokens, suppose there are at least two species. Write \(\mu,\sigma\) for its mean and standard deviation. For **any** nonzero symmetric unimodal polynomial \(H\) with nonnegative coefficients, let \(P=FH\) (normalized), with mean \(\mu_P\) and standard deviation \(\sigma_P\).

* At every bond \(k-1,k\) with \(4\sigma_P\le |k-1/2-\mu_P|\le A\sigma\), the first difference of \(P\) has the weak sign toward the mean.
* Taking \(H=1\), the first differences in \(|k-1/2-\mu|\le A\sigma\) cannot exhibit a negative difference followed by a positive one.

There is no centering assumption on the actual mode. The sign argument is a quantitative version of the smooth convolution argument in the lab's [SparseCentralShape](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/SparseCentralShape.md) and [Cinna Davis's eventual theorem](https://github.com/1337isnot1337/solved-conjectures/blob/8360bb8f976c56f9083ef4798b5fa5d17529650c/research/bressoud-goulden/eventual.md).

## 1. Convolution and the derivative comparison

First suppose \(s=N-\max_i a_i\ge K\), and use part III. Let \(\tau=\sigma_P/\sigma\ge1\). For the first assertion it suffices to consider \(4\tau\le A\), and the second uses \(\tau=1\). Scale the law of \(H\) about its center by \(1/\sigma\), then smooth it by a uniform on \([-1/(2\sigma),1/(2\sigma)]\). Call the resulting symmetric unimodal law \(J\), of variance \(\tau^2-1+1/(12\sigma^2)\). Its unimodality follows by the expansion in nonnegative centered intervals.

Write the proxy of part III as \(g*h\), with \(g=\varphi\) and \(h=\delta_0\) in the normal case. Let \(G=g*J,\ f=G*h\). At the sites \(x=(k-j/2-\mu_P)/\sigma\), the scaled differences \(\sigma^{j+1}\Delta^j P(k)\) for \(j=1,2\) differ from \(f^{(j)}(x)\) by at most
\[
 2B^{-1}\ \text{ in the normal case},\qquad
 2N^{-1/2000}\ \text{ in the other case}.
\]
Indeed convolve the comparisons in part III with the unsmoothed lattice law first. Adding the continuous half-cell moves either derivative by at most \(\|g^{(j+1)}\|_\infty/(2\sigma)\), and \(\sigma\ge N/10\).

In the respective cases put
\[
 (c,C,L,v)=
 \begin{cases}
 (e^{-100A^2},10,0,1),\\
 (e^{-K^{10}},K^{10},10K,1/(100K^2)).
 \end{cases}
\]
For \(|x|\le A+L+1\) we have
\[
 G'(x)=-x k(x),\qquad c\le k(x)\le C,\qquad
 \|G'''\|_\infty\le C.
\]
The letter \(k\) in \(k(x)\) denotes a function, extended by continuity at zero. For the upper bounds use part III and symmetry. For the lower bound the sum of the uniform terms in \(g\) and the law \(J\) is symmetric unimodal. It is a mixture of centered intervals \([-b,b]\) by horizontal levels, with \(\mathbb E b^2\le 3(\tau^2+1)\). Consequently \(b\le4A\) with probability at least \(1/2\). Independently, the normal variance \(V_*\) lies between \(\mathbb E V_*/2\) and 20 with probability at least \(1/24\) by the second-moment inequality and \(\mathbb E V_*^2\le3(1.01)^2\). In the normal case \(V_*=1\). The negative derivative divided by \(x\) for a normal of variance \(u\) convolved with an interval of radius \(b\) is
\[
 (2\pi)^{-1/2}u^{-3/2}\exp(-(x^2+b^2)/(2u))
 \frac{\sinh(x b/u)}{x b/u}.
\]
The last ratio is at least 1. Use the indicated events and the lower bound on \(\mathbb E V_*\) in part III. This gives the stated \(c\). The interchange of derivatives is justified by the Gaussian bound in the normal case, and by the integrable Fourier bounds for the conditional normal mixture in part III in the other case. Specifically the determinant estimate bounds \(\mathbb E \exp(-u^2 V_*/2)\) before any uniform factors are included. The same argument gives \(G'(x)<0\) on the whole open positive half-line.

## 2. A quantitative single crossing

Set \(D_0=A+L+1\), \(\delta=c^2 v/(1000 C^2 D_0^2)\). For \(|x|\le A\),
\[
 |f'(x)|\le2\delta\quad\Longrightarrow\quad f''(x)\le-4\delta.
 \tag{1}
\]
For a point mass \(h\) at zero, \(|x|\le2\delta/c\) and \(G''(0)\le-c\), so the claim follows by the third derivative bound.

Otherwise let \(p\) denote the log-concave density of \(h\), and \(T\) a random variable of that law. Its mean is zero and variance at least \(v\). Write \(Y=T-x\). Then \(f'(x)=\mathbb E[Y k(Y)]\) by symmetry and \(\mathbb E|Y|\ge v/D_0\). If \(|f'|\le2\delta\), both \(\mathbb E Y_+\) and \(\mathbb E Y_-\) are at least
\(m=c v/(4C D_0)\).
In particular \(x\) is interior to the support. Take a supergradient \(s\) of \(\log p\) there. Integration by parts gives
\[
 f''(x)-s f'(x)=\int (t-x) k(t-x)\,(dp(t)-s p(t)\,dt).
\]
Use one-sided interior values for the endpoint jumps and zero outside. A bounded compact log-concave density is of bounded variation and locally absolutely continuous in its positive interior. On the right of \(x\) the signed measure is nonpositive, and on the left it is nonnegative, including any endpoint jumps.

For \(s\ge0\), the right side is at most
\(-c(\Pr(Y>0)+s\mathbb E Y_+)\)
by keeping the positive half-axis of \(Y\) and integrating \(Y\,dp\). For \(s<0\) use
\(-c(\Pr(Y<0)+|s|\mathbb E Y_-)\).
Thus the term \(s f'(x)\) is absorbed by \(c|s|m\), and \(f''(x)\le-c m/D_0\), proving (1). This estimate does not require a bound on a log derivative near the edge of a simplex projection.

There is a unique mode \(x_*\) on the full line. Indeed the derivative has strict signs outside the support of \(h\) by the signs of \(G'\), and the same argument with a compact interval containing that support gives negative second derivative at every zero. With \(h=\delta_0\) this follows directly. The centered density \(f\) has variance at most \(1.02\tau^2\), so \(|x_*|\le2\tau\). To see the mode bound for a unimodal law, split the horizontal level intervals at a mode \(b\) and sample \(b+U V\), where \(U\) is uniform on \([0,1]\) and independent of the signed endpoint offset \(V\). For a centered law \(b^2\le\mathbb E V^2/4\), and \(\operatorname{Var}+b^2=\mathbb E V^2/3\).

By (1), the portion with \(|f'|\le2\delta\) in the window is a single interval about the mode. The derivative can leave it only in the decreasing direction and cannot return. Each end is within \(1/2\) of the mode, since the slope of the derivative is at most \(-4\delta\) inside. Both comparison errors of Section 1 are below \(\delta\) by the explicit \(B,K,N\). This proves the outer signs. Between consecutive uncertain bonds, the intervening integer has its scaled coordinate in this interval, so the discrete second difference is strictly negative. This proves the second assertion.

## 3. A bounded minority

Now let \(1\le s<K\). Put \(M=N-s\). Then \(M\ge64s\), so the root is unimodal by [the dominant-letter theorem](DominantLetter.md). We show that every positive superlevel interval of \(F\) has midpoint within \(M\) of the mean. Consequently convolution with any \(H\) as above has the required outer signs. Indeed expand \(F\) by horizontal levels, then every summand multiplied by \(H\) is symmetric unimodal at a center within \(M\) of \(\mu_P\), and \(4\sigma_P\ge M\) by conditioning on the largest letter first.

When \(s=1\) this is immediate. For \(s\ge2\) scale the uncentered score by \(1/M\). Its interval probabilities differ by at most \(10(s+1)^2/M\) from those of \(Z\), the sum of \(s\) independent continuous uniforms on \([0,1]\). Indeed, except for probability at most \((s+\binom{s}{2})/M\), deletion of the largest letter occurs first and the identity permutation occurs in the cycle expansion of \(G(s,M-1)\). That term is the sum of \(s\) independent discrete length-\(M\) uniforms and a residual score between 0 and \(s+s(s-1)/2\). Round down the continuous uniforms to couple the two sums. The displacement is at most \((s^2+2s)/M\), and \(Z\) has density at most 1.

The density of \(Z\) increases strictly up to \(s/2\) on its support and is symmetric. This follows by convolution, beginning with the triangular density. For any two grid intervals of length \(1/64\) with endpoints multiples of \(1/64\) inside the support, if the second lies strictly closer to the center than the first, its probability exceeds the first by at least \(1/(64^s s!)\). Indeed the distribution function is
\(\sum_{j=0}^s(-1)^j\binom sj (x-j)_+^s/s!\)
by inclusion-exclusion on the cube. The same strict ordering holds for the **average lattice coefficient per site** in these half-open intervals. The interval errors are smaller than half the stated gap even after allowing \(128/M\) for a one-site difference in the number of sites. More explicitly each interval has at least \(M/64-1\) sites, so if the second average were no larger its probability could exceed the first by at most \(128/M\). We have \((20(s+1)^2+128)64^s s!<M\) from \(N\ge10^{K^{1000}}\).

Every mode in the scaled units lies within \(1/8\) of \(s/2\), by comparing consecutive such grid intervals between \(s/2-1/8\) and \(s/2\) and their reflections, using unimodality. Write \(l,u\) for the scaled endpoints of a positive superlevel interval, which contains the modes. If \(l+u\le s-1\), then \(l\le s/2-7/8\) and \(u\ge s/2-1/8\). Choose a grid interval inside \([l,l+1/16]\), and another inside \([u+1/16,u+1/8]\). The latter is inside the support of \(Z\) and strictly closer to its center, yet every coefficient there is below the superlevel threshold while every one in the first interval meets it. This is impossible. Applying the same result to the reversed tournament gives \(2D/M-l-u>s-1\), where \(D=\sum_{i<j}a_i a_j\). The reversal identity follows by reflecting each Gaussian product and complementing its shift. Since \(s\le D/M<s+1\), this proves the midpoint bound and completes both assertions.
