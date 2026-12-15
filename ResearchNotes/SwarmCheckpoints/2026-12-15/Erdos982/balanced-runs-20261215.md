# A bounded run of opposite balanced pins forces a global alternating polygon

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft for [Erdős problem 982](https://www.erdosproblems.com/982), 15 December 2026. This is a finite sufficient condition, independent of the large-order incidence argument, the ordered-density criterion and the theorem for two concentric circles. The proof uses only elementary geometry, counting, a finite linear recurrence and five moments. It does not prove that every polygon has the required run.

## 1. Statement

Write \(V_i\) for the vertices in counterclockwise order of a strictly convex polygon of order \(n=2m\), indices modulo \(n\). The exterior turns are positive and have sum \(2\pi\). At \(V_i\), set aside \(V_{i+m}\). Compare the multisets of distances to \(V_{i+1},\ldots,V_{i+m-1}\) and to \(V_{i-1},\ldots,V_{i-m+1}\). Call the pin **balanced** if these multisets are equal, including multiplicity. Call the pin **covered** if their sets of values are equal, allowing different multiplicities. The pin is covered precisely when every target other than itself and the opposite vertex has at least one equal-distance partner in the other open half.

**Theorem.** Suppose for 41 consecutive indices, and also for their opposites, the pins are balanced and the exterior turns are at most \(\pi/12\). Then the entire polygon consists of equally spaced rays with alternating radii about one centre. In particular some pin has at least \(m\) distinct positive distances.

More generally, number the 41 indices \(-8,\ldots,32\). It suffices to assume coverage and the turn bound there and at their opposites, and full balance only on \(0,\ldots,24\) and their opposites. In the latter interval, once the local form (2) is obtained, it suffices through §5 that the first five power sums of **squared** distances agree on the two open halves at \(V_0,V_2,\ldots,V_{22}\), and that the first sums agree at all the 25 pairs. Section 6 then uses full balance at just the first two pairs.

If \(m\le41\), the interval condition covers all indices, using repetition if necessary. For \(m\le11\) the turn bound on all indices would contradict the total turn. Thus whenever the hypotheses hold we have \(m\ge12\), used in the local argument.

## 2. A fan of matched targets

Fix an oriented boundary subarc \(p=v_0,v_1,\ldots,v_l=q\) of length at most \(m\), in either direction. At any covered internal pin \(v_t\), the target \(q\) has a match \(y_t\) in its backward open half. Such a target is either before \(v_t\) in the given subarc or exterior to that subarc. In the latter case
\[
                            |p-y_t|<|p-q|.                          \tag{1}
\]
Indeed the cyclic order is \(p,v_t,q,y_t\). The sum of the diagonals strictly exceeds the sum of opposite sides, by strict triangle inequalities at their crossing. Hence \(|p-q|+|v_t-y_t|>|p-y_t|+|v_t-q|\), giving (1).

The choices \(y_t\) at all covered internal pins are automatically distinct. If \(s<t\) and \(y_s=y_t=y\), the common partner is before both pins in the subarc or exterior. In either case the order is \(y,v_s,v_t,q\). The strict diagonal inequality contradicts equality of both distances to \(y,q\) at both pins.

**Nearest chord.** Suppose \(q\) is a nearest target at \(p\). If the first \(h\) internal vertices are covered, their partners are necessarily \(y_t=v_{t-1}\) for \(1\le t\le h\), by (1) and injectivity. Moreover \(q\) is nearest at each of these vertices. To prove this inductively, assume it is nearest at \(v_{t-1}\). Relative to the shorter subarc starting at \(v_{t-1}\), every exterior target is strictly farther from \(v_t\) than \(q\) is, by the same diagonal inequality. For any closer target in the remaining subarc the coverage at \(v_t\) would supply a closer target in the backward half. Only \(v_{t-1}\) there is not exterior, and it ties \(q\). This is impossible. In particular, writing \(s_t=|v_t-q|\),
\[
              s_{t-1}\le |v_{t-1}-v_t|=s_t,\qquad
              \cos\angle v_{t-1}qv_t=s_{t-1}/(2s_t)\le1/2 .
\]
The angular intervals at \(q\) are disjoint and contained in an angle strictly less than \(\pi\). Thus \(h\le2\). **Every nearest chord of span at least four skips an uncovered pin among the first three vertices in that direction.**

Now suppose the indices within three steps on either side of \(p\) are covered and have turns at most \(\pi/12\). Then \(p\) has no nearest chord of span at least two. Spans two and three are excluded because consecutive edge vectors along the short arc have pairwise positive dot products, and longer spans by the fan argument. If \(p\) itself is covered, its two adjacent distances are therefore equal. This applies to either orientation of a chord of span exactly \(m\), since its internal pins have \(q\) in their open half.

**Second chord.** Suppose throughout the eight steps in either direction from \(p\), including \(p\), there is coverage and the same turn bound. By the preceding result the five steps on either side of \(p\) have a common side length \(L\), and the only nearest targets at \(p\) are its two neighbours. In particular its second distinct distance is less than \(2L\), by the chord to a second neighbour. It cannot occur at span three to five, since along any such subarc the edge headings lie in an interval of width at most \(\pi/3\), and the chord length is at least its span times \(L\cos(\pi/6)\).

Suppose it occurs at \(q\) with span \(l\ge6\). Apply the fan construction to \(t=1,\ldots,5\). By (1) the only possible exterior partner is \(v_{-1}\), the neighbour of \(p\) outside the arc. Thus \(y_t=v_{j_t}\) with \(-1\le j_t<t\). Since all sides used in that range have length \(L\),
\[
   (t-j_t)L\ \ge\ |v_t-y_t|=|v_t-q|>
                         tL\cos(\pi/6)-2L .
\]
This gives \(j_t<2+t(1-\cos(\pi/6))<3\). Five different partners would have to use just the four indices \(-1,0,1,2\), a contradiction. Only the two second neighbours can realize the second distance, so by coverage both do. Consequently the exterior turns at the two immediate neighbours of \(p\) coincide, by the two-step chord formula.

## 3. Two local arcs

Apply §2 to \(P_i=V_i\) and \(Q_i=V_{i+m}\) for \(0\le i\le24\). On each list the sides are equal and the turns have period dividing two. Identify the plane with \(\mathbb C\). We have
\[
 P_i=C+a_{i\bmod 2}\lambda^i,\qquad
 Q_i=D+b_{i\bmod 2}\mu^i,                                       \tag{2}
\]
where \(\lambda=e^{\mathrm i\alpha},\ \mu=e^{\mathrm i\beta}\) with \(0<\alpha,\beta\le\pi/12\). The nonzero numbers \(a_0,a_1\) have positive real ratio, and so do \(b_0,b_1\). For instance, if the first two turns at internal vertices are \(\delta,\gamma\), take \(2\alpha=\delta+\gamma\). Every two steps the edge vectors rotate by \(\lambda^2\). If the first two edge vectors are \(e_0,e_1\), take \(a_0=(e_0+e_1)/(\lambda^2-1)\) and \(a_1=(e_1+\lambda^2e_0)/(\lambda(\lambda^2-1))\). Their ratio \(a_1/a_0=\cos(\gamma/2)/\cos(\delta/2)\) is positive. This gives (2) with \(C=P_0-a_0\).

Put
\[
 \nu_i=\sum_{j=i+1}^{i+m-1}(\delta_{V_j}-\delta_{V_{j+m}}),
 \quad
 Z_i=\sum_{j=i}^{i+m-1}(V_j-V_{j+m}),\quad
 M_i=\int z\,d\nu_i=(Z_i+Z_{i+1})/2 .
\]
Here \(\delta_z\) denotes unit point mass. As the pins of an opposite pair have the same open halves with signs interchanged, balance implies
\[
                  \int |z-X|^{2d}\,d\nu_i=0
              \quad(X=P_i,Q_i,\quad d\ge1).                      \tag{3}
\]
Subtract at \(d=1\) to get \(M_i\perp P_i-Q_i\), by zero total mass. Also \(Z_{i+1}-Z_i=2(Q_i-P_i)\). Hence \(|Z_i|\) is constant through our run.

We recall a finite recurrence fact. A sequence of the form \(\sum_z f_z(k) z^k\), with distinct nonzero \(z\) and polynomials of degrees at most \(d_z\), is identically zero if it vanishes at \(\sum_z(d_z+1)\) consecutive integers. Indeed it is annihilated by \(\prod_z(E-z)^{d_z+1}\) for the shift \(E\), a recurrence with nonzero first and last coefficients. Each polynomial must then vanish, by applying all the factors except those at its own root, which preserve its degree and nonvanishing.

By summing two steps of \(Z\) in (2),
\[
 Z_{2k}=H+4k(D-C)+F\lambda^{2k}+G\mu^{2k}.
\]
Here \(F,G\ne0\) since \(a_0+a_1\lambda\) and \(b_0+b_1\mu\) are nonzero. Subtract the common squared norm from the squared modulus of this expression. Its recurrence has order at most \(3+4+4+2=13\), allowing a quadratic constant-frequency term, linear terms at \(\lambda^{\pm2},\mu^{\pm2}\), and constant coefficients at \((\lambda/\mu)^{\pm2}\). Coincidences only reduce the bound. The 13 values at \(k=0,\ldots,12\) therefore make the squared modulus constant identically. Boundedness gives \(C=D\). If \(\alpha\ne\beta\), the larger of the two positive frequencies \(2\alpha,2\beta\) cannot coincide with the difference frequency in absolute value or modulo \(2\pi\). Its coefficient forces \(H=0\). The difference frequency then has nonzero coefficient from \(F\overline G\), impossible. Thus \(\alpha=\beta\).

Translate the common centre to 0, so the two lists have one angular step and possibly different initial rays and radii.

## 4. Moment extraction

Write \(w=\lambda^2\) and use the six masses
\[
 \Delta=\delta_{Q_0}+2\delta_{Q_1}+\delta_{Q_2}
        -\delta_{P_0}-2\delta_{P_1}-\delta_{P_2}.
\]
Shifting one step in \(\nu_i\) adds \(\delta_{Q_i}+\delta_{Q_{i+1}}-\delta_{P_i}-\delta_{P_{i+1}}\). Thus \(\nu_{2k+2}-\nu_{2k}\) is \(\Delta\) rotated by \(w^k\). For moments \(A_{uv}(k)=\int z^u\bar z^v\,d\nu_{2k}\) and \(\Delta_{uv}=\int z^u\bar z^v\,d\Delta\), put \(h=u-v\). We obtain, for \(0\le u,v\le5\),
\[
 A_{uv}(k)=
 \begin{cases}
 A_{uv}(0)+k\Delta_{uv},&h=0,\\
 A_{uv}(0)+(1-w^{hk})\Delta_{uv}/(1-w^h),&h\ne0.
 \end{cases}                                                    \tag{4}
\]
The 11 powers \(w^{-5},\ldots,w^5\) are different because \(0<\alpha\le\pi/12\).

For \(1\le d\le5\) expand (3) at \(P_{2k}=a_0 w^k\). This gives
\[
       \sum_{0\le u,v\le d} B^d_{uv}w^{(v-u)k} A_{uv}(k)=0 ,
 \qquad B^d_{uv}=\binom du\binom dv
                     (-a_0)^{d-u}(-\overline{a_0})^{d-v}.
\]
The coefficients are nonzero. After (4) this expression has recurrence order at most \(2d+2\), with a linear term supported only at frequency 0. The 12 consecutive values \(k=0,\ldots,11\) suffice to force every coefficient to vanish.

The coefficient of \(k\) gives \(\sum_u B^d_{uu}\Delta_{uu}=0\). Since \(\Delta_{00}=0\), induction gives \(\Delta_{dd}=0\) for every \(d\le5\). Already \(d=1,2\) give
\[
                       \{|a_0|,|a_1|\}=\{|b_0|,|b_1|\}             \tag{5}
\]
as multisets, by comparing the sum and sum of squares of the squared radii.

For each \(h=1,\ldots,5\), the coefficient at \(w^{-h}\) gives
\[
    \sum_{v=0}^{d-h} B^d_{v+h,v}
       \left(A_{v+h,v}(0)+\frac{\Delta_{v+h,v}}{1-w^h}\right)=0
               \qquad(h\le d\le5).
\]
Induction from \(d=h\) now yields
\[
                    A_{uv}(0)=\frac{\Delta_{uv}}{w^{u-v}-1}
                               \qquad(0\le v<u\le5).             \tag{6}
\]
In particular for **every** real polynomial \(f\) of degree at most four that vanishes at both squared radii of (5),
\[
                        \int z f(|z|^2)\,d\nu_0=0 .               \tag{7}
\]
Indeed the corresponding moment of \(\Delta\) is zero by its support, and the denominator in (6) is the same for all these terms.

## 5. The first opposite chord goes through the common centre

Rotate coordinates to make \(a_0=A>0,\ a_1=B>0\), and write \(b_0=U e^{\mathrm i\phi},\ b_1=V e^{\mathrm i\phi}\) with \(U,V>0\) and \(0\le\phi<2\pi\). We want \(\sin\phi=0\). Put \(d_0=b_0-a_0,\ d_1=b_1-a_1\). Equation (6) for \(u=1,v=0\) gives
\[
                 M_0=(\cos\alpha\, d_0+d_1)/(\mathrm i\sin\alpha).
\]
As \(M_0\perp d_0\), we have \((AV-BU)\sin\phi=0\), by taking the determinant of \(d_0,d_1\). If \(\sin\phi\ne0\), (5) therefore gives \(U=A,V=B\).

The first radial moment \(\int |z|^2\,d\nu_i\) is unchanged from \(i=0\) to 1 by (5). By (3) it equals \(2P_i\cdot M_i\). The shift relation gives \(M_1=M_0+d_0+\lambda d_1=\lambda(\cos\alpha\, d_1+d_0)/(\mathrm i\sin\alpha)\). Therefore
\[
      A(A\cos\alpha+B)\sin\phi=B(B\cos\alpha+A)\sin\phi .
\]
So \(A=B\) if \(\sin\phi\ne0\).

It remains to exclude the noncollinear equal-radius case. Rescale to \(A=B=1\), so \(P_i=\lambda^i,\ Q_i=e^{\mathrm i\phi}\lambda^i\). Define \(t=|z|^2\), \(S_j=\int t^j d\nu_0\), and
\[
                       m_h=\sin(h\phi)\cot(h\alpha/2).
\]
By (6), \(\Re\int z^h t^j\,d\nu_0=m_h\) for \(h\ge1,\ h+j\le5\). Indeed \(\Delta_{j+h,j}=(e^{\mathrm i h\phi}-1)(1+\lambda^h)^2\). Expand (3) at \(P_0=1\) for \(d=1,2,3\), using \(S_0=0\). In order these identities give
\[
 S_1=2m_1,\qquad S_2=-2m_2,\qquad S_3=12m_1+6m_2+2m_3 .
\]
In particular
\[
                       \int t(t-1)^2\,d\nu_0=14m_1+10m_2+2m_3 .   \tag{8}
\]
Both \(|m_2|,|m_3|\le |m_1|\), since \(|\sin(h\phi)|\le h|\sin\phi|\) and \(\tan(h\alpha/2)\ge h\tan(\alpha/2)>0\) for these \(h\). The right side of (8) has the strict sign of \(\sin\phi\).

The oriented line of \(P_0Q_0\) separates the two open arcs strictly. Its affine functional
\[
             \ell(z)=\Re(e^{-\mathrm i\phi/2}z)-\cos(\phi/2)
\]
is positive on the positive part of \(\nu_0\) and negative on its negative part. Indeed its unit normal points to the right of the directed chord from \(1\) to \(e^{\mathrm i\phi}\), the side of the counterclockwise arc from the first endpoint to the second. Thus \(\int\ell(z)t(t-1)^2\,d\nu_0\ge0\). By (7) and (8) this is \(-\cos(\phi/2)(14m_1+10m_2+2m_3)\), strictly negative because \(\cos(\phi/2)\) and \(\sin\phi\) have the same sign for \(0<\phi<2\pi,\ \phi\ne\pi\). This proves \(\sin\phi=0\) in all cases.

## 6. From the two arcs to the entire polygon

Now \(P_0,Q_0\) lie on a line through 0. Choose a real linear functional positive on the positive part of \(\nu_0\) and negative on its negative part, zero along that line. Apply it to (7) with
\[
                          f(t)=(t-A^2)^2(t-B^2)^2 .
\]
Every term in the resulting sum is nonnegative and the linear factor is nonzero at every target in the two open arcs. Hence all the vertices have one of just the two radii \(A,B\).

For either \(i=0,1\), rotate so that \(P_i=p>0,\ Q_i=q\in\mathbb R\setminus\{0,p\}\). For each remaining point \(z\) put \(X=|z-p|^2,\ Y=|z-q|^2\). The pairs \((X,Y)\) satisfy
\[
                 Y=(q/p)X+(1-q/p)|z|^2+q^2-pq .
\]
They lie on at most two parallel lines of common nonzero finite slope. Give each pair its weight from \(\nu_i\), summing weights at coincident pairs. By balance at both pins, all its row and column sums vanish. Such a finite array on two parallel lines is zero. To see this, in the graph with vertices the two coordinate lists and edges the occupied pairs, degrees are at most two. A cycle would have to alternate the two lines at every step. At each pair of consecutive steps the first coordinate would move by the same nonzero translation, making a cycle impossible. A finite nonempty forest cannot support nonzero edge weights with zero sums at all its vertices, by looking at a leaf. This argument includes one line.

The two distance values determine a point uniquely up to reflection across the pin line, since the two pins differ. The two open arcs are on strictly opposite sides. Thus reflection in the line of \(P_i,Q_i\) preserves the whole polygon. This holds at \(i=0,1\). The two reflections through the origin compose to a rotation by \(2\alpha\) sending \(V_j\) to \(V_{j+2}\), since each reflection reverses the boundary order and fixes its own pin. The origin is interior, for example by averaging the orbit of \(V_0\), whose size is \(m\ge12\). The angular order of this orbit therefore gives \(2\alpha=2\pi/m\). By (2), \(V_1\) is on the intervening ray. The entire polygon has the asserted alternating form.

For completeness take the larger radius to be 1, the smaller \(s\), and \(\alpha=\pi/m\). Then \(s>\cos\alpha=c\) by strict convexity at an inner point between its two outer neighbours. Take a pin of radius \(r\) whose opposite vertex is outer. The squared chord to a target of radius \(u\) at separation \(\theta\) is \(g_u(\theta)=r^2+u^2-2ru\cos\theta\). For \(\alpha\le\theta\le\pi-2\alpha\),
\[
 g_s(\theta)\le g_1(\theta),\quad
 g_c(\theta+\alpha)-g_1(\theta)
       =\sin\alpha(2r\sin(\theta+\alpha)-\sin\alpha)>0,\quad
 g_s(\theta+\alpha)\ge g_c(\theta+\alpha).
\]
These follow by expansion, \(r\ge s>c>1/2\), and \(\cos\theta\le c\). Thus steps \(1,\ldots,m-1\) give distinct strictly increasing distances. The outer opposite target has distance \(r+1\), strictly greater than all of them. This proves the theorem.

## 7. Quantitative consequence and limitation

Call an index exceptional if unbalanced or its turn exceeds \(\pi/12\). There are at most 23 turns above the threshold. In a failure every interval of 41 opposite pairs contains an exceptional index. Counting cyclic interval starts among the \(m\) pair indices shows that at least \(\lceil m/41\rceil-23\) pins are unbalanced. In particular this is a uniform lower bound linear in the order up to an additive constant. Each unbalanced pin contributes at least two to the half-distance imbalance \(W\) of half-balance-20261215.md.

The result does not show that such a run exists in every hypothetical failure, or give control when imbalances occur throughout the boundary. The proof uses neither rational approximation nor any externally reported finite calculation.
