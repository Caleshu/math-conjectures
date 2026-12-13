# Effective comparison, part II. The sparse frequency bound

This appendix to [the unrestricted reduction](EffectiveReduction.md) makes the singleton-block argument uniform for use with explicit parameters. It uses [part I](EffectiveRectangles.md), [the angular estimate for singleton tournaments](AngularSingletons.md), and the lab's [sparse central shape method](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/SparseCentralShape.md).

Let \(N\ge10^{10000}\) be the total mass, \(R\le N^{0.99}\) the mass contributed by species with at least two copies, and \(n=N-R\). Let \(H\) be the sum of squared out-minus-in degrees on the \(n\) singleton vertices, using their induced tournament, and put
\[
 D_*^2=H+n^2(1+R).
\]
For the full major statistic,
\[
 |\phi_F(t)|\le\min\{1,10^{1000}(D_* |t|)^{-16}\},\quad 0<|t|\le\pi .
 \tag{1}
\]

## Clock estimate, also for denser words

For this paragraph only allow arbitrary \(R\), assume \(N\ge100\), maximum count at most \((1-\epsilon)N\), \(0<\epsilon\le1/2\), and \(R>0\). Assign independent uniform priorities to all tokens and order species by decreasing maximum, giving the deletion-order probabilities in the recurrence. Among priorities above \(1-\epsilon/8\), with probability at least \(1-2\exp(-\epsilon^2 R/128)\) there are at least \(\epsilon R/16\) repeated-species tokens and at most \(\epsilon N/4\) singleton tokens, by Hoeffding. Stop on first deleting at least \(\epsilon R/16\) repeated mass. Before any of those deletions, at most \(5\epsilon N/16\) mass has gone, and after each at least \(\epsilon N/2\) remains. Each repeat deletion of count \(a\) in this prefix supplies a rectangle with \(b\ge N/2\) and smaller side at least \(\epsilon a/2\). The sum of the smaller sides is at least \(\epsilon^2 R/32\). These are properties of the order witnessed by the clock event. By (1)–(2) of part I and total variance, we have
\[
 \begin{split}
 |\phi_F(t)|&\le \exp(-10^{-10}\epsilon^2 R\min(1,N^2t^2))
                 +2\exp(-\epsilon^2 R/128),\\
 \operatorname{Var} F&\ge \epsilon^2 RN^2/10^4
 \quad\text{if }\epsilon^2 R\ge1000.
 \end{split}
 \tag{2}
\]
Use the full lattice frequency interval for the first estimate. In the sparse case one can take \(\epsilon=1/2\).

## Blocks

Return to the sparse hypotheses and write \(v=D_* |t|\). We may assume \(v\ge10^{60}\), since the desired bound otherwise exceeds 1. For \(|t|\ge0.01\), pairing adjacent positions of the whole word gives \(|\cos(t/2)|^{\lfloor N/2\rfloor-R}\). Indeed, flip the pairs containing only singleton letters. Each such pair changes only its own comparison, and the eligible pairs are unchanged by the flips. This bound is at most \(e^{-10^{-6}N}\), which suffices using \(v\le10N^{3/2}\).

Write \(t>0\) by symmetry, \(t<0.01\) and
\[
 L=\max(H,n^2 R),\qquad K=\left\lceil\max(nt,(Lt^2)^{1/3})\right\rceil.
\]
We have \(10\le K\le n/4\), and \(v^2\le3K^3\). Split the singleton slots into \(K\) consecutive blocks as equal in size as possible. Each size \(b\) satisfies \(n/(2K)\le b\le2n/K\), so \(bt\le2\). Freeze repeat positions and labels. Given the sets assigned to the blocks, the internal orders are independent. Each block contributes a singleton score on a set \(Q\) plus a row-by-slot assignment sum accounting for comparisons with repeated species. The other contributions are fixed.

For a repeat of multiplicity \(a\), the two possible gap score lists at gaps \(j=0,\ldots,a\) are \(j\) and \((j+1)\mathbf1_{j<a}\). Their total variation as lists is at most \(3a\). Thus summing the variation of both lists over the disjoint position ranges of the blocks and over all repeats gives at most \(3R\). Among the first \(\lfloor K/3\rfloor\) blocks at least \(K/8\) have variation at most \(100R/K\). These choices depend only on the frozen repeat layout. In each such block, every row of the assignment matrix has range at most \(100R/K\). An assignment sum of a uniform bijection on \(b\) symbols has variance \(\sum_{i,j}(w'_{ij})^2/(b-1)\), with \(w'\) obtained by subtracting row and column means and adding the grand mean. This follows by expanding the square and sampling two distinct columns. Subtract row minima first and use that double centering is an orthogonal projection. The change to the conditional characteristic modulus is therefore at most
\[
 t\sqrt{2b}\,100R/K\le200\sqrt{R/n}.
 \tag{3}
\]
Here \(K^3\ge n^2 R t^2\). No independence from the internal score is needed.

If \(L=n^2R\) and \(K\le10R\), use (2) directly. We have \(R\min(1,N^2t^2)\ge K/10\): when \(nt<1\), use \(Rn^2t^2\ge(K-1)^3\). This suffices. In all other cases, write \(\rho^2=H/n^2\). Whenever \(\rho^2\le10^9 K\), we have \(L\le10^9 K n^2\), so
\(t^2\binom b2\ge10^{-12}\)
from the definition of \(K\). Indeed \(nt\ge (K-1)^{3/2}/\sqrt{10^9 K}\) or \(nt\ge K-1\), and \(\binom b2\ge b^2/4\). The angular upper bound from Section 1 of AngularSingletons applies to every block since \(bt\le2\), bounding its internal modulus by
\[
 \big(1+t^2(\tbinom b2+H_Q)/65536\big)^{-128}.
 \tag{4}
\]
This is at most \(1-10^{-16}\) in this case, and (3) is less than \(10^{-40}\). The conditional product gives an exponential bound in \(K\).

## The high-energy case

It remains to treat \(\rho^2>10^9 K\). Here \(L=H\), since the case \(R\ge \rho^2,\ K\le10R\) was already taken. Also \(K-1\le(Ht^2)^{1/3}\), since \(nt\le K\) and \(\rho^2>K\).

Expose the chosen blocks one at a time. Before each draw the residual singleton set \(S\) is marginally a uniform subset of size \(l\ge n/2\). With probability at least \(1-4e^{-\rho^2/4000}\),
\[
 H_S\ge H/100.
 \tag{5}
\]
Here and below, degrees on a set use its induced tournament. For details, when sampling \(m\) vertices out of \(p\), let \(H_0=\sum_i d_i^2\) on the full set. For weights \(w_i=d_i^2/p^2\in[0,1]\), Markov's inequality at exponential parameter \(-1\) and sampling without replacement give
\[
 \Pr\left(\sum_{\rm sampled}d_i^2<\frac{mH_0}{2p}\right)
 \le \exp(-0.13 mH_0/p^3).
\]
Use \(e^{-w}\le1-(1-e^{-1})w\) and the elementary-symmetric-mean bound on the sample product. At a sampled vertex the deviation \(Z_i\) from \((m-1)d_i/(p-1)\) is a centered sample sum of at most \(m\) signs. Thus \(\mathbb E\exp(\sum Z_i^2/(4m^2))\le3\) by [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830) and Jensen. Also \(\mathbb E\sum Z_i^2\le m^2\) by the sample variance formula. Taking \(p=n,m=l\), outside the stated exceptions the retained original squared norm is at least \(H/4\), the shrinkage factor is at least \(1/3\), and the squared error is at most \(H/1000\). The norm triangle inequality proves (5).

Condition now on any residual set satisfying (5). Apply the same sampling estimates with \(p=l,m=b,H_0=H_S\). With probability at least \(1/2\), the original squared norm retained is at least \(H/(400K)\) and the squared error is at most \(H/(10^5 K^3)\). Indeed the first failure costs at most \(\exp(-0.13\rho^2/(200 K))\), and the second at most \(4\cdot10^5 K/\rho^2\) by Markov. The shrinkage factor is at least \(1/(4K)\), giving \(H_Q\ge H/(20000K^3)\). In particular \(t^2H_Q\ge10^{-6}\), and (3)–(4) give an expected modulus at most \(1-10^{-17}\) on this draw.

The residual-good events are measurable just before the corresponding draw. Insert their indicators, bounding the omitted event by the union bound via (5). Peel the final conditional factor, then the preceding one, and so forth. The resulting bound is
\[
 (1-10^{-17})^{K/8}+4K e^{-\rho^2/4000}.
\]
All cases above give at most \(10 e^{-10^{-22} v^{2/3}}\). Since \(v^{16}=(v^{2/3})^{24}\), elementary maximization proves (1).
