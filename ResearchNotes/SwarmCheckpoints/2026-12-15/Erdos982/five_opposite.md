# Five opposite vertices and an exact finite criterion

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 13 December 2026. This argument concerns [Erdős problem 982](https://www.erdosproblems.com/982) and does not use asymptotics or algebraic incidence theorems.

## 1. A local obstruction

Let \(P=(p_i)\) be a strictly convex polygon, labelled cyclically. Consider four consecutive pins \(p_i,p_{i+1},p_{i+2},p_{i+3}\), each with a list of five consecutive targets. Shift the list by one position in the same direction when moving to the next pin. Suppose no pin is on its own list and the four common targets of each neighbouring pair of pins are distinct from both of those pins.

**Lemma.** Some pin sees at least three distinct distances on its list.

Indeed for neighbouring pins \(p,q\), the differences \(d(q,x)-d(p,x)\) strictly increase along the four common targets \(x\) in the polygon order from \(q\) to \(p\). For \(p,q,x,y\) in cyclic order, the diagonals of that strictly convex quadrilateral satisfy
\[
 d(p,x)+d(q,y)>d(p,y)+d(q,x).
\]
Thus \(d(p,x)-d(q,x)>d(p,y)-d(q,y)\). We will use the increasing differences \(d(q,x)-d(p,x)\).

Suppose each list had at most two distance levels. Four distinct differences force exactly two levels at both pins, with all four pairs of levels used. Denote the low and high levels in each row by 0 and 1. The strict ordering of the four differences gives precisely two possibilities for the last four entries of one row and the first four of the next. Ordered so the first entry has the smallest \(d(q,x)-d(p,x)\), the possibilities are
\[
 \begin{array}{cc}
 p&q\\
 1100&0101\\
 1010&0011.
 \end{array}
\]
The first pair occurs when the gap of the first row exceeds that of the second, and the second pair when the order of the gaps is reversed. Equal gaps cannot give four distinct differences. For either interior row its first four entries must be \(0101\) or \(0011\), and its last four \(1100\) or \(1010\). Matching the overlap of length three leaves only the row \(01010\). But two such adjacent rows are forbidden by the table. This proves the lemma.

For \(n=2m\), \(m\ge4\), the list at \(p_i\) can be taken to be \(p_{i+m-2},\ldots,p_{i+m+2}\). Thus a sufficient condition for the half bound is that four consecutive pins each have \(m-3\) other distinct distances disjoint from the distances to their respective opposite lists. The condition concerns only those four pins.

## 2. A sufficient condition in polar coordinates

Let \(n\ge14\), \(\theta=2\pi/n\), \(c=\cos\theta\). Suppose the vertices are on all \(n\) successive rays of a regular grid with increment \(\theta\) about some origin. Their radii can be arbitrary in \([V,U]\), where
\[
 V/U\ge 2c-1.
\]
Then some vertex sees at least \(\lfloor n/2\rfloor\) distances. The bound applies to asymmetric patterns of the radii.

Normalise \(U=1\), set \(q=V/U\), \(h=1-c\), and write \(m=\lfloor n/2\rfloor\). A pin of radius \(r\) sees a target of radius \(u\) at unsigned angular separation \(\alpha\) at squared distance \(r^2+u^2-2ru\cos\alpha\). If two targets at different grid angles \(\alpha,\beta\) and radii \(u\ge v\) tie, then
\[
 |\cos\alpha-\cos\beta|=
 \frac{u-v}{u}\left|\frac{u+v}{2r}-\cos\beta\right|
 \le(1-q)\frac{1+3q}{2q}\le h(3+1/q). \tag{1}
\]
Here \(c\ge\cos(\pi/7)>0.9\), \(q\ge2c-1>0.8\) and \(1-q\le2h\).

Set \(m=\lfloor n/2\rfloor\). We claim that each angular level \(j\theta\), \(1\le j\le m-3\), is separated from every other angular level. Consider two distinct levels, at least one in that range.

* If both angles are at most \(3\theta\), their cosines are positive, so the absolute value within the expression on the right of the equality in (1) is at most \(1/q\). This gives the bound \(2h/q<(1+2c)h=\cos\theta-\cos(2\theta)\), the smallest gap there.
* If the larger angle exceeds \(3\theta\) and is at most \(\pi-2\theta\), then both cosines are at least \(-\cos(2\theta)\). Thus (1) is sharpened to
\[
 2h\left(\frac{1+q}{2q}+\cos(2\theta)\right)
 =h(4c^2-1+1/q).
\]
The last adjacent gap of length \(\theta\) before the larger angle has size at least \(\cos(2\theta)-\cos(3\theta)=h(4c^2+2c-1)\). This follows from the sine formula for the cosine gap, since the midpoint of that interval lies between \(5\theta/2\) and \(\pi-5\theta/2\). This is strictly greater than the sharpened bound because \(1/q<2c\).
* If the larger angle exceeds \(\pi-2\theta\), then for even \(n\) the gap is at least \(\cos\theta-\cos(3\theta)=4hc(1+c)\). For odd \(n\) it is at least
\(\cos(3\theta/2)-\cos(7\theta/2)=2h\cos(\theta/2)(4c^2+2c-1)\).
Both bounds are greater than \(h(3+1/q)\).

Thus every pin already sees at least \(m-3\) distances disjoint from the remaining targets. For even \(n\) these remaining targets are exactly the five opposite targets, and Section 1 proves the claim. For odd \(n\) they are six consecutive opposite targets. Two successive six-target lists have five common targets, impossible with only two distance levels at each pin by strict ordering of the five differences. This proves the polar criterion.

## 3. Two radii as a consequence

If exactly two radii \(1,q\) occur on the full grid, they satisfy \(q>2c-1\). Take a vertex of radius \(q<1\) adjacent to one of radius 1, and denote by \(v\) the radius on its other side. The oriented area determinant of these three consecutive vertices is
\[
 \sin\theta\big(q(1+v)-2vc\big)>0,
\]
as follows by putting the middle ray on the positive horizontal axis. Since \(v\ge q\) and \(v/(1+v)\) is increasing, \(q>2vc/(1+v)\ge 2qc/(1+q)\), giving the required inequality. Section 2 applies.

This proves the half bound for every such binary radial pattern for \(n\ge14\), without requiring any rotational symmetry of that pattern. The argument also covers all polygons on the regular rays with arbitrary radii under the displayed ratio hypothesis. More generally Section 1 applies without any assumption on rays whenever the four-pin separation condition holds. It does not establish that every convex polygon has four such pins.
