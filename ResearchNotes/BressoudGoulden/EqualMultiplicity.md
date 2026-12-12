# Equal multiplicities of at least two

**Theorem.** For every finite tournament, the Bressoud–Goulden tournamented major-index polynomial is symmetric and unimodal whenever all present letters have the same multiplicity \(m\ge2\).

This note proves the missing common multiplicities \(6,7,8,9\), using a uniform analytic bound and an exact finite check. The other cases are [three and four](EqualMultiplicityThreeFour.md), [five](EqualMultiplicityFive.md), and [Cinna Davis's result for two and at least ten](https://github.com/1337isnot1337/solved-conjectures/blob/bfc20a1c818b1006dc65426ec6e9e1e0dbd86c4a/research/bressoud-goulden/common-multiplicity.md). Neither the arbitrary singleton case nor the arbitrary unequal case is settled by this theorem. The [unrestricted major-index question](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open.
[Cinna Davis's earlier public proof](https://github.com/1337isnot1337/solved-conjectures/blob/0f6b4011112334b0585ec94b3427da9fb4ca5376/research/bressoud-goulden/repeated-common.md) covers the same theorem, including counts three through nine, using a quasipolynomial certificate. It was posted earlier on December 12, 2026. The proof below gives a separate cycle-index bound for counts six through nine.

## Reduction

The [paired deletion formula](EqualMultiplicityThreeFour.md#the-paired-deletion-formula), using the last-occurrence expansion from [Bressoud–Goulden, §3](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15), gives a positive sum of products with a common center. At stage \(j\ge2\), apart from a shift and a positive scalar the factor is
\[
H=(1+q^s){b+h\brack h}_q,\qquad h=m-1,\quad b=m(j-1),\quad s=mt,
\qquad 0\le t\le j-1,\quad t\equiv j-1\pmod 2.
\]
The stage \(j=2\) always has \(s=m\).

## Large stages: a cycle-index bound

Write \(B=b+1\), \(N=hb\), \(G={b+h\brack h}_q\), \(D(k)=[q^k](1-q)G\), \(E(a)=[q^a](1-q)^2G\), and \(d=h-3\). Through degree \(N/2\) the first differences of \(H\) are nonnegative by Gaussian unimodality. (Equivalently, the Gaussian is the weight enumerator, in steps of two, of \(\operatorname{Sym}^h(\operatorname{Sym}^b\mathbb C^2)\), with each irreducible weight string a centered interval.) For \(N/2<k\le(N+s)/2\), the difference equals \(D(k-s)-D(N+1-k)\) by symmetry. This is \(-\sum_{a=k-s+1}^{N+1-k}E(a)\). The arguments \(u=(N/2+1-a)/B\) in that sum lie in \([0,1]\) and pair by reflection with \(u+v=s/B\le1\).

By weighted Burnside on \(h\)-tuples from \(\{0,\ldots,b\}\), the Gaussian has the cycle expansion
\[
h!G=\sum_{\pi\in S_h}\prod_{C\text{ cycle of }\pi}[B]_{q^{|C|}},
\]
where \([B]_x=1+x+\cdots+x^{B-1}\). For the identity permutation, the normalized second difference \(B^{-d}[q^a](1-q)^2[B]_q^h\) differs from
\[
\phi_h(u)=\frac{1}{d!}\sum_{\ell=0}^{h}(-1)^\ell {h\choose\ell}(h/2-u-\ell)_+^d
\]
by at most \(C_h/B^2\), for \(C_h=2,5,12,24\) at \(h=5,6,7,8\), respectively. To check the bound, expand \((1-q^B)^h/(1-q)^{h-2}\). With \(z=a-\ell B+(d+1)/2=B(h/2-u-\ell)\), its individual truncated binomial coefficient for \(z>0\) is \(\prod_{i=1}^d(z+i-(d+1)/2)/d!\). The formula also vanishes at the intervening negative integer values of \(a-\ell B\); both terms are zero for \(z\le0\). Pairing opposite factors bounds the error from \(z^d/d!\) by \(c_d z^{d-2}\) for \(c_2,c_3,c_4,c_5=1/8,1/6,5/48,1/24\). Summing these bounds gives \(C_h\).

On \(0\le u\le1\), direct expansion gives, in order of height,
\[
\begin{aligned}
\phi_5(u)&=-5/4+3u^2-5(u-1/2)_+^2,\\
\phi_6(u)&=-1+3u^2-5u^3/3,\\
\phi_7(u)&=-77/96+7u^2/4-5u^4/6+35(u-1/2)_+^4/24,\\
\phi_8(u)&=-2/3+4u^2/3-5u^4/6+7u^5/24 .
\end{aligned}
\]
These are increasing (differentiate separately on each side of \(1/2\)). The largest paired mean for \(u+v\le1\) is attained when the pair sums to 1 and one argument is 0. Indeed, with \(w=u(1-u)\), expanding the four sums at \(u,1-u\) gives respectively \(-3/4-w\), \(-2/3-w\), \(-229/384-43w/48-5w^2/24\), and \(-13/24-19w/24-5w^2/24\). Thus the mean is at most \(-\alpha_h\), for \(\alpha_h=3/8,1/3,229/768,13/48\), respectively.

For a nonidentity permutation with \(c\) cycles and \(f\) fixed points, absorb \(r=\min(f,2)\) factors of \(1-q\) into fixed-point factors. The remaining difference factor \((1-q^B)^r(1-q)^{2-r}\) has at most two units of positive coefficient mass and two of negative mass. At least one cycle factor remains. Fixing all but one of the cycle values determines the last, so every coefficient of their product is at most \(B^{c-r-1}\). The absolute normalized error from the permutation is therefore at most \(2/B^{h-c+r-2}\).

For \(h=5,6,7,8\), the numbers of nonidentity permutations with exponent \(h-c+r-2=1\) are \(45,30,21,28\); for heights seven and eight, the numbers with exponent 2 are \(490,427\). All other exponents are at least 2 for heights five and six, and at least 3 for heights seven and eight. These counts follow from the cycle-type multiplicity \(h!/\prod_i i^{n_i}n_i!\), where \(n_i\) counts cycles of length \(i\). Including the identity error, upper bounds on the total normalized error are
\[
90/B+150/B^2,\quad
60/B+1383/B^2,\quad
42/B+992/B^2+9056/B^3,\quad
56/B+878/B^2+79728/B^3 .
\]
These are less than \(\alpha_h\) for \(B\ge247,204,169,235\), respectively. Consequently each paired mean of \(h!E(a)/B^d\) is negative, and the required first differences of \(H\) are positive. This holds for all integer \(0\le s\le b\), and covers all stages \(j\ge42,30,22,27\) for \(m=6,7,8,9\), respectively.

## Finite certificate and the seven-copy exception

The [exact checker](check-equal-multiplicity.mjs) verifies every admissible \(s\) for \(2\le j\le100\) and \(m=6,7,8,9\). It builds the Gaussian via \(\prod_{i=1}^h(1-q^{b+i})/(1-q^i)\) to degree \(hb\), and checks 18,065,046 differences across 10,196 blocks. The only negative lower-half difference has \((m,j,s,k)=(7,3,14,49)\), and is \(-6\). Multiplying this block by \(1+q^7\) repairs it: the first differences at degrees 43 through 52 are \(142,136,123,112,97,85,67,52,35,17\); all earlier differences are nonnegative, as also checked directly. Every relevant deletion product has the stage-two factor \(1+q^7\), and after this repair its remaining Gaussian factor is symmetric unimodal. Convolution of centered intervals therefore shows that every full deletion product is symmetric unimodal. Their common center gives the result for \(6,7,8,9\), and hence the theorem.
