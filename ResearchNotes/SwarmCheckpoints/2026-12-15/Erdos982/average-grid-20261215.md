# Equality and explicit finite circle tests for the average bound

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private follow-up, 15 December 2026. These notes concern the sum of the distinct positive distance counts at vertices of a strictly convex polygon. Sections 1–3 are finite statements. Section 4 is conditional on the proposed asymptotic proof in average-20261215.md. The cyclotomic bound used here is the one in circles.md, §1 from [Beukers and Smyth](https://webhomes.maths.ed.ac.uk/~chris/preprints/beukers_smyth.pdf).

## 1. Explicit grid stability

Take as a model \(Q\) a regular \(q\)-gon, or an alternating-radius grid of \(q=2d\) slots with \(d\ge5\), angular increment \(\gamma=\pi/d\), and radii \(U\ge V>U\cos\gamma\) on alternating parities. Consider a strictly convex polygon \(P\) with \(\delta=|Q\setminus P|\), \(e=|P\setminus Q|\). Suppose the centre is not one of its vertices. Let \(c=44\) and \(g=q-\delta\) for the regular case, and \(c=176\), \(g=\max(0,q/2-\delta)\) for the alternating case. Then
\[
 \sum_{p\in P}D(p)-\binom{q-\delta+e}{2}
 \ \ge\ \delta\left(\lceil q/2\rceil-\frac{3\delta+1}2\right)
  +e\left(\left\lceil g/2\right\rceil-c-\frac{3(e-1)}2\right).\tag{1}
\]

Indeed the model satisfies the two bounds (12) in average-20261215.md by reflection and the angular gap comparison. Removing model points as pins costs at most \(\delta\lfloor q/2\rfloor\) from its sum. Further losses at retained pins are at most \(\delta+2\binom\delta2=\delta^2\) from deleted antipodes or complete reflected pairs. Each extra point ties a grid value at at most \(c\) retained pins, using the cyclotomic estimate for at most one or four pin and target radius pairs. If its radius equals that of the grid target, a tie would put the extra point on a model slot already. Extra targets therefore gain at least \((q-\delta)e-ce-e(e-1)\) at retained pins, by the two-pin quota for equal extra targets. At each extra pin the retained part of a model circle provides at least \(\lceil g/2\rceil\) values. Subtracting the new binomial coefficient and collecting terms proves (1). In particular, if both displayed coefficients are nonnegative the average conjecture holds. There is strict margin if a positive coefficient is multiplied by a positive count.

## 2. The full alternating grid

Take \(U=1\), \(V=s\in(\cos\gamma,1]\). The full model has equality in the average bound exactly as follows for \(d\ge5\):
\[
 s=
 \begin{cases}
 (\cos\gamma+\sqrt{\cos^2\gamma+3})/3,&d\text{ even},\\
 2\cos(\gamma/2)-1,&d\text{ odd}.
 \end{cases}\tag{2}
\]
Both numbers lie strictly between \(\cos\gamma\) and 1. Every pin sees the \(d-1\) different nonantipodal angular values by the cosine-gap bound in circles.md, §3. The \(d\) pins opposite radius 1 have a unique farthest antipode, hence \(d\) values. At the other pins with radius \(r\), the antipode has radius \(s\). It cannot tie a nonantipodal target of radius \(s\). If an angular target of radius 1 at separation \(\alpha\) ties it, the difference \(\cos\alpha+1\) is at most \((1-\cos\gamma)(1+1/\cos\gamma)\) by the same distance equation. For \(\alpha\le\pi-2\gamma\), the lower bound \(1-\cos(2\gamma)=2(1-\cos\gamma)(1+\cos\gamma)\) is larger. Thus only the neighbours of the antipode are possible. Both have radius 1. For \(d\) even the pin has \(r=s\), and the equation is \(4s^2=s^2+1+2s\cos\gamma\). For \(d\) odd the pin has \(r=1\), and the equation is \(1+s=2\cos(\gamma/2)\). This gives (2), and each equality is attained in a strictly convex polygon by the radius condition. The resulting counts are \(d\) at half the pins and \(d-1\) at the other half.

For a regular polygon the average bound is an equality exactly at odd orders.

## 3. An arbitrary circle containing most vertices

Let \(a\) vertices be on one circle, \(b=n-a\) outside its vertex subset, with \(a\ge3\). The following convenient sufficient condition for Fishburn's bound is independent of the angular gaps:
\[
 a\ge 10b+440.\tag{3}
\]
Here the \(a\) vertices include every vertex on the circle. If \(b=0\) the bound holds at once since each distance has multiplicity at most two. Suppose \(b>0\).

Let \(S\) count, over pins on the circle, the singleton distances to the other circle points in that layer alone. The circle-pin sum restricted to that layer is \(\binom a2+S/2\). If the centre is a vertex, all the circle points lie in an open semicircle by a strict supporting line there. Order their angles in this semicircle. A tied pair at a circle pin must have angles averaging to the pin angle. The rank imbalance gives \(S\ge\lfloor a^2/2\rfloor\) by summing \(|(j-1)-(a-j)|\) over \(j=1,\ldots,a\). Even the circle-pin sum alone is sufficient under (3), since \(\lfloor a^2/2\rfloor\ge2ab+b(b-1)\).

Otherwise every off-circle pin sees at least \(a/2\) distances to the circle. Let \(h\) be the size of the largest class of angles differing by rational multiples of a turn. We have
\[
 S\ge (a^2-h^2)/2.\tag{4}
\]
To see this, measure angles in turns and use their classes in the rational vector space \(\mathbb R/\mathbb Q\). Apply a rational linear functional on their finite-dimensional span that separates the finitely many classes. Its value at a circle pin is the average of its values at any two equidistant circle targets there. Order the resulting levels. At a level of size \(j\) with \(l\) preceding points, each pin sees at least \(|2l+j-a|\) singleton targets, from the imbalance on its two sides. The sum of \(j|2l+j-a|\) over the levels is the midpoint sum of \(|2x-a|\) over intervals of lengths \(j\) partitioning \([0,a]\). The integral is \(a^2/2\). Only the interval containing \(a/2\) in its interior can cause a loss, at most \(j^2/2\). This proves (4).

When \(h\le7a/8\), (4) gives \(S\ge15a^2/128\), greater than \(ab+b(b-1)\) under (3). Thus the circle-pin sum and the \(ab/2\) contribution suffice.

When \(h>7a/8\), take just the \(h\) members of that class as the main circle set, rotating so their phases are roots of unity. Put \(k=n-h\). At these pins the \(k\) additional targets supply at least \(hk-44k-k(k-1)\) new values in total by the same cyclotomic and two-pin counts as in (1). A point on the same circle at an angle outside the chosen class cannot tie a main-circle target at such a pin. The other \(k\) pins see at least \(h/2\) main-circle values each. Thus the excess over \(\binom n2\) is at least
\[
 k(h-3k-85)/2.
\]
Now \(h-3k=4h-3a-3b>a/2-3b\ge a/5\ge88\) under (3), as required.

## 4. A conditional eventual equality classification

The proposed argument in average-20261215.md uses a sequence of strict failures. All the limiting upper bounds and strict contradictions there apply equally to a sequence of non-strict cases with \(\sum D(p)\le\binom n2\) until the last model comparison. Hence if that argument is correct, every such sequence has a subsequence approximating the model in Section 1 with \(q\to\infty\), \(\delta+e=o(q)\). Both coefficients of (1) are then strictly positive. No deletions or additions are possible on that subsequence. Consequently, conditional on the cited argument, for all sufficiently large orders equality occurs exactly for the regular odd polygons and the alternating grids in (2), up to similarity. This would still give no explicit cutoff or conclusion at arbitrary remaining finite orders.
