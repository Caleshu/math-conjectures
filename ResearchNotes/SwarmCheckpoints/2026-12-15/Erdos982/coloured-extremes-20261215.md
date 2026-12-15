# Different-colour extremes in a reflected polygon

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft of 15 December 2026 for [Erdős problem 982](https://www.erdosproblems.com/982). This resolves the two-relation case left in reflected-widths-20261215.md. The geometric assertion does not assume an arithmetic restriction, a distance bound, or a limit on the number of colours. No conclusion for arbitrary polygons is claimed here.

## 1. A coloured theorem

**Theorem.** Let the vertices of a strictly convex polygon consist of \(P_i=(x_i,t_i)\), with \(x_i>0\) and the \(t_i\) strictly increasing, and their mirrors \(P_i'=(-x_i,t_i)\). Give each mirror pair a colour. Use at least two colours. For some right-hand pin \(P_i\), among all vertices of colours different from its own, either its nearest neighbour or its farthest neighbour is unique.

One may pass to any subfamily of mirror pairs before applying this statement. In particular other vertices on the axis do not affect the assertion about the selected pairs.

Write
\[
     L_{ij}=(x_i-x_j)^2+(t_i-t_j)^2,\qquad
     U_{ij}=(x_i+x_j)^2+(t_i-t_j)^2.
\]
Only pairs of different colours, called cross pairs, are used in this section and §§2–4. Since \(L_{ij}<U_{ij}\), the question concerns the minimum of \(L\) and the maximum of \(U\) in each restricted row. Assume for a contradiction that both extrema are repeated in every such row.

We use two strict comparisons. The points on the right chain have strictly concave widths as functions of height. Indeed each is the rightmost hull point at that height by extremality and reflection, and no three are collinear. Also for \(i<h,\ j<l\),
\[
          \sqrt{U_{ij}}+\sqrt{U_{hl}} <
          \sqrt{U_{il}}+\sqrt{U_{hj}}.                               \tag{1}
\]
The terms on the right are the diagonals of a convex quadrilateral, whose sum exceeds either opposite-side sum. The comparison holds without any colour conditions. In particular, if a fixed set of \(q\) left targets gives a repeated maximum in each of \(p\) right rows, then \(p\le q-1\). The maximizing target indices in successive rows move down in the order, with at most shared endpoints of their ranges, and every row uses at least one gap.

## 2. A short cycle gives a narrow strip

Scale the shortest cross distance to 1. Consider the graph of the right-hand cross pairs at distance 1. At every nonisolated vertex there are at least two neighbours, by the minimum hypothesis. Two edges cannot cross. Indeed if \(ac,bd\) cross at length 1, a side in each of the pairs \(\{ab,cd\},\{bc,da\}\) is shorter than 1. Those two short sides are monochromatic, forcing a monochromatic diagonal. Thus some simple cycle exists and runs in convex order on its vertices. Its sides all have length 1.

List this cycle by increasing height. Its closing side joins its two endpoints, so the total rise \(H\) on its remaining edges is at most 1. Write the increments of the remaining edges as
\[
       (\epsilon_j\sqrt{1-h_j^2},h_j),\qquad h_j>0,\quad
       \epsilon_j\in\{1,-1\},\qquad\sum h_j=H .
\]
There are at least two such edges, so each \(h_j<1\). There are equally many signs of each kind. In fact strict convexity of \(f(u)=1-\sqrt{1-u^2}\) on \([0,1]\) with \(f(0)=0\) gives \(\sum f(h_j)< f(H)\). Hence
\[
       \left|\sum\epsilon_j\right|
           \le\sqrt{1-H^2}+\sum f(h_j)<1.
\]
By strict concavity of width all the positive signs precede the negative ones. Let \(X\) be their meeting vertex, \(A\) the last vertex before it and \(B\) the first after it.

The distance \(AB\) is at most 1. To see this, start with the two central increments and add one increment of each sign at a time, working outwards. At any stage let the current displacement be \((s,h)\). Since the signs are balanced, \(|s|\le\sum f(h_j)\le h\) for the current terms. A new pair contributes \((e,g)\), with \(|e|\le g,\ g>0\) for the same reason. The increase of squared norm is at least \(2hg+g^2-2|s||e|\ge g^2>0\). The final norm is 1, proving the assertion also for a triangular cycle.

Translate vertically and, if needed, reverse the height direction. Put
\[
  X=(r,0),\quad A=(a,-\sin\alpha),\quad B=(b,\sin\beta),\qquad
  a=r-\cos\alpha,\quad b=r-\cos\beta,\qquad 0<\alpha\le\beta<\pi/2.
\]
The angle \(AXB\) is \(\alpha+\beta\), so \(AB\le1\) implies
\[
 \alpha+\beta\le\pi/3,\quad r>\cos\alpha\ge\sqrt3/2,\quad
 0<a\le b<r,\qquad h:=\sin\alpha+\sin\beta\le1.                    \tag{2}
\]
The colours of \(A\) and \(B\) each differ from that of \(X\). We do not require them to differ from each other.

## 3. The strip cannot contain two colours

Let \(I\) consist of **all** right vertices with heights strictly between those of \(A\) and \(B\), including \(X\). Each \(Z\in I\setminus\{X\}\) has \(x_Z>r\). For example on the portion from \(X\) to \(B\), strict concavity gives \(x_Z>b\). If \(x_Z\le r\), the point lies in the rectangle with opposite corners \(X,B\) and its height is strictly intermediate. Thus \(ZX,ZB<1\), impossible because \(X,B\) have different colours. The other portion is identical. By concavity no such extra vertices can occur on both portions. Hence the entire height range of \(I\) has length at most \(\sin\beta<\sqrt3/2\).

If \(j,k\in I\) have different colours then \(|x_j-x_k|>1/2\), by their distance of at least 1. For any \(i\in I\), if \(x_j>x_k\) then \(U_{ij}>U_{ik}\). The horizontal squared difference is
\[
      (x_j-x_k)(2x_i+x_j+x_k)>2r,
\]
and the vertical squared terms differ by less than \(3/4\).

For any \(i\in I\), every \(z\) outside \(I\), including \(A,B\), satisfies
\[
                        U_{iz}<(x_i+r)^2 .                           \tag{3}
\]
Indeed on the side beyond \(B\), write \(\tau=b-x_z\in[0,b]\). By concavity, \(t_z-t_B\le\tau\tan\beta\). Therefore
\[
             U_{iz}\le(x_i+b-\tau)^2+(h+\tau\tan\beta)^2 .
\]
It suffices to bound both endpoints of this convex quadratic. At 0 the horizontal saving is \(2(x_i+r)\cos\beta-\cos^2\beta>1\), since \(x_i+r\ge2r>\sqrt3\) and \(1/2<\cos\beta\le1\). At \(b\) we use
\[
 h+b\tan\beta=\sin\alpha+r\tan\beta
      < r(\tan\alpha+\tan\beta)\le \sqrt3\,r ,
\]
and \(x_i^2+3r^2\le(x_i+r)^2\). The tangent sum bound follows from \(\alpha+\beta\le\pi/3\). On the side beyond \(A\) the same two endpoint bounds hold, since \(\sin\beta+r\tan\alpha<r(\tan\beta+\tan\alpha)\). This proves (3).

Suppose now that there are at least two colours in \(I\). Call the colour of a widest vertex there \(C\), and that of a widest vertex of the other colours there \(D\). Ties in these choices have the same colour by the horizontal separation. For every pin of colour \(C\) in \(I\) the maximum over cross pairs must be attained in colour \(D\) within \(I\), by the strict comparison and (3). For pins of colour \(D\) there it must be attained in \(C\) within \(I\). Write \(c,d\) for the sizes of these two colour groups in \(I\). The repeated-maximum hypothesis and (1) give \(c\le d-1,\ d\le c-1\), a contradiction.

## 4. The remaining colour

Every vertex of \(I\) now has the colour of \(X\). For an extra \(Z\) there, any target below \(A\) is farther from \(Z\) than \(A\), by both horizontal and vertical separation, and any target above \(B\) is farther than \(B\). Both \(A,B\) are of other colours. The minimum hypothesis forces \(ZA=ZB\). The perpendicular bisector of \(AB\) already contains \(X\), and both \(X,Z\) are strictly on the right side of the line \(AB\) by concavity. Two different points on this half of the bisector cannot both be vertices, since the nearer one to \(AB\) lies inside the triangle made by \(A,B\) and the other. Thus \(I\) consists just of \(X\).

Finally for pin \(B\), the value \(U_{BX}=4rb+1\) is larger than all the \(U_{Bz}\) with \(z\notin I\). On the side above \(B\) the bound \((2b-\tau)^2+\tau^2\tan^2\beta\le4b^2\) follows by convexity on \([0,b]\) and \(\beta<\pi/3\). On the side at or below \(A\), the endpoint bounds as in (3) are
\[
       (a+b)^2+h^2\le4b^2+1,\qquad
       b^2+(h+a\tan\alpha)^2\le 1+4b^2/3+2b/\sqrt3.
\]
Both are strictly smaller than \(1+4rb\) by (2). Thus there is a unique cross maximum at \(B\), attained at the mirror of \(X\). This is the final contradiction.

## 5. Application to the width relations

Return to a reflection-invariant strictly convex polygon with \(m\) pairs and \(k=0,1,2\) axial vertices. Choose the axis vertical. Let \(G_i\) have one directed edge for each pair \(j\), from \(L_{ij}\) to \(U_{ij}\), using actual squared values as vertices. Let \(C_i\) be the space of circulations, regarded as vectors on the \(m\) edges, and
\[
      W=\{w\in\mathbb Q^m:\sum_j x_j w_j=0\}.
\]
Each \(C_i\subseteq W\) by summing the edge differences \(4x_i x_j\). Its \(i\)-th coordinate vanishes since zero is a leaf. Write \(V\) for the span of all the \(C_i\). We can use complexifications of these rational spaces as well.

**Rank-two obstruction.** There do not exist independent vectors \(u,v\in\mathbb C^m\) with
\[
                        u_i v-v_i u\in C_i\otimes\mathbb C
                           \quad\text{for every }i.                   \tag{4}
\]
Indeed retain the indices with \((u_i,v_i)\ne(0,0)\) and give them projective colours \([u_i:v_i]\). There are at least two colours. The support of the displayed circulation at a retained pin consists exactly of the retained indices of all other colours. In this support the smallest \(L\) can occur only at lower ends of the edges and the largest \(U\) only at upper ends. Conservation forces each to be repeated, contradicting the theorem. This proof even works for an arbitrary coefficient field, using the corresponding kernel of the integer incidence matrix.

**Corollary.** Suppose \(k\le1\) and
\[
                    \dim V\le 2 .
\]
Then some vertex sees at least \(\lfloor n/2\rfloor\) distinct positive distances. In particular this holds whenever the \(m\) half-widths span at least \(m-2\) rational dimensions, with no further restriction on products or moments.

Indeed in a failure every off-axis pin has at most \(m-1\) positive levels. Then \(G_i\) has \(m\) edges and at most \(m\) vertices including zero, so \(\dim C_i\ge1\). The span \(V\) cannot have dimension 0 or 1, because every \(C_i\) vanishes at its own coordinate. If \(u,v\) form a basis in dimension 2, then whenever \((u_i,v_i)\ne(0,0)\), \(C_i\) must equal the full one-dimensional subspace of \(V\) vanishing there. This gives (4) at all indices, impossible.

The same proof applies to the span of one arbitrarily chosen nonzero circulation at each pin. Thus a failure with \(k\le1\) requires at least three independent choices in every such list.

## 6. A simultaneous bound

For any complex linear space \(H\le\mathbb C^m\) of dimension \(s\ge2\), let \(J\) consist of the indices where evaluation on \(H\) is nonzero, and write \(C_i\) for the complexified spaces. Then
\[
                   \sum_{i\in J}(s-1-\dim(H\cap C_i))\ge 2s-3.      \tag{5}
\]
In fact on \(\bigwedge^2 H\) the map \(u\wedge v\mapsto u_i v-v_i u\) has image the \((s-1)\)-dimensional kernel of evaluation at \(i\) for \(i\in J\), and zero image otherwise. Requiring its values to belong to \(C_i\) costs \(s-1-\dim(H\cap C_i)\) homogeneous linear equations. The Grassmannian of two-planes in \(H\), in its Plücker embedding, has dimension \(2(s-2)\) and consists of the projective classes of nonzero decomposable two-vectors. If there were at most \(2(s-2)\) equations in total, their projective intersection with this Grassmannian would be nonempty by the projective dimension theorem over \(\mathbb C\). This would contradict (4).

For example take \(H=V\otimes\mathbb C\) of dimension three in a possible failure with \(k\le1\). At least three active indices must have just one independent circulation. Their three conditions on \(\bigwedge^2 H\) jointly have rank three, since every two-vector in dimension three is decomposable. Here the statement about rank concerns the full set of conditions from active indices. The argument leaves higher dimensions and the general two-axial-vertex problem unresolved.

## Reproduction

Use python3 -B check_coloured_extremes.py for exact finite controls on the geometric comparisons and the rank condition. The proof does not depend on numerical enumeration. The two alternatives in the theorem are both needed. Three colours at \((1,\pm\sqrt3/2),(3/2,0)\) with their same-colour mirrors have both farthest cross distances tied at every pin. Replacing \(3/2\) by \(5/2\) makes the three right vertices equilateral, giving ties at the nearest cross distances. The checker also constructs longer equilateral cycles with paired interior colours.
