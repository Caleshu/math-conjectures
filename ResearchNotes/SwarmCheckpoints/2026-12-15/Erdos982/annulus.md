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

## 2. A finite annulus criterion with arbitrary angular gaps

Let \(n\ge14\). Suppose an interior point \(O\) has the property that the minimum angular gap between consecutive vertex rays is \(\theta>0\), and the minimum and maximum radii \(V,U\) about \(O\) satisfy
\[
 V/U\ge2\cos\theta-1.
\]
Then some vertex sees at least \(\lfloor n/2\rfloor\) distances. The angles may be nonuniform and the radii may take arbitrarily many values.

Put \(c=\cos\theta\), \(h=1-c\). Normalise \(U=1\) and set \(q=V/U\) for the ratio before normalisation. Then \(c\ge\cos(\pi/7)>0.9\), \(q>0.8\), \(1-q\le2h\).

### A comparison independent of the radii

A pin of radius \(r\) sees a target of radius \(u\) at unsigned angular separation \(\alpha\) at squared distance \(g_u(\alpha)=r^2+u^2-2ru\cos\alpha\). We claim
\[
 g_u(\alpha)<g_v(\beta)\qquad
 \big(\theta\le\alpha\le\pi-3\theta,\quad\alpha+\theta\le\beta\le\pi\big)
 \tag{1}
\]
for any \(r,u,v\in[q,1]\).

It suffices to preclude a tie when \(\beta=\alpha+\theta\), since equality is then impossible throughout the connected box of radii, the strict sign is known at equal radii, and \(g_v\) increases in angle. Denote the larger of the target radii by \(s\) and the smaller by \(t\), and the angle associated to the smaller by \(\psi\). An equality would give
\[
 \cos\alpha-\cos\beta
 =\frac{s-t}{s}\left|\frac{s+t}{2r}-\cos\psi\right|.
\]
If \(\beta\le3\theta\), both cosines are positive, so the right side is at most \(2h/q\), strictly less than \((1+2c)h=\cos\theta-\cos(2\theta)\), the smallest gap there. Otherwise \(3\theta<\beta\le\pi-2\theta\). The right side is at most
\[
 (1-q)\left(\frac{1+q}{2q}+\cos(2\theta)\right)
 \le h(4c^2-1+1/q).
\]
For the first inequality, put \(z=t/s\ge q\), use \(s/r\le1/q\), and observe that \((1-z)((1+z)/(2q)+\cos(2\theta))\) decreases with \(z\). The left side is at least
\(\cos(2\theta)-\cos(3\theta)=h(4c^2+2c-1)\)
by the sine formula for the gap and the bounds on the midpoint of the two angles. This is strictly larger since \(1/q<2c\). This proves (1).

### Choosing the shorter angular arc

Write \(m=\lfloor n/2\rfloor\), \(k=m-3\). At each pin \(p_i\), consider the two boundary arcs of \(k\) steps starting there, one in each direction. Their total angular width is at most \(2\pi-(n-2k)\theta\). Since \(n-2k\ge6\), the smaller width \(\alpha_0\) is at most \(\pi-3\theta\). All targets on the shorter arc have increasing unsigned angles between \(\theta\) and \(\alpha_0\), spaced by at least \(\theta\), so their \(k\) distances are distinct by (1).

The remaining middle list \(p_{i+k+1},\ldots,p_{i+n-k-1}\) consists of the vertices interior to the boundary arc left out by the two \(k\)-step arcs. Their unsigned angles are at least \(\alpha_0+\theta\), since both ways around from the pin cover one of the two initial arcs and at least one extra gap. Thus all their distances exceed every distance on the shorter initial arc by (1).

For even \(n\) this is exactly the five-target list of Section 1. For odd \(n\) it contains six consecutive targets. Two successive six-target lists have five common targets, impossible with only two distance levels at both pins by strict ordering of the five differences. In either case a pin sees at least \(k+3=m\) distinct distances.

## 3. Two radii as a consequence

Now take all \(n\) equally spaced rays, so \(\theta=2\pi/n\). If exactly two radii \(1,q\) occur on them, they satisfy \(q>2c-1\). Take a vertex of radius \(q<1\) adjacent to one of radius 1, and denote by \(v\) the radius on its other side. The oriented area determinant of these three consecutive vertices is
\[
 \sin\theta\big(q(1+v)-2vc\big)>0,
\]
as follows by putting the middle ray on the positive horizontal axis. Since \(v\ge q\) and \(v/(1+v)\) is increasing, \(q>2vc/(1+v)\ge 2qc/(1+q)\), giving the required inequality. Section 2 applies.

This proves the half bound for every such binary radial pattern for \(n\ge14\), without requiring any rotational symmetry of that pattern. Section 2 also covers irregularly spaced rays with arbitrary radii under its ratio hypothesis. More generally Section 1 applies without any assumption on rays whenever the four-pin separation condition holds. It does not establish that every convex polygon has four such pins.
