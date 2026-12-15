# Distance partitions, arithmetic obstructions and a finite reduction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. These are partial results for [Erdős problem 982](https://www.erdosproblems.com/982), with the threshold also stated as C2 in [Erdős and Fishburn](https://link.springer.com/content/pdf/10.1007/BF02573998.pdf). The unrestricted conjecture remains open in this work. The partition argument develops the method of [Wu and Peng, §§1–2](https://hexagonmath.org/pdf/2612.00264v1). The extensions below are derived here, without any priority claim.

## 1. A count with a cost for mixed distance classes

For a finite plane set \(S\) of \(n\) points with no three collinear, write \(T(X,Y)\) for the sum, over \(p\in X\), of the number of different positive distances to \(Y\). Write \(I(X,Y)\) for the sum over those pins of the number of equidistant unordered target pairs in \(Y\setminus\{p\}\). All sets here are subsets of \(S\). A distance class at a pin is the full group of its targets in \(S\) at one positive distance.

Take a partition \(S=A\sqcup B\), \(a=|A|\ge b=|B|>0\). Write \(M(A,B)\) for the number of distance classes, summed over all pins, meeting both parts. Then
\[
 T(S,S)+M(A,B)=T(S,A)+T(S,B).
\]
For \(Z\subset S\) put \(z=|Z|\) and define
\[
 L(Z)=\sum_{\{x,y\}\subset Z}(2-w(x,y))
       +\sum_{p,C:\,|C\cap Z|\ge1}\binom{|C\cap Z|-1}2,
\]
where \(w(x,y)\) counts the pins of \(S\) on the perpendicular bisector, and \(C\) runs over the classes at \(p\). Both sums are nonnegative, the first because no line contains three pins. Counting a class with \(j\) targets using \(\binom j2=(j-1)+\binom{j-1}2\) gives
\[
 T(S,Z)=z(n-z)+L(Z). \tag{1}
\]

Put \(U=T(A,A)\) and \(V=T(B,A)\). Since \(I(A,A)\ge a(a-1)-U\) and \(I(S,A)\le a(a-1)\), we have \(I(B,A)\le U\). For each positive integer \(r\), use
\[
 \binom j2\ge rj-\frac{r(r+1)}2
\]
for integral \(j\), with equality at \(r,r+1\). Summing over the \(V\) occupied classes from \(B\) to \(A\) gives
\[
 T(S,S)+M(A,B)
 \ge ab+L(B)+\frac{2ab}{r+1}
             +\left(1-\frac2{r(r+1)}\right)U. \tag{2}
\]
All coefficients of \(U\) here are nonnegative. Cauchy–Schwarz also gives
\[
 T(S,S)+M(A,B)\ge ab+L(B)+ U+\frac{(ab)^2}{ab+2U}.\tag{3}
\]
Indeed the sizes of the \(V\) classes have sum \(ab\) and sum of squares at most \(ab+2U\).

### Consequences for a hypothetical failure

The desired bound for convex \(S\) would follow from \(T(S,S)\ge\binom n2\), since the maximum is an integer. Thus an actual counterexample contains an inclusion-minimal subset failing that average bound. Redefine \(S\) to be this subset and write \(\delta=\binom n2-T(S,S)\ge1\). Subsets remain in strictly convex position, but we do not assume that this minimal subset also fails the maximum bound.

For **every** partition as above, \(U\ge\binom a2\). Formula (2) implies the simultaneous restrictions
\[
 M(A,B)\ge\delta+L(B)+
 \left\lceil\frac{2rab-a(a-1)}{r(r+1)}-\binom b2\right\rceil
 \qquad(r=1,2,\ldots). \tag{4}
\]
In particular an equal partition has at least \(\delta+n/2\) mixed classes, even ignoring \(L(B)\). For imbalanced partitions one can take \(r=\lfloor(n-1)/b\rfloor\). The smooth bound
\[
 M(A,B)\ge \delta+L(B)+\frac b2+
      \frac{b^2(a-b+1)}{2(n-1)} \tag{5}
\]
follows directly from (3). The function \(u+(ab)^2/(ab+2u)\) is increasing on \(u\ge\binom a2\), since \(n\ge3\) and \(n-1\ge\sqrt2 b\). Substitution yields (5). Any fixed proportion \(0<b/n<1/2\) bounded away from both endpoints therefore forces quadratically many mixed classes.

In particular, join two targets whenever they are equidistant from some pin of \(S\). This graph must be connected. A partition into components would have \(M=0\). In the original polygon, before taking a minimal subset, a stronger simple test is available. If all target components have sizes at most \(n/2\), then (1) summed over their sizes \(z_i\) gives
\[
 T(S,S)\ge n^2-\sum_i z_i^2\ge n^2/2.
\]
This test alone does not address a single large component.

## 2. An arithmetic class with the stronger average bound

Suppose every subset of at least two points admits a nontrivial partition with \(M=0\) for its own pins. Then
\[
 T(S,S)\ge n^2/2\qquad(n\ge2).\tag{6}
\]
For \(n=2\) this is equality. At a larger size take such a partition. Then \(a\ge2\), and induction on \(A\) gives \(U\ge a^2/2\). By (3) and monotonicity the lower bound on \(T(S,S)\) is at least
\[
 ab+a^2/2+\frac{ab^2}{a+b}\ge n^2/2.
\]
This is the induction of Wu and Peng, restated to isolate the input required from arithmetic.

Here is one way to obtain the partitions. A discrete valuation \(v\) below is additive, takes values in \(\mathbb Z\cup\{\infty\}\) with \(v(0)=\infty\), and has \(e=v(2)>0\). The residue field has characteristic two. Consider a real field \(K\) with such a valuation, a positive \(d\in K\), and a coordinate description of the points using \(x,y\in K\) in which squared distances, up to a common scale, are
\[
 Q(\Delta x,\Delta y)=(\Delta x)^2+d(\Delta y)^2.
\]
Suppose some \(\alpha\in K\) satisfies
\[
 r=v(\alpha^2+d)\ \text{odd},\qquad r<2v(2\alpha).\tag{7}
\]
The case \(\alpha=0\) is allowed. Then (6) holds for every finite set of these points with no three collinear.

To prove this, set \(u=x-\alpha y\), so \(Q=u^2+2\alpha uy+(\alpha^2+d)y^2\). For every nonzero difference vector,
\[
 v(Q)=\min(2v(u),\, r+2v(y)).
\]
The two finite values have opposite parity and the middle term has valuation greater than their mean. Zero coordinates obey the same formula by direct inspection.

On any finite subset choose the minimum of the valuations of its nonzero squared distances. One of the two displayed terms gives that minimum, with the choice the same for all minimisers by parity. Let \(f\) be the associated linear coordinate, \(u\) or \(y\), and \(h=\min_{i\ne j}v(f_i-f_j)\). Translate \(f\) by its value at one point and divide by a fixed difference \(\lambda\) with \(v(\lambda)=h\). The residues \(z_i\) of these normalised coordinates are defined and take at least two values. Divide all squared distances by \(\lambda^2\) or \((\alpha^2+d)\lambda^2\) respectively. Their residues are exactly
\[
 (z_i-z_j)^2.
\]
The other pure term and mixed term vanish in the residue field, including on nonminimising edges. Therefore a tie at any pin between targets \(i,j\) forces \(z_i=z_j\), by injectivity of squaring in characteristic two. Any one nonempty residue class and its nonempty complement give a partition with \(M=0\). This works afresh in every subset. No approximation of the real vertices has been made.

### Examples and intrinsic version

* For ordinary coordinates \(d=1\), any \(v\) with \(v(2)\) odd works by taking \(\alpha=1\). In particular this proves the stronger bound over **every real number field of odd degree**, including configurations made so by a Euclidean similarity. Indeed \(2\mathcal O_K=\prod\mathfrak p_i^{e_i}\), and \(\sum e_i f_i=[K:\mathbb Q]\) by taking ideal norms, with \(f_i\) the residue degrees. Some \(e_i\) is odd, so use \(v_{\mathfrak p_i}\). The same proof works whenever at least one such prime has odd ramification index.
* For an intrinsic test take two vertices as \((0,0),(1,0)\) by a similarity, and let \(K\) be generated by the resulting squared distances \(D_{ij}\). For each vertex \(x_i=(1+D_{0i}-D_{1i})/2\) belongs to \(K\). Choose a third vertex of nonzero height \(h\). Then \(d=h^2\in K\), and all heights are \(K\)-multiples of \(h\) since the pairwise products of heights lie in \(K\) by the polarisation identity. In these coordinates condition (7) uses only \(K\) and \(d\). For instance \(v(d)\) odd suffices by \(\alpha=0\).
* When all normalised squared distances are rational, write \(d=2^k u\) with \(u\) a 2-adic unit in \(\mathbb Q\). The test applies if \(k\) is odd, or if \(k\) is even and \(u\equiv1\bmod4\) by taking \(\alpha=2^{k/2}\). Rational squared lengths alone do not force (6). An equilateral triangle has \(d=3/4\) in this model and its three pins see just three distances in total.

## 3. Scope

These are exact finite restrictions. The dyadic argument need not work for even ramification. For example a regular odd polygon has a connected target graph, with an apex for every pair. An unrestricted counterexample cannot be approximated away by a rational perturbation. Under perturbation, equalities can break and the distinct counts can increase. The estimates do not rule out a connected, highly mixed target graph with the arithmetic exceptions above.
