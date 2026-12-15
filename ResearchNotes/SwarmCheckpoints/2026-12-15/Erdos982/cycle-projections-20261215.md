# Two distance lists, exterior turn and rational ranks

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. These are all-order restrictions, extending rank-cycles-20261215.md and crossing-ties-20261215.md. They do not give an unrestricted solution.

Throughout \(P\) is a strictly convex set of \(n\) vertices. Put \(D_{ij}=|i-j|^2\) and use \(d_p\) for the number of distinct positive distances at the vertex \(p\). For two pins \(p,q\) and a target set disjoint from them, form the bipartite incidence graph of the two lists. Its vertices on either side are the distance values occurring in that list. A target contributes an edge between the two values it has at the pins. Parallel edges are permitted.

## 1. A forest on an arc of bounded turn

Let \(S\) be the open boundary arc of targets from \(q\) to \(p\) counterclockwise. Thus the order is \(p,q,S\), with any vertices from \(p\) to \(q\) omitted. Let \(\Theta\) denote the sum of the original exterior turns at the vertices of \(S\). Define \(\gamma_x=\angle pxq\) for \(x\in S\).

Every cycle in this graph contains an edge \(x\) with
\[
                      \Theta>\pi+\gamma_x .                        \tag{1}
\]
Thus the subgraph on the targets with \(\gamma_x\ge\Theta-\pi\) is a forest. In particular **the full graph is a forest whenever \(\Theta\le\pi\)**. For any pair of pins at least one of its two open arcs has this property. If the arc contains \(t>0\) targets and the graph is a forest, the two lists use at least \(t+1\) values in total. More precisely their sum equals \(t\) plus the number of components on occupied values.

To prove (1), the quantities \(|qx|-|px|\) increase strictly with \(x\) along \(S\). For \(y\) before \(z\), the diagonals of \(p,q,y,z\) have strictly larger sum than the opposite sides \(qy,pz\). Thus the two lists together distinguish the targets, excluding parallel edges. Choose on a cycle an edge \(x\) minimizing the sum of the two distances. Its two cycle neighbours, at one list and the other, strictly increase the other distance. Thus there are \(y,x,z\) in that order with
\[
                         |qy|=|qx|,\qquad |pz|=|px|.
\]
Write \(\alpha=\angle xpz,\ \beta=\angle xqy\). The rays at \(x\) towards \(z,p,q,y\) are in that order in an open half-plane. Therefore
\[
 \pi>\angle zxy=(\pi-\alpha)/2+\gamma_x+(\pi-\beta)/2,
 \qquad \alpha+\beta>2\gamma_x .
\]
It follows that
\[
            \angle qpz+\angle pqy
             =\pi-\gamma_x+\alpha+\beta>\pi+\gamma_x.              \tag{2}
\]
In the polygon consisting of \(p,q,S\), the sum of the interior angles at \(p,q\) equals \(\Theta\), by total turning. Each angle on the left of (2) is bounded above by the corresponding one of these two interior angles. This proves (1). In particular (2) uses the directions of the chords \(qy,zp\). It does not give a lower bound for just the original vertex turns from \(y\) through \(z\) with the end chords omitted.

If every pin fails the floor bound, an adjacent pair would have at most \(2\lfloor n/2\rfloor-2\le n-2\) vertices in its graph on the other \(n-2\) targets. This graph must have a cycle. Thus every boundary edge \(pq\) has an opposite target with
\[
                \tau_p+\tau_q+\gamma_x<\pi
\]
where \(\tau_i\) are exterior turns. In particular no two consecutive exterior turns sum to \(\pi\) or more.

## 2. Signed sums from cycles

Take all \(n-2\) other targets for a pair of pins, on both sides if applicable. Write \(W_{pq}\) for the space over a real subfield \(K\) of weights \(w\) on the vertices, zero at \(p,q\), summing to zero within each class at each of the two pins. This is the circulation space of the bipartite incidence graph. It is spanned by alternating signs on even cycles, with a double edge giving the vector supported on the two corresponding targets with signs \(+1,-1\). A spanning forest plus one edge at a time gives a basis. With \(c\) the number of components and \(e_p(q)\) the indicator that \(pq\) is a singleton at \(p\), it has dimension
\[
       n-2-d_p-d_q+e_p(q)+e_q(p)+c .
\]
For \(n\ge3\) this is positive for every pair if all pins fail.

For \(w\in W_{pq}\), let \(a_w=\sum_i w_i i\), where \(i\) denotes the point vector, and \(F_w(r)=\sum_i w_i |r-i|^2\). The total weight is zero and \(F_w(p)=F_w(q)=0\), so
\[
             a_w\cdot(q-p)=0,\qquad
             F_w(r)=-2a_w\cdot(r-p).                               \tag{3}
\]
Consequently a cycle gives either zero at every pin or a strict sign on each open arc, opposite for opposite arcs. For an adjacent pair it must have one weak sign on all other pins. In the zero case the coefficients give a vanishing linear combination of \((1,i,|i|^2)\). This case cannot be discarded in general.

A check of one purely ordinal obstruction follows from (3). On an alternating cycle compare the two equally large sorted lists of distances from another vertex \(r\) to the positive and negative targets, including a zero if appropriate. Strict componentwise dominance (weak at every position and strict somewhere) determines the sign of \(F_w(r)\). Two vertices on the same open arc cannot give opposite strict dominances, and two on opposite arcs cannot give the same strict dominance.

## 3. A strict four-cycle sign

Let \(x_{ij}\), \(i,j=1,2\), be four distinct targets on a single open arc from \(q\) to \(p\), with squared distances \(A_i\) to \(p\) and \(B_j\) to \(q\), where \(A_1<A_2\) and \(B_1<B_2\). Both pairs of values occur in all four combinations. Then for **every** vertex \(r\) on that arc,
\[
      D_{r,x_{11}}+D_{r,x_{22}}
                 < D_{r,x_{12}}+D_{r,x_{21}}.                      \tag{4}
\]
There is strict reversal on the other open arc, and equality at \(p,q\).

In coordinates \(p=(0,0), q=(L,0)\) with \(S\) above the horizontal line, the first coordinate is \(X_{ij}=(A_i-B_j+L^2)/(2L)\). Thus \(X_{21}\) is largest and \(X_{12}\) smallest. In the arc order, \(x_{21}\) occurs first and \(x_{12}\) last by strict increase of \(|qx|-|px|\). By strict convexity both other points are strictly above the line \(x_{21}x_{12}\), since the directed chord goes from right to left and the intervening arc is on its right. Also
\(X_{11}+X_{22}=X_{12}+X_{21}\). Subtracting the heights of the chord at these abscissae gives \(Y_{11}+Y_{22}>Y_{12}+Y_{21}\). Apply (3) with signs \(+,-,-,+\) in row order to obtain (4). This demonstration uses the real geometry of the original polygon.

## 4. Common lengths and perpendicular directions over a field

Let \(L_K\) be the \(K\)-span of all vertex differences in the plane, \(t=\dim_K L_K\), \(h_{pq}=\dim_K(L_K\cap(q-p)^\perp)\). Part 2 yields
\[
        h_{pq}\ge \dim W_{pq}-k_{pq}+\epsilon_{pq},                 \tag{5}
\]
where \(k_{pq}\) is the dimension of the space of all dependencies over \(K\) among the lifted targets \((1,i,|i|^2)\) excluding \(p,q\). One can take \(\epsilon_{pq}=1\) if some pin \(r\) ties \(p,q\) and \(p+q-2r\) is outside the span of the differences of the other targets. Otherwise take zero. Indeed the kernel of \(w\mapsto a_w\) on \(W_{pq}\) is contained in that dependency space, and the extra vector is perpendicular and independent when present.

A second test uses actual common lengths across the pins. Let \(u_{pq}\) be the number of distinct positive lengths in their union. Form a graph on these values and zero, **identifying** values that occur at both pins. For every vertex \(i\), including the two pins, include the oriented edge from \(|pi|\) to \(|qi|\). Write \(c^*_{pq}\) for its number of components. Then
\[
                        t-h_{pq}\le u_{pq}+1-c^*_{pq}.              \tag{6}
\]
Indeed the projection of an arbitrary difference onto \(q-p\) is up to the factor two a difference of two terms of the form \(D_{pi}-D_{qi}\). These terms lie in the image of the incidence space on the value labels, with each formal label evaluated at its square. The incidence rank is \(u_{pq}+1-c^*_{pq}\). The projection image has dimension \(t-h_{pq}\), as claimed.

As an illustration, if the vertices are affinely independent over \(K\) (so \(t=n-1\)) in a maximum failure, (6) requires
\[
 h_{pq}\ge |\mathcal D_p\cap\mathcal D_q|+c^*_{pq}+(n\bmod2),
\]
where \(\mathcal D_p,\mathcal D_q\) are the two sets of distinct positive distances. In particular every chord must have at least two independent perpendicular vectors in \(L_K\). Two nonparallel chords have disjoint perpendicular spaces except for zero, so the two lower bounds add to at most \(t\). For example at even order two pairs of pins with identical lists of positive values within each pair must be parallel, since either pair would have \(h_{pq}\ge t-(n/2-1)=n/2\). In general \(t=n-1\) cannot be assumed.

## 5. Scope

Run `python3 -B check_cycle_projections.py` for controls of the forest, sign and rank inequalities. The structure does not exclude general cases with few ordinary lengths in common, many rational dependencies, or cycles involving both arcs.
