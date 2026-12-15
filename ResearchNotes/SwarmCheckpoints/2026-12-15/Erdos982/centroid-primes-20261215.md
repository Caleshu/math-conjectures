# Centroid constraints and a quadratic range for ramified primes

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This continues residue-reflections-20261215.md. The objective is a uniform arithmetic restriction on a potential failure of [Erdős 982](https://www.erdosproblems.com/982). All thresholds are sufficient and may be improvable. The argument below does not handle arbitrary real vertex sets.

## 1. Result

For an \(n\)-point plane set \(S\) with no three collinear, let \(T(S,S)\) be the sum of its numbers of distinct positive distances from the individual pins. Suppose that in some similarity coordinates, squared distances up to a common factor are
\[
 (x_i-x_j)^2+d(y_i-y_j)^2,\qquad x_i,y_i,d\in K\subset\mathbb R,\quad d>0,
\]
and \(K\) has a discrete valuation \(v\) with \(v(d)\) odd and residue characteristic \(p\ge5\). Then
\[
 T(S,S)\ge\binom n2
\]
in either of the following ranges:
\[
 n\le3p-3,\qquad\text{or}\qquad
 p\ge31,\ \ n\le p(p-8)/2 . \tag{1}
\]
In particular the Erdős floor bound follows there. With rational normalised squared distances take two reference points to \((0,0),(1,0)\). If the squared height of a third point has an odd exponent at a prime \(p\ge31\) with \(p\ge4+\sqrt{16+2n}\), the second range applies. The coordinate argument is in the preceding draft.

The first range only requires the existence, on each subset with at least two points, of nonconstant labels \(c_u\in\mathbb F_p\) satisfying
\[
 |u-x|=|u-y|\quad\Longrightarrow\quad
 c_x=c_y\quad\text{or}\quad c_x+c_y=2c_u . \tag{2}
\]
For the second range we also require that two different nonempty classes of the same cardinality prime to \(p\) have different Euclidean centroids. Both properties hold in the valuation model. Indeed on each subset use the nonconstant residue labels from §6 of residue-reflections-20261215.md, formed from one translated and scaled coordinate. If necessary compose them with a linear form over the prime field nonzero on some difference. An equality of centroids of equally large sets implies equality of the sums in that coordinate. Reducing and applying the linear form would give identical labels of the two classes when their common size is nonzero modulo \(p\).

## 2. Reductions and a classwise estimate

Suppose the conclusion fails and choose an inclusion-minimal failure, renaming its size \(n\). The given range is inherited, as are the required labelling properties. Fix an admissible labelling as above. Write \(A_i\) for the label classes, \(a_i=|A_i|\), \(Q=\sum_i a_i^2\), \(U_i=T(A_i,A_i)\). The preceding draft, §§2–5, implies that every residue occurs, every \(a_i\ge2\), and \(a=\max_i a_i<n/2\).

At pins of \(A_i\), let \(V_{ij}=T(A_i,A_j)\) for \(j\ne i\) and \(R_{ij}=a_i a_j-V_{ij}\). The perpendicular-bisector quota gives
\[
 \sum_{i\ne j}R_{ij}\le U_j.
\]
Indeed the number of equidistant pairs within \(A_j\) at its own pins is at least \(a_j(a_j-1)-U_j\), and at all pins at most \(a_j(a_j-1)\).

For each \(j\) define
\[
 B_j=\sum_{k:a_k<a_j}a_{(j+k)/2}(a_j-a_k).
\]
We claim the lower bound
\[
 2T(S,S)\ \ge\ n^2-Q+\sum_j\max(U_j,B_j). \tag{3}
\]
At pins of label \(i\), targets of label \(i\) stay separate, and the other labels can merge only in the disjoint pairs \(j,k\) with \(j+k=2i\). The two lists in a pair contribute at least \(\max(V_{ij},V_{ik})\) in total. Thus twice the count is bounded below by \(2\sum U_j+\sum V_{ij}\) plus the sum of the absolute list differences over the pairs. For \(a_j>a_k\), that difference is at least \((a_i(a_j-a_k)-R_{ij})_+\). Each \(i\ne j\) is used at most once for fixed \(j\). The total additional contribution is at least \(\sum_j(B_j-U_j)_+\), while \(\sum V_{ij}\ge n^2-Q-\sum U_j\). This proves (3).

When \(n\le3p-3\), a class of size 2 gives \(U_j=2\). For \(a_j=t+2\) with \(1\le t\le n-2p\le p-3\), we have
\[
 B_j\ge 2(pa_j-n)\ge2p(t-1)+6
 \ge(t+2)(t+1).
\]
The last difference is \((t-1)(2p-t-4)\). Thus every summand in (3) is at least \(a_j(a_j-1)\), contradicting failure. This proves the first range.

## 3. Controlling the largest class

Assume \(p\ge31\). Translate a largest label to 0, and write \(a=a_0,\ b=n-a\), and \(c\) for the second largest weight. Use \(m=\min_i a_i\ge2\), \(r_i=a_i-m\), \(h=a-m\), \(R=\sum r_i=n-pm\), \(v_0=R-h\). Use \(E\) from the preceding draft, so that
\[
 2T(S,S)\ge n^2-Q+E(a_\bullet).
\]
Therefore \(E(a_\bullet)-Q+n<0\). The proper-support weight estimate (6) of that draft, applied to \(r_\bullet\), yields
\[
 0> E(a_\bullet)-Q+n
 \ge -(h-v_0)_+ h +mW-(2m-1)n+pm^2,\qquad
 W=\sum_{i<j}|a_i-a_j|. \tag{4}
\]
Here the order in \(i<j\) is arbitrary. To verify (4), subtract the common \(m\) from the weights. All positive differences in \(E\) are unchanged, and the lost term is \(mW\), since each ordered target and reflected target specify their unique centre. The square sum loses \(2mR+pm^2\). If \(R=0\) the estimate is immediate.

We first show \(a<n/4\). Write \(Q_B=\sum_{i\ne0}a_i^2\). As in the earlier argument the number of mergers at pins of label 0 is at most \(Q_B\), since \(\sum_{i\ne0}a_i a_{-i}\le Q_B\). At pins of label \(i\ne0\) the pair of labels \(0,2i\) accounts for at most \(a_i a_{2i}\) mergers, and the rest for at most \(a_i(b-a_i-a_{2i})/2\). Summing gives at most \(b^2/2\) since doubling permutes the nonzero residues. By (2) of the preceding draft,
\[
 T(S,S)\ge n^2-a^2-2Q_B-b^2/2
          =2ab+b^2/2-2Q_B .
\]
Consequently \(Q_B>a(2b-a)/4\). Since \(Q_B\le bc\), if \(n/4\le a<n/2\) we must have \(c>n/10\). Indeed for \(t=a/n\in[1/4,1/2]\), \(t(2-3t)/(4(1-t))\ge1/10\), by checking the concave quadratic after multiplication.

Let \(s_k=|\{i:r_i\ge k\}|\), \(1\le k\le h\). Then
\[
 W=\sum_k s_k(p-s_k)
  =(p-1)h+\sum_k(s_k-1)(p-1-s_k)
  \ge(p-1)h+(p-1)(c-m)-R .
\]
Indeed \(1\le s_k\le p-1\), and \(s_k\ge2\) for the first \(c-m\) layers. As \(a<n/2\) we have \((h-v_0)_+\le (p-2)m\). Inserting the last bound for \(W\) in (4), and dropping the nonnegative combined term in \(h\), gives
\[
 0> m\big((p-1)c+(p+1)m-3n\big)+n .
\]
This is impossible if \(c>n/10\) and \(p\ge31\), proving \(a<n/4\).

## 4. A variance bound

We now prove that under the same failure assumption
\[
 Q\le \frac{p+3}{p-1}\frac{n^2}{p}. \tag{5}
\]
We also check that no two equal weights are multiples of \(p\) in the second range of (1).

If \(h\le v_0\), (4) gives \(W<2n\). Since \(W\ge(p-1)h\) by the layer calculation,
\[
 pQ-n^2=\sum_{i<j}(a_i-a_j)^2
       \le h W <4n^2/(p-1)
\]
when \(h>0\), and the zero case is immediate. Also (4) with \(W\ge(p-1)h\) gives
\[
 a=m+h<\frac{(2m-1)n-m^2}{m(p-1)}<\frac{2n}{p-1}.
\]
This is less than \(p\) in the second range.

Suppose \(h>v_0\). Applying \(W\ge(p-1)h\) in (4) and collecting terms gives
\[
 0>(n-2a+m)h-(2m-1)R-pm(m-1). \tag{6}
\]
Since \(a<n/4\), the coefficient of \(h\) exceeds \(n/2\) and the subtracted terms sum to at most \(2mn\). Thus \(h<4m\). Replacing \(n-2a+m\) by \((p-1)m-h+v_0\) and using \(R<2h\) in (6) gives
\[
 (p-9)mh<pm(m-1),\qquad h<\frac{p}{p-9}(m-1).
\]
Consequently
\[
 Q-n^2/p=\sum_i r_i^2-R^2/p\le hR<2h^2<4m^2
\]
since \(2(31/22)^2<4\). As \(m\le n/p\), this proves (5). In the second range \(m<p/2\), whence \(h<p\). The largest weight is unique because \(h>v_0\). If two other weights were multiples of \(p\), then \(v_0\ge2(p-m)>p\), a contradiction. This proves the required multiplicity check.

## 5. The centroid comparison

For a pin \(u\) of label \(i\) and a pair of different labels \(j,k\) with \(j+k=2i\), let \(b(u,j,k)\) be the number of distinct values shared by its two distance lists to \(A_j,A_k\). Write
\[
 L=\sum_i\sum_{u\in A_i}
      \sum_{\substack{\{j,k\}\\j+k=2i,\ j\ne k}}
       (a_j+a_k-2b(u,j,k)).
\]
By (2) in residue-reflections-20261215.md,
\[
 2T(S,S)\ge n^2-Q+L. \tag{7}
\]
In fact \(L=n^2-Q-2K\) for the total number of mergers \(K\), and the separate lists always have sum at least \(n^2-Q\).

For a fixed pair of unequal sizes, every summand is at least one. For equal sizes a summand is even, and vanishes only if the two lists are free of repeats and identical as multisets. At such a pin \(u\) the sums of squared distances are equal:
\[
 \sum_{x\in A_j}|x|^2-\sum_{y\in A_k}|y|^2
   =2u\cdot\left(\sum_{x\in A_j}x-\sum_{y\in A_k}y\right).
\]
By §4 and the centroid hypothesis this is the equation of a genuine line, containing at most two pins. Thus over the pins of label \(i\) each pair of labels contributes at least
\(\min(a_i,2(a_i-2))\ge a_i-2\). There are \((p-1)/2\) such pairs at every label, so
\[
 L\ge \frac{p-1}{2}(n-2p). \tag{8}
\]

Combining (5), (7) and (8), failure of the sum bound requires, with \(t=n/p\),
\[
 0<\frac{p+3}{p-1}t^2-\frac{p+1}{2}t+(p-1).
\]
By §2 and (1) it suffices to consider \(5/2\le t\le(p-8)/2\). This quadratic is convex. At those endpoints its values are respectively
\[
 -\frac{(p-21)(p+4)}{4(p-1)},\qquad
 -\frac{p^2-9p-188}{4(p-1)} ,
\]
both negative for \(p\ge31\). This contradiction completes the proof. \(\square\)

## Scope

The proof uses exact identities and the two-pin quota on every bisector. The hypotheses impose arithmetic restrictions on the metric or a corresponding labelling and centroid property on its subsets. The arguments leave a general real polygon outside these restrictions untreated. Even in the rational squared-distance case, small ramified primes and the absence of such primes remain possible.
