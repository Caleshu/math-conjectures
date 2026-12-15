# A rational-angle theorem and a rank restriction on every violating row

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This is a finite result with an exact arithmetic verification script. It concerns the convex problem [Erdős 982](https://www.erdosproblems.com/982). It needs independent mathematical review. This theorem uses an angular hypothesis and does not cover arbitrary convex configurations.

Angles throughout this note are measured in units of \(\pi\).

## 1. Statement

Let \(P\) be the vertices of a strictly convex plane \(n\)-gon, \(D(p)\) the number of its distinct positive distances from \(p\), and \(T=\sum_p D(p)\).

**Theorem.** Suppose \(D(p)<(n-1)/2\) at one vertex \(p\), and there is a full distance class \(C\) of at least three other vertices at \(p\) such that every triangle \(p,x,q\), \(x\in C,\ q\in P\setminus\{p,x\}\), has rational angles. Then \(T\ge\binom n2\).

In particular if every two chord directions of \(P\) differ by a rational multiple of \(\pi\), then \(T\ge\binom n2\), so some vertex sees \(\lfloor n/2\rfloor\) distinct distances or more. Indeed either all pins see at least \((n-1)/2\), or the deficient pin has some class of size at least three and we can apply the theorem.

Here is an implication that uses only the proposed equality pattern. Give each unordered chord a variable \(h_{xy}=h_{yx}\) and form the real homogeneous system
\[
  2h_{xy}=h_{px}+h_{py}\qquad(|p-x|=|p-y|,\ x\ne y).             \tag{1}
\]
For every \(p,C\) as above in a configuration violating the sum bound, some solution of (1) must be **nonconstant** on the chords having an endpoint in \(\{p\}\cup C\). Indeed the actual unoriented line angles \(\phi_{xy}\) satisfy (1) modulo one. This follows by reflecting the two pin rays across the perpendicular bisector. Choosing lifts, the actual vector therefore satisfies a system with the same integer matrix and integer right side. Every linear difference of entries forced to vanish in the homogeneous system is rational on the actual vector, by solving over the rationals. Constancy on all the indicated chords would imply the rational-angle hypothesis. In particular the rank of (1) must be at most \(\binom n2-2\) in any counterexample to Erdős 982. The stronger local restriction applies there to **every** pin and every class of size at least three.

## 2. Angles at one pin and one pivot

Translate and rescale so \(p=0\) and \(C\) is on the unit circle. All rays to other vertices at \(p\) are in an open sector of width less than 1 in our units, in their boundary order. Write \(k=|C|,\ s=n-1-k\). Call \(q\in P\setminus(\{p\}\cup C)\) a pivot and \(r=|q|\ne1\) its radius.

A configuration consisting of a centre and \(n-1\) points on its circle already satisfies the sum bound. At each circle point the distances to the other circle points have multiplicity at most two. At both angular end points of the open semicircle occupied by the circle points these distances are all distinct by strict monotonicity of chord length. Hence
\[
 T\ge 1+(n-1)(n-2)/2+(n-2)=\binom n2.
\]
We may suppose \(s\ge1\).

For each \(x\in C\), in the triangle \(p,x,q\) take the angles at \(x,q\) and replace any obtuse one by its supplement. Write \(a,b\in\mathbb Q\cap(0,1/2]\) for the results. The sine rule gives
\[
 r=\sin(\pi a)/\sin(\pi b),\qquad a\ne b.                     \tag{2}
\]
Call \((a,b)\) a representation. Its possibilities for the signed offset \(z\) of the ray \(px\) from \(pq\), with the actual angle \(\beta\) at \(q\), are
\[
 (\pm(1-a-b),\, b), \qquad
 (\pm|a-b|,\, b\ \text{if }a>b,\ 1-b\ \text{if }b>a).         \tag{3}
\]
The reason is that only the larger of the two sines can come from an obtuse angle. At a fixed pivot one representation permits at most two unit targets. The four possible rays from \(q\) form two unoriented lines through \(q\) making acute angle \(b\) with \(qp\), and no third vertex can lie on either line. Since \(k\ge3\), every pivot radius has at least two representations.

We will frequently use a necessary angular test for two options \((z,\beta),(z',\beta')\). If \(zz'<0\), then \(\beta+\beta'<1\) and \(|z-z'|<1\). If \(zz'>0\), then
\[
  (|z|-|z'|)(\beta-\beta')<0.                                  \tag{4}
\]
For the opposite sides use the sector at \(q\) and the sector at \(p\). For the same side, order the rays relative to \(pq\) at \(p\). The targets farther in this order are strictly closer in angle to \(qp\) at \(q\), by the common boundary order seen from every vertex of a strictly convex polygon. Equivalently the two triangles on the same side of \(pq\) have opposite orders of their base angles at the two endpoints. These tests also apply upon interchanging the pivot and the unit target. In that use the data are \((-z,\,1-|z|-\beta)\). They compare different pivots at any fixed unit target.

## 3. Which radii can have multiple representations?

The underlying classification is related to [Myerson, 1993](https://doi.org/10.1007/BF01844426), with a corrected table reproduced in [Theorem 3.3 of this paper](https://arxiv.org/pdf/2610.22970). To avoid depending on a transcribed table we give the necessary reduction and regenerate its finite part.

Write \(S(a)=\sin(\pi a)\). A nontrivial identity
\[
 S(x)S(y)=S(z)S(w),\qquad x,y,z,w\in\mathbb Q\cap(0,1/2]         \tag{5}
\]
means that the two unordered pairs differ. We claim that either all four entries are multiples of \(1/420\), or up to the product-preserving interchanges the two pairs are
\[
 (1/6,\sigma),\qquad (\sigma/2,(1-\sigma)/2),\quad 0<\sigma\le1/2 .
\]

For the proof use the following elementary short-relation fact. In a minimal vanishing sum of at most eight roots of unity, the quotients of all terms have orders dividing 210. Rotate one term to 1 and take the least common order \(M\). For a prime \(l\mid M\), if \(l^2\mid M\), the degree of \(\mathbb Q(\zeta_M)\) over \(\mathbb Q(\zeta_{M/l})\) is \(l\). Grouping terms by the exponents modulo \(l\), the powers \(1,\zeta_M,\ldots,\zeta_M^{l-1}\) are independent over the smaller field. Every group must vanish separately, contradicting minimality or the least order. If \(l\) divides \(M\) just once, write the roots as powers of \(\zeta_l\) times roots of order dividing \(M/l\). The same extension has degree \(l-1\) and the polynomial \(1+X+\cdots+X^{l-1}\) is the minimal polynomial of \(\zeta_l\). Thus all coefficient groups are equal, and nonzero by minimality and least order. There must be at least \(l\) terms. This proves the fact using only the cyclotomic degree formula.

Expand (5) as the vanishing sum of the eight roots \(\exp(\pm\pi\mathrm i A)\) for
\[
 A=|x-y|,\quad 1-x-y,\quad 1-|z-w|,\quad z+w.
\]
The terms in each coset of the group of 210th roots sum to zero, by decomposing into minimal relations. If every occupied coset is its own inverse, each \(A\) is a multiple of \(1/210\), giving the stated grid.

Otherwise a coset different from its inverse contains between two and four terms, one per corresponding cosine, counted with multiplicity. For two terms they are opposite and the two associated cosines cancel. For four, four unit vectors summing to zero separate into two opposite pairs, as a nonzero sum of two unit vectors determines the unordered pair. Either case forces pairwise cancellation of the four cosines. This is trivial in (5). Indeed the two cosines from either side cannot cancel one another because its sine product is positive. Cross cancellation either gives the same sum and absolute difference of the entries, or, ordering \(x\ge y,z\ge w\), gives \(x-y+z+w=x+y+z-w=1\). Then \(x=z=1/2,\ y=w\).

For three terms the unit vectors form an equilateral triangle and the fourth cosine is zero. Up to interchanging sides we have \(x+y=1/2\), since a strict difference of positive angles at most \(1/2\) cannot be \(1/2\). The two terms belonging to \(1-|z-w|\) and \(z+w\) differ in arguments by \(\pm2/3\) modulo 2. Consequently one of \(z+w\pm |z-w|\) is \(1/3\), as these numbers belong to \((0,1]\). So one of \(z,w\) is \(1/6\). The double-angle formula now gives the displayed family.

Applying (5) to equal ratios in (2), the non-grid alternative is therefore the pair of representations
\[
 F_1(t)=(\min(2t,1-2t),t),\qquad
 F_2(t)=(1/2-t,1/6),\qquad 0<t<1/2,                           \tag{6}
\]
or both pairs reversed. In the displayed order the radius is \(2\cos(\pi t)\), and in the reversed order its reciprocal. Exclude \(t=1/3\) since \(r=1\). If one representation of a given radius is on the \(1/420\)-grid then all are, since either member of (6) on that grid forces \(t\) onto it. Off that grid there can be only two representations. Indeed each pair of representations needs one member having an entry \(1/6\), by (6). Among three there would have to be two such members. For a fixed ratio other than one these have to be \((1/6,a),(b,1/6)\), giving \(S(a)S(b)=S(1/6)^2\). The family or grid dichotomy for (5) puts them on the grid, a contradiction.

The accompanying script checks the grid of \(210\cdot209\) ordered pairs with distinct entries, by the exact methods of §6. There are 436 classes of two and ten of three, with no larger multiple representations. Of these, 36 classes of two and all ten classes of three are outside the two-member family (6). In particular every actual class of unit targets has \(k\le6\) as soon as a pivot is present.

## 4. The one-parameter checks

For a radius whose full representation set consists just of (6), either orientation, all the possible offsets (3) lie in
\[
 \{\ \pm t,\ \pm(1-3t),\ \pm(1/3+t),\ \pm(1/3-t)\ \}.           \tag{7}
\]
For three unit targets in angular order call the ordered pair of their angular differences from the first their shape \((A,B)\), so \(0<A<B<1\). Put \(E=(1/3,2/3)\).

We use an exact one-dimensional sign check. Split the parameter interval at
\[
 0,\ 1/18,\ 1/12,\ 1/9,\ 1/6,\ 5/24,\ 2/9,\ 1/4,\ 4/15,\
 5/18,\ 7/24,\ 3/10,\ 1/3,\ 3/8,\ 7/18,\ 5/12,\ 4/9,\ 1/2 .
\]
On the open intervals the check proves the following.

1. Any four compatible unit targets at a pivot have four distinct absolute offsets, so that pivot sees four distinct distances to them.
2. For a fixed shape other than \(E\), two different pivots of that same radius cannot both occur. Indeed the two triples of offsets would have to be translates. For corresponding positions of those triples apply (4) and the opposite-side test to the pivots as seen from each unit target, using the interchanged data of §2. At least one test fails.
3. For shape \(E\), a pivot has radius \(2\cos(\pi t)\) and separation \(t\) from the middle unit target. Thus it belongs to the unit circle centred at that middle target.

For completeness, the script generates the cuts without rounded trigonometric calculations. Begin with \(0,1/6,1/4,1/3,1/2\). The signed offsets, the actual angles in both roles and the absolute offsets are affine between these breaks, using (3) and (6). Add the roots of every nonconstant affine comparison of offsets for sign, order and width, all angle sums against 1 and differences against zero, and all comparisons of absolute offsets. Add all equalities of two directed offset gaps, and comparisons of gaps against \(1/3,2/3\) and offsets against \(\pm t\). These are exactly the types of tests used in the three checks. Each affine function is recovered from two exact interior rational values. After the cut all tests have constant truth values on the open interval, including identically zero comparisons. One midpoint per interval and orientation therefore checks the entire open case. This is an exhaustive sign decomposition.

Call the 46 exceptional grid classes in §3 and all multiple-representation classes at any of the listed cut parameters *special*. There are 72 different special radii. The third assertion above for shape \(E\) extends to these also, in the form that every pivot lies on the unit circle centred at the middle target. At each special compatible triple the script checks directly that the absolute middle offset \(\delta\) lies in \((0,1/2)\) and \((1/2-\delta,1/6)\) belongs to the representation set, giving \(r=2\cos(\pi\delta)\).

## 5. Reduction to a finite list

When \(k=3\) and the triple has shape \(E\), all pivots and the two outer targets lie on the unit circle centred at the middle target. The original pin does too. Hence the centre-and-circle argument in §2 applies. Otherwise choose a triple of unit targets of shape different from \(E\), possible whenever \(k>3\) by taking the first two with two different choices for the third.

If no pivot has special radius, then \(k\le4\) and all \(s\) pivot radii are different, by §4. Consequently
\[
 1+s=D(p)<(n-1)/2=(k+s)/2 .
\]
As \(s\ge1,\ k\le4\) we have \(k=4,\ s=1\). The pivot sees four distinct distances by §4. Each angular end of the four unit targets sees three distinct distances to the other three, and each interior unit target sees at least two. Thus \(T\ge 2+4+6+4=16>\binom62\).

It remains to handle a special pivot. Its possible compatible signed triples give 258 distinct shapes other than \(E\). Rotate so the three unit targets are at angular coordinates \(0,A,B\). For fixed shape all special pivots are obtained by taking the negative of the first signed offset for the pivot angle and using the corresponding radius. All other possible pivots can be found by assigning three different expressions in (7) to the signed offsets. Solve for \(t\) from the two differences \(A,B\). If both slope differences vanish then the three expressions have the same slope, which for an increasing triple of distinct expressions only gives shape \(E\). Otherwise there is at most one solution, and we test it in both orientations of (6) using (3) and §2. This enumerates a finite superset of all possible pivots.

Place an edge between two such pivots if they pass the necessary tests of §2 at all three fixed targets. Enumerate all nonempty cliques. For each clique, any additional unit target must be among the options (3) compatible with all three anchors at every selected pivot. Take the intersection of these option sets. Enumerate all subsets of size at most three whose angular width is less than 1. These are enough by \(k\le6\). Unnecessary candidates do no harm. The exact check in §6 verifies \(T\ge\binom n2\) on every resulting list, proving the theorem.

## 6. Verification details

Run from this directory with ordinary Python 3.10 or later, assertions enabled.

```
python3 -B check_rational_directions.py
```

The script uses only the standard library. Its two modular checks have different purposes.

* To group ratios on the grid of §3, reduce the primitive 840th root \(\xi\) by sending it to a primitive root in each of four prime fields. The ratio for entries \(i,j\) is \((\xi^i-\xi^{-i})/(\xi^j-\xi^{-j})\), with nonzero denominator in each reduction. True equalities survive. Every collision is then verified over characteristic zero. For the eight signed terms of the cross-multiplied difference write \(\sum c_j\xi^{n_j}\). The integer
\[
 \sum_{i,j}c_i c_j\sum_{d\mid\gcd(840,n_i-n_j)}d\,\mu(840/d)
\]
is the sum of squared absolute values over all Galois conjugates, by expanding and using inclusion-exclusion for primitive powers of \(\xi\). It vanishes exactly for a true equality. This verifies the partition including every multiple representation.
* To check a candidate list, take the least common denominator \(L\) of all angle coordinates and representation entries used in that case. Reduce \(\exp(\pi\mathrm i/L)\) to an element of order \(2L\) in a prime field of cardinality 1 modulo \(2L\). The program checks primality by trial division and the order by all proper divisors. For the vertex \(r e^{\pi\mathrm i v}\) use the two images of \(r e^{\pm\pi\mathrm i v}\), computing \(r\) by (2). All sine denominators stay nonzero because their angles are positive and at most \(1/2\). Subtract the two coordinates of each pair of vertices and take the product to get the reduced squared distance. A distinctness count in the reduced field is a **lower** bound on the real count, since a genuine equality survives the homomorphism. Only distances to other indices are counted. Thus any loss of distinctions in reduction is conservative for this purpose.

In the run of 15 December 2026, the candidate counts for orders \(5,6,7,8,9,10,11\) were \(1208,3692,4014,2344,704,122,10\) respectively, for 12,094 lists. No candidate failed the average bound in the verified reductions. The proof does not rely on a previously claimed solution for small orders.

## Limit

The direction system (1) is only a necessary linear condition on an actual polygon. When it has further null directions, rationally perturbing the line angles might destroy concurrency at the vertices. Nor does perturbing the vertices preserve the required distance equalities. No inference from the theorem to all real configurations by approximation is intended.
