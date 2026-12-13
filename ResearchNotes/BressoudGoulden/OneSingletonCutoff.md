# An explicit cutoff for one singleton

**Theorem.** Let \(r\ge50\). In every tournament on \(r+1\) letters, the tournamented major-index polynomial is unimodal when one letter occurs once and all \(r\) other letters occur twice. No regularity or symmetry of the full polynomial is required.

This treats the large-order range of the one-singleton profile, complementing the [all-order regular-tournament proof](RegularOneSingleton.md). The [arbitrary-core certificate](arbitrary-core-one-singleton/) now settles all smaller orders for this same profile, but not the [general conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263). Compare the external [eventual theorem](https://github.com/1337isnot1337/solved-conjectures/blob/8360bb8f976c56f9083ef4798b5fa5d17529650c/research/bressoud-goulden/eventual.md), which does not state a numerical cutoff, and the separate sufficient conditions in [PR #1835](https://github.com/1337isnot1337/solved-conjectures/pull/1835).

## Pairing positions

Fix the number \(t\) of doubled letters whose last occurrences precede the singleton \(x\). The [last-occurrence formula](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15) (also used in the regular-case note) gives each ordinary order a monomial times \(K_t=\prod_{j=1}^r[w_j]_q\), with \(w_j=2j-1\) for \(j\le t\) and \(2j\) otherwise. Here \([w]_q=1+q+\cdots+q^{w-1}\). If \(P\) is the first \(t\) ordinary letters, \(I=\{v:v\to x\}\), and \(O\) its ordinary complement, the monomial exponent is \(2B+2|O\cap P|+|I\setminus P|\), where \(B\) counts ordinary backward edges.

Fix the unordered pairs of ordinary letters in positions \(i,r+1-i\), for \(1\le i\le\lfloor r/2\rfloor\), and fix the middle letter if present. The independent flips of these pairs give a translate of
\[
K_t\prod_i(1+q^{s_i}),\qquad 0\le s_i\le4(r-2i+2).
\]
Indeed, the two positions of every inner pair are between the outer positions, so the edges between the pairs contribute only to the outer flip. Flipping pair \(i\) changes the ordinary contribution by at most \(2(2(r-2i)+1)\) and the singleton contribution by at most three. This accounts also for edges involving a fixed middle letter.

Reversing the ordinary order stays in the orbit and complements \(B\). If \(p_v\) is the fraction of flips for which \(v\in P\), and \(\epsilon_v=1\) on \(O\), \(-1\) on \(I\), the orbit's center is
\[
r^2-r/2+|I|+\tfrac32\sum_v\epsilon_v p_v.
\]
Here the ordinary edge contribution has mean \(\binom r2\) and the interval product has degree \(r^2-t\). The centers therefore lie in a common interval of length \(3r/2\).

## Curvature of the orbit products: the original bound for 64 and above

For any subset of the binomial factors, let \(H\) be their product with \(K_t\), and \(c\) its center. Its coefficients are strictly concave at all integer \(k\) with \(z=|k-c|\le2r\). To prove this, normalize by \(H(1)\). The centered characteristic function is
\[
\phi(\theta)=U(\theta)\prod_{i\text{ retained}}\cos(s_i\theta/2),
\qquad U(\theta)=\prod_j\frac{\sin(w_j\theta/2)}{w_j\sin(\theta/2)}.
\]
The variance is less than \(r^3\): the uniform factors contribute at most \(\sum_j j^2/3<r^3/8\); the binomials contribute at most \(4\sum_i(r-2i+2)^2\le4r^2+2r^3/3\). The latter bound follows by bounding all but the first square by half the integral of \(u^2\) from 0 to \(r\).

Fourier inversion gives the sign of \(2H_k-H_{k-1}-H_{k+1}\) as the sign of the integral of \((1-\cos\theta)\phi(\theta)\cos(z\theta)\) on \([0,\pi]\). Set \(b=\pi/(4r)\) and \(\alpha=r^3/19\). On \(0\le\eta\le\theta<\pi/r\), \(U\) is positive and
\[
U(\theta)\le U(\eta)e^{-\alpha(\theta^2-\eta^2)}.
\]
From Euler's sine product, the logarithmic derivative of each ratio with respect to \(\theta^2\) is at most its value at zero, \(-(w_j^2-1)/24\): for each corresponding product term the derivative is proportional to the negative difference \(w_j^2/(1-w_j^2u)-1/(1-u)\), which increases in magnitude for \(u\ge0\) before the first zero. Summing the derivative bounds gives at least \(r(r^2-1)/18\ge\alpha\) in absolute value.

For \(0\le u\le3/4\), pair \(\theta=b(1+u)\) with \(\eta=b(1-u)\). Each cosine frequency \(a\), including \(z\), lies between 0 and \(2r\). Thus \(\cos(a\eta)\ge0\) and
\[
\cos^2(a\eta)-\cos^2(a\theta)=\sin(2ab)\sin(2abu)\ge0.
\]
The ratio of the positive weights \((1-\cos\theta)U(\theta)\) and \((1-\cos\eta)U(\eta)\) is at most \((\theta/\eta)^2e^{-\alpha(\theta^2-\eta^2)}\le1\). The first inequality uses the decrease of \(\sin v/v\); the second follows from \(\operatorname{arctanh}(u)/u\le(2/3)\log 7<4/3\le\alpha b^2\). Hence the paired integral over \([b/4,7b/4]\) is nonnegative.

The integrand on \([0,b/4]\) is nonnegative. On its subinterval \(0\le\theta\le5/(4r^{3/2})\), the variance gives \(\phi(\theta)\ge1-r^3\theta^2/2\), and \(\cos(z\theta)\ge9/10\), \(1-\cos\theta\ge9\theta^2/20\). Thus the integral on \([0,b/4]\), multiplied by \(r^{9/2}\), is greater than \(1/8\), since it is at least
\[
\frac{81}{200}\int_0^{5/4}v^2(1-v^2/2)\,dv.
\]
For \([7b/4,\pi/r]\), the absolute integral with the same scaling is at most
\[
\frac{19^{3/2}}2\left(\frac y2+\frac1{4y}\right)e^{-y^2}<\frac{23}{200},
\qquad y=(7b/4)\sqrt\alpha\ge5/2.
\]
This follows by integrating \(\theta^2e^{-\alpha\theta^2}/2\), integrating by parts, and using \(\int_y^\infty e^{-v^2}\,dv\le e^{-y^2}/(2y)\). The bound decreases for \(y\ge5/2\); \(e^{25/4}>500\) suffices for the strict inequality.

Finally, at least \(r/2\) of the widths are at least \(r\). Use \(\sin(\theta/2)\ge\sqrt2\,\theta/\pi\) on \([\pi/r,\pi/2]\) and \(\sin(\theta/2)\ge1/\sqrt2\) on \([\pi/2,\pi]\). Bounding the other characteristic factors by one gives the combined scaled bound
\[
\frac{\pi^3 r^{3/2}}{r-6}2^{-r/4}
 +2\pi r^{9/2}(\sqrt2/r)^{r/2}<1/100.
\]
For the first term \(64\sqrt r\,2^{-r/4}\le1/128\) suffices; for the second use \(2\pi r^{9/2}32^{-r/2}<1/1000\). Both bounds decrease for \(r\ge64\). The two possible negative contributions sum to less than \(1/8\). This proves strict curvature in the claimed window.

## From curvature to unimodality

The product \(K_t\) is symmetric unimodal by convolution of centered intervals. Induct over the binomial factors. Adding a gap \(s\) sums two translates of the earlier product. The first differences, indexed at comparison midpoints \(k-1/2\), are nonnegative left of both translate centers and nonpositive right of both. Between the centers they decrease by the curvature bound on the new product: the entire interval lies within \(s/2\le2r\) of its center. Thus each orbit product is unimodal.

All translated orbit centers lie in the common interval of length \(3r/2\) found above. The same argument applies to the sum over orbits, since every summand is concave at every integer within that interval. This proves the theorem.

## Sharpening the cutoff to 50

The proof above gives the initial cutoff 64. The following bounds replace its numerical Fourier estimates, without changing the pairing of positions or the argument from curvature to unimodality. The [rational arithmetic checker](check-one-singleton-cutoff-50.mjs) verifies the numerical comparisons.

### Retain the existing pairing

Use the published note's notation: widths w_j are 2j-1 or 2j, gap frequencies s_i/2 ≤ 2(r-2i+2) ≤ 2r, and z=|k-c|≤2r. The normalized centered characteristic function is φ=U times a subset of the gap cosines. Write b=π/(4r), A=1801/100, α=r³/A. The original Euler-product derivative bound r(r²−1)/18 is at least α for r≥50. Also αb²≥4/3. Therefore the same paired-integral argument on [b/4,7b/4] is nonnegative: for partners b(1±u), 0≤u≤3/4, the cos factors on the lower-frequency partner are nonnegative and at least the absolute corresponding cos factors on the upper-frequency partner, and the positive weight ratio is ≤1. Only strict positive mass near zero and the two negative-tail bounds need replacing.

### Low frequencies: use the product, rather than the variance bound on the whole product

The variance satisfies
    Var(H) ≤ r(r+1)(2r+1)/18 + (2/3)r(r+1)(r+2) < (411/500)r³.
Indeed the interval variances sum to at most (1/3)∑j². For the binomial factors use 4∑(r-2i+2)² ≤ (2/3)r(r+1)(r+2), by summing squared positive integers of the parity of r up to r (possibly adding 1). The ratio of this total bound to r³ decreases in r and is less than 411/500 at r=50.

Put v=r^(3/2)θ and v0=111/80. The interval [0,v0/r^(3/2)] lies in [0,b/4] for r≥50; the remainder of [0,b/4] has nonnegative integrand. For each factor call its centered variance V_i. Its characteristic function is real and at least 1-u_i, u_i=V_i θ²/2, by cos x≥1-x²/2. We have V_i≤4r² and hence u_i≤2v0²/r≤v0²/25<1. Therefore
    log φ ≥ −∑u_i/(1−v0²/25) ≥ −a v²,
where a=223/500 satisfies (411/1000)/(1−v0²/25) < a. This step works for every retained subset of gaps.
Also cos(zθ)≥1−v²/25 and 1−cos θ≥(499/1000)θ² by Taylor (θ²≤12/1000). Thus the low integral, multiplied by r^(9/2), is bounded below by
    (499/1000) ∫_0^v0 v² (1−v²/25) [1−a v²+(a v²)²/2−(a v²)³/6] dv > 258/1000.
Taylor with positive fourth-derivative remainder gives the polynomial lower bound to e^(−a v²); all the other factors of the inequality are nonnegative. The displayed integral is rational.

### Middle tail: use the larger derivative constant

The original Gaussian integral bound now reads
    (A^(3/2)/2)(y/2+1/(4y))e^(−y²),  y=(7π/16)√(r/A)≥229/100.
The expression decreases in y. At y=229/100 the numerator is <48 using √A<4.244; the exponential denominator exceeds 189 by summing the terms through degree 13 of the Taylor series at 1311/250 < (229/100)². Hence this tail is <254/1000.

### Far tail: use the extra wide intervals

The existing bound on [π/r, π/2] used at least r/2 widths ≥r. Of those widths, at least floor(r/4) are in fact ≥3r/2, so the bound after multiplying by r^(9/2) improves to
    π³ r^(3/2)/(r−6) · 2^(−r/4) · (2/3)^floor(r/4) < 9/10000.
The last term is nonincreasing and the smooth part decreases for r≥50; check r=50 using π<22/7, √50<7.1, √2>7/5. The original [π/2,π] bound is at most 2πr^(9/2)32^(−r/2)<1/10000, also decreasing on this range.
Thus the two tails together are <0.255, while the low-frequency contribution is >0.258. This proves strict central curvature in the same window, and the original two-stage summation over gaps and orbit centers proves unimodality.

## Why small orders need a different argument

The failure can occur even for a **transitive** tournament, not merely for an overly large abstract class of gap tuples.

- For r=6, orient the doubled letters 1→2→…→6 transitively, with the singleton x placed between 1 and 2 in this transitive order. Use the ordinary base order 1,2,3,4,5,6, pair mirrored positions, and fix t=1. The last-occurrence shift is initially zero; the three independent flips add 21, 10, and 2, respectively. The intervals have lengths 1,4,6,8,10,12. The orbit polynomial has coefficients at degrees 31 through 37 equal to 4296,4269,4252,4246,4252,4269,4296, a strict central dip. The full polynomial is unimodal.
- Summing all possible singleton positions t does not rescue such an orbitwise argument in general. For r=4, take x as the source above the doubled letters 1→2→3→4 in transitive order. The mirrored orbit gives fixed gaps 10,2 for every t and base shift 2t. Its contribution summed over t=0,…,4 has coefficients at degrees 12 through 20 equal to 194,191,187,183,182,183,187,191,194. It is nonunimodal, despite the full tournament again being transitive.

The examples were computed by exact integer convolution. They suggest the genuinely small-irregular regime will need grouping across different ordinary orbits or an argument not requiring every orbit to be unimodal separately.

For several singleton letters, see the [mixed-profile extension](ManySingletonsDoubled.md).
