# Effective comparison, part III. Approximating the law

This appendix to [the unrestricted reduction](EffectiveReduction.md) uses the estimates in [part I](EffectiveRectangles.md) and [part II](EffectiveSparse.md). We will need errors much smaller than ordinary distributional approximation errors because a sign can be close to zero. We explicitly separate the nonsymmetric limit that occurs when only a few copies belong to repeated letters.

Use real parameters
\[
 A\ge 10^6,\qquad B=10^{A^{10}},\quad K=B^{10000},\qquad T(A)=10^{K^{1000}}.
\]
Let \(F\) have total mass \(N\ge T(A)\), largest count \(M\), and \(s=N-M\ge K\). Write \(\mu,\sigma\) for its mean and standard deviation. We prove that for \(j=1,2\) the functions
\[
 \sigma^{j+1}\Delta^j F(k),\qquad x=(k-j/2-\mu)/\sigma
\]
are uniformly within the following errors of \(f^{(j)}(x)\). The probability law convention of part I is in force.

1. In the normal case, \(f=\varphi\) is the standard normal density, with errors \(<B^{-1}\).
2. Otherwise \(f=g*h\) with errors \(<N^{-1/2000}\). The law has mean zero and variance between \(0.99\) and \(1.01\). The factor \(h\) is either a unit atom at zero or a centered log-concave density supported on \([-10K,10K]\) with variance at least \(1/(100K^2)\). The factor \(g\) is the density of a sum of independent centered uniforms and an independent mixture of centered normals of random variance \(V_*\), with
\[
 \mathbb E V_*\ge1/(100K^2),\quad
 \mathbb E V_*^2\le3(\mathbb E V_*)^2,\quad
 \max_{0\le j\le3}\|g^{(j)}\|_\infty\le K^{10}.
\]

The alternatives may overlap. No assertion of an exactly centered mode is used.

## 1. Moments and the largest count

The initial formulas follow from [the lab's variance note](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/Equidistribution.md) and the [effective theorem of Cinna Davis](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective.md). We specify the identities needed here. For counts \(a_i\), let
\[
 D=\sum_{i<j}a_i a_j,\quad
 V_0=(N^3-\sum_i a_i^3)/36+D/12,\qquad
 L=\sum_{ijk\ {\rm cyclic}}\frac{2a_i a_j a_k}{a_i+a_j+a_k}.
\]
The normalized last-letter recurrence at each step chooses \(i\) with probability \(a_i/N\). Conditional on \(i\) the law is \(q^{d_i}G(a_i-1,N-a_i)F_{-i}\), \(d_i=\sum_{i\to j}a_j\). Therefore \(\mu=D/2,\ \sigma^2=V_0-L\). In detail, the mean changes by \(e_i=d_i-(N-a_i)/2\), of expectation zero. Put \(l_i=L-L_{-i}\). After retaining the new rectangle, the proposed variance decreases by \(v_i=(N^2-a_i^2)/12-l_i\), of expectation \(\mathbb E e_i^2\) by the triple expansion in [DominantLetter](DominantLetter.md). This proves the variance formula by induction. At any prefix the same identities hold with the remaining mass and profile, as acquired variances add independently. Hence \(|e_i|\le N/2,\ |v_i|\le N^2\) using \(l_i\le 2d_i(N-a_i-d_i)\).

We also use \(N^2/100\le\sigma^2\le N^3\) whenever at least two species remain. If \(M\le N/2\), the tournament inversion variance is no larger than \(\sigma^2\) since its cyclic correction is \(2\sum_{\rm cyclic} a_i a_j a_k/3\). Its independent-priority two-token decomposition leaves variance \(D/12\) from orthogonal degenerate pair terms, and \(D\ge N^2/4\). The decomposition is the clock identity in [AngularSingletons](AngularSingletons.md), restricted to pairs of different species. If \(M>N/2,\ M\ge2\), conditioning on deletion of the largest species first gives a variance lower bound \((M/N)(M-1)sN/12\ge N^2/96\). For the last inequality use \(M-1\ge M/2,\ s\ge1\). The upper bound is immediate.

Suppose first that \(M\ge s B^{100}\). The law after deleting this letter first is a translate of \(G(s,M-1)F_{-i}\). Its probability is at least \(1-B^{-100}\). Write \(\tau^2=(M-1)sN/12\) for the rectangle variance. From the variance decrement,
\[
 |\sigma^2-\tau^2|\le s^3+Ms+s^2,\qquad
 |\sigma/\tau-1|\le 100 B^{-100}.
\]
The normal comparison of part I applies to this rectangle with accuracy \(B^{-2}\) since \(s\ge K\) and \((N-1)/\tau\le5/\sqrt s\). The centered residual has standard deviation at most \(s^{3/2}\), and the conditional mean displacement is at most \(s/2\). Relative to \(\tau\) their sum is at most \(10 B^{-100}\). Convolution and change of scale therefore add at most \(10^5 B^{-100}\) to the error, using the bounded normal derivatives through order three and \(\sup_y|y\varphi^{(j+1)}(y)|\le10\) for \(j=1,2\). The other choices have combined probability at most \(B^{-100}\). Their normalized derivative suprema on the scale \(M\sqrt{(s-1)/12}\) are at most 2 by the pre-deletion bound in Section 5 of DominantLetter. This scale differs from \(\sigma\) by a factor less than 2. This proves the normal case.

## 2. Many repeat copies

Now \(M<sB^{100}\), so \(M\le(1-\epsilon)N\) with \(\epsilon=B^{-101}\). Suppose \(R\ge N^{0.99}\), using the total mass of species of count at least two. By part II, (2),
\(\sigma\ge \epsilon N^{1.495}/100\).
For \(|t|N\le1\) one has
\[
 |\phi_F(t)-e^{-\sigma^2t^2/2}|\le 30 N^4 |t|^3 .
\]
Indeed expose a full deletion order. Conditional on it the centered rectangle product differs from the corresponding normal of the same variance by at most \(24 N^5t^4\) by part I, (1), since the sum of the rectangle variances is at most \(V_0\). To average the resulting approximation telescope the process
\(\exp(it(\mu_{\rm current}-\mu)-t^2\operatorname{Var}_{\rm current}/2)\)
over prefixes. The modulus is at most 1. The multiplicative change is \(\exp(it e_i+t^2 v_i/2)\). Its conditional expectation differs from 1 by at most \(5(N|t|)^3\), since \(it e_i+t^2(v_i-e_i^2)/2\) has conditional expectation zero. This remainder bound follows by Taylor expansion through order two in the imaginary part and order one in the real part, using \(|t e_i|,|t^2 v_i|/2\le1/2\). There are at most \(N\) steps.

Invert through \(|u|=\sigma|t|\le N^{0.025}\). Including the sinc correction, the integrated scaled error is bounded by \(10^{10}\epsilon^{-3}N^{-0.335}\), by integrating the cubic bound against \(u^j\). Beyond this use part II, (2), where \(R\min(1,N^2t^2)\ge N^{0.04}\) since \(\sigma^2\le N^3\). The integrated cost including the normal tail is at most \(10^3 N^5\exp(-10^{-10}\epsilon^2 N^{0.04})\). Their sum is below \(B^{-1}\).

## 3. Sparse repeat copies and a large variance parameter

It remains that \(R\le N^{0.99}\). We use the following decomposition from [SparseLimit, Section 2](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/SparseLimit.md). Write \(X\) for the centered score, \(Y\) for the centered score on the \(n=N-R\) singletons, and \(d_i\) for their signed row sums in the induced tournament. Put \(H=\sum d_i^2\), \(J=R+H/n^2\), \(D_*^2=n^2(1+J)\). Use independent uniform token clocks. Then
\[
 X=Y+nZ+E,\qquad Z=\sum_{a\ {\rm repeated}}(W_a-a/2),
 \qquad \|E\|_2\le \sqrt n R+R^{3/2}.
\]
There is a separate term for every repeated species, even if some counts coincide. These terms and \(Y\) are mutually independent. Indeed a repeat of count \(a\) has a uniform simplex vector of clock gaps \(g_0,\ldots,g_a\). Averaging over singleton clocks gives
\[
 W_a=\sum_{j=0}^a g_j\big(j+p(1-(a+1)\mathbf1_{j=a})\big),
 \qquad
 \operatorname{Var}(W_a)=\frac a{12}-\frac{a p(1-p)}{a+2}\in[a/48,a/12],
\]
where \(p\) is the fraction using the second gap list in part II. The formula uses the first two uniform simplex moments. The conditional error in the singleton/repeat score is a centered sum over \(n\) independent clocks with range at most \(R\) each. The repeat-only part has variance at most \(R^3\). This proves the error bound. The independent part has variance between \(D_*^2/48\) and \(D_*^2/12\); use \(n(n-1)/2\ge n^2/4\). Consequently
\[
 D_*/10\le\sigma\le D_*,\qquad \|E\|_2/\sigma\le 100 N^{-0.005}.
\]

If \(J\ge K\), ignore the degenerate singleton kernel of standard deviation at most \(n\) and replace each \(W_a\) for \(a>\sqrt J\) by its value at \(p=0\). The change per such species has variance at most 1 by the gap formula, and there are at most \(\sqrt J\) such species. The endpoint values \(p=0,1\) each have the law of a sum of \(a\) independent uniforms, since the weights on the gaps are permutations of \(0,\ldots,a\). Their centered fourth moments are at most \(a^2\), as are the corresponding moments for intermediate \(p\) by convexity on the common gaps. Decompose each large species at \(p=0\) into its individual uniforms using its original clocks.

The resulting independent centered sum in units of \(\sigma\) has total \(L^2\) discrepancy at most
\(200(N^{-0.005}+J^{-1/4})\)
from \(X/\sigma\), and variance within three times this bound of 1. Its sum of fourth moments is at most
\[
 10^4\frac{H/n^2+R\sqrt J+R}{(1+J)^2}\le 3\cdot10^4 J^{-1/2}
\]
by \(\sum d_i^4\le n^2 H\). Replace the independent variables one by one by centered normals of matching variance. The sum of the third absolute moments for both arrays combined is at most \(10^3 J^{-1/4}\), by Cauchy–Schwarz and the Gaussian moment formula. Thus the characteristic function error against the standard normal is bounded by
\(10^4(|u|+u^2+|u|^3)(N^{-0.005}+J^{-1/4})\).
Through \(U=B^{100}\) the scaled integrated cost, including the lattice correction, is at most \(10^6 U^6(N^{-0.005}+J^{-1/4})\). Above this cutoff part II, (1), gives cost at most \(10^{1001}U^{-13}\) including the normal tail. This proves the normal alternative.

## 4. The bounded-parameter approximation

Finally suppose \(J<K\). Keep \(nZ/\sigma\) exactly as the factor \(h\). If present it has variance at least \(1/(100K^2)\) since \(\sigma\le n K\); it has the stated support and is log-concave by projection of uniform measure on a product of simplexes, using [Prékopa's theorem](https://acta.bibl.u-szeged.hu/14411/).

Apply the isonormal Gaussian replacement of [AngularSingletons, Sections 3 and 4](AngularSingletons.md) to \(Y/\sigma\), with no extra coins. Use the deletion threshold \(|d_i|>\sigma^{3/4}\). There are at most \(100\sqrt{\sigma}\) such exceptional vertices since \(H\le100\sigma^2\), and \(n\le10\sigma\). As in that proof the deleted kernel terms have normalized squared norm at most \(100\sigma^{-1/2}\). The small-coordinate second moments satisfy \(\sum\gamma_i\le100,\ \gamma_i\le\sigma^{-1/2}\) using \(\gamma_i=(d_i^2+m-1)/(12\sigma^2)\) with \(m\) nonexceptional vertices. The fourth-moment and Taylor bounds there therefore give characteristic error at most
\[
 10^6 (|u|+|u|^3)N^{-0.005}
\]
for the entire \(X/\sigma\) against the resulting independent convolution \(g*h\), including the omitted \(E\). Its variance differs from 1 by less than \(0.01\) by the \(L^2\) discrepancies and preservation of the first two moments in the Gaussian replacement.

In the proxy for \(Y\), conditional on the cosines, the normal variance \(V_*\) has expectation at least \(m(m-1)/(24\sigma^2)\ge 1/(100K^2)\) and second moment at most three times its squared expectation. The first 32 harmonic determinants in Section 4 of AngularSingletons bound \(|\widehat g(u)|\) by \(\min(1,(600K/|u|)^{32})\), since \(m(m-1)\ge n^2/8\). Fourier inversion gives the stated derivative bounds by splitting at \(600K\). Finally take \(U=N^{0.0001}\). Low-frequency integration including the lattice correction costs at most \(10^8 U^6N^{-0.005}\). High-frequency integration by part II and the determinant bound costs at most
\[
 10^{1000}U^{-13}+(600K)^{32}U^{-29}.
\]
Their sum is less than \(N^{-1/2000}\). This proves the two alternatives.
