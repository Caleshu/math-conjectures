# A uniform comparison for a dominant letter

Research draft, 2026-12-13. All letter counts below are positive. Delete zero counts first.

**Theorem.** Let one letter have count \(M\), and let the sum of all other counts be \(s\). If \(M\ge64s\), the tournamented-major-index polynomial is unimodal. There is no condition on the number, counts, or orientations of the other letters, or on the arcs at the distinguished letter. In particular the other letters can all be singletons.

This is a partial answer to the [unimodality question](https://github.com/1337isnot1337/solved-conjectures/issues/1263). The proof gives explicit constants. The earlier lab note [OneGrowingMultiplicity](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/OneGrowingMultiplicity.md) treats fixed minority data eventually, and supplies the elementary three-singleton calculation used below. The [eventual theorem](https://github.com/1337isnot1337/solved-conjectures/blob/8360bb8f976c56f9083ef4798b5fa5d17529650c/research/bressoud-goulden/eventual.md) of Cinna Davis leaves a finite range with no numerical bound. The [effective theorem](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective.md) there uses a minimum retained Gaussian variance fraction \(Q\). When all the other letters are singletons, \(Q=0\) because the long letter can be deleted last. The comparison here charges that order according to its probability. I make no priority claim.

The accompanying script **check_giant.py** uses only integer and rational arithmetic for its comparisons. Run it with Python 3.9 or later, without optimization. Decimal displays in this note are exact rational constants unless identified as bounds or rounded results.

## 1. Recurrence and the parameter that decreases by one

Put \([L]=1+\cdots+q^{L-1}\), \(G(h,w)={h+w\brack h}_q\). Use the same symbol for a polynomial and its law after dividing by its value at 1 when explicitly discussing probabilities. For total mass \(N\), counts \(a_i\), and \(d_i=\sum_{i\to j}a_j\), the [Bressoud–Goulden formula, Theorem 3.2](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15) in the lab's latest-last-occurrence-first form is

\[
 F=\sum_i q^{d_i}G(a_i-1,N-a_i)F_{-i}.
\]

The probability of term \(i\) is \(a_i/N\) at 1. The mean is \(D/2\), \(D=\sum_{i<j}a_i a_j\). Indeed the conditional displacement is \(e_i=d_i-(N-a_i)/2\), whose weighted mean vanishes. The variance is at most

\[
 V=\frac{N^3-\sum a_i^3}{36}+\frac{N^2-\sum a_i^2}{24}.
\]

For a short derivation, the Gaussian variance is \((a_i-1)(N-a_i)N/12\), and the decrement of \(V\) exceeds it by \(h_i=(N^2-a_i^2)/12\). Directly expanding the squares gives
\(\sum_i a_i(h_i-e_i^2)=2\sum_{\text{cyclic }ijk}a_ia_ja_k\),
since the three products of incident signs on a triple sum to 1 or \(-3\). Total variance proves the bound by induction. The exact variance formula is in the lab's Equidistribution note and the cited effective theorem.

Condition on a prefix of \(k_0\) minority deletions, retaining every Gaussian factor acquired. Drop the known monomial translation. Write \(R\) for the remaining minority profile with mass \(r\), \(H\) for the retained product and \(P\) for the conditional law of \(H F_{M,R}\). Each factor of \(H\) has width between \(M\) and \(M+s-1\). The parameter

\[
 m=r+\sum_{G(h,w)\text{ in }H}h=s-k_0
\]

decreases by **one**, irrespective of which minority count is deleted next. In fact deleting count \(a\) removes \(a\) from \(r\) and appends height \(a-1\). If the next deletion is the distinguished letter, the law becomes

\[
 L=q^{d_*} H\,G(r,M-1)\,F_R.
\]

Here the long rectangles have total height \(m\). For each such rectangle and \(1\le l\le h\),
\(M\le w+l\le M+s\).
The mean of \(L\) differs from the current mean \(\mu\) by at most \(r/2\), and the remaining alternatives together have probability at most \(r/M\). The mean displacement for any one of them is at most \((M+s)/2\).

For \(j=1,2\), put
\(\Delta^j P(t)=[q^t](1-q)^jP(q)\), with \(P(1)=1\) and zero padding. Use
\(x=t-j/2-\mu\), \(h_m=\sqrt{m/12}\), \(\sigma_m=Mh_m\), \(\alpha=3/8\), \(\eta=1/64\).
We will prove the following statements.

* For \(m\ge3\), the first difference has the sign of \(-x\) on
\(\alpha\sigma_m\le |x|\le\alpha\sigma_m+(M+s)/2\).
* For \(m\ge5\), the second difference is strictly negative when \(|x|\le\alpha\sigma_m\). This holds also for the initial profile with \(s=4\) and minority types \((3,1),(2,1,1),(1,1,1,1)\).

These local statements suffice. At \(m\le2\) the law is symmetric unimodal. Cases \(r\le1\) or a single minority species follow from Gaussian unimodality. For two minority singletons only a directed triangle needs explanation, and its polynomial is \([M+1](q[M]+q+q^M)\). The shorter factor has support of length \(M\), so the product is symmetric unimodal. Products of symmetric unimodal factors stay so by expanding in centered intervals. For \(r=0\), the distinguished species may be the only one left.

There is one more class of states. **After deleting the distinguished letter**, freeze \(m\) and retain the full long product \(Y=H G(r,M-1)\). Continue deleting the remaining letters, keeping their short rectangles. At any such prefix, after a translation, the law is \(Y Z\), where \(Z\) is a product of the acquired short rectangles and the enumerator on the undeleted minority. Its variance is at most \(r^3/36+r^2/24\), by the decrement formula, and its degree bound is at most \(r(r-1)/2\), since every deletion loses the cross degree \(a b\) while appending only \((a-1)b\). Its mean is half its formal degree bound obtained by adding the rectangle degrees to the current \(D\). Each next displacement is at most \(s/2\). We prove the first local statement for these states too, measuring from their own means. The law \(L\) is their first instance. Using the current means avoids assuming that the whole minority support is short compared with \(\sigma_m\).

Now induct backwards in the number of remaining deletions. After the distinguished deletion, a terminal product is symmetric unimodal. Before that deletion the cases \(m\le2\) above stop the descent. Otherwise at distances exceeding \(\alpha\sigma_m+(M+s)/2\), every child lies on the same side of its own mean at distance at least \(\alpha\sigma_{m'}\), since \(m'\le m\). Thus the signs, weakly, propagate to both whole tails. At the root, between consecutive bonds left in the central interval the intervening integer is in the strict concavity band. Hence there can be no decrease followed by an increase. The small initial profiles requiring a separate central argument are handled in Section 6.

## 2. Exact smoothing by random permutation cycles

For a rectangle with \(W=w+1\),

\[
 G(h,W-1)=\frac{1}{h!}\sum_{\pi\in S_h}
 \prod_{C\in\pi} [W]_{q^{|C|}}.
\]

This follows by extracting \(z^h\) from \(\prod_{i=0}^{W-1}(1-zq^i)^{-1}\) via the exponential series. Equivalently, apply orbit counting to tuples under coordinate permutations, weighting by the sum of entries. A permutation with \(d=h-\#\mathrm{cycles}\) has probability \(W^{h-d}/(W(W+1)\cdots(W+h-1))\le M^{-d}\) in the normalized expansion of a long factor. Across independent rectangles of total height \(l\), these permutations form a subgroup of \(S_l\). Add their deficits and their fixed point counts, denoting the totals by \(d,f\). They give \(f\) ordinary uniforms of lengths at least \(M\) and the other cycles give stepped uniforms with maximum atom at most \(1/M\).

For any such component, even after convolution with any probability law, one has

\[
 \|\Delta^j\|_\infty\le 2^{j-1}M^{-u},\qquad
 u=\min(j+1,f+\mathbf 1_{f<l}).
\]

If \(l=0\), use the trivial bound. Otherwise reserve one uniform for its maximum atom, preferring a stepped one. Cancel up to \(u-1\) of the factors \(1-q\) against distinct other ordinary uniforms. Each gives two signed atoms divided by the interval length. The positive and negative parts of the remaining signed filter each have mass at most \(2^{j-1}M^{1-u}\), which proves the claim.

## 3. Small parameter, with all minority orders included

Here \(3\le m\le6\) for \(j=1\) and \(5\le m\le6\) for \(j=2\). The extra \(m=4,j=2\) case below concerns the root only. With \(k\) additional minority deletions before the distinguished species, the long height becomes \(l=m-k\). The probability of exactly \(k\) is at most \((m)_k/M^k\), with \((m)_k=m!/(m-k)!\), since the remaining minority mass drops by at least one per choice. For a post-deletion state only \(k=0\) occurs. Let \(C(l,d,f)\) count the permutations of \(l\) points with deficit \(d\) and \(f\) fixed points. On the scale \(M^{j+1}\), all terms other than \(k=d=0\) together cost at most

\[
 E_{m,j}=2^{j-1}\sum_{k=0}^m (m)_k
 \sum_{d,f:\ k+d>0} C(m-k,d,f) M^{j+1-u-k-d}.
\]

At the root \(m=4,j=2\) in the three listed cases, all possible \(F_R\) have a factor \([2]\) with nonnegative quotient. For \((3,1)\) this is \([4]\), for \((2,1,1)\) use the transitive formula or the directed-triangle polynomial \(2q[2](1+q+q^2)\), and for singletons pair the first two positions. In the \(k=0,d=2,f=0\) term the two stepped uniforms of length \(M\) have step two. Combining one with \([2]\) gives a uniform of length \(2M\). The second-difference bound improves from \(2/M\) to \(1/M^2\) by the same cancellation. Replace the contribution of these three permutations in \(E_{4,2}\) by \(3/M\). The script checks that all resulting powers of \(M\) in the error are negative, allowing substitution \(M=64m\).

In the main term, trim each ordinary interval of length \(W_i\) to the central \(M\) positions, rounding either way if necessary. The probability of the main term and all trimmings succeeding is at least

\[
 w_0=(1-\eta)\left(1-\frac{m-1}{128}\right)(1+\eta)^{-m}.
\]

Indeed, the probability of all fixed points given the long product is \(\prod_{i}\prod_{b=0}^{h_i-1}(1+b/W_i)^{-1}\ge1-\binom m2/M\). Conditional on a first failed trimming, the other \(m-1\) coordinates are still independent ordinary uniforms of lengths at least \(M\). This costs at most \(2^{j-1}(1-(1+\eta)^{-m})\) in the scaled comparison because \(m-1\ge j+1\).

On a successful trimming, condition also on the residual score. In units of \(M\), the new centered coordinate \(z\) differs from \(x/M\) by at most
\[
 \rho=\frac{m+3}{256},
\]
using \(m/2\) for rounding, \(m/2\) for the first mean displacement and \(m(m-1)/4\) for residual spread. By symmetry it suffices to lower bound the negative of the scaled difference on
\[
 \begin{cases}
 [\alpha h_m-\rho,\ \alpha h_m+\rho+(1+\eta)/2],&j=1,\\
 [0,\ \alpha h_m+\rho],&j=2 .
 \end{cases}
\]

The signed difference of \(m\) independent length-\(M\) uniforms, multiplied by \(M^{j+1}\), differs from
\[
 f_m^{(j)}(z)=\frac{1}{a!}\sum_{b=0}^m(-1)^b\binom mb (z+m/2-b)_+^a,
 \quad a=m-j-1,
\]
by at most \(2^{m+1}/M^2\) on these intervals. In fact the binomial expansion of \((1-q^M)^m/(1-q)^{m-j}\) replaces \(v_+^a\), \(v=z+m/2-b\), by
\(\prod_{i=1}^a(v+(i-(a+1)/2)/M)\)
for \(v\ge(a+1)/(2M)\), and zero otherwise. Here \(1\le a\le4\), \(v\le4\). After division by \(a!\), the error for \(v\) above the cutoff is at most \(2/M^2\) by multiplying the paired factors. Below the cutoff a positive lattice \(v\) is at most \((a-1)/(2M)\), giving the same bound.

The script bounds \(-f_m^{(j)}\) below by its Bernstein coefficients on intervals of length at most \(1/100\), splitting at all knots. It subtracts the discrete error and multiplies by \(w_0\). After subtracting \(E_{m,j}\) and the trimming cost all seven margins exceed \(0.043\). At \(m=6\) it also checks the unconditional bounds
\[
 \sqrt{2\pi}\sigma_m^{j+1}\|\Delta^j P\|_\infty \le
 \sqrt{2\pi}h_m^{j+1}(2^{j-1}+E_{m,j}) <2
\]
without any trimming.

## 4. Fourier comparison for a retained long product, \(m\ge7\)

Apply the following argument to the next-distinguished-letter law \(L\) measured from the current mean, and to any post-deletion state measured from its own mean. Both have a long product \(Y\) of total height \(m\), a residual law \(Z\) of variance at most \(m^3/36+m^2/24\), and an overall displacement of at most \(m/2\). Write \(h=h_m,\ \sigma=Mh,\ y=x/\sigma\). In the scale \(\sqrt{2\pi}\sigma^{j+1}\), the first and second differences are within \(0.24,0.70\) respectively of

\[
 -y e^{-y^2/2}, \qquad (y^2-1)e^{-y^2/2}.
\]

Here are the details and the explicit bounds tested by the script. Use the Fourier variable \(u=\sigma t\), \(|t|\le\pi\). Inversion and centering give multiplier \((-iu)^j\operatorname{sinc}(t/2)^j\), with \(\operatorname{sinc}(v)=\sin(v)/v\), and phase \(e^{-iuy}\). The absolute-integral prefactor over positive frequencies is \(\kappa=\sqrt{2/\pi}<0.8\).

**Low frequencies.** Put \(a=3.09h\). For \(0\le u\le a\) a centered long rectangle has characteristic function
\(\prod_{l=1}^{h_i}\operatorname{sinc}((w_i+l)t/2)/\operatorname{sinc}(lt/2)\).
All arguments lie in \([0,\pi/2]\). On this interval
\[
 0\le-\log\operatorname{sinc}(v)-v^2/6\le v^4/135.
\]
The remainder increases with \(v\). Indeed expand the logarithm of Euler's sine product, retaining the quadratic term and bounding the rest by \(v^4/(180(1-v^2/\pi^2))\). Thus the log characteristic function of \(Y\) lies between
\[
 -(1+\eta)^2u^2/2-(1+\eta)^4u^4/(15m)
 \quad\text{and}\quad -(1-\eta^2)u^2/2.
\]
Use \(M\le w_i+l\le M+s\) and \(l\le s\). The phase of the displacement costs at most \(\eta u/(2h)\). The centered residual characteristic function differs from 1 by at most \(u^2\operatorname{Var}(Z)/(2\sigma^2)\), and the lattice sinc power costs at most \(u^2/(12\sigma^2)\). Together with the exponential difference, the error inside the \(u^j\) integral is at most
\[
 e^{-(1-\eta^2)u^2/2}\big(Au+Bu^2+Cu^4\big),\qquad
 A=\eta\sqrt{3/7},\quad B=\eta+2\eta^2,\quad C=(1+\eta)^4/105.
\]
After extending the positive bounds to infinity the two scaled errors are bounded by \(1.01(A+1.6B+6.4C)\) and \(1.01(1.6A+3B+15C)\), from the elementary Gaussian moments. The omitted normal tails are bounded by \(\kappa e^{-a^2/2}\) and \(\kappa(a+1/a)e^{-a^2/2}\), using integration by parts.

**High frequencies.** For the cycle expansion of \(Y\) let \(d\) be its total cycle deficit. Across all rectangles,
\[
 \Pr(d)\le \binom md\left(\frac{m}{2M}\right)^d.
\]
Indeed the probabilities are bounded by the elementary symmetric functions of the numbers \(b/W_i\), \(0\le b<h_i\), by the rising-factorial cycle count. Their mean is at most \(m/(2M)\), so use Maclaurin's inequality (or average pairs while keeping the sum fixed). There are at least \(b_d=\max(0,m-2d)\) fixed points.

When \(b=b_d\ge j+2\), each of these ordinary intervals has characteristic modulus at most \(2.03h/u\) for \(t\le1/2\) and at most \(4.1/M\) for \(1/2\le t\le\pi\). These follow from \(1/(M\sin(t/2))\). Thus the scaled tail for this conditional component costs at most
\[
 T_d=\frac45\left(\frac{a^{j+1}z^b}{b-j-1}
       +\frac{(3.15h M)^{j+1}(4.1/M)^b}{j+1}\right),
 \quad z=0.66>2.03/3.09.
\]
If \(b<j+2\), bound its high-frequency contribution by the whole signed coefficient bound in Section 2 plus its low-frequency integral in absolute value. There is always at least one further atom bound if the number of ordinary intervals is at most \(j\), since \(m\ge7\). This gives
\[
 T_d=\frac{0.8 a^{j+1}}{j+1}
       +2.51 h^{j+1}2^{j-1} M^{j+1-\min(j+1,b+1)}.
\]
The use of a signed integral in this second estimate is important. We bound the high-frequency contribution to the coefficient, without asserting a small absolute integral there.

In both estimates the product with \(\binom md(m/(2M))^d\) is nonincreasing in \(M\ge64m\). Substitute \(M=64m,\ \beta=1/128\). The script sums \(\binom md\beta^d T_d\) for \(7\le m<20\). For \(m\ge20\) the first class of terms is bounded by
\[
 0.8\left(a^{j+1}+
 \frac{(3.15h)^{j+1}4.1^{j+2}}{(j+1)z^{j+2} M}\right)0.68^m.
\]
This follows by replacing \(1/(b-j-1)\) by 1, bounding \((4.1/M)^{b-j-2}\le z^{b-j-2}\), then applying the binomial theorem and \(z+\beta/z<0.68\). The second class is at most
\[
 \left(\frac{0.8 a^{j+1}}{j+1}
       +2.51h^{j+1}2^{j-1}M^j\right)
     2^m(0.09)^{m-j-1}
\]
because \(2d\ge m-j-1\) and \(\sqrt\beta<0.09\). Both bounds decrease from \(m=20\), by \(0.68(21/20)^4<1\). The rational certificate adds the three costs. Rounded upwards, the sums are \(0.214,0.671\), below the stated tolerances.

## 5. The comparison survives arbitrary early deletions

The normalized absolute suprema of both differences for \(L\) and for every post-deletion state are at most \(1.70\), since the corresponding normal expressions have magnitude at most 1. For all pre-deletion states with \(m\ge6\) the normalized suprema are less than 2. The base was checked in Section 3. The contribution from all possible early minority choices together at a step with \(m\ge7\), using induction on \(m\), is bounded by
\[
 2\eta\left(\frac m{m-1}\right)^{(j+1)/2}<0.04.
\]
This proves the supremum claim and also controls either adverse sign.

On the prescribed first-difference annulus, \(3/8\le |y|\le1.05\), so \(|y|e^{-y^2/2}>0.34\). For the curvature band, \((1-y^2)e^{-y^2/2}>0.79\). After the errors \(0.24,0.70\) and weighting the leading term by at least \(1-\eta\), both margins still exceed \(0.04\). Thus Sections 3–5 prove the local statements used in Section 1, with the Gaussian rectangles allowed to depend on each deleted letter.

## 6. The remaining initial profiles

The empty minority and all transitive cases follow from the Gaussian multinomial formula, and \(s\le2\) was handled in Section 1. If \(s=4\) and the minority counts are \((2,2)\), the directed triangle polynomial is
\[
 q^2G(M-1,4)G(2,2)+(q^2+q^M)[M+3]G(M,2).
\]
Both summands are symmetric unimodal with the same center. The paired intervals overlap. The other mixed cases with \(s=4\) were covered by the smoothing in Section 3.

For \(s=3\) and minority counts \((2,1)\), the directed triangle polynomial is
\[
 G(M,2)(q[M+1]+q^2+q^M)
\]
up to reflection. This follows by grouping the last letters, as in the lab's DirectedTriangles note. If \(g_k=[q^k]G(M,2)\), then \(g_k=\lfloor k/2\rfloor+1\) up to \(M\), reflected about \(M\) and zero outside. The first difference at \(k\le(3M+2)/2\) is
\[
 g_{k-1}-g_{k-M-2}+\Delta g_{k-2}+\Delta g_{k-M}.
\]
Only \(\Delta g_{k-2}\) can be negative, for odd \(k>M+2\). Then the reflected first index \(2M-k+1\) is even and exceeds \(k-M-2\) by at least 1, so the first pair covers the loss of 1. Symmetry finishes.

For \(s=3\) and three minority singletons, put \(d=d_*\). In the central interval \(5M/4\le t\le7M/4\), the unnormalized first difference is
\[
 3M-2t+4\quad\text{or}\quad
 3M-2t+5-((t-d-1)\bmod 3)
\]
according as the three singletons are transitive or cyclic. To reproduce the short calculation from OneGrowingMultiplicity, the term deleting the distinguished letter first contributes the coefficient of \(q^t\) in
\[
 q^d\prod_{j=0}^2(1-q^{M+j})\cdot
 \begin{cases}
 (1-q)^{-2},\\
 3q/((1-q)(1-q^3)).
 \end{cases}
\]
Only zero and one numerator shifts contribute. For exactly one singleton preceding the distinguished letter, each such singleton contributes \(+1\) if it beats that letter and \(-1\) otherwise, since the two orders left after them give \(G(M-1,2)[2]=[M][M+1]\). Their sum is \(3-2d\). The remaining first differences are supported within 4 of a multiple of \(M\). All these range checks hold for \(M\ge192\). The two displayed expressions are nonincreasing on the central interval, including the wrap of the residue. Every bond with \(|x|<\alpha\sigma_3\) lies there since \(\mu=(3M+3)/2\) and \(\alpha\sigma_3=3M/16\). Section 1 supplies the outer signs. This completes the theorem.
