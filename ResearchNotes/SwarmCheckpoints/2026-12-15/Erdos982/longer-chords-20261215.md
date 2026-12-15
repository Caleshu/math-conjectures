# Longer chords forced by ordered equal distances

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. These results are uniform necessary inequalities. The argument concerns the ordering of different radii at the same image as well as the fixed-radius bound. It gives no unrestricted sum theorem.

## 1. The map

In a strictly convex polygon write \(|ab|\) for distance. At every vertex \(p\) list the other vertices in cyclic order starting just after it. At an unordered edge \(px\) of length \(r\), let \(u_p(x)\) count occurrences of this length after \(x\) in the list at \(p\). Let \(v_p(x)\) count the earlier ones.

Choosing a later occurrence at both ends gives a quadrilateral in cyclic order
\[
              q,\ x,\ y,\ p,\qquad |qx|=|xp|=|py|=r .
\]
Call \(qy\) its image, an unordered edge. The diagonal inequality gives \(R=|qy|>r\), since \(|px|+|qy|>|qx|+|py|\). The number of choices for \(px\) is \(u_p(x)u_x(p)\). When ordering an image \(q,y\), always name the two other points according to the displayed cyclic order, interchanging both pairs of names if necessary.

**Claim.** At a fixed image \(qy\), order the preimages by the points \(x\) along \(q\) to \(y\). All these \(x\)'s are different. The \(p\)'s occur in the same order on \(y\) to \(q\), and the lengths \(r\) strictly increase in that order. For two preimages \(i<j\), both \(|p_i x_j|\) and \(|p_j x_i|\) are strictly between \(r_i\) and \(r_j\). In particular the map is injective for a fixed \(r\), even allowing all later occurrences.

## 2. Ordering by angle

Let \(\alpha=\angle xqy,\ \gamma=\angle qyx,\ \beta=\angle pyq,\ \delta=\angle yqp\), using ordinary interior angles. In the two isosceles triangles based on \(pq\) and \(xy\) the respective base angles are \(\alpha+\delta\) and \(\beta+\gamma\). Adding the angles in triangle \(xpy\) or comparing the two expressions for the direction of \(xp\) gives
\[
                       \alpha-2\gamma=\beta-2\delta.                \tag{1}
\]
For clarity, the angle at \(p\) in \(xpy\) is \(\pi-2(\beta+\gamma)\). The same angle by the split at \(p\) in triangle \(qpy\) is \(\pi-\beta-\delta-(\alpha+\delta)\). This proves (1).

Along the \(x\)-arc from \(q\) to \(y\), \(\alpha\) decreases strictly and \(\gamma\) increases strictly. Along the \(p\)-arc from \(y\) to \(q\), \(\beta\) decreases strictly and \(\delta\) increases strictly. These are the angular orders at the endpoints of the chord, by strict convexity. Thus (1) forces the stated ordering and distinctness.

Given two preimages use the order \(q,x_i,x_j,y,p_i,p_j\). The strict diagonal inequality on \(p_i,q,x_i,x_j\) gives \(|p_i x_j|<r_j\), and on \(p_i,p_j,x_j,y\) gives \(|p_i x_j|>r_i\). For the other cross edge use \(p_i,p_j,x_i,y\) and \(p_j,q,x_i,x_j\) in the same way. This proves the claim.

Here is a second proof just of fixed-length injectivity. Normalise \(q=0,\ y=R>0,\ x=r e^{-\mathrm i\alpha},\ p=R-r e^{-\mathrm i\beta}\). The inequality \(|px|<R\) implies
\[
 R\cos((\alpha+\beta)/2)>r\cos((\alpha-\beta)/2)
 \quad\Longleftrightarrow\quad
 \tan(\alpha/2)\tan(\beta/2)<\frac{R-r}{R+r}=c.
\]
This follows by expanding the square and cancelling a positive cosine. Two different choices at the same length have both \(x\) and \(p\) different. For instance if \(x\) is fixed, \(p\) lies on the perpendicular bisector of \(xy\) on the prescribed side of that chord, allowing at most one such vertex. Now the chord \(x_1x_2\) has \(q\) and \(y\) strictly on its same side, so
\[
 R\cos((\alpha_1+\alpha_2)/2)<r\cos((\alpha_1-\alpha_2)/2).
\]
In particular \(\tan(\alpha_1/2)\tan(\alpha_2/2)>c\), and the analogous inequality holds for the two \(\beta\)'s. Multiplication contradicts the two strict bounds above.

## 3. Consequences at all levels

Write \(r_1>\cdots>r_L\) for the positive lengths. Let \(E_k\) be the number of edges at \(r_k\), \(V_k\) the number of vertices incident to such an edge, and put
\[
 H_k=\sum_{px:\,|px|=r_k}u_p(x)u_x(p),
\]
each edge once. Every assertion also holds on replacing both \(u\)'s by \(v\)'s.

* The image endpoints belong to the vertices incident to \(r_k\). Thus \(H_k\) is at most the number of strictly longer edges among just these vertices. In particular
\[
 E_k-V_k\le H_k\le \sum_{j<k} E_j .
\]
For the left inequality, exactly \(V_k\) incidences are last in their lists at this length. The number of edges with neither end last minus the number with both ends last is \(E_k-V_k\).
* At any edge with both \(u\)'s positive,
\[
                   u_p(x)+u_x(p)\le k .                             \tag{2}
\]
Indeed all choices of later \(q\) and \(y\) give a rectangle of longer distances \(|qy|\). For fixed \(q\), the points \(y\) lie on the circle about \(p\) of radius \(r_k\), and follow \(x\) as seen from \(p\), whereas \(q\) precedes \(x\). Their distances from \(q\) therefore strictly increase. For fixed \(y\), the points \(q\) on the circle about \(x\) follow \(p\), whereas \(y\) precedes \(p\). This gives the same strict increase. A monotone path through the rectangle has \(u_p(x)+u_x(p)-1\) strictly increasing entries, and only \(k-1\) longer levels are available.
* Across the first \(K\) levels, an image at \(r_j\) can have at most \(\lceil(K-j)/2\rceil\) preimages. Indeed their smaller lengths are distinct and two such lengths always have an intermediate distance level. Hence
\[
              \sum_{k\le K}H_k\le\sum_{j<K}
                 \left\lceil\frac{K-j}2\right\rceil E_j.             \tag{3}
\]
In particular the preimages from any two consecutive levels have disjoint images.

## 4. Arbitrarily many preimages if the length varies

For every \(k\ge2\) take real parameters \(1>t_1>\cdots>t_k>0\). Put \(q=0,\ y=1\) and
\[
 x_j=\frac{3+t_j^2-2\mathrm i t_j}{3+3t_j^2},
 \qquad p_j=1-x_j.
\]
The \(x_j\) are on the lower right quadrant of the circle with centre \(2/3\) and radius \(1/3\), approaching \(y\) in counterclockwise order. The list \(q,x_1,\ldots,x_k,y,p_1,\ldots,p_k\) is strictly convex. One verification uses the successive headings. Write \(\theta_j=2\arctan t_j\in(0,\pi/2)\), so \(x_j=(2+e^{-\mathrm i\theta_j})/3\). The edge \(qx_1\) has heading in \((-\pi/4,0)\), the successive circle chords through \(y\) have strictly increasing headings in \((0,\pi/2)\), and the remaining headings are the same ones plus \(\pi\). This gives one full turn with positive turns below \(\pi\).

The circle equation gives \(|1-2x_j|=|x_j|\), hence \(|qx_j|=|x_jp_j|=|p_jy|\). These are choices of the very next equal length at both ends. For the list at \(p_j\), the circle of radius \(|p_jy|\) about \(p_j\) meets the circle of the \(x\)'s at \(x_j\) and \(y\), so contains no other target between them. The other end follows by the half-turn. All \(k\) edges \(p_jx_j\) therefore give the same image \(qy\).

The gaps in (3) cannot simply be replaced by a single common bound on the number of preimages independent of \(K\). This construction is centrally symmetric and supplies no counterexample to Erdős 982. The inequalities above leave open the required global sign of \(\sum_k(E_k-V_k)\).

Run python3 -B check_longer_chords.py to test the angular conclusions via cyclic order, the intermediate lengths, both versions of (2)–(3), and arbitrarily specified finite sizes of the rational family. All theorem statements are based on the geometric argument above.
