# Half-windows, opposite cuts and an area obstruction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. The results here are necessary conditions valid at every order with no shape or arithmetic hypothesis. They are insufficient for the full conjecture. The last section tests the gap by an exact family with all the required failures of monotonicity.

## 1. A system of disjoint arcs

Use a strictly convex counterclockwise \(2m\)-gon, with vertices \(V_j\) in lifted index order, \(V_{j+2m}=V_j\). Put \(Q_i=V_{i-m}\). The half-window ending at \(V_i\) in the forward direction from \(Q_i\) has targets \(V_{i-m+1},\ldots,V_i\). The reverse one has targets \(V_{i+m-1},\ldots,V_i\).

Assume **neither half-window from any pin is strictly increasing in distance**. This is necessary if all pins have fewer than \(m\) distinct positive distances. The odd-order question reduces to the even case by deleting one vertex.

For each edge \(j\) define
\[
\begin{split}
 P_j&=\max\{i: |Q_i-V_j|\ge |Q_i-V_{j+1}|\},\\
 N_j&=\min\{i: |Q_i-V_j|\le |Q_i-V_{j+1}|\},
\end{split}
\]
using the integer range \(j+1-m\le i\le j+m\) in both definitions. Along this range the difference \(|Q_i-V_j|-|Q_i-V_{j+1}|\) is strictly decreasing. For two interior pins this follows from the strict inequality between the diagonal sum and the opposite-side sum in their convex quadrilateral with the edge endpoints. At the end pins it follows from the strict triangle inequality. In particular \(N_j-P_j\) is 0 or 1, the thresholds translate by \(2m\) each period, and
\[
 P_j\le j+m-1,\qquad N_j\ge j+2-m.
\]
Our assumption is equivalent to
\[
 \max_{j<i} P_j\ \ge i,\qquad \min_{j\ge i} N_j\ \le i
 \quad\text{for every integer }i.                                  \tag{1}
\]
Indeed those two comparisons detect adjacent failures on the two walks. The threshold bounds exclude edges outside the walks.

Mark an edge red if \(P_j\) is strictly greater than at every earlier edge. Mark an edge blue if \(N_j\) is strictly less than at every later edge. The comparison uses the whole lift, so both nonempty sets of marks are periodic. By (1), a red edge has \(P_j\ge j+1\), and a blue edge has \(N_j\le j\). No edge has both colours.

Ignore unmarked edges in forming colour runs. For each red run \(i\) take its last edge \(j_i\) and the first edge \(k_i\) of the following blue run. Also let \(\alpha_i\) be the first red edge of this run, and \(\beta_i\) the last blue edge of the preceding blue run. Select **any** integer
\[
 \beta_i+1\le c_i\le\alpha_i .
\]
These choices are independent. The periodic list of cut indices \(c_i\) determines \(t\) selected arcs, where \(t\) is the number of red runs in one period. Each contains a disjoint interval of at least two edges from \(j_i\) through \(k_i\), with
\[
 c_i\le j_i< k_i< c_{i+1},\qquad
 P_{j_i}\ge\alpha_{i+1}\ge c_{i+1},\qquad
 N_{k_i}\le\beta_i+1\le c_i .                                      \tag{2}
\]
For the first threshold comparison apply (1) at \(\alpha_{i+1}\) and use the last strict prefix record before it. For the second use (1) at \(\beta_i+1\) and the first strict suffix record there or later.

Write \(C_i=V_{c_i}\) and \(p_i=Q_{c_i}\). The pin at the opposite index from the later cut sees a nonincrease on the first marked edge. The pin opposite the earlier cut sees a nondecrease on the last marked edge. In detail,
\[
 |p_{i+1}-V_{j_i}|\ge |p_{i+1}-V_{j_i+1}|,\qquad
 |p_i-V_{k_i}|\le |p_i-V_{k_i+1}|.                                \tag{3}
\]
The index order
\[
 c_i-m<c_{i+1}-m< j_i< k_i+1<c_i+m                                \tag{4}
\]
is strict by (2) and the threshold bounds. This also proves \(t\ge2\). The proof does not require the complete cut arc from \(c_i\) to \(c_{i+1}\) to be shorter than a half-window.

## 2. Angle and area inequalities

Use the midpoints
\[
 L_i=(V_{j_i}+V_{j_i+1})/2,\qquad R_{i+1}=(V_{k_i}+V_{k_i+1})/2.
\]
For the two cuts and the two midpoints the cyclic order is \(p_i,p_{i+1},L_i,R_{i+1}\). The consecutive edge directions along a strictly convex polygon turn strictly positively. In fact
\[
 \det(L_i-p_{i+1},\,R_{i+1}-p_i)>0.                                 \tag{5}
\]
Here are details concerning angle lifts. Let \(F(x,y)=\arg(V_y-V_x)\) for \(x<y<x+2m\), with the polygon linearly interpolated for a midpoint. Use the increasing lifts, so \(F(x+2m,y+2m)=F(x,y)+2\pi\) and \(F(y,x+2m)=F(x,y)+\pi\). With either endpoint fixed the angle increases in the other endpoint, strictly when the three positions are not on one edge. These conventions follow by starting at the outgoing edge direction at \(x\), or by continuity on the strip of ordered pairs. We also use point names for the corresponding lifted indices. For the outgoing edge heading \(\sigma_j\), (3) says
\[
 F(p_{i+1},L_i)+\pi/2\ \le\ \sigma_{j_i}\ <\ \sigma_{k_i}\
 \le\ F(p_i,R_{i+1})+\pi/2.                                       \tag{6}
\]
Indeed the pin is on the left of the directed edge. Its projection on the edge line is at or beyond the midpoint in the first comparison and at or before the midpoint in the second. In these lifts each difference between edge heading and heading from pin to midpoint is in \((0,\pi)\). Equivalently, for \(a<b<c\) in one period, \(F(b,c)-F(a,b)\) is the positive exterior turn of that triangle. For the determinant, the positive difference \(F(p_i,R_{i+1})-F(p_{i+1},L_i)\) is less than \(\pi\), since it is at most \(F(p_i,R_{i+1})-F(p_i,L_i)<\pi\).

In particular the two interior angles of this quadrilateral at the pins have sum greater than \(\pi\). In fact their sum is \(\pi+F(p_i,R_{i+1})-F(p_{i+1},L_i)\). For \(t=2\), the two selected midpoint pairs are on opposite sides of the same two pins. The two contributions at each pin are disjoint angles inside its original interior angle. The two sums would thus have total below \(2\pi\), impossible. We have proved \(t\ge3\).

Write \(A\) for unsigned polygon area, and \([x,y,z]\) for the area of a triangle. Then
\[
 \boxed{\quad A(R_1,L_1,R_2,L_2,\ldots,R_t,L_t)>
 A(p_1,\ldots,p_t)+\sum_i[p_i,R_i,L_i].\quad}                     \tag{7}
\]
The vertices on the left are just the selected edge midpoints in boundary order. By (4), \(p_i\) is outside the boundary interval \(R_i\) through \(L_i\). Thus every triangle on the right has positive orientation in the displayed order. Sum (5) and use the shoelace formula. In detail, with \(x\wedge y=\det(x,y)\), the sum is
\[
 \sum_i\{L_i\wedge R_{i+1}-p_i\wedge p_{i+1}
                  +p_i\wedge (L_i-R_i)\}.
\]
This is twice the difference in (7). The inequality holds separately for every allowed choice of the cuts.

If the cut set is invariant under adding \(m\) to the indices, (2) is impossible. Indeed every gap \(c_{i+1}-c_i\) is then less than \(m\) since \(t\ge3\). Move \(L_i,R_{i+1}\) out to \(C_i,C_{i+1}\), respectively. The strict angle inequality (6) between the two viewing directions is preserved, and the angle difference stays below \(\pi\) by the same quadrilateral argument. Sum the resulting determinants to obtain \(A(C_1,\ldots,C_t)>A(p_1,\ldots,p_t)\), contrary to the invariance. This last untrimmed comparison applies whenever every cut gap is less than \(m\).

## 3. The two-edge obstruction

A stronger version of (6) uses both endpoints.
\[
\begin{split}
 F(p_{i+1},V_{j_i})+F(p_{i+1},V_{j_i+1})+\pi
 &\le 2\sigma_{j_i} < 2\sigma_{k_i}\\
 &\le F(p_i,V_{k_i})+F(p_i,V_{k_i+1})+\pi.                          \tag{8}
\end{split}
\]
For example, in the triangle on \(p_{i+1},V_{j_i},V_{j_i+1}\), the angle at \(V_{j_i}\) is at most the angle at \(V_{j_i+1}\), by (3). They are \(\pi+F(p_{i+1},V_{j_i})-\sigma_{j_i}\) and \(\sigma_{j_i}-F(p_{i+1},V_{j_i+1})\) respectively. The other comparison is reversed.

Suppose \(k_i=j_i+1\) for every \(i\), writing \(W_i=V_{j_i+1}\) for their common endpoint. If \(t=2d+1\) is odd, it is impossible to choose the cuts with
\[
 p_i=W_{i+d}\qquad\text{for every }i                               \tag{9}
\]
in cyclic notation.

For \(t=3\), \(p_i=W_{i+1}\), \(p_{i+1}=W_{i-1}\). Put \(X=V_{k_{i-1}+1}\) immediately after \(W_{i-1}\) and \(Y=V_{j_i}\) immediately before \(W_i\). By (3),
\[
 |W_i-X|\ge |W_i-W_{i-1}|,\qquad |W_{i-1}-Y|\ge |W_{i-1}-W_i|.
\]
Set \(A=W_{i-1},B=W_i,\ \alpha=\angle XAB,\ \beta=\angle ABY\). Then \(\alpha+\beta\ge 2\pi/3\). If this sum is below \(\pi\), the rays \(AX\) and \(BY\) meet at a point \(Z\) with \(X\) on \(AZ\) and \(Y\) on \(BZ\). Indeed the polygon is on the inner side of both supporting lines, so in this half-plane the intervening arc is in triangle \(ABZ\). Now \(|BZ|\ge |BA|\) since a disk centred at \(B\) of radius \(|BA|\) cannot contain \(Z\) in its interior and omit \(X\) from its interior. Similarly \(|AZ|\ge |AB|\). The angle at \(Z\) is at most \(\pi/3\), proving the assertion. The exterior turn along the arc from the outgoing edge at \(A\) to the incoming edge at \(B\) is \(\alpha+\beta\). Summing over the three arcs consumes at least \(2\pi\) while omitting the strictly positive turns at the \(W\)'s, which is impossible.

For \(t=2d+1\ge5\), replacing the outside targets in (8) by the more distant-in-order \(W_{i-1}\) and \(W_{i+1}\) gives
\[
 F(p_{i+1},W_{i-1})+F(p_{i+1},W_i)
  < F(p_i,W_i)+F(p_i,W_{i+1}).                                     \tag{10}
\]
These targets are different from the pins and the corresponding lifts still lie between each pin and its next copy. Indeed \(p_i\) is \(W_{i-d-1}\) in the lift before \(W_i\). Put \(B_h=\sum_{i=1}^t F(W_i,W_{i+h})\) for \(1\le h<t\). Reversing each chord and shifting indices,
\[
 B_{t-h}=B_h+(t-2h)\pi .
\]
After summing (10), the left side is \(B_{d-1}+B_d-4d\pi\), and the right side is \(B_{d+1}+B_{d+2}-4(d+1)\pi\). These are equal, a contradiction.

Combining these conclusions gives the unconditional numerical restriction
\[
                         3\le t\le m-1.                            \tag{11}
\]
Indeed \(t=m\) would require an exact tiling by two-edge intervals, with cuts every other vertex. For even \(m\) the cuts are invariant under adding \(m\), contrary to §2. For odd \(m\) their opposite pins are exactly as in (9).

## 4. Retaining exact distance information

For a requested counterexample we have much more than (1). At the pin \(Q_i\), consider any block \(V_s,\ldots,V_t\) of at least \(m\) targets between \(i-m\) and \(i+m\), excluding those endpoints. The number of links between *consecutive occurrences of the same value* within this block must be at least \(t-s+1-(m-1)\). Each such link \(x<y\) necessarily obeys
\[
 F(Q_i,V_x)+F(Q_i,V_y)+\pi=2F(V_x,V_y).                            \tag{12}
\]
Moreover either all adjacent comparisons in \([x,y]\) are equal, or some edge there has \(P_j\ge i\) and another has \(N_k\le i\), with a strict descent and a strict ascent respectively. This follows by telescoping the changes of the distances along the block.

The same link \(x<y\) can be used for at most one distinct pin on the complementary boundary arc. The perpendicular bisector of \(V_xV_y\) passes through its midpoint and can hit at most one vertex on that arc. Thus (12) is subject to disjointness of the links across pins observing a common target block. For example for each target block of size \(h\ge m\), the \(2m-h\) other pins collectively require at least \((2m-h)(h-m+1)\) distinct links in the block. All of (1)–(11) survive even if this extra information is dropped. The construction below explains why this matters.

## 5. A check on the limitation

Let \(w=\exp(2\pi\mathrm i/3)\), and let \(h\ge4\) be even. Write \(s=j/h\) for \(j=0,\ldots,h-1\). In the plane identified with \(\mathbb C\), take the \(3h\) points
\[
 w^i\big\{1-s+sw+\delta s(1-s)(1+w)\big\},
 \qquad i=0,1,2,\qquad \delta=1/(10h^2).
\]
These are strictly convex in the indicated order. Each edge is \(w^i/h\) times \(w-1+\delta(1-(2j+1)/h)(1+w)\). The second direction \(1+w\) is a clockwise quarter-turn from \(w-1\). The headings therefore increase strictly on each side, and turn by strictly between 0 and \(2\pi/3\) at each of the three corners. They make exactly one turn, which proves strict convexity. For instance, the signed heights from the line of any edge rise and then fall around the boundary to zero and are positive at the other vertices.

No pin has a strictly increasing half-window in either direction. First use \(\delta=0\) for the comparison. From a pin of parameter \(s\le 1-2/h\), the step after the next corner changes squared distance by
\[
 3\big(h^{-2}-(1-s)/h\big)\le-3/h^2,
\]
and is within the first \(3h/2\) steps. For \(s=1-1/h\), use the step after the *second* corner. Its index is \(h+2\le3h/2\) and the change is \(3(h^{-2}-(2-s)/h)\le-3/h^2\). Reflection gives the reverse assertion. In the perturbed set each displacement is at most \(\delta/4\), so each squared distance changes by at most \(\sqrt3\,\delta+\delta^2/4<2\delta\). All these comparisons remain strict.

In contrast, a pin at \(s=1/h\) sees at least \(2h-2\ge 3h/2\) positive distances. At \(\delta=0\) use the \(h-1\) targets forward to the first corner and the \(h-1\) targets on the preceding side at fractions \(k/h,\ k=2,\ldots,h\) of the side length from the initial corner. In units of \(3/h^2\) the squared lengths are \(j^2\), \(1\le j\le h-1\), and \(1+k^2-k\) respectively. The latter integers lie strictly between \((k-1)^2\) and \(k^2\). The gap of at least \(3/h^2\) between unequal squared distances survives the perturbation. This infinite family defeats an argument based only on the nonincrease conditions. It supplies no counterexample to Erdős 982.

The independent script check_opposite_cuts.py uses integer arithmetic, including for the triangular family, to check the threshold and area claims on finite examples, and a formal linear combination of chord-angle symbols to test the cancellation in (10). Neither the script nor these tests are needed for the geometric proof.
