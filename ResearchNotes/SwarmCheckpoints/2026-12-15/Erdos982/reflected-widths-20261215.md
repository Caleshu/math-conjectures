# One reflection, signed width relations and products of widths

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft of 15 December 2026 for [Erdős 982](https://www.erdosproblems.com/982). These are uniform restrictions on a failure with one reflection symmetry. Neither rotations nor arithmetic angular spacing are assumed. The unrestricted question is unresolved here.

## 1. Setup and main consequences

Consider a strictly convex \(n\)-gon invariant under reflection in a line. Take the line vertical and write the off-axis vertices as
\[
  P_i=(x_i,t_i),\quad P_i'=(-x_i,t_i),\qquad
  x_i>0,\quad t_1<\cdots<t_m .
\]
No two right vertices have equal height, by extremality and reflection. The two sides are in reverse order on the boundary. There are \(k=0,1,2\) vertices on the axis, so \(n=2m+k\). Call \(x_i\) the half-width. All products and ranks below refer to these numbers.

Let \(V\subset\mathbb R\) be their rational span, \(r=\dim_{\mathbb Q}V\), \(c=m-r\), and let
\[
 W=\{w\in\mathbb Q^m:\textstyle\sum_j w_j x_j=0\},\qquad
 d=\binom{r+1}{2}-\dim_{\mathbb Q}\langle x_i x_j:1\le i,j\le m\rangle .
\]
Thus \(c=\dim W\) and \(d\) is the dimension of the kernel of multiplication on \(\operatorname{Sym}^2_{\mathbb Q}V\), after incorporating all linear relations. A signed relation means a nonzero member of \(W\) with entries in \(\{-1,0,1\}\), counted up to overall sign.

**When \(k\le1\)** the floor bound holds if there is at most one signed relation. In particular it holds if \(c\le1\). If \(c=2\), any failure must satisfy **all** of these further conditions:
1. The signed relations have the three-group form in §4 and each has at least four nonzero entries.
2. Every \(w\in W\) satisfies
\[
       \sum_j w_j x_j t_j=\sum_j w_j x_j(x_j^2+t_j^2)=0 . \tag{1}
\]
3. The quadratic defect obeys
\[
                          d\ge\left\lceil\frac{3(m-3)}8\right\rceil . \tag{2}
\]
In particular the floor bound follows for two independent rational relations and smaller \(d\), even when \(m\) is arbitrary.

A restriction for any \(c\) is that if no signed relation satisfies both moment conditions (1), a failure with \(k\le1\) requires \(m\le (3^c-1)/2\). This and the more detailed counting test of §3 apply without the hypothesis \(c=2\).

**When \(k=2\)** there are additional constraints. A failure with \(c=0\) requires \(d\ge\lceil(m-1)/2\rceil\), and one with \(c=1\) requires \(d\ge\lceil(m-3)/4\rceil\). There are also signed tests involving the two axial heights in §7.

## 2. The interval graph at a pin

At \(P_i\) put
\[
 L_{ij}=|P_i-P_j|^2,\quad U_{ij}=|P_i-P_j'|^2,
 \qquad U_{ij}-L_{ij}=4x_i x_j>0 .
\]
Use a graph \(G_i\) with vertices the different values appearing as endpoints \(L_{ij},U_{ij}\), including zero. Its \(m\) edges, indexed by \(j\), are oriented \(L_{ij}\to U_{ij}\). Repeated edges are allowed. We do not add the axial targets to this graph. Write \(v_i,b_i\) for its vertex and component counts and \(q_i=m-v_i+b_i\) for its cycle rank. If the pin has \(D_i\) distinct positive distances in the full polygon then \(v_i\le D_i+1\). The occurrence of zero only on edge \(i\) makes that edge a bridge.

A vector of edge flows which conserves mass at each vertex belongs to \(W\), by summing the edge differences \(4x_i x_j\) times the flows. Its coordinate \(i\) is zero. In particular
\[
           q_i\le\dim\{w\in W:w_i=0\}. \tag{3}
\]
A simple cycle gives a signed relation, with signs according to traversal. Fundamental cycles of a spanning forest form a basis of the circulation space. We call a signed relation realised at pin \(i\) if it is a circulation there, without requiring its support to be a single cycle.

If \(k\le1\) and every pin fails, then \(D_i\le m-1\), hence \(q_i\ge b_i\ge1\) at every right pin. One signed relation cannot suffice, since it cannot be realised at any index in its own support. This proves the first sufficient condition.

## 3. How many pins can realise one relation?

A realised \(w\) has
\[
           \sum_j w_j\big(F(U_{ij})-F(L_{ij})\big)=0 \tag{4}
\]
for every function on the distance levels. Using \(F(s)=s^2\), expanding, and using \(\sum w_jx_j=0\) gives
\[
     \sum_j w_j x_j (x_j^2+t_j^2)=2 t_i\sum_j w_jx_j t_j .
\]
Unless both sides vanish identically as functions of \(t_i\), at most one pin realises \(w\). This proves the counting restriction in §1, since projection to some \(c\) coordinates is injective on \(W\).

There is a second bound. If the support \(S\) of \(w\) has size \(s\), then the greatest \(U_{ij}\) for \(j\in S\) must occur at least twice. It is larger than every \(L_{ij}\) for \(j\in S\), so (4) with its indicator forces cancellation. For \(i<h\) and \(j<l\), strict convexity gives
\[
             \sqrt{U_{ij}}+\sqrt{U_{hl}}
                < \sqrt{U_{il}}+\sqrt{U_{hj}} .
\]
These are the opposite sides and the diagonals, respectively, of the quadrilateral of two right pins and two left targets. It follows that the sets of maximising indices within the fixed \(S\) are ordered in reverse, with successive ranges allowed to share only an endpoint. Each pin realising \(w\) uses at least one of the \(s-1\) gaps in the ordered list \(S\), and none uses its own index as a member of \(S\). Thus the number of realisations is at most
\[
                         \min(s-1,m-s). \tag{5}
\]
In particular the sum of these bounds over signed relations is at least \(\sum q_i\), using 1 instead whenever it is smaller and (1) fails for that relation. This gives a test for arbitrary width ranks.

## 4. Exactly two rational relations and at most one axial vertex

Now assume \(k\le1,\ c=2\) and all pins fail. Call \(i\) active if the coordinate functional \(w\mapsto w_i\) on \(W\) is nonzero. At such a pin (3) forces \(q_i=b_i=1,\ v_i=m\). Its unique cycle gives a signed vector spanning the kernel of its coordinate functional.

Choose two independent coordinate functionals. Their two kernel generators, normalised as signed relations, form a basis of \(W\). The nonzero coordinate functionals, written in that basis up to sign, are among
\[
                    (1,0),\quad(0,1),\quad(1,1),\quad(1,-1).
\]
The first two are present by construction. Both of the last two cannot occur, since a vector vanishing on one of them and of unit size on the first two would have size two on the other. Thus there are at most three groups of active indices according to their projective coordinate functionals. For each group, the cycle at every pin in it has support exactly the union of the other groups.

Write \(a\) for the active count. If a group has size \(h\), (5) gives \(h\le a-h-1\). There cannot be just two groups since their two inequalities would contradict each other. Thus there are three groups. In a choice of basis and with individual signs, the coordinate functionals are
\[
                 (1,0),\qquad(0,1),\qquad(-1,-1).
\]
Consequently **the only signed relations up to sign** are the three kernel generators just described. Indeed both coordinates of a possible vector and their sum must be in \(\{-1,0,1\}\).

If \(a=3\), all three half-widths agree by their two-term relations, impossible on a strictly convex set. Otherwise the inequalities for the group sizes require at least two groups of size at least two. Each of their kernel generators is realised at two or more different heights. By §3 both satisfy (1), and they span \(W\). In particular no two half-widths anywhere have rational ratio, since the resulting two-term relation would contradict (1) at distinct heights.

Every active graph \(G_i\) is connected. At a disconnected graph, necessarily \(q_i=b_i=2\) and the circulation space equals \(W\). All three signed relations are realised there. If \(b\) is the number of disconnected graphs, summing (5) over the three supports gives
\[
                    m+2b\le 2a-3,\qquad b\le m-a .
\]
Thus \(4b\le m-3\).

## 5. Excluding a three-term relation in §4

Suppose two group sizes add to three. They are 1 and 2, and the remaining size is at most two by the bound in §4 and at least two by exclusion of two-term relations. Denote the groups by \(A,B,C\), with \(A\) a singleton. Translate vertically and scale so that its right point is \((1,0)\).

Use the signed relation on \(A\cup B\), oriented positive at \(A\). From each of its three reflected pairs choose the point \((w_j x_j,t_j)\). This triple and its mirror are disjoint. We claim it is an equilateral triangle with centre on the axis. Indeed (1) and the width identity say that the three vectors
\[
                           (1,t_j,x_j^2+t_j^2)
\]
are dependent. The heights are distinct, so the third coordinate is affine in the second. This puts the three points on a circle with centre \((0,\beta)\). Translate that centre to zero and scale the radius to 1, using complex numbers \(z\) with reflection \(z\mapsto-\bar z\). The first two complex power sums of the triple agree with those of its mirror by the width identity and the first equation of (1). The first two elementary symmetric functions therefore agree too. For three unit complex numbers \(e_2=e_3\overline{e_1}\). The products \(e_3\) of the two triples differ, since otherwise their monic cubics would agree. Thus \(e_1=e_2=0\), proving the claim.

At any pin of \(C\), (4) states that the two distance multisets to these mirror triples coincide. On the common circle each paired pair of points is exchanged by reflection in the line joining the pin to the centre. Indeed the points are different and have the same projection on that line. The composition with the vertical reflection preserves the equilateral triangle, so the line makes angle \(60^\circ\) with the vertical, the vertical line itself being excluded. This holds also at the mirrors of the pins. Interchanging \(B,C\) gives another triangle centred at \((0,\gamma)\), with both pairs of \(B\) on the corresponding two lines through this centre.

Before any circle normalisation the two points chosen from \(B\), by rotating \((1,0)\) through \(120^\circ\) in either direction around \((0,\beta)\), are
\[
      \left(-\tfrac12\pm\tfrac{\sqrt3}2\beta,\
             \tfrac32\beta\pm\tfrac{\sqrt3}2\right).
\]
For each, \(\gamma\) must be its second coordinate plus or minus its first coordinate divided by \(\sqrt3\). The two sets of options are
\[
        \{\beta+2/\sqrt3,2\beta+1/\sqrt3\},\qquad
        \{\beta-2/\sqrt3,2\beta-1/\sqrt3\}.
\]
They intersect only when \((\beta,\gamma)=\pm(\sqrt3,5/\sqrt3)\). The requirement with \(\beta,\gamma\) exchanged is impossible. This excludes support size three.

## 6. Products from connected graphs

For any \(k\), let \(b\) be the number of disconnected \(G_i\). We prove the general restriction
\[
                            r\le 1+b+2d . \tag{6}
\]
This statement does not need a failure assumption. If all the graphs are disconnected it is immediate. Otherwise take a connected \(G_i\). Every value in a connected graph \(G_j\) is in \(4x_j V\), by travelling from zero and summing the signed differences of the edges. In fact one can use integral combinations of the half-widths.

Begin with the subspace \(V_0\) of \(V\) spanned by \(x_i\) and the \(x_j\) of the disconnected graphs. Traverse a spanning tree of \(G_i\) from zero. At every stage keep a subspace \(V_*\) containing the starting space, the half-widths of the edges traversed, and the visited vertex values divided by \(4x_i\). Suppose we are to follow edge \(j\) from a visited endpoint of value \(4x_i u\). If \(x_j\in V_*\), the next normalised value \(u\pm x_j\) is already available. Otherwise \(G_j\) is connected and \(j\ne i\). In particular the starting endpoint is not zero. The same value occurs in \(G_j\) because \(U_{ij}=U_{ji}\) and \(L_{ij}=L_{ji}\). Hence \(x_i u=x_j v\) as real numbers for a nonzero \(v\in V\). In the formal symmetric square of \(V\),
\[
                            x_i u-x_j v
\]
belongs to the kernel of multiplication and lies outside \(\operatorname{Sym}^2 V_*\). Indeed \(x_j\notin V_*\) and \(v\ne0\), so their product cannot be in that smaller symmetric square, as is seen in a basis extending one of \(V_*\). Enlarge \(V_*\) by \(x_j,v\), adding at most two dimensions. Each such step gives a relation independent of all previous ones. There can be at most \(d\) steps. At the end every vertex of \(G_i\) has been reached. All \(x_j\) are differences of the normalised vertex values, including those of edges outside the spanning tree. This proves (6).

For §4 use \(r=m-2\) and \(b\le(m-3)/4\) in (6), which gives (2).

## 7. Two axial vertices

For \(k=2\), failure gives \(D_i\le m\) and \(v_i\le m+1\). If \(G_i\) has no cycles, then \(v_i=m+1\), it is connected, and both axial distances occur among the vertices of this graph. Write \(a_0,a_1\) for the two axial heights. The path between these two positive distance levels avoids edge \(i\), which ends at the leaf zero. The same holds for a path from either of these levels to \(U_{ii}=4x_i^2\). Thus each of the following numbers must be expressible as \(\sum_{j\ne i}\eta_j x_j\) with \(\eta_j\in\{-1,0,1\}\), with possibly different coefficients each time:
\[
    \frac{(a_1-a_0)(2t_i-a_0-a_1)}{4x_i},\qquad
    \frac{x_i^2+(t_i-a_\ell)^2}{4x_i}-x_i,\quad \ell=0,1 .
\]
For \(c=0\) all \(G_i\) are trees so (6) says \(d\ge(m-1)/2\). For \(c=1\) there is at most one signed relation, and (5) gives at most \((m-1)/2\) pins with cycles. The number of disconnected graphs is no larger. Since \(r=m-1\), (6) gives \(d\ge(m-3)/4\).

## Scope

The conditions depend on one reflection. They leave both low rational rank and exceptional algebraic identities untreated. In particular (6) is weaker when many products of widths already lie in a small field. There is no deduction of a reflection symmetry from the general problem. The checks in check_reflected_widths.py are independent finite tests of the identities and graph counts.
