# A shorter unrestricted finite reduction

Research draft, 2026-12-13. The [major-index question](https://github.com/1337isnot1337/solved-conjectures/issues/1263) is still open in this work. The purpose of this note is to give a quantitative theorem for every orientation and every profile, without a minimum conditional smoothing assumption. It strengthens [the first explicit reduction](EffectiveReduction.md). Its four appendices are reused below with the indicated numerical improvements. There is no claim of priority or outside review.

**Theorem.** Any counterexample to tournamented-major-index unimodality with positive multiplicities has total word length
\[
 N<10^{10^{3000}}.
\]
This is far beyond a practical finite search. The [qualitative eventual theorem](https://github.com/1337isnot1337/solved-conjectures/blob/8360bb8f976c56f9083ef4798b5fa5d17529650c/research/bressoud-goulden/eventual.md) and [the effective minimum-variance criterion](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective.md) of Cinna Davis and the lab notes cited in the appendices are the starting points.

Write
\[
 H=10^{70},\qquad \theta=H^{-2},\qquad A=H^4,\qquad K=10^{1200},\qquad R_0=10^{10^{2800}}.
\]
Here \(H\) denotes a height threshold. We use \(n\) for **remaining word length**, not number of letters, except when quoting the local notation in a cited appendix. All probability laws are normalized by the polynomial's value at 1. A bond with endpoints \(k-1,k\) has coordinate \(x=k-1/2-\mu\) about the relevant mean. The outer sign means \(P(k)\le P(k-1)\) for positive \(x\) and the reversed inequality for negative \(x\).

The two changes that shorten the reduction are useful separately.

* The central comparison need only treat a band of width proportional to \(n\) adjoining \(4\sigma_P\). In the large-variance alternative it is automatically a narrow band in standard deviation units.
* Grouping through a fixed **fraction of word mass** produces a reserved smoothing factor on every branch. We do not charge all its accumulated mean displacements at once. A failure farther out must survive successively up to this stopping point, unless some intermediate polynomial already fails inside its own narrow band.

## 1. A simpler criterion for a product of rectangles

In a product \(Y\) of nonconstant Gaussian rectangles use \(b_i\) for the sum of the sides, and \(S\) for the standard deviation of the product. If
\[
 \lambda=\max_i b_i/S\le10^{-32},
\]
then for \(j=1,2\),
\[
 \sup_k\left|S^{j+1}\Delta^j Y(k)-
 \varphi^{(j)}((k-j/2-\mu_Y)/S)\right|<10^{-20},
 \qquad\varphi(u)=(2\pi)^{-1/2}e^{-u^2/2}.
 \tag{1}
\]
The error is less than \(10^{-40}\) if \(\lambda\le10^{-40}\).

Here is a proof using [part I](EffectiveRectangles.md). In its one-rectangle bound (3), replace \(10^{-1000}\) by \(10^{-40}\), retaining its exponents \(p\), with smaller side \(h\), larger side \(w\), \(b=h+w\), and \(z=b|t|\). For \(z\le1\) the logarithmic estimate there suffices. For \(1\le z\le100h\) use (2) there and
\[
 p\log(1+10^{-36}h^3)\le10^{-6}h.
\]
Use \(\log(1+y)\le y\) through \(h=10^{12}\) and \(32\log h\le10^{-6}h\) thereafter. For \(z\ge100h\), put \(s=\sqrt{\pi h/z}\), so \(7/z\le s\le1\). In the cycle expansion of [DominantLetter](DominantLetter.md), each fixed point has modulus at most \(7/z\). A permutation of deficit \(d\) contributes modulus at most \(s^{h-2d}\), even if \(h-2d<0\). Its probability is at most \((w+1)^{-d}\). Sum using the rising factorial formula for cycle counts and the arithmetic-geometric mean inequality. This gives
\[
 |\phi(t)|\le s^h\prod_{j=0}^{h-1}\left(1+\frac{j}{(w+1)s^2}\right)
 \le (s+\pi h/(zs))^h
 =(4\pi h/z)^{h/2}\le (z/h)^{-h/5}.
\]
At \(z=100h\) the desired comparison follows from the preceding logarithmic inequality, and thereafter the logarithmic growth in \(z\) of \((1+10^{-40} h z^2)^p\) is at most \(2p\le h/5\).

If at least half the product variance comes from rectangles with \(h\ge256\), use their product alone for a modulus bound. Otherwise use only the other rectangles. Each of those has variance at most \(256\lambda^2 S^2\), so the concavity argument of part I applies to that group. In either case
\[
 |\phi_Y(t)|\le(1+10^{-44} S^2 t^2)^{-8}.
\]
For \(|u|=S|t|\le1/\lambda\), keep the Gaussian decay in part I, (1). The characteristic function and lattice multiplier error after removing the factor \((-iu)^j\) is at most
\(\lambda^2(24u^4+u^2)e^{-u^2/2}\).
The total integrated low cost is below \(10^4\lambda^2\) by Gaussian moments. At higher frequencies the integrated cost, including the missing Gaussian tail, is at most \(2\cdot10^{352}\lambda^{13}\). This proves (1).

## 2. A fixed-parameter alternative at length at least \(R_0\)

Write \(F\) for the remaining enumerator, \(\sigma\) for its standard deviation, \(M\) for the greatest count and \(s=n-M\). Suppose at least two species remain. We use [part II](EffectiveSparse.md), [part III](EffectiveLaw.md), and [part IV](EffectiveSigns.md). In applying these references, total length is now \(n\), and the parameters \(K,B,T(A)\) in part III are replaced throughout by the three independent constants \(10^{1200},10^{20},R_0\), respectively. We record the numerical checks for making these substitutions.

**Bounded minority.** If \(s<K\), the argument of part IV, Section 3 applies verbatim. Indeed \(M\ge64s\) and
\((20(s+1)^2+128)64^s s!<M\)
since the decimal logarithm of the left side is below \(2000K\). The root is unimodal by [DominantLetter](DominantLetter.md) and the outer signs for \(FJ\) hold whenever \(|x|\ge4\sigma_{FJ}\), for any nonnegative symmetric unimodal multiplier \(J\).

**High variance.** In all the normal cases below, \(\sigma/n\ge\sqrt K/20\), and for \(j=1,2\),
\[
 \sup_k\left|\sigma^{j+1}\Delta^j F(k)-
 \varphi^{(j)}((k-j/2-\mu_F)/\sigma)\right|<10^{-20}.
 \tag{2}
\]
For the rest of this section suppose \(s\ge K\).

1. When \(M\ge10^{2000}s\), use part III, Section 1, using (1) here with error \(10^{-40}\) for the leading rectangle, whose side ratio is at most \(5/\sqrt K\). The other terms and scale change cost at most \(10^6\cdot10^{-2000}\). Conditioning on this first choice gives the variance lower bound.
2. Otherwise the clock parameter in part III, Section 2 is \(\epsilon=10^{-2020}\). If the mass of repeated species is at least \(n^{0.99}\), use the proof there. We have \(\sigma/n\ge\epsilon n^{0.495}/100\), low cost at most \(10^{6070} n^{-0.335}\) and high cost at most \(10^3 n^5\exp(-10^{-4050} n^{0.04})\), both below \(10^{-30}\). For instance \(10^{-4050} n^{0.04}>100\log n\) throughout this range.
3. Otherwise let \(J_0\) be the sparse parameter denoted by \(J\) in part III, Section 3. If \(J_0\ge K\), its variance comparisons give the claimed scale using that singleton mass is at least \(n/2\). Use the proof there with integration cutoff \(U=10^{40}\). Its low cost is at most \(10^6 U^6(n^{-0.005}+K^{-1/4})<10^{-50}\). The proof in part II actually gives \(10\exp(-10^{-22} v^{2/3})\) for \(v\ge10^{40}\). The only lower size requirement in the block proof after discarding small \(v\) is a block count at least 10, which follows from \(3(\text{block count})^3\ge v^2\) and the definition of the count. Equivalently \(v^2\le K_b^2+2K_b^3\) directly for that integer \(K_b\). Since the scale \(D_*\) there exceeds or equals \(\sigma\), we may bound the modulus at \(|u|\ge U\) by \(10^{1801}|u|^{-50}\), using \(10(75\cdot10^{22})^{75}<10^{1801}\). The integrated high cost is below \(10^{-70}\), including the Gaussian tail.

**Remaining sparse case.** Here \(J_0<K\). Part III, Section 4 gives the comparison to \(g*h\) with error \(<n^{-1/2000}\). Its low cost \(10^8 n^{0.0006-0.005}\) and high cost \(10^{1000} n^{-0.0013}+(600K)^{32} n^{-0.0029}\) sum to less than that error. All other estimates there require only that \(n\) be large compared with fixed powers of \(K\), for example \(K^{10000}< n^{0.0001}\) here.

The following sharpened parameters will suffice in part IV. The singleton mass \(m\) satisfies \(\sigma\le m\sqrt{1+J_0}\le m\sqrt{2K}\). Thus the conditional normal variance has expectation at least \(1/(500K)\), using the trace lower bound \(m^2/(8\cdot24\sigma^2)\) after the exceptional vertices are removed. Unless \(h\) is an atom, its variance is at least \(1/(500K)\), and its support is contained in \([-10\sqrt K,10\sqrt K]\), by the spacing variance and \(m/\sigma\le10/\sqrt{1+J_0}\). Its density is log-concave as there.

Use part IV, Sections 1 and 2, with
\[
 L=10\sqrt K,\quad C=K^{10},\quad v=1/(500K),\quad c=e^{-10^6 K^2}.
\]
Indeed \(D_0=A+L+1\le12\sqrt K\). On the good normal and interval events in part IV, the normal variance is at least \(1/(1000K)\) and at most 20, and the interval radius is at most \(4A\). The exponent loss in the lower bound on \(-G'(x)/x\) is at most \(80000K^2\), and the stated \(c\) allows the prefactor and event probabilities. The curvature margin
\[
 c^2v/(1000 C^2 D_0^2)>e^{-10^7 K^2}>2n^{-1/2000}
\]
suffices. Consequently \(F\) has no negative first difference followed by a positive one on \(|x|\le A\sigma\), and \(FJ\) has the outer signs on \(4\sigma_{FJ}\le |x|\le A\sigma\) for any nonnegative symmetric unimodal multiplier \(J\).

## 3. The band every descent must cross

Let \(Y\) be a product of rectangles, possibly empty. Write \(S=\sigma_Y\) and \(s_P=\sigma_P=\sqrt{\sigma^2+S^2}\) for \(P=FY\). For each factor require one of the following bounds on its side sum \(b\),
\[
 b\le2n \quad\text{or}\quad b\le10^{-32} S.
 \tag{3}
\]
Assume either \(n\ge R_0\) or \(S\ge R_0^2/\theta\). Then the outer signs hold on the band
\[
 4s_P\le |x|\le 4s_P+(2H+20)n.
 \tag{4}
\]
Moreover if \(n\ge R_0\) and \(Y=1\), the signs on \(|x|\le4\sigma\) cannot include a negative difference followed by a positive one.

For one species or fewer, symmetry and unimodality suffice. Otherwise \(\sigma\ge n/10\) by part III. We may work on the positive side by reflection. If \(\sigma<\theta s_P\), then \(4\le x/S\le4.2\), and (3) implies \(b/S\le10^{-32}\) for all factors, since \(2n/S\le40\theta\). Apply (1) to \(Y\) and convolve with \(F\), exactly as in the first reduction. The error against \(\varphi'(x/S)\) in units \(S^2\) is at most \(10^{-20}+2\sigma/S\), smaller than \(10^{-5}\), a lower bound on \(-\varphi'(x/S)\).

Otherwise \(\sigma\ge\theta s_P\), so \(n\ge R_0\) even under the second alternative in the hypothesis, using \(\sigma^2\le n^3\). Now \(x/\sigma\le4/\theta+10(2H+20)<A\). For the bounded minority and remaining sparse cases, Section 2 proves the assertions. In the high variance case, (2) gives the central assertion immediately, using the first derivative for \(0.1\le|x|/\sigma\le4\) and the second derivative for the intervening sites. Also \(4\le x/s_P\le4.1\), by \(\sigma/n\ge\sqrt K/20\).

If \(S\le\sigma\), convolve (2) with the law of \(Y\). Adding the continuous half-cell as in part IV costs less than \(10^{-20}\) on the scale \(\sigma^2\). Its smoothed symmetric unimodal law in units of \(\sigma\) is a mixture of centered intervals of radius \(b'\) with \(\mathbb E(b')^2\le4\). Thus \(b'\le4\) with probability at least \(3/4\). The formula of part IV for the derivative of a normal convolved with such an interval, with \(4\le x/\sigma\le6\), gives an absolute derivative of at least
\((3/4)\cdot4e^{-26}/\sqrt{2\pi}>10^{-14}\)
with the desired sign.

If \(S>\sigma\), then (3) and the high variance lower bound give (1) for \(Y\). We need a distributional comparison of \(F\), which also follows directly from (2). Write \(y_k=(k-\mu_F)/\sigma\) and \(D_k=\sigma F(k)-\varphi(y_k)\) with normalized coefficients. Then
\[
 |D_k-D_{k-1}|\le 2\cdot10^{-20}/\sigma
\]
by the mean value estimate for the normal derivative. Since \(\sum_k |D_k|/\sigma\le3\) by the total variation bound for a normal Riemann sum, \(\max |D_k|\le10^{-8}\). Otherwise moving through the next \(\lfloor10^{10}\sigma\rfloor\) sites preserves at least half this lower bound, giving mass greater than 3. Summing through \(|y_k|\le1000\) and using Chebyshev's inequality for both tails, with Riemann sum error at most \(4/\sigma\), gives
\[
 \sum_k|F(k)-\varphi(y_k)/\sigma|<3\cdot10^{-5}.
\]
Apply (1) to \(Y\), average against \(F\), and make this last substitution. Replacing the resulting normal Riemann sum by its integral costs less than \(4/\sigma\), since the integral of the absolute derivative in \(y\) of \(\varphi(y)\varphi'((x-\sigma y)/S)\) is at most 4. The answer in units \(S^2\) is within \(4\cdot10^{-5}\) of
\((S/s_P)^2\varphi'(x/s_P)\).
Its magnitude exceeds \(5\cdot10^{-5}\) with negative sign because \((S/s_P)^2>1/2\) and \(-\varphi'(4.1)>10^{-4}\). This proves (4).

## 4. A product reserved for the rest of the descent

Suppose \(Z\) is a fixed product of rectangles with \(\sigma_Z\ge R_0^2/\theta\) and all side sums at most \(10^{-32}\sigma_Z\). Then \(FZY'\) has the outer signs everywhere beyond four of its own standard deviations, for any remaining word length and any product \(Y'\) of rectangles with smaller side at least \(H\). Indeed such a rectangle has side sum divided by its own standard deviation at most \(5/\sqrt H\), so (3) holds. Induct on the number of remaining letters. The base of at most one letter is symmetric unimodal. Write \(P=FZY'\). If \(x>4s_P\) and (4) does not apply, expand one step of the last-occurrence recurrence. The new mean moves by at most \(n/2\), and retaining the new rectangle changes the variance by at most \(n^2\) by part III. Keep it if its smaller side is at least \(H\). Otherwise expand it into individual monomials at additional displacement at most \(Hn/2\). Each child therefore lies beyond four of its own standard deviations on the same side, since its standard deviation is at most \(s_P+n\). The induction proves the claim, including the opposite side by reflection.

## 5. Descent until half the mass has gone

Start at total length \(N\ge10^{10^{3000}}\) with no multiplier. While the remaining length \(n\ge N/2\), expand one deletion if the first letter has multiplicity at least two. If the first is a singleton, take one more deletion and group the two choices of order when both are singletons. The internal edge of such a pair gives exactly \([2]=1+q\), and the cross shift is unchanged. This paired step comes from the eventual theorem. Use it only when there are at least two species. Stop at zero or one species, where symmetry and unimodality suffice.

Retain all acquired rectangles, including the pair factors. Each has side sum at most \(N\), so every state before passing the half-mass threshold satisfies (3). Its band (4) is settled. A violation with \(x>4s_P+(2H+20)n\) must survive in some child. The child's mean moves by at most \(n\), and its standard deviation is at most \(s_P+2n\), since there are at most two variance decrements of magnitude \(\le n^2\), and pairing adds at most \(1/4\). Thus the violation would remain outside four standard deviations in that child. Continue until the threshold is crossed.

At the crossing step let \(n'\) be the new mass, \(n\ge N/2\) the preceding one and \(Y\) the whole acquired product, with standard deviation \(S\). If \(n'<H\), expand the remaining recurrence completely. Each additional center displacement in total is at most \((n')^2/2\), much smaller than \(n\), and all terminal products are symmetric unimodal. This rules out a surviving violation in this case.

Otherwise \(n'\ge H\). Every repeat deletion has supplied a rectangle of side sum at least \(N/3\). In fact before a repeat deletion the mass was at least \(N/2-1\) because a singleton may have been taken in the same step. Let \(l\) be the sum of the smaller sides of all these rectangles, excluding pair factors. If \(l\ge H\), then \(S^2\ge H N^2/216\) by the individual variance formula. Every side sum is at most \(N\le10^{-32}S\), and \(S\ge R_0^2/\theta\). Take \(Z=Y\) in Section 4.

If \(l<H\), each of the smaller sides is exactly the deleted count minus one, since the residual length after each deletion is at least \(H\). The deleted repeat mass is below \(2H\). At most one unpaired singleton has occurred per repeat, so at least \(N/5\) singleton pairs have been taken, since more than \(N/2\) mass has gone. Reserve just the resulting product \(Z\) of pair factors. Its variance is at least \(N/20\), so it meets both requirements in Section 4. Expand the other acquired factors into monomials. The extra displacement is at most \(lN/2\le H n\). The violation before the crossing step had \(x>4s_P+(2H+20)n\), so even after this displacement and the crossing step, the surviving child would be beyond four of its own standard deviations, contrary to Section 4.

The negative side is identical under reversal of all arcs. Hence at the root the signs hold beyond \(4\sigma\), and Section 3 excludes any dip inside it. This proves the theorem.

The arithmetic in these changes can be replayed with **check_short.py**, in addition to **check_reduction.py** and the other checks. They audit numerical inequalities and exact identities. The analytic argument and the remaining finite interval are not replaced by an enumeration.
