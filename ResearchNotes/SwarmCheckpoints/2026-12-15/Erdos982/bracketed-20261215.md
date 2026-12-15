# Crossings, repeated targets and distance ranks

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private continuation of middle-20261215.md and crossing-ties-20261215.md for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. These are necessary conditions at every order. They give no full solution.

## 1. More targets with disjoint companions

At a pin \(p\), write the other vertices in boundary order starting after \(p\). Say an occurrence \(x\) is bracketed when it has a target of at least its distance strictly before it and another strictly after it. Call all other members of the distance class of \(x\) its companions at \(p\). As elsewhere, an active vertex is farthest, including ties, from at least one pin, and an inactive vertex is never farthest. Let \(B\) denote the inactive set and \(b=|B|\).

**Lemma.** For fixed \(x\), the sets of companions at the pins where \(x\) is bracketed are pairwise disjoint. If \(x\) is bracketed but is not farthest at that pin, it is inactive.

To see disjointness, take a companion \(y\) and a bracketing point \(z\) on the other side of \(x\) in the pin's row. We have \(\angle yxz>\pi/2\). Indeed normalise \(p=0,\ x=1,\ y=e^{-i\alpha},\ z=t e^{i\beta}\) with \(\alpha,\beta>0,\ \alpha+\beta<\pi,\ t\ge1\), reflecting if needed. At \(t=1\) the angle is obtuse by the inscribed-angle theorem, and the dot product \((y-x)\cdot(z-x)\) decreases with derivative \(\cos(\alpha+\beta)-\cos\beta<0\). In the order at \(x\), \(y,z\) are on opposite sides of \(p\). Their rays are in disjoint outer subintervals of the sector of all the rays at \(x\), which has width less than \(\pi\). If the ray of \(y\) has a ray more than \(\pi/2\) later, \(y\) must be before \(p\), and if it has one that much earlier, \(y\) must be after \(p\). Hence only one arc from \(x\) to \(y\) can contain such a pin. A perpendicular bisector meets at most one vertex on that open arc.

For inactivity order targets after \(x\), and write the two bracketing points as \(y<p<z\) in this order. At any pin \(q>p\) in this order the strict diagonal inequality on \(x,y,p,q\) gives \(d(q,y)>d(q,x)\). For \(q<p\) reversal using \(z\) gives \(d(q,z)>d(q,x)\). This proves the second part.

Write \(U_x\) for the set of \(y\ne x\) with \(\angle yxz>\pi/2\) for some other vertex \(z\). The lemma gives
\[
 \sum_{p:\ x\ \text{bracketed}} (|C_p(x)|-1)\le |U_x|.
\]
It applies even to pairs and to the end members of large classes, in addition to all middle members.

## 2. Joint count

At each pin and nonfarthest class \(C\) of size \(k\ge2\), let \(a_C\) be the number of its two end members which are bracketed. Its bracketed members cost \( (k-1)(k-2+a_C)\) units of the preceding quota.

Mark every target that is strictly between two members of a common strictly higher distance class and belongs to a class of size at least two. Splitting marks as singletons leaves a noncrossing partition. In any interleaving of distinct classes the lower-distance member between the higher two is marked. Every mark is bracketed and nonfarthest. Thus with \(u_p\) the minimum number of extra blocks needed for a noncrossing refinement,
\[
 \sum_p u_p\le\sum_{p,C}(k-2+a_C).
\]
All sums over \(p,C\) in this section use the nonfarthest classes of size at least two. Write \(L=\sum_{p,C}(k-2)\). Splitting the companion cost now gives
\[
 L+\sum_p u_p+\sum_{p,C}(k-2)(k-3+a_C)
 \le\sum_{x\in B}|U_x|.                                         \tag{1}
\]
This records a tradeoff. It need not improve the older bound \(2L\le\sum_{x\in B}|U_x|\) when most of the crossing marks are middles of triples.

For clarity let \(S\) count nonfarthest singleton classes, \(f_p\) the maximum-distance multiplicity, \(T=\sum_p D_p,\ E=\binom n2\). In lifted indices the last farthest target of a pin is at most the first farthest target of the next pin, by strict diagonal inequality. Hence \(\sum_p(f_p-1)\le n-b\) on the active list. Counting classes gives
\[
 2(E-T)= L-S+\sum_p(f_p-2)\le L-S-b.
\]
Together with (4) in crossing-ties-20261215.md, this yields the universal inequality
\[
 3(E-T)+S+b+
 \tfrac12\sum_{pq\in\partial P}(c_{pq}-1+e_{pq}+e_{qp})+
 \sum_{p,C}(k-2)(k-3+a_C)
 \le\sum_{x\in B}|U_x|.                                         \tag{2}
\]
Here each \(c_{pq}\) counts components of the bipartite incidence graph of the two positive distance lists restricted to the other \(n-2\) targets. One can take \(e_{pq}=1\) when the boundary length is unique from \(p\), and 0 otherwise. The stronger optimum-split version in that file also holds.

For a failure at all pins \(2(E-T)\ge (1+(n\bmod2))n\). Thus (2) requires a positive budget of angle-eligible inactive targets even after accounting for the coincidences on adjacent pairs and all high multiplicities.

## 3. Directional ranks at every pin

For fixed \(x\), order the other vertices after \(x\). Let \(\lambda_p,\rho_p\) count the companions of \(x\) at \(p\) earlier and later than \(p\), respectively, in this order. No bracketing assumption is needed. At any \(q\ne x\),
\[
 \#\{y:\ d(q,y)>d(q,x)\}
 \ \ge\ \sum_{p<q}\lambda_p+\sum_{p>q}\rho_p .                   \tag{3}
\]
Indeed the earlier companions at \(p<q\) are strictly farther by the same diagonal comparison. They are distinct as \(p\) varies since the witnessing pin is required to be after that companion. The later companions at \(p>q\) are treated in reverse and are on the other side of \(q\).

It follows that if \(x\) occurs anywhere among the first \(j\) targets in descending distance order, it is a middle at at most \(j\) pins. A tie for the top \(j\) here requires fewer than \(j\) strictly farther points. More precisely \(\sum_p\min(\lambda_p,\rho_p)-\max_p\min(\lambda_p,\rho_p)<j\). In particular all but one of the largest-depth contributions are bounded by the best distance rank of that target.

**Path interpretation.** Form a directed graph for fixed \(x\) with an arrow \(p\to y\) whenever \(y\) is earlier than \(p\) and is tied with \(x\) at \(p\). Every arrow decreases the order, and every point has at most one incoming arrow by the perpendicular bisector argument. This is a directed forest. In the forest for \(x\), a vertex \(p\) is a leaf if and only if \(x\) is last in its class at \(p\). Thus the sum of the numbers of leaves over all \(x\) is exactly \(T\). To prove the sum bound one would need at least half the forest vertices to be leaves on average.

There is an additional geometric restriction on these forests. Write \(r_p=d(x,p)\). An arrow over angle \(\alpha\) at \(x\) has \(r_y=2r_p\cos\alpha\), so \(\alpha<\pi/2\). For two arrows \(p\to y\to z\) with angles \(\alpha,\beta\), respectively, \(2\beta>\alpha\). Normalise \(x=0\), \(y=e^{i\beta}\), \(z=2\cos\beta\), \(p=e^{i(\beta+\alpha)}/(2\cos\alpha)\). The two headings for \(z,y,p\) in that order are \(\pi-\beta\) and \(\pi+\beta-\alpha\), so the inequality follows from the positive turn.

The rank and crossing tests admit an exact integer check on finite polygons in check_bracketed.py. The script is a consistency test of the formulas. It has no role in proving a universal inequality.
