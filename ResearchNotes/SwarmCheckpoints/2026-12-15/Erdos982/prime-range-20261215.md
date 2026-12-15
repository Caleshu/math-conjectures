# Wider quadratic ranges at a ramified prime

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft of 15 December 2026. This uses centroid-primes-20261215.md and residue-reflections-20261215.md. The final asymptotic improvement also uses conic-moments-20261215.md. It concerns [Erdős 982](https://www.erdosproblems.com/982).

## 1. Statement

As in the centroid draft, let \(S\) have \(n\) points with no three collinear and let \(T\) be the sum of the numbers of distinct positive distances from the pins in \(S\). Suppose the squared distances up to a common factor are
\[
        (x_i-x_j)^2+d(y_i-y_j)^2,\qquad x_i,y_i,d\in K\subseteq\mathbb R,\quad d>0 .
\]
Assume a discrete valuation with \(v(d)\) odd and residue characteristic \(p\ge31\). Then
\[
     T\ge\binom n2\qquad\text{if}\qquad
     n\ \le\ \max\{3p^2/4-8p,\ p^2-16p^{7/4}\}. \tag{1}
\]
The first range works also under the abstract projected-label and centroid assumptions in §1 of the centroid draft. The second uses the actual unprojected residue classes. Neither result extends to general real polygons by approximation. The first bound is the stronger one for moderate primes.

## 2. Recalled estimates

Suppose there is an inclusion-minimal failure and rename its size \(n\). For any projected nonconstant labelling by \(\mathbb F_p\) as in the centroid draft, let \(a_i\) be its weights, \(Q=\sum a_i^2\), \(a=\max a_i\), \(W=\sum_{i<j}|a_i-a_j|\) and \(t=n/p\). From §§2–4 of that draft,
\[
  2\le a_i<n/4,\quad
  Q\le A n^2/p,\quad a\le Ht,\quad
  W<2(p-1)n/(p-9),\qquad
  A=\frac{p+3}{p-1},\quad H=1+\frac{p}{p-9}. \tag{2}
\]
In fact for \(h=a-m\le v_0=n-pm-h,\ m=\min a_i\), we had \(a<2n/(p-1)\), \(W<2n\). In the other case \(h<p(m-1)/(p-9)\) and \(W\le (p-1)(h+v_0)\). Also
\[
         \sum_{a_i>t}(a_i-t)\le W/p\le 2(p-1)t/(p-9), \tag{3}
\]
by summing \(p(a_i-t)=\sum_j(a_i-a_j)\) over the positive deviations.

For each unordered pair of labels \(j,k\), let \(i=(j+k)/2\). At \(u\) in class \(i\) put
\[
       \ell(u,j,k)=a_j+a_k-2b(u,j,k)
\]
where \(b\) counts the distinct values common to the two distance lists. Write \(L\) for the sum of these quantities over all such pairs and pins. By (7) in the centroid draft, failure requires
\[
                          L<Q-n . \tag{4}
\]
We count from a baseline of two units at every such pin and pair, a total \((p-1)n\). If the weights differ by at least two, there is no loss. When the weights are equal and prime to \(p\), there is a loss of at most four units per pair. Indeed the equality of the full lists implies equality of their sums of squared distances, and the centroids are distinct, leaving at most two pins on a line. When the weights differ by one there is a loss of at most one per pin. A loss requires the shorter list to have all distinct entries and be contained in the longer one with multiplicity.

## 3. Parity alone

Suppose \(t\le T_0=3p/4-8\). By the preceding result in the centroid draft we can assume \(t\ge (p-8)/2\). The number of pairs differing by one is at most \(p^2/4\), since they join weights of opposite parity. Each centre carries at most \((p-1)/2\) pairs, so their total loss is bounded using (3) by
\[
        \frac{p^2 t}{4}+\frac{p-1}{2}\frac Wp
        \le\frac{pn}{4}+\frac{p-1}{p-9} n .
\]
The number of labels of weight at least \(p\) is at most
\[
       D_0=\frac{2p T_0}{(p-9)(p-T_0)}
          =\frac{2p(3p-32)}{(p-9)(p+32)}
\]
by (3). Charge the entire loss on pairs of equal multiples of \(p\) to this group, at most \(D_0^2 Ht\) units. Thus
\[
 L\ge(p-1)n-\frac{pn}{4}-\frac{p-1}{p-9}n-2p(p-1)-D_0^2 Ht.
\]
With (2) and (4), this would require
\[
 0>\frac{3p}{4}-At-\frac{p-1}{p-9}
              -\frac{D_0^2 H}p-\frac{2(p-1)}t . \tag{5}
\]
The right side is concave in \(t\), and positive at both endpoints. To check the latter, use \(z=p-31\ge0\). At \((p-8)/2\), after multiplication by \(4(p-9)^3(p-8)(p-1)(p+32)^2\), the coefficients in descending powers of \(z\) are
\[
 (1,264,28882,1720056,61209693,1334222232,17367447288,122764982480,356577215856).
\]
At \(T_0\), using \((p-9)^3(p-1)(p+32)^2(3p-32)\), they are
\[
 (4,739,59985,2652627,66135423,885731278,5341132696,6957796368).
\]
This proves the first range of (1).

## 4. Returning to the unprojected labels

For the rest of the proof suppose
\[
              3p/4-8<t\le p-16p^{3/4}. \tag{6}
\]
In particular \(p^{1/4}>60\), since for \(p\ge31\) the inequality \(p^{1/4}/4+8p^{-3/4}>16\) is otherwise impossible. Also \(t>0.74p\).

Take the unprojected primary residues in the valuation model. Translate one to zero and let \(G\) be their \(\mathbb F_p\)-span of dimension \(r\ge1\). For the weights \(b_x\) on \(G\), write \(B=\sum b_x^2\). We claim \(r=1\). Suppose \(r\ge2\). Every nonzero linear functional to \(\mathbb F_p\) is nonconstant on the support, so (2) applies to its projection. Averaging the square sum of projected weights over all linear functionals including zero gives
\[
       n^2/p+(1-1/p)B\le (1-p^{-r})A n^2/p+p^{-r}n^2 .
\]
This follows by counting the probability \(1/p\) of merging a given pair of different labels. Thus
\[
              B\le (4/(p-1)^2+p^{-r})n^2\le 6t^2 .
\]
For \(u\in G\) put \(m_u=\tfrac12\sum_x |b_x-b_{2u-x}|\). The same reflection bound (5) of residue-reflections-20261215.md holds on \(G\). It uses only the disjoint reflected pairs around each centre. Therefore
\[
                 \sum b_u m_u<B-n<6n .
\]
More than \(3n/4\) points have centres with \(m_u\le24\). These centres affinely span \(G\), since otherwise a nonzero projection would put that many points in a single label against (2). Choose three of them with two independent differences from the first. Reflection in the first followed by reflection in either other centre gives a translation by twice the difference, moving at most 48 units of mass in total variation. Every translation in the resulting two-dimensional subgroup moves at most \(48(p-1)\) units, using coefficients from \([-(p-1)/2,(p-1)/2]\) and the triangle inequality.

Let \(S_0\) be the support of \(b\). Under a random translation in that subgroup the expected mass still in \(S_0\) is at least \(n-48(p-1)\). Each translated point has at most \(|S_0|\le n\) chances in \(p^2\) to lie there. Hence \(n(1-n/p^2)\le48(p-1)\), contrary to (6), since the left side exceeds \(0.74p^2\cdot16p^{-1/4}\). This proves the claim. Thus the projected classes are the actual primary classes after choosing a basis.

## 5. Counting good pins

Write \(s=p^{3/4}\), and call a label exceptional if \(|a_i-t|>s\). By (3) and the equality of positive and negative deviations their number is at most \(5p^{1/4}\). All pairs touching them together lose at most \(25 p^{9/4}\) units, since \(2a_i\le 2Ht<5p\). Among the remaining pairs the usual equal-size allowance costs at most \(2p(p-1)\). Their common size is strictly below \(p\).

For each remaining pair whose sizes are \(m+1,m\), the valuation coordinates can be translated and scaled so the larger class reduces to \((1,0)\) and the smaller to \((0,0)\). Indeed the nonleading Cartesian coordinate has strictly positive valuation after scaling the leading one, by the parity of \(v(d)\) in the original field. Here
\[
 m\ge t-s>0.7p,\qquad m+1\le t+s\le p-15s .
\]
The hypothesis (1) of conic-moments-20261215.md holds. Every unit loss at this pair gives a pin to which that result applies. The total loss over all such pairs is therefore at most
\[
                 (p^2/4)\,25(2p)^{3/4}<11p^{11/4}.
\]
Using \(p^{1/4}>60\),
\[
  (p-1)n-L\le 11p^{11/4}+25p^{9/4}+2p^2<11.1p^{11/4}.
\]
But
\[
          pn-Q\ge pt(p-At)\ge 0.74p^2(16s-5)>11.1p^{11/4}.
\]
This contradicts (4), proving (1). \(\square\)

## 6. An elementary restriction at two pins

This independent observation checks part of the matching mechanism without the moment argument. Use the valuation coordinates \(X,Y\) with metric \(X^2+dY^2\), \(v(d)=1\), primary labels \(X\bmod\mathfrak m\) and integral coordinates. This normalisation is possible by scaling the second coordinate by a power of a uniformiser. Use target sets of distinct primary labels \(j,k\) and sizes \(m+1,m\), where \(1\le m\le p-2\). A good pin means containment of the shorter squared-distance multiset in the longer, with one leftover \(r_u\).

Suppose \(u,v\) are two good pins and \(\nu=v(X_v-X_u)\le v(Y_v-Y_u)\), with a finite \(\nu\). At the two pins, distances to each target class change by a constant \(C_j,C_k\) modulo valuation at least \(\nu+1\), by subtracting the squared distances. Their difference \(\delta=C_k-C_j\) has valuation exactly \(\nu\), since \(2(j-k)\ne0\). Write \(S_u\) for the longer squared-distance multiset at \(u\) in the quotient. Then
\[
       S_u\uplus\{r_u+\delta\}=(S_u+\delta)\uplus\{r_v-C_j\}.
\]
Translation by \(\delta\) has order \(p\). On each orbit, consecutive multiplicities of \(S_u\) differ only at the two displayed endpoints and then by one. A nonempty complete orbit would cost \(p\) entries, while \(|S_u|=m+1<p\). Therefore the endpoints differ and
\[
                 S_u=\{r_u,r_u-\delta,\ldots,r_u-m\delta\}
\]
with no repetitions in the quotient. In particular the least valuation among differences of entries of \(S_u\) is precisely \(\nu\), and \(\delta\) is uniquely determined in the quotient by summing the progression, since \(m(m+1)/2\) is a unit.

It follows that no three good pins can satisfy the displayed coordinate dominance condition pairwise. At the first pin the two changes in \(X\) would have identical valuation and leading term, from the formula for \(\delta\). At a second pin the third change would then have to have the same valuation as the first, an impossibility. This calculation alone leaves the case of many vertically separated pins.

## Boundary

The leading constant 1 in the second term of (1) uses the new conic argument and the projection estimate. This is still a restriction involving the prime relative to \(n\). For example, for \(n=p^2\) the condition in (1) fails, and uniform label classes of size \(p\) would also defeat the simple centroid step. No assertion here rules out a minimal failure lacking a suitable valuation.
