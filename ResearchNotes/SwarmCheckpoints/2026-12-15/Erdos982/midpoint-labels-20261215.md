# Midpoint labels and a stronger arithmetic reduction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This finite argument extends the separated-label method of [Wu and Peng](https://hexagonmath.org/pdf/2612.00264v1) and partitions-20261215.md. It gives a sufficient condition and a restriction on possible counterexamples to [Erdős 982](https://www.erdosproblems.com/982). It does not assert the existence of the required labels on all polygons.

## 1. An ordered-label theorem

Let \(S\) be a finite set of \(n\ge2\) plane points, no three collinear. For \(X,Y\subseteq S\) write \(T(X,Y)\) for the sum over \(p\in X\) of the number of different positive distances from \(p\) to \(Y\). Write \(I(X,Y)\) for the total number of unordered pairs in \(Y\setminus\{p\}\) tied at those pins. Say a real labelling \(\ell:S\to\mathbb R\) is admissible if
\[
 |p-x|=|p-y|\quad\Longrightarrow\quad
 \ell(x)=\ell(y)\quad\text{or}\quad
 \ell(x)+\ell(y)=2\ell(p). \tag{1}
\]

**Theorem.** If each subset \(S'\subseteq S\) of size at least two has a nonconstant admissible labelling for its own points and pins, then
\[
 T(S,S)\ \ge\ n^2/2.
\]
In fact only a recursive chain of subsets is needed. For any nonconstant admissible labelling, either the conclusion holds or a single label class \(A\) has \(a=|A|>n/2\) and \(T(A,A)<a^2/2\).

**Elementary counts.** A pair of targets has at most two witnessing pins, since they lie on its perpendicular bisector. Each class of \(k\) targets loses \(k-1\le\binom k2\) distinct distances against the unmerged count. Thus
\[
 T(S,Y)\ge |Y|(n-|Y|). \tag{2}
\]
For \(A\sqcup B=S\), \(a=|A|\ge b=|B|\), \(U=T(A,A)\), we have
\[
 I(B,A)\le a(a-1)-I(A,A)\le U.
\]
The class sizes from \(B\) to \(A\) have sum \(ab\) and sum of squares at most \(ab+2U\). If \(U\ge a^2/2\), Cauchy–Schwarz gives
\[
 T(S,A)\ge U+\frac{(ab)^2}{ab+2U}
             \ge a^2/2+\frac{ab^2}{a+b}. \tag{3}
\]
The second inequality uses monotonicity in \(U\) on the stated range, since \(ab+2U\ge a(a+b)\ge2ab\). Also \(\binom k2\ge2k-3\) for integers \(k\ge1\), so
\[
 T(S,A)\ge U+\frac{2ab-U}{3}
       \ge a^2/3+2ab/3. \tag{4}
\]

**Counting mergers at a median.** Order the nonempty label classes on the line. In each pin's distance list, a class can meet at most two labels, and if there are two they are strictly on opposite sides of the pin label, by (1). Choose a weighted median label, of class \(A\) and size \(a\), with the left and right masses \(l,r\le n/2\). Reverse the order so \(l\ge r\). Put \(b=l+r\), and write \(b_i\) for the sizes of the individual nonmedian classes.

A merger means one distance class using two labels. At the median pins there are at most \(ar\) mergers. At pins strictly to the left count the targets even farther left, and use the reflected argument to the right. All nonmedian pins together have at most
\[
 K=\tfrac12\big(l^2+r^2-\sum_i b_i^2\big) \tag{5}
\]
mergers. Therefore
\[
 \begin{split}
 T(S,S)&\ge T(S,A)+bn-\sum b_i^2-K-ar\\
       &= T(S,A)+bn-l^2-r^2+K-ar. \tag{6}
 \end{split}
\]
When \(a\le n/2\), substituting (2) gives the desired result directly. Indeed
\[
 n^2/2-a^2-l^2-r^2-ar
 =a(n-2a)/2+(l-r)(n/2-l)\ \ge0.
\]

**The large median class.** Suppose \(a>b>0\) and \(T(A,A)\ge a^2/2\). Write \(z=a/b>1,\ x=r/b\in[0,1/2]\). From (3) and (4) we have
\[
 T(S,A)\ge a^2/2+b^2(1/2+f),\quad
 f=
 \begin{cases}
 (z-1)(3-z)/6,&1<z\le2,\\
 (z-1)/(2(z+1)),&z\ge2 .
 \end{cases} \tag{7}
\]

Let \(M_A\) count mergers involving label \(A\). Assume for contradiction \(T(S,S)<n^2/2\). Separating just \(A,B\) and using \(T(S,B)\ge ab\) gives \(M_A>b^2 f\). Also \(M_A\le K\). There is a second useful upper bound. Translate the median label to 0. At a pin of nonzero label \(c\), a merger using 0 must use a target of label \(2c\). Thus
\[
 M_A\le\sum_{c\ne0} b_c b_{2c}\le (l^2+r^2)/4. \tag{8}
\]
Use zero weights for missing labels. On either side of 0 the graph of links \(c,2c\) is a disjoint union of paths. Bipartition the paths. The sum of products on the links is at most the product of the two total part weights and therefore at most one quarter of the squared total.

Combining (6) and (7) with \(K\ge M_A>b^2 f\) gives the necessary conditions
\[
 2f+2x(1-x)-zx<0,\qquad f<((1-x)^2+x^2)/4. \tag{9}
\]
Put \(y=1/2-x\). The first left hand side is
\[
 2f-(z-1)/2+zy-2y^2\ \ge\
 2f-(z-1)/2+(z-1)y,
\]
and the second condition gives \(y^2>2f-1/4\).

* For \(1<z\le3/2\), \(2f\ge(z-1)/2\), already impossible.
* For \(3/2<z\le2\) the first condition would need \(y<(z-3/2)/3\). Yet
\[
 y^2>(z-3/2)(5/2-z)/3\ge(z-3/2)^2/9 .
\]
* For \(z\ge2\) it would need \(y<(z-1)/(2(z+1))\). But
\[
 y^2>(3z-5)/(4(z+1))\ge (z-1)^2/(4(z+1)^2)
\]
by \(z^2\ge3\).

This proves the recursive assertion. Induct on \(n\), starting with \(n=2\), to prove the theorem. \(\square\)

## 2. A rank test for lifting labels

Suppose each tie admits one of the linear equations in (1) over a field of characteristic 0 or prime \(p\). Choose a satisfied equation for each tie. This is an integer matrix with row sums zero and rows of the forms
\[
 e_x-e_y\qquad\text{or}\qquad e_x+e_y-2e_p .
\]
If the labelling is nonconstant then the rank in the given field is at most \(n-2\). In characteristic 0 the same is true over \(\mathbb Q\), giving a nonconstant real labelling without any field embedding into \(\mathbb R\).

Every square minor of size \(k\) has absolute value at most \(2^k\). Expand the second kind of row as \((e_x-e_p)+(e_y-e_p)\) and use multilinearity. Each resulting determinant is 0 or \(\pm1\), by expanding along a row with at most one surviving nonzero entry, or using the constant null vector if no such row exists. Thus the same rank conclusion holds if \(p>2^{n-1}\). More economically, if there are \(s\) distinct labels, collapse equal labels before making the matrix. It suffices to have \(p>2^{s-1}\).

The same proof works for a nonconstant solution in \(\mathbb Z/p^k\) whose coordinates include a unit difference, if \(p^k>2^{n-1}\). After subtracting one coordinate, deleting its column and applying the adjugate to any full minor, its determinant must annihilate a unit. Thus that determinant vanishes modulo \(p^k\) and hence over the integers. This last observation requires exact linear equations in the ring. A product vanishing in a nonfield need not have either factor zero.

In particular any inclusion-minimal failure of \(T\ge n^2/2\) of size \(n\) has rational rank \(n-1\) for **every** choice of one of those two rows per tie. Here a singleton is not counted as a failure. This is a finite necessary test, with exponentially many row choices in a naive implementation.

## 3. Arithmetic corollaries

Normalize the coordinates as in partitions-20261215.md so that squared distances up to one common positive scale are
\[
 (x_i-x_j)^2+d(y_i-y_j)^2,\qquad x_i,y_i,d\in K,\quad d>0.
\]
Assume \(K\) has a discrete valuation \(v\) with \(v(d)\) odd. In any subset, the minimum valuation over the squared distances comes from one fixed pure term, since the valuations of the two terms have opposite parity. Translate the corresponding coordinate by its value at a selected point and divide it by a difference of least valuation in this coordinate. This gives integral coordinates with nonconstant residues. Dividing all squared distances by the square of that normalizing difference, with an additional factor \(d\) for the second coordinate, gives residues \((u_i-u_j)^2\). At any tied pin this implies (1) in the residue field.

Consequently \(T(S,S)\ge n^2/2\) in each of these cases.

* The residue field has characteristic 0.
* The residue field has prime characteristic \(p>2^{n-1}\). The same prime works in all subsets, so the lifting criterion applies at every step.
* The residue characteristic is two. Then all ties have equal target labels already, since squaring is injective. One may assign distinct real numbers to the distinct residues. See partitions-20261215.md for the more general dyadic norm criterion.

These tests apply to intrinsic squared distances. Normalize two points to \((0,0),(1,0)\). If \(K\) is the field of the normalized squared distances, all first coordinates lie in \(K\) by subtraction of the two squared-distance equations. Choose a third point of height \(H\ne0\). Then \(d=H^2\in K\) and every height divided by \(H\) lies in \(K\) by polarization. For rational normalized squared distances, the existence of a prime exceeding \(2^{n-1}\) with odd exponent in \(H^2\) is therefore sufficient. If one changes the reference triangle the square class is unchanged, since oriented areas are all rational multiples of its oriented area in this description and squared distances used for rescaling are in \(K\).

### A uniform geometric application over function fields

Consider any set in strict convex position given by
\[
  (x_i(t),\sqrt{d(t)}\,y_i(t)),\qquad x_i,y_i,d\in F(t),
\]
where \(F\subset\mathbb R\) is a field, \(t\in\mathbb R\) is transcendental over \(F\) and \(d(t)>0\). If \(d\) is not a constant times a square in \(F(t)\), some irreducible factor in the rational function has odd multiplicity. Its valuation has residue characteristic 0. Thus the stronger sum bound holds for this entire class. This is an exact algebraic specialization argument and makes no approximation of a polygon with ties.

## Scope

The midpoint condition can fail. For example an equilateral triangle has no nonconstant admissible real labelling, since a point of greatest label would have to be the midpoint of two distinct lower labels or the labels would quickly all coincide. More explicitly if the three labels are distinct, the greatest is not the mean of the other two. If just two labels agree, the pin of a repeated label violates (1) on the other two targets. Its sum \(3\) is below \(9/2\), although it satisfies the Erdős floor bound. The small odd residue case in general and the passage to unrestricted real coordinates remain open here.
