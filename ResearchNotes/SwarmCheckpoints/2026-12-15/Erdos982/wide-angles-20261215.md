# Short bases at farthest pins

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private geometric note, 15 December 2026, for [Erdős 982](https://www.erdosproblems.com/982). This is a local necessary condition at every order. It does not exclude arbitrary small angles.

## 1. One-sided ties

Let \(P\) be in strictly convex position, \(O\in K=\operatorname{conv}P\), and \(p,x,y\) distinct vertices with \(|px|=|py|=r\). Suppose \(O\ne p,x,y\). Suppose the two rays \(px,py\) lie on the same closed side of the line \(pO\) and, in that half-plane, make angles \(t,t+b\) with \(pO\) respectively, where \(0\le t<t+b<\pi\). If \(|Oy|\le|Op|=R\), then
\[
                       2t+3b<\pi,\qquad xy<r.                    \tag{1}
\]

Indeed \(r\le2R\cos(t+b)\) implies \(t+b<\pi/2\). The vertex \(x\) cannot be in the triangle \(pOy\), since it is extreme and distinct from all three. Intersect \(Oy\) with the ray to \(x\), or take the determinant on the line \(Oy\), to get
\[
                r\sin b>R(\sin(t+b)-\sin t).
\]
For \(t=0\) this says \(r>R\), as \(x\ne O\). Combining with the upper bound gives
\[
                         \sin(t+2b)>\sin(t+b).
\]
Taking the difference of sines yields (1), including \(xy=2r\sin(b/2)<r\).

In particular for an arbitrary interior \(O\), every **wide** tie, meaning \(b\ge\pi/3\), wholly on one side demands an outer target \(y\) strictly farther from \(O\) than the pin is. At any tie the outer target is also farther from \(O\) than the inner target, by subtracting the two squared distances and comparing the cosines. Here outer and inner refer to angular deviation from the ray \(pO\).

There is also a version for non-strict order reversals. Keep the angular data, suppose \(a=|px|\le c=|py|\), and still require \(|Oy|\le R\). The same reasoning gives
\[
 \frac ca < \frac{c\sin b+R\sin t}{R\sin(t+b)}
       \le\frac{\sin(t+2b)}{\sin(t+b)}
       =2\cos b-\frac{\sin t}{\sin(t+b)} .
\]
Thus \(2t+3b<\pi\) as before and \(xy<a\) by the cosine law.

## 2. Multiple triples and ranks

In a fixed positive distance class at \(p\), order the rays in their open sector of width less than \(\pi\). Call an internal member wide when its angular separations from the immediately preceding and following members are both at least \(\pi/3\). A class with such a member has a triple of consecutive rays with these two gaps. Two wide members in the same class would require at least three gaps of that size, which is impossible. Write \(L_p^{\rm wide}\) for the number of these members at the pin.

For any \(O\in K\setminus P\), the direction \(pO\) is in the sector of the polygon at \(p\). Of three successive rays at least two are in one of the closed half-sectors separated by this direction. If both gaps are wide, one such pair is wide. The outer member of that pair is strictly farther than \(p\) from \(O\) by §1. It belongs to this class only. Consequently
\[
           L_p^{\rm wide}\ \le\ \#\{y\in P:|Oy|>|Op|\}
                         \qquad(O\in K\setminus P).               \tag{2}
\]
For a vertex viewpoint \(O\ne p\), at most one of these classes can contain \(O\), and the same inequality holds with 1 added on the right. This exception matters for an equilateral triangle when \(O\) is the inner ray target. No assumption is needed when counting a wide pair on a side that avoids the vertex \(O\).

Let \(L_p=\sum_C (|C|-2)_+\) and \(s_p\) be the number of singleton classes, summing over all positive-distance classes at \(p\). Let \(g_p\) count consecutive gaps smaller than \(\pi/3\) in those classes. Every nonwide internal member is incident to such a gap and each gap is incident to at most two internal members, so
\[
        n-1-2D_p=L_p-s_p\le L_p^{\rm wide}+2g_p-s_p .
\]
At any pin farthest from a nonvertex point of \(K\), \(L_p^{\rm wide}=0\). In a failure, such a pin must have \(2g_p\ge1+(n\bmod2)+s_p\). In particular it must see an isosceles triangle with base strictly shorter than the two equal legs. This applies to each contact of a minimum enclosing circle, since its centre is in the convex hull and cannot be a vertex. It also follows by choosing any interior point and a farthest vertex. Thus the half bound holds if all equal-leg triangles at even one such farthest pin have apex angle at least \(60\) degrees.

A related geometric constraint at an arbitrary point of \(K\setminus P\) is as follows. In each class order the rays on either side of \(pO\) from least to greatest angular deviation. On a given side, if the last target is no farther from \(O\) than \(p\) is, all these rays lie in an interval of width strictly less than \((\pi-2t)/3\), with \(t\) the first ray's deviation, whenever at least two rays are present. Apply §1 to the first and last.

## 3. Scope

There is no bound here showing that the short gaps required by (2) cannot occur together. In particular the hypotheses on a farthest pin do not follow from the conjectural failure alone. The inequalities make no use of a regularity hypothesis, the rational case or any finite search.
