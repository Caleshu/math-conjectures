# The two largest distances at each pin

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working note, 15 December 2026, for [Erdős #982](https://www.erdosproblems.com/982). This concerns the two largest **local** levels, which are allowed to be different at every vertex. For the two largest global levels see top-two-20261215.md. This is a partial result with all orders allowed.

## 1. Definitions and result

In a strictly convex plane polygon of order \(n\ge3\), write \(F_i\) for the farthest class at vertex \(i\) and \(G_i\) for its second-farthest class, possibly empty. Let \(D_i\) count distinct positive distances there, and set
\[
 C_j=\sum_i\#\{x\ne i:|ix|\text{ is among the }j\text{ largest distinct positive distances at }i\}.
\]
A bound \(C_j<(2j+1)n\) for all polygons of order \(n=2j+2\) would settle the question, since if every \(D_i\le j\), then \(C_j=n(n-1)\). The odd case follows by deleting a vertex. This observation does not establish that bound at higher levels.

Call a vertex active if it appears in at least one \(F_i\), including ties. Write \(a,b=n-a\) for the active and inactive counts respectively. For active \(L\), let \(u_L\) count pins with \(F_i=\{L\}\). Each gap is the open arc between consecutive active vertices, with no other active target inside it. A gap is bridged if a single pin has both its endpoints as farthest targets on the arc avoiding the pin.

For a pin \(i\) with \(G_i\ne\varnothing\), put
\[
 \Delta_i=\max_{x\ne i}|ix|^2-\max_{x\in G_i}|ix|^2.
\]
Define a set of active labels \(J\) as follows. In either orientation one must have the cyclic order of six distinct vertices
\[
                  P,\ T,\ K,\ L,\ X,\ R
\]
where \(K,L,R\) are consecutive in the active list, \(X\) inactive, and
\[
 K,L\in F_P,\qquad L,R\in F_T,\qquad
 X,R\in G_P,\qquad K\in G_T.                                      \tag{1}
\]
Then include \(L\) in \(J\). Thus the two incident gaps are bridged, at \(P,T\), and \(X\) can either be second-farthest or rank lower at \(T\).

**Theorem.**
\[
 C_2\le 4n+|J|-\sum_{L\ {\rm active}}(u_L-1)_+,\qquad
 |J|\le\min(a,2b).                                               \tag{2}
\]
Every configuration (1) has \(\Delta_P>\Delta_T\). Its gap \(LR\) projects to a longer interval than \(KL\) on the line \(PT\). In particular \(C_2\le4n\) if all the defined differences \(\Delta_i\) at bridging pins are the same. If \(C_2>4n\), (1) occurs with at most one pin between \(P,T\), and that pin, if present, has unique maximum at \(L\) and second class exactly \(\{K,R\}\).

## 2. Farthest order

Use indices lifted to the integers with period \(n\), and at pin \(i\) take the target window \(i<x<i+n\). For \(P<T<x<y<P+n\), the sum of the diagonals of the convex quadrilateral strictly exceeds the sum of its opposing sides. Thus
\[
                  |Px|+|Ty|>|Py|+|Tx|.                            \tag{3}
\]
In particular if \(P\) rates \(y\) at least as far as \(x\), then \(T\) rates \(y\) strictly farther. This gives \(h_i\le l_{i+1}\), where \(l_i,h_i\) are the first and last farthest indices. Indeed a contrary inversion would have both targets available at both pins, contradicting (3).

Every active vertex between \(l_i,h_i\) belongs to \(F_i\), since its witnessing pin cannot be earlier or later. A bridged gap has a unique bridging pin. Let \(w\) count the unbridged gaps. Then
\[
                 \sum_i|F_i|=n+a-w.                                \tag{4}
\]
Each active vertex before \(l_i\) is strictly farther at \(i\) than every target earlier in the same window. To see this, choose a witnessing pin for that vertex, lifted so the vertex lies in its window. That pin precedes \(i\), and (3) gives the claim. The reverse property holds after \(h_i\).

Split \(G_i\) into a left side before \(l_i\), a right side after \(h_i\), and the interior part between the two extremes. Count empty sides over all pins by \(M\), counting both at a pin without a second class. The right side lies in the next gap after \(h_i\), possibly including its far active endpoint. Indeed if the endpoint is in the window, it beats every later target by the reverse record property. If the window ends inside the gap the containment is immediate. The same argument applies on the left.

To count \(G_i\), start with \(2n-M\), one place per nonempty side. For each right side charge every member except the last, for each left side every member except the first. Also charge all interior second-class members. The charges are all to inactive targets in gaps. If \(c(L,R)\) counts the charges in a gap in positive boundary order, then
\[
       C_2=3n+a-w-M+\sum_{L,R} c(L,R).                              \tag{5}
\]

## 3. Counting one gap

Fix the lift \(L<R\) and let \(s\) be the number of intervening inactive vertices. Pins with last maximum \(L\) can give right charges in this gap. Their nonempty right sides are ordered from pin to pin, the last member of each side no later than the first member of a later side. In fact an inversion would have both targets in both windows since the earlier pin reached the later target and both pins precede \(L\). Both targets are after the last maximum at both pins, so (3) rules out the inversion. Thus right charges are individually distinct. Left charges from pins with first maximum \(R\) are likewise individually distinct. Write \(U,V\) for the respective charged sets.

A common target \(X\in U\cap V\) gives pins \(P,Q\), with \(P\) ending at \(L\), \(Q\) starting at \(R\), and second-class companions \(Y<X<Z\), with \(Y\in G_Q,\ Z\in G_P\) and \(L\le Y,\ Z\le R\). The farthest order gives \(P<Q\) and all three comparison targets are in both windows. By (3), \(Q\) rates \(Z\) strictly above \(X\), and \(P\) rates \(Y\) strictly above \(X\). Hence \(Z=R,\ Y=L\). At most one right side can contain \(R\) and another target in this gap, by the ordered sides just proved. Likewise only one left side can contain \(L\) and another target. Thus two distinct common charges would have to be tied to each other at both \(P,Q\), impossible by (3). This proves \(|U\cap V|\le1\).

In an unbridged gap this gives \(c(L,R)\le s+1\). Consider now a bridged gap at \(T\). Write \(W=G_T\cap(L,R)\) for its interior charges.

* If \(W\) is empty there is at most one excess over \(s\). When there is such an excess, use the preceding common charge. Necessarily \(P<T<Q\), since a pin with maximum ending at \(L\) cannot be the bridging pin and the same applies at \(R\). Also \(T\)'s first and last maxima are \(L,R\).
* If \(W\) is nonempty, every right charge lies at or before \(\min W\). Otherwise use (3) at its pin \(P\) and at \(T\), since \(\min W\) is present at \(P\) after its last maximum and all interior targets in this gap are rated at most second at \(T\). Similarly all left charges lie at or after \(\max W\). Consequently
\[
 c(L,R)\le s+\mathbf1_{\{\min W\in U\}}+\mathbf1_{\{\max W\in V\}}.
\]
If \(X=\min W\) has a right charge at \(P\), its accompanying later second target has to be \(R\). By (3) it must beat \(X\) at \(T\), and \(R\) is the only maximum in that direction up to \(R\). Also the first maximum at \(T\) is \(L\). Reverse the order for a left charge at \(\max W\).

For each of the possible extra right charges use the left side at \(T\), and for an extra left charge use the right side at \(T\). In the empty-\(W\) case there is just one possible excess and either direction can be used. No side can be used twice, since the gap in question starts at the first maximum or ends at the last one.

If that side is empty, spend its unit from \(M\). Otherwise we obtain exactly (1). For example for an extra right charge \(X\) at \(P\) the bridging pin \(T\) has a left second-class target \(K<L\). In the lifted order \(P<T<K<L<X<R<P+n\). Since \(|TK|\ge |TX|\), (3) implies \(|PK|>|PX|\), whence \(K\in F_P\). In particular \(K\) is active, and by the record property it is the immediate active predecessor of \(L\). Every left second-class target of \(T\) must be this same \(K\). This also covers the empty-\(W\) case, in which \(|TK|>|TX|\). The other direction follows by reversal. The same label \(L\) cannot pay twice. Its two adjacent gaps would have to be bridged by the very same \(P,T\) and a charge in the reverse direction would need another, inactive member of the left side of \(T\), already shown to be exactly \(\{K\}\).

Finally at least \(\sum_L(u_L-1)_+\) units of \(M\) are at pins with unique maximum. Indeed for any one \(L\), two such pins cannot both have both second sides nonempty. The earlier pin would have a right second target, the later one a left second target, an inversion in the ordered maxima after the shared \(L\) is omitted. These two targets are in both windows. This yields the contradiction to (3). None of these omissions was used at a bridge. Combining the charges in (5) proves the first bound in (2), as the unbridged gaps cost at most \(w\) and \(\sum s=b\).

When \(C_2>4n\), at least one extra charge of type (1) remains after spending all the omissions at the pins with unique maximum. Thus for its label \(L\) no such pin has any omission. Every intervening pin between \(P,T\) has its unique maximum at \(L\), so there is at most one. If this pin exists, then after \(L\) its best target is \(R\), since \(R\) is second at \(P\) and beats every earlier interior target strictly at the intervening pin by (3). Later targets beyond \(R\) lose by the record property. The reversed argument with \(T,K\) handles the other side, as claimed.

## 4. Projection and descent

Reflect if necessary to take the cyclic order of (1) counterclockwise. Put \(P=(0,0), T=(d,0)\), with \(d>0\). Denote the first coordinates of \(K,L,X,R\) by \(k,l,x,r\). Subtract squared distances at the two pins. Then
\[
 \Delta_P=2d(l-r),\qquad
 \Delta_T=2d(k-l),\qquad
 2d(x-r)=|TR|^2-|TX|^2\ \ge\ \Delta_T.                             \tag{6}
\]
In particular \(k>l,\ x>r\). Along the chain from \(T\) back to \(P\) the first coordinates decrease on a single interval, with possible increasing pieces at either end. Indeed the first-coordinate changes on the edges of the inscribed convex hexagon have the signs of the cosines of their strictly increasing headings starting at \(PT\). Since \(KL\) and \(XR\) have strictly negative changes, so does the intervening \(LX\). Hence
\[
           l-r>x-r\ge k-l>0,\qquad \Delta_P>\Delta_T .               \tag{7}
\]
One also has the quantitative constraint
\[
           (l-x)|LR|^2>2d(l-r)^2.                                  \tag{8}
\]
In fact \(X\) is strictly above chord \(LR\) at abscissa \(x\) and its ordinate is positive. The squared distance from \(T\) to that chord point is \(|TR|^2-|LR|^2(x-r)(l-x)/(l-r)^2\). Use the last identity of (6) and \(|TX|\) strictly greater than this chord distance.

Assign each \(L\in J\) an arrow \(P\to T\) between the pins bridging the two adjacent gaps. These arrows have no directed cycle by (7). The underlying unoriented graph may have a cycle. To count \(J\), it is a subset of the \(a\) active labels and each label borders at least one gap with an inactive point. There are at most \(b\) such gaps, proving the second bound in (2).

## 5. An exact local example and limitations

In order \(P,T,K,L,X,R\) take
\[
             (0,0),\ (5,0),\ (7,24),\ (0,25),\ (-11,18),\ (-18,11).
\]
All cyclic triples have strictly positive orientation. The first two rows of squared distances are
\[
                 (0,25,625,625,445,445),\qquad
                 (25,0,580,650,580,650).
\]
The other four pins have farthest targets \(R,T,T,K\) respectively. Thus \(X\) is inactive and (1) holds with \(\Delta_P=180,\ \Delta_T=70\). Here \(C_2=16<4n\). A local exclusion of (1) itself cannot settle the count.

Both neighboring arrows can arrive at the same pin. In order \(P,T,Q,K,L,X,R,Z\) use
\[
 (-2,1),\ (0,0),\ (2,1),\ (24,18),\ (15,27),\ (0,30),\ (-15,27),\ (-24,18).
\]
Here \(F_P=\{K,L\}, G_P=\{X,R\}\), with squared radii \(965,845\). Reflection gives the classes at \(Q\). At \(T\) the classes are \(\{L,R\}\) and \(\{K,X,Z\}\) with squared radii \(954,900\). The gap \(LR\) has \(s=1\) and three charges. The other pins have farthest targets \(Z,Z,T,K,K\), in order from \(K\). For the empty-\(W\) case take instead
\[
 (-1,1),\ (0,0),\ (1,1),\ (6,7),\ (5,8),\ (0,9),\ (-5,8),\ (-6,7).
\]
At \(T\), \(K,Z\) are tied second at squared distance 85 and \(X\) has squared distance 81. This time the gap \(LR\) has two charges. The checks include every ordered triple in each example.

For checks use python3 -B check_local_levels.py in this directory. The argument does not depend on testing finitely many examples. The bounds above do not prove \(C_2\le4n\) in general, or control any larger number of local levels sufficiently for the pinned-distance conjecture.
