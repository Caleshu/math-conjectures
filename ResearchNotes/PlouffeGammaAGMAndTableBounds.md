# Exact bounds and an AGM computation for Plouffe's theta tables

## Compute Γ(3/4) without evaluating an exponential

On PDF pages 5–6 of *Numbers in the base e^π*, Plouffe proposes computing Γ(3/4) from the theta value at e^(-289π), using a numerically identified degree-136 polynomial for its algebraic multiplier, not for the theta value itself. There is a direct classical algorithm. With M the arithmetic–geometric mean,
$$
\Gamma(3/4)=\pi^{1/4}\sqrt{M(1,1/\sqrt{2})}.
$$
Indeed θ₃(e^(-π))²=2K(1/√2)/π=1/M(1,1/√2). In the first equality the self-complementary elliptic modulus has theta nome e^(-π). The second equality is Gauss's AGM formula. Combine this with the classical θ₃(e^(-π))=π^(1/4)/Γ(3/4). FLINT documents the equivalent AGM formula for Γ(1/4), which converts to this one by homogeneity and reflection. [Plouffe, PDF pp. 5–6](https://arxiv.org/pdf/2509.15609#page=5) · [NIST DLMF, elliptic integral and theta](https://dlmf.nist.gov/20.9) · [Gauss's AGM](https://dlmf.nist.gov/19.8) · [FLINT](https://flintlib.org/doc/algorithms/special-functions/gamma.html)

The included integer-interval check certifies the first 5,000 digits after the decimal point in 12 AGM iterations. For 1,000 digits, 10 iterations suffice. These counts describe the enclosed AGM phase. The demonstration computes π by Machin's alternating series. A high-performance implementation can supply a certified π enclosure from a faster routine. The AGM computation does not depend on that polynomial. A [separate proof](PlouffeTheta289MinimalPolynomial.md) verifies the printed polynomial and proves its minimality.

## Error terms for the two tables

Write θ(q)=Σ_{k∈Z}q^(k²). Poisson summation gives θ(e^(-π/n))=√n θ(e^(-πn)). With x=e^(-πn), the successive exponents k² for k≥1 differ by at least three, so
$$
2\sqrt{n}x<\theta(e^{-\pi/n})-\sqrt n<\frac{2\sqrt{n}x}{1-x^3}.
$$
The error is asymptotic to 2√n exp(−πn). It is less than 10^(−n) for every integer n≥1. To see this, use e^π>21 and bound the ratio to 10^(−n) above by 2√n(10/21)^n/(1−21^−3). This bound starts below one and decreases since consecutive terms have ratio at most √2·10/21. [Plouffe, PDF pp. 4–5](https://arxiv.org/pdf/2509.15609#page=4) · [NIST DLMF 20.7.32](https://dlmf.nist.gov/20.7.E32)

For the Rogers–Ramanujan continued fraction let φ=(1+√5)/2, s=R(e^(-4πn)) and z=e^(-4πn/5). Ramanujan's reciprocity, recorded by Kang as (6.1), gives (φ+R(e^(-π/n)))(φ+s)=φ²+1. It follows that
$$
\phi^{-1}-R(e^{-\pi/n})=\frac{(1+\phi^{-2})s}{1+s/\phi},
\qquad
\frac{z}{1+z^5}<s<z.
$$
The bounds follow from the positive continued fraction. The error is asymptotic to (1+φ^−2) exp(−4πn/5). It is below 10^(−n) for every n≥2 since 1+φ^−2<7/5 and e^(4π/5)>12, giving a ratio less than (7/5)(5/6)^n≤35/36. For n=1 it exceeds 0.1. In fact 12<e^(4π/5)<12.5 gives s>(2/25)/(1+12^−5), while φ>3/2 and s<1/12 bound the denominator by 19/18. Then the lower bound with 1+φ^−2>11/8 exceeds 0.1. The elementary exponential estimates follow, for example, from the sixth Taylor sum at 3.14 and 2.5, and the tenth sum at 88/35 plus a geometric bound on the remaining terms. Use 3.14<π<22/7. Precision here is absolute error. The table's n=2 value rounds to 0.61 at two decimal places while the limit rounds to 0.62. [Ramanujan reciprocity in Kang, eq. 6.1](https://matwbn.icm.edu.pl/ksiazki/aa/aa90/aa9014.pdf#page=16) · [Plouffe's tables](https://arxiv.org/pdf/2509.15609#page=4)

At every positive integer n the continued-fraction value is an algebraic unit expressible in radicals. This is Duke's Theorem 2 applied directly at τ=i/(2n). The classical modular polynomial Φ_(2n)(1728,J) has J=j(2ni)=j(i/(2n)) as a root. Substituting the rational function of R from Duke's equation (2.5) and clearing denominators provides an exact polynomial for the desired value. A positive root near the table value can be selected by root isolation when needed. This is prior theory applied to a particular sequence of arguments. [Duke, eq. (2.5) and Thm. 2](https://www.math.ucla.edu/~wdduke/preprints/bams4.pdf#page=3) · [Sutherland, modular polynomials](https://www-math.mit.edu/~drew/ClassicalModPolys.html)

## Standalone integer interval check

All intermediate endpoints enclose the corresponding numbers at fixed decimal scale. The arctangent series are alternating and the first omitted term is below one scale unit. Integer square roots round outward. At every AGM iteration the geometric-mean lower endpoint and arithmetic-mean upper endpoint enclose the limit. Matching truncations certify the result.

Run `node ResearchNotes/check-plouffe-gamma-agm.cjs` to replay the 1,000- and 5,000-digit interval certificates.
