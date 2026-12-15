# Distance tables that defeat several planar relaxations

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working note, 15 December 2026. This is a limitation on potential proof methods for [Erdős 982](https://www.erdosproblems.com/982). These are **not counterexamples**. A configuration in the plane cannot realise even the prescribed pattern of ties.

## 1. Construction

For every \(n=2m\ge222\) with \(m\) odd, label abstract vertices by \(\mathbb Z/n\mathbb Z\) and use the smaller cyclic step \(k=k(i,j)\). Set \(u_i=12(i\bmod2)\), \(f(k)=k(n+1-k)\). Use the distances
\[
 d(i,i)=0,\qquad d(i,j)= n+f(k)+u_i+u_j \quad (i\ne j). \tag{1}
\]
Each row has exactly \(m-1\) distinct positive entries. In fact the values depend on \(k=1,\ldots,m\) at each pin, and
\[
 f(m-s)=m(m+1)-s(s+1).
\]
A collision between different steps requires \(s(s+1)-t(t+1)=12\) with \(s>t\ge0\). The factorisation \((s-t)(s+t+1)=12\) gives exactly \((6,5),(3,0)\). At even pins the first pair collides, and at odd pins the second does. Thus the only classes above size two are one four-member class at each even pin and one triple at each odd pin.

The farthest vertices are all odd. An even pin has its unique opposite vertex as farthest. An odd pin has both vertices at step \(m-1\) as farthest. This accounts for half the full vertex set as inactive, consistent with the necessary bound in uniform-20261215.md.

## 2. Order and elementary geometric tests

**Strict quadrilateral inequalities.** Extend \(f\) symmetrically on the full sequence \(0,\ldots,n\), by \(f(k)=f(n-k)\) for \(k>m\). The sequence is strictly concave, including at \(m\). Thus for any four distinct cyclic vertices the two diagonals have larger total length than either opposite pair of sides. Indeed, writing their positive successive arc steps \(a,b,c,d\), strict concavity gives
\[
 f(a+b)+f(b+c)>f(b)+f(a+b+c)=f(b)+f(d).
\]
Both arguments on the left are strictly inside the interval with endpoints \(b,a+b+c\) and the two sums of arguments agree. Rotate cyclically for the other pair. All added vertex terms cancel. Consequently strict monotonicity of comparisons on either side of a chord holds as well.

**Middle angles.** In any class of size at least three order the targets cyclically from the pin, and take three of them \(a,x,b\) in that order. The angle at the middle in the Euclidean realisation below is obtuse. Indeed the successive steps \(i,j\) between these targets satisfy \(i+j\le12\), \(ij\ge10\) for the four-member class and \(i=j=3\) for the triple. The distance at step \(k\le12\) is between \(n(k+1)-k(k-1)\) and \(n(k+1)+24\). For the four-member class,
\[
 d(a,b)^2-d(a,x)^2-d(x,b)^2\ge
 19n^2-4104n-1152>0.
\]
Here the coefficient of \(n^2\) is at least \(2ij-1=19\) in the smallest case, and the linear loss is bounded by \(2(13)(132)+48(14)\). For the triple the lower bound \(17n^2-(2(7)(30)+48(8))n-1152>0\) suffices. The separate companion sets for any fixed middle target are disjoint. Only an even vertex can be a middle. At such a vertex the relative companion offsets are \( \{-1,10,11\}, \{1,-10,-11\}, \{-3,3\}\), up to exchanging the first two sets.

**Short chains and the rank constraints in ranks.py.** At each pin the distances strictly increase in either direction through step \(m-6\), since the successive increments of \(f\) before that step exceed 12. Split the indices by three support labels into arcs whose sizes differ by at most one. The sizes are all strictly below \(m-6\). On each arc the strict chain comparisons hold. For any support label \(o\), each target strictly between the other two supports on the arc avoiding \(o\) has larger distance from \(o\) than at least one of the other supports. Indeed on the shorter-step portions this follows by strict increase, and all steps beyond \(m-6\) have values strictly above the values at the supports. Consequently the clauses marked C and R in ranks.py hold. The comparison monotonicity from the quadrilateral inequalities gives B and P. In detail, for \(o,p,x,y\) cyclic, \(d(o,x)\le d(o,y)\) implies \(d(p,x)<d(p,y)\) by the diagonal inequality, and reversal gives the other case of P. The comparisons in T concern three real edge lengths, so hold directly. All rows use the required rank range despite these constraints.

## 3. A Euclidean embedding of full affine dimension

Here we check that the obstruction persists even if the squared distance matrix is required to come from Euclidean space, provided the dimension is unspecified. In particular Ptolemy's inequalities also hold.

Let \(F_{ij}=f(k(i,j))\), \(U=\operatorname{diag}(u)\), \(S_{ij}=d(i,j)^2\). A superscript \(\circ2\) denotes entrywise squaring. For \(z\in\mathbb R^n\) with \(\sum z_i=0\), direct expansion gives
\[
 z^T S z=z^T(F^{\circ2}+2nF)z+4z^T U Fz
            +2(u^Tz)^2-\sum_i(n+2u_i)^2 z_i^2.\tag{2}
\]
The subtracted diagonal accounts for the zero distances on the diagonal.

For the nonzero Fourier modes \(j=1,\ldots,n-1\), put \(s=\sin(\pi j/n)\), \(\sigma=(-1)^j\). The corresponding eigenvalues are
\[
 \lambda_j(F)=-\frac{n+1-\sigma}{2s^2},\qquad
 \lambda_j(F^{\circ2})=
 \frac{n+1+(m^2+m-1)\sigma}{s^2}
 -\frac{3(n+1-\sigma)}{2s^4}. \tag{3}
\]
One verification uses the cyclic second difference \(\Delta a_i=a_{i+1}+a_{i-1}-2a_i\), whose Fourier multiplier is \(-4s^2\). With \(k_i=\min(i,n-i)\), \(g_i=i(n-i)=k_i(n-k_i)\) for \(0\le i<n\), the defining row of \(F\) is \(g+k\) and that of \(F^{\circ2}\) is \(g^2+(2n+1)k^2-2k^3\). The identities used are
\[
 \begin{array}{ll}
 \Delta g=-2+2n\delta_0, &\Delta k=2\delta_0-2\delta_m,\\
 \Delta(g^2)=2n^2+2-12g-4n\delta_0,&
 \Delta(k^2)=2-4m\delta_m,\\
 \Delta(k^3)=6k+2\delta_0-(6m^2+2)\delta_m .
 \end{array}
\]
Here \(\delta_i\) denotes a unit mass at index \(i\). These formulas give (3) immediately since constants vanish on the nonzero modes.

For a unitary Fourier transform write \(X=\|z\|_2\) and \(Y^2=\sum_{j\ne0}|\widehat z_j|^2/\sin^4(\pi j/n)\). By (3),
\[
 z^T(F^{\circ2}+2nF)z\le-3nY^2/2,\qquad
 \|Fz\|_2\le(n+2)Y/2.
\]
For the first, the coefficient of \(1/s^2\) is at most \(n+m^2+m-n^2<0\). Also \(U=6I-6\operatorname{diag}((-1)^i)\), so \(4z^TU Fz\le24X\|Fz\|_2\) because \(z^TFz\le0\). Since \(u^Tz=-6\sum_i(-1)^iz_i\), (2) yields
\[
 z^T S z \le -\tfrac32 nY^2+12(n+2)XY-(n^2-72n)X^2<0
\]
for nonzero \(z\), as \(36(n+2)^2<(3n/2)(n^2-72n)\) for \(n\ge222\).

Thus the Gram matrix \(G_{ij}=(S_{i0}+S_{j0}-S_{ij})/2\), \(1\le i,j<n\), is positive definite by taking \(z_0=-\sum_{i\ne0}z_i\). It realises exactly (1) in Euclidean dimension \(n-1\), and no lower dimension is possible.

## 4. The equality pattern also excludes a convex planar lift

The full rank by itself excludes these numerical lengths in the plane. More is true. Every pin in the pattern ties its two immediate neighbours and its two neighbours at step 2. In a strictly convex planar realisation all sides would have a common length. The lengths of two-step chords would have period two, hence the positive exterior turns would be periodic of period two by the formula \(2\ell\cos(\theta/2)\) for a two-edge chord. Two steps thus rotate edge directions by \(2\pi/m\), since the exterior turns sum to \(2\pi\). A single orientation-preserving plane isometry taking the first directed edge to the third maps every vertex to the vertex two steps later. Its nonzero rotation angle makes it a rotation of order \(m\). This gives two regular orbits. The elementary two-orbit argument in rotation.md, Section 1, proves the half bound in that case, contradicting the imposed \(m-1\) levels.

Thus a dimension-sensitive condition or a further planar comparison is indispensable for these relaxations. The construction leaves the actual conjecture unresolved.
