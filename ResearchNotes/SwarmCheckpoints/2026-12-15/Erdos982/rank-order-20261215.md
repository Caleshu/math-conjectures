# From best distance ranks to two monotone lists

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft for [Erdős #982](https://www.erdosproblems.com/982), 15 December 2026. The main inequality below is elementary, quantitative and holds at every order. Its use to deduce a positive density of bad ranks in a hypothetical counterexample also invokes the separate finite ordered-matching theorem, with its analytic dependency. This does not settle the question without restrictions.

Let \(P\) be \(n\ge3\) points in strictly convex position, in boundary order, and \(K\) their convex hull. Write \(d(p,x)\) for distance, \(D_p\) for the number of distinct positive distances at vertex \(p\), \(T=\sum D_p,\ E=\binom n2\). At each pin \(p\), start the target list immediately after \(p\). Let \(b_p\) be the minimum number of deletions needed for a strictly increasing list followed by a strictly decreasing list. There is no comparison required across the split. Put
\[
 H=\sum_{x\in P}h_x,\qquad h_x=\min_{t\in K}\#\{y\in P:d(t,y)>d(t,x)\},
 \qquad \eta_p=(2D_p-(n-1))_+ .
\]
We will use a discrete version \(H_*\le H\) in §1.

**Theorem.**
\[
 \begin{split}
      2(E-T)&\le H_*\le H,\\
      \sum_p b_p&\le n+8224\big(3H_*+2n+\sum_p\eta_p\big).          \tag{1}
 \end{split}
\]
If \(T\le E\) one has also \(\sum_p\eta_p\le H_*+n\). In particular in any failure of the maximum conjecture
\[
                       \sum_p b_p\le42000 H_* .                   \tag{2}
\]
Indeed \(H_*\ge2(E-T)\ge n\) and every \(\eta_p=0\) in that case.

The implication of (2) and the theorem in ordered-density-20261215.md is
\[
               \boxed{\, H\ge H_*>2\cdot10^{-53} n^2 \,}          \tag{3}
\]
in a hypothetical counterexample. In particular more than \(10^{-53}n\) different vertices would each have **more than \(10^{-53}n\) strictly farther competitors from every viewpoint in the closed polygon**. Otherwise the sum would be at most \(2\cdot10^{-53}n^2\). This increases the necessary depth beyond just being inactive in the farthest-point diagram. The earlier count of inactive vertices in uniform-20261215.md has a much better numerical constant for inactivity alone.

## 1. A discrete rank and the first inequality

For a fixed target \(x\) cut the boundary circle at \(x\), giving it coordinates \(0\) to \(n\) with the vertices at integers and \(x\) at both ends. For any \(y\ne x\) let
\[
 L_y=\max\{p<y:d(p,y)\ge d(p,x)\},\qquad
 R_y=\min\{p>y:d(p,y)\ge d(p,x)\}
\]
over the integer coordinates, including \(0,n\). Use the closed intervals \(J_y=[L_y,R_y]\). On the continuous boundary \(d(t,y)\le d(t,x)\) describes a closed interval containing \(y\), cut out by a perpendicular bisector which separates \(x,y\). The two ends are rounded **outward** to the neighbouring integer positions to obtain \(J_y\), with no movement when an end is already a vertex. Put
\[
        h_x^*=\min_{t=1,\ldots,n-1}\#\{y\ne x:t\notin J_y\},
              \qquad H_*=\sum_x h_x^* .
\]
The minimum includes the same value as allowing arbitrary real \(0\le t\le n\) because the ends are integers and each \(J_y\) contains its own internal label. In particular \(h_x^*\le h_x\). Indeed a point of \(K\) satisfying any subcollection of the original half-plane inequalities can be replaced by a boundary point, extending the ray from \(x\) since \(x\) lies strictly outside every one of those half-planes.

As in rank-cycles-20261215.md, \(h_x^*\) equals the maximum number of disjoint pairs of targets \(y,z\) with \(J_y\cap J_z=\varnothing\), with no label used twice. Any such incompatible pair makes \(\angle yxz>\pi/2\), since otherwise the midpoint of \(yz\) would satisfy both half-plane inequalities and extension to the boundary would give a common point. Hence the graph of incompatible pairs is bipartite, splitting the sector of width less than \(\pi\) at \(x\) into its two halves. A set of intervals with pairwise intersections has a common point. The minimum vertex cover therefore has size \(h_x^*\). The result follows by the bipartite matching theorem.

Here is the short proof of \(2(E-T)\le H_*\). At each oriented boundary edge \(p,q\), make a bipartite graph whose vertices are the two lists of distinct distances from \(p,q\) on the remaining \(n-2\) targets. Each target joins its two values. The ordered differences \(d(q,x)-d(p,x)\) are strictly increasing over the targets in order after \(q\), by the strict diagonal inequality. In any cycle, a target \(x\) with least sum of the two distance values has a later equal target \(z\) at \(p\) and an earlier equal one \(y\) at \(q\). Indeed its neighbours on the cycle have larger values in their nonshared row. The order is \(p,q,y,x,z\). Call all such targets with both companions marked. After removing all marks the graph is a forest, so the number of marks is at least \(n-1-D_p-D_q\).

At a common marked target \(x\) the order cut at \(x\) is \(x,z,p,q,y\). Thus \(R_z=p,\ L_y=q\) by the two equalities. This gives disjoint \(J_z,J_y\). Across the boundary edges marking \(x\), the chosen \(z\)'s are distinct by their right endpoints and likewise the \(y\)'s by their left endpoints. The two roles cannot overlap by the obtuse-angle property and their order in the sector at \(x\). So each \(x\) accounts for at most \(h_x^*\) marks. Summing proves the first inequality of (1).

## 2. A bound on individual ranks

For each \(x\) choose a minimizing integer \(t_x\ne x\) in §1, allowing different \(x\)'s to use the same vertex. Write
\[
       S_x=\{y:t_x\notin J_y\},\qquad
       c_x=|S_x|+\#\{y:x\in S_y\}.
\]
In particular \(\sum_x c_x=2H_*\).

In the target row of \(p\) lift a target to \(p<x<p+n\) and its own witness to \(x-n<t_x<x\). Omit \(x\) when \(t_x=p\). For the others assign type L when \(t_x<p\) and R when \(t_x>p\). The following implications are immediate from the interval ends in the cut at \(x\).
\[
\begin{array}{lll}
 x\text{ of type L},&p<y<x,\ d(p,y)\ge d(p,x)&\Longrightarrow y\in S_x,\\
 x\text{ of type R},&x<y<p+n,\ d(p,y)\ge d(p,x)&\Longrightarrow y\in S_x .
\end{array}                                                        \tag{4}
\]
For example in the first line \(L_y\ge p>t_x\) in the cut from \(x-n\) to \(x\). In the second use \(y-n<p<t_x\), so the right endpoint is at most \(p\).

Also omit \(x\) if it has an equality of the indicated kind in (4). Call the total number of omissions at \(p\) in this construction \(a_p\). Then
\[
                            \sum_p a_p\le n+H_* .                   \tag{5}
\]
In fact for each \(y\in S_x\) a tie can be charged at most once. The side of the cut relative to \(t_x\) determines whether the pin must be between \(t_x\) and \(y\) or between \(y\) and \(t_x\), with \(y\) respectively after or before \(t_x\) in the cut at \(x\). Only one of those two cases applies. On the specified boundary arc between \(x,y\) at most one vertex can lie on their perpendicular bisector. The other \(n\) charges allow all \(p=t_x\).

The surviving L targets all have distinct distances, and so do the surviving R targets. In particular \(2D_p\ge n-1-a_p\). If \(T\le E\), summing positive and negative parts of \(2D_p-(n-1)\) proves the claimed bound on \(\sum\eta_p\).

Let \(r_p(x)\) denote the increasing rank of \(d(p,x)\) among the **distinct positive** distances at \(p\), starting at 1. Write \(\rho(p,x)\) for the unsigned number of boundary steps between them. Extend both quantities by zero when \(x=p\). We claim
\[
            \boxed{\quad |r_p(x)-\rho(p,x)|\le a_p+\eta_p+c_x
                            \quad(p\ne t_x).\quad}                  \tag{6}
\]
This applies to targets omitted for an equality, too.

For \(x\ne p\) of type L put \(k=x-p\). Among the \(k-1\) preceding targets, all but at most \(a_p+c_x\) are surviving L targets strictly closer than \(x\). Indeed the omitted ones cost at most \(a_p\), any at least as far belong to \(S_x\) by (4), and a preceding R target strictly closer has \(x\in S_y\) by (4) at \(y\). Consequently \(r_p(x)\ge k-a_p-c_x\). In the other direction there are at least \(n-1-a_p-D_p\) surviving L targets, at most \(k\) of them through \(x\). Of the later ones at most \(c_x\) are no farther than \(x\), since then \(x\in S_y\). The later strictly farther ones all have distinct distances, giving
\[
                    r_p(x)\le k+a_p+c_x+2D_p-(n-1).
\]
Use \(k=p+n-x\) with the same argument in reverse for type R. This proves (6) if \(k=\rho(p,x)\). If \(k>n/2\), the lower estimate implies \(k\le D_p+a_p+c_x\). Thus
\[
     r_p(x)-\rho(p,x)\le D_p-(n-k)\le2D_p-n+a_p+c_x ,
\]
while the lower estimate with \(k\ge\rho(p,x)\) still suffices. This proves (6).

## 3. A planar comparison

Suppose distinct vertices occur in cyclic order \(L,x,R,p,q\) in either orientation. If
\[
                   d(p,x)\le d(p,R),\qquad d(q,L)>d(q,R),           \tag{7}
\]
there cannot be points \(u,u'\) with
\[
 \begin{split}
        d(u,p)&<d(u,R)<d(u,L)<d(u,q),\\
        d(u',q)&<d(u',L)<d(u',R)<d(u',p).
 \end{split}                                                       \tag{8}
\]
This is a special case of the obstruction in uniform-20261215.md. Place \(L,R\) on the horizontal axis with \(L\) on the left and \(x\) below. Both \(p,q\) are above. The second inequality of (7) makes \(q-L\) have positive horizontal component. The first gives
\[
                      (p-R)\cdot(R-x)\le-|R-x|^2/2<0 .
\]
The two vectors point upwards and the determinant of \(R-x,p-R\) is positive by convexity. Thus \(p-R\) has negative horizontal component. From (8), subtracting squared-distance comparisons gives \(u-u'\) positive dot product with \(R-L\) and \(p-R\), and negative dot product with \(q-L\). The first forces positive horizontal component, then the second positive vertical component, contradicting the third.

## 4. Deleting positions by translated tests

All positions in this section are cyclic, with indices modulo \(n\) and real test positions rounded as indicated. Put
\[
                        w_i=1+a_i+\eta_i+c_i .
\]
For an ordered pin and target \((p,x)\) put \(m=n/2\) (possibly nonintegral) and
\[
                A=\min(\rho(p,x),m-\rho(p,x)).
\]
The antipodal position, if a vertex, will automatically be deleted. Orient the indices, reversing if needed, so that relative to \(p=0\) the target \(x\) has index \(m+D\), \(0\le D<m\). Thus \(A=\min(D,m-D)\). For an exact antipode either orientation may be chosen consistently.

Test the following 16 positions. All of them, including their orientation, are translates by \(p\) of fixed positions once the original signed step from \(p\) to \(x\) is fixed.
\[
 \begin{array}{ll}
 p,\ x,\ L=x-\lfloor A/12\rfloor,\\
 \lfloor D/2\rfloor+j & (0\le j\le2),\\
 \lfloor3m/2+5D/8\rfloor+j & (0\le j\le4),\\
 \lfloor m/2+5D/8\rfloor+j & (0\le j\le4).
 \end{array}                                                       \tag{9}
\]
Delete \(x\) from the row of \(p\) if \(p=t_x\) or if **any** tested weight is larger than \(A/128\). In particular a surviving position has \(A\ge128\).

The total number of deletions is at most \(n+8224\sum_i w_i\). Indeed fix a tested vertex \(i\) and one of the 16 tests. The number of possible steps with \(A<128w_i\) is at most \(4\cdot128w_i+2\). These are the integer positions in the two windows about the pin and its antipode. For each signed step there is only one possible pin giving \(i\) in the specified test, by translation. Since \(w_i\ge1\), the bound follows by \(16\cdot514=8224\), also allowing the \(n\) cases \(p=t_x\). By (5),
\[
                         \sum_i w_i\le 2n+3H_*+\sum_i\eta_i .
\]

## 5. Monotonicity after the tests

Suppose two retained targets on one side give a violation, so orient as in (9) at the target \(x\) farther in index steps, and call the other \(R\). In these lifts
\[
        p=0,\quad x=m+D,\quad R=x+z<n,\qquad
        z>0,\quad d(p,x)\le d(p,R).
\]
The quantity \(A_R\) for \(R\) is at most \(A+z\). Applying (6) at \(p\) to these targets shows
\[
              z\le 2w_p+w_x+w_R\le(4A+z)/128,
                      \qquad z\le4A/127<A/31.                      \tag{10}
\]
Choose \(q\) from the three positions in the second row of (9), avoiding \(t_L,t_R\). Choose \(u,u'\) from the last two rows respectively, each avoiding the four witnesses \(t_p,t_q,t_L,t_R\). This is possible by the sizes of the lists. All chosen weights except possibly \(w_R\) are at most \(A/128\); for \(w_R\) the bound is \((1+1/31)A/128\). In particular any required comparison at \(q,u,u'\) involving the indicated targets follows from (6) if the signed difference of the two unsigned step counts is above \(A/28\) in the desired direction. Indeed the possible total error is at most \((4+1/31)A/128<A/28\).

At \(q\), both \(L,R\) are more than \(m\) forward steps away, since \(D/2-A/12-2>0\). Thus \(L\) is farther by \(R-L\ge\lfloor A/12\rfloor>A/28\) in unsigned step count. We get \(d(q,L)>d(q,R)\), as in (7). The order \(L,x,R,p,q\) holds since \(q<L\).

Here are the checks for (8). Before rounding, use the ideal positions
\[
         q_0=D/2,\quad u_0=3m/2+5D/8,\quad u'_0=m/2+5D/8 .
\]
They have unsigned step counts
\[
\begin{array}{c|ccc}
      &p&x&q_0\\\hline
 u_0 &|m/2-5D/8|&m/2-3D/8&m/2-D/8\\
 u'_0&\min(m/2+5D/8,3m/2-5D/8)&m/2+3D/8&m/2+D/8 .
\end{array}
\]
The successive separations in the first row, and in reverse in the second row, are at least \(\min(D/4,m-D)\ge A/4\). Replacing \(x\) by \(L\) or \(R\), and using the chosen \(q,u,u'\), costs at most \(A/12+10\) in any of these comparison gaps, by the triangle inequality on the index circle. Here the viewing position moves at most 4 steps, the comparison with \(q\) costs at most 2 more, and (10) bounds the rightward replacement of \(x\). The remaining margin is greater than \(A/28\), since \(A\ge128\).

Finally \(u\) views both \(R,L\) strictly backwards within a half-turn, and \(u'\) views them strictly forwards within a half-turn. Indeed before rounding the corresponding steps to \(x\) are between \(m/8\) and \(7m/8\), and \(A/12+4<m/8\) since \(m\ge2A\). Thus the gap \(R-L>A/28\) has the correct sign at each of \(u,u'\). All comparisons in (8) follow. This contradicts §3, proving strict monotonicity within each retained half-row.

The two halves give the two lists defining \(b_p\), and §4 proves (1). The proof of (1) uses no asymptotic passage and no separate algebraic rigidity proposition.

## 6. Remaining limitation

For very thin polygons with many vertices near almost straight sides, \(H_*\) can be quadratic. Ordering by exposure witnesses does not itself ensure the small rank hypothesis. Even where the coarser continuous ranks are used, the lower bound in (3) is an obstruction to a failure, not a contradiction. Its very small constant comes from the earlier rigidity threshold on long blocks of ordered matches.

See check_rank_order.py for exact tests of the discrete ranks, signed inequalities, translated counts, and rounded positions.
