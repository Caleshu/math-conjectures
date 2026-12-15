# Two adjacent pins suffice to measure the rank obstruction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private auxiliary proof, 15 December 2026. Use the notation of rank-order-20261215.md, §1. This concerns [Erdős 982](https://www.erdosproblems.com/982) and does not imply a general upper bound of subquadratic order.

## 1. A pair of adjacent comparisons

At \(x\) cut the indices from 0 to \(n\) as before. For \(1\le i<n\) let
\[
  P_i=\#\{z:0<z<i,\ d(i,z)\ge d(i,x)\},\qquad
  Q_i=\#\{y:i<y<n,\ d(i,y)\ge d(i,x)\}.
\]
Set \(P_0=Q_n=0\), and
\[
             f_x=\max_{1\le i\le n-2}\min(P_i,Q_{i+1}).
\]
Thus the count uses only the distance tables at successive polygon vertices. We have
\[
       f_x\le h_x^*=\min_{1\le t<n}(P_{t-1}+Q_{t+1})\le2f_x.
\]
Indeed \(P_i=\#\{z:R_z\le i\}\) and \(Q_i=\#\{y:L_y\ge i\}\), by the half-plane interval description. This proves the middle identity and shows \(P_i\) nondecreasing and \(Q_i\) nonincreasing. At a pair realizing the maximum, either \(t\le i\), costing at least \(Q_{i+1}\), or \(t>i\), costing at least \(P_i\). For the upper bound take the least \(t\) with \(P_t>f_x\), or \(t=n-1\) if there is none. Then \(P_{t-1},Q_{t+1}\le f_x\).

If \(f_x=k>0\), some edge \(p\to q\) and sets \(Z,Y\), each of size \(k\), have cyclic order
\[
                       x,\ Z,\ p,\ q,\ Y
\]
and satisfy
\[
 \begin{array}{ll}
  d(p,z)\ge d(p,x),&d(q,z)>d(q,x),\\
  d(q,y)\ge d(q,x),&d(p,y)>d(p,x)
 \end{array}
                     \qquad(z\in Z,\ y\in Y).
\]
The strict comparisons follow by the diagonal inequality. At every point of the open edge, **all \(2k\) competitors** are strictly farther than \(x\), by linear interpolation of differences of squares. Every pair \(z\in Z,y\in Y\) is incompatible for \(x\) in §1 of rank-order. Thus the angle at \(x\) between their rays is obtuse.

Consequently the proposed necessary condition \(H_*>2\cdot10^{-53}n^2\) for failure, with its stated analytic dependencies, implies that more than \(5\cdot10^{-54}n\) targets admit this configuration with \(k>5\cdot10^{-54}n\). This is just the preceding inequality summed over the targets.

## 2. A limitation

For \(k\ge12\) take the points
\[
       A_i=(i,i^2/(100k^2)),\qquad
       B_i=(i,1-i^2/(100k^2)),\quad 0\le i\le k.
\]
The lower strictly convex chain \(A_0,\ldots,A_k\) and the upper strictly concave chain \(B_k,\ldots,B_0\) form a strictly convex polygon. For \(k/3\le i\le2k/3\) use \(x=A_i,\ p=B_i,\ q=B_{i-1}\), with \(Z=\{A_{i+j}:3\le j\le\lfloor k/3\rfloor\}\) and \(Y=\{A_{i-j}:3\le j\le\lfloor k/3\rfloor\}\). Each \(z\) has horizontal separation at least 3 from \(p\) whereas \(d(p,x)\le1\). Each \(y\) has horizontal separation at least 2 from \(q\) whereas \(d(q,x)\le\sqrt2\). This shows \(f_x\ge\lfloor k/3\rfloor-2\) at a positive proportion of the targets and \(H_*=\Omega(n^2)\). These examples already satisfy the pinned-distance bound by their many different distances from \(A_0\). In fact \(A_0\) sees \(k\) different distances to \(A_1,\ldots,A_k\), and the distance to \(B_0\) is 1, strictly smaller than all of those.
