# Two extremal-rate pins when the centre is a vertex

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private continuation of radial-flow-20261215.md, 15 December 2026, for [Erdős 982](https://www.erdosproblems.com/982). This proof concerns the maximum conjecture at the least possible order. It uses only smaller-order instances of the maximum conjecture.

**Theorem.** Let \(P\) be a strictly convex counterexample of least order to the pinned floor bound. Fix a vertex \(O\). If each originally equal-legged triangle stays equal-legged for all real \(t\) under
\[
                  x(t)=O+(1+t g_x)(x-O)
\]
with \(O\) fixed, all rates on the other vertices agree. Equivalently the conclusion holds if all smaller strictly convex polygons satisfy the conjecture and \(P\) has a nonuniform motion as above, in the form that \(P\) must then satisfy the conjecture as well.

## 1. Two pins with perfect external pairings

Take \(O\) as origin. Assume at least two different rates. No two other vertices have the same unoriented line through \(O\). Their ray directions lie in a common open semicircle by strict convexity. Write \(x=r_x u_x\) with \(r_x>0,\ |u_x|=1\).

The order \(n\) is even by deletion. Separate the noncentral vertices into groups of equal rate. Recall the two immediate implications of comparing squared distances in the homogeneous variables \(s,t\), using \(x(s,t)=(s+t g_x)x\). From a pin \(p\) of a group \(G\), no distance to \(G\cup\{O\}\) can occur outside it, by putting \(s=-g_p,\ t=1\). At an external tie \(px=py\), in independent coordinates \(L=s+t g_p,t\), one has
\[
 \big((r_x-p\cdot u_x)L + (g_x-g_p)r_x t\big)^2
       +\big(|p|^2-(p\cdot u_x)^2\big)L^2
\]
equal to the corresponding expression for \(y\). The \(t\)-coefficients inside the squares are nonzero. Thus the two linear forms agree up to sign and \((p\cdot u_x)^2=(p\cdot u_y)^2\). In particular the target lines are exchanged by reflection about \(Op\), and every external class has size at most two.

Let \(g=|G|\). An even \(g\) is impossible. A pin seeing at least \(g/2\) distances in \(G\) receives at least \(\lceil(n-g-1)/2\rceil\) more from outside \(G\cup\{O\}\). A singleton group also suffices, since its pin sees \(O\) and at least \((n-2)/2\) more distances. Therefore every group has odd size \(g\ge3\).

Call a pin in \(G\) good there if it sees at least \((g-1)/2\) distances in \(G\). There are at least two such pins. Indeed by removing any one point from \(G\), the remaining \(g-1\) have a pin seeing this many distances by minimality, using the elementary case of two points when needed. Each good pin sees exactly this number in \(G\) and the \(n-g-1\) external targets are perfectly paired. Otherwise its total would reach \(n/2\).

Use either the largest-rate or the smallest-rate group \(G\). Choose two distinct good pins \(p,q\) there. At these pins the nonzero coefficients \((g_x-g_p)r_x\) have the same sign for all external targets. Thus the sign in the comparison of the linear forms above must be positive. Along a pair at \(p\),
\[
   |g_x-g_p| r_x=|g_y-g_p|r_y,\qquad
                   r_x-r_y=p\cdot(u_x-u_y).                        \tag{1}
\]
The same holds at \(q\). We prove that \(Op,Oq\) are at least \(\pi/4\) apart, but all points of the **other** extremal-rate group lie in a common angular interval of width strictly below \(\pi/4\). Using the first assertion on the other group will contradict the second.

## 2. An alternating component of the two pairings

Use angles modulo \(\pi\) for unoriented lines through \(O\). Reflection at \(p\) is the involution \(\theta\mapsto 2\arg p-\theta\); the corresponding formula holds for \(q\). Both permutations of the external lines are fixed-point-free. Their product is a rotation. Since there are external lines it has finite order \(h\).

In any connected component of the two perfect matchings, the external targets divide into two alternating sets \(A,B\) of size \(h\) apiece. One can see this directly from the even cycle formed by the two matchings, allowing two parallel edges. The product advances two steps on one part, and goes back two on the other. Every line has orbit size \(h\) under that rotation. Thus each of \(A,B\) has line angles spaced by \(\pi/h\). The two lists of **rays**, taken in the common open semicircle, alternate with no coincident entries. Put \(\tau=\pi/(2h)\).

Let \(U_A=\sum_{x\in A}u_x,\ U_B=\sum_{y\in B}u_y\). They have equal positive norm, since each sums \(h\) evenly spaced unit vectors of step \(2\tau\) in an open semicircle. Each sum points along the midpoint of the corresponding interval of angles, by pairing symmetric terms. These midpoint directions are distinct. Sum the second equation of (1) over the matching directed from \(A\) to \(B\), and repeat for \(q\). This yields
\[
                    (p-q)\cdot(U_A-U_B)=0.
\]
Consequently \(p-q\) is parallel to \(U_A+U_B\), whose direction is the midpoint of the two midpoint directions. The direction of \(U_A+U_B\) is identical for all components. Indeed parallelism allows just two opposite choices and all these sums point into the same open semicircle.

Use this common direction as horizontal, angle 0. In every component, the angles now have the following exact form, for some \(0<\delta<\tau\) possibly depending on the component,
\[
       -\pi/2+2j\tau+\delta,\qquad
       -\pi/2+2(j+1)\tau-\delta,\qquad 0\le j<h.                    \tag{2}
\]
The two equally spaced lists are translates by a positive angle less than \(2\tau\) after interchanging them if needed. Their combined endpoints are opposite in sign by centring at the mean of their midpoints. Their span is less than \(\pi\), giving (2).

Reflection about either pin line exchanges the two lists, so each pin angle is a multiple of \(\tau\). For example, adding one angle from each list in (2) gives an even multiple of \(\tau\), and twice the pin angle equals this sum modulo \(\pi=2h\tau\). The pin angles can be taken in \([-\pi/2,\pi/2]\), since every ray including the pins belongs to one common open semicircle and the two extreme angles in (2) are \(\pm(\pi/2-\delta)\) with \(0<\delta<\tau\). The two pins have equal vertical coordinate. This coordinate is nonzero because \(O,p,q\) are not collinear. By reflecting and renaming the pins if needed, write
\[
           -\pi/2\le \phi_p<\phi_q<0,\qquad \phi_p,\phi_q\in\tau\mathbb Z.
                                                                    \tag{3}
\]
In particular \(h\ge2\); the possible two-edge component when \(h=1\) is excluded by (3).

## 3. One pin is vertical

In a component (2), any multiple of \(\tau\) strictly between \(-\pi/2\) and \(\pi/2\) is a gap centre, with adjacent angular points at offsets \(\pm\beta\) where \(0<\beta<\tau\). They are paired if this is a pin angle, because the pin reflection exchanges the two lines and there is just one external target on each line.

Suppose \(\phi_p>-\pi/2\). The pair at angles \(\phi_p-\beta,\phi_p+\beta\) has equal radii by (1), since its two direction vectors have the same inner product with \(p\). Thus the first target has strictly smaller vertical coordinate than the second. Yet the second ray is strictly between \(Op\) and \(Oq\), and the first is outside that interval. In a strictly convex polygon with vertex \(O\), the other vertices occur in their angular order from \(O\). Hence the second target lies strictly on the side of \(pq\) opposite \(O\), below the horizontal line \(pq\), and the first lies above it. This contradicts the order of the vertical coordinates. We have proved
\[
                             \phi_p=-\pi/2 .                       \tag{4}
\]

## 4. The other pin and the opposite group

By (4), \(p\)-pairing acts on (2) by \(\theta\mapsto-\theta\). Indeed it is reflection about the vertical on lines, with representatives in the open right semicircle. Since \(p-q\) is horizontal, \((p-q)\cdot(u_x-u_y)=0\) on a \(p\)-pair. Thus the second equation of (1) holds with \(q\) replacing \(p\) on both matchings. Connectivity shows that on each component
\[
                     r_x=d+q\cdot u_x
                         =d+R\cos(\theta_x-\phi_q),\quad R=|q|      \tag{5}
\]
for some real \(d\).

At \(q\) the two neighbouring directions are at offsets \(\pm\beta\), \(0<\beta<\tau\), with radii \(d+R\cos\beta\). Their chord meets \(Oq\) at radius \((d+R\cos\beta)\cos\beta\). The pin must lie strictly farther out, by extremality in the presence of \(O\). This gives
\[
                        d<R\sin^2\beta/\cos\beta<R\sin\tau ,
\]
using \(\tau\le\pi/4\). At the largest angle \(\eta=\pi/2-\delta\) in (2), positivity of (5) gives
\[
                    d>R\sin(|\phi_q|-\delta).
\]
Since \(\phi_q\) is a negative multiple of \(\tau\) in (3), these comparisons exclude \(|\phi_q|\ge2\tau\). Therefore
\[
                   \phi_q=-\tau,\qquad
                   \phi_q-\phi_p=\pi/2-\tau\ge\pi/4.                \tag{6}
\]

The largest angle \(\eta\) is uniquely farthest from \(\phi_q\) in its component, since the angles range from \(-\eta\) to \(\eta\) and \(\phi_q<0\). Its separation is less than \(\pi\). Hence (5) has its unique minimum there. But \(|g_x-g_p|r_x\) is constant and positive throughout a component by the first part of (1). Any vertex of the other extremal-rate group in this component must realize its smallest radius, since \(|g_x-g_p|\) is then largest. All these other-group rays must therefore lie in the single interval \((\pi/2-\tau,\pi/2)\). Their angular span is strictly below \(\pi/4\), contradicting (6) applied with that group instead.

This proves the theorem. The proof is independent of smaller-order sum bounds or a classification of equality. It does not address first-order motions without the quadratic term. The auxiliary file check_radial_flow.py includes exact tests of the order and arithmetic steps.
