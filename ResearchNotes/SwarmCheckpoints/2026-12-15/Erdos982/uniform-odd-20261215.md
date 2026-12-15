# A density alternative and rigidity at odd equality

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private follow-up, 15 December 2026. This note strengthens uniform-20261215.md. The same definitions of strict convexity, activation (including tied farthest targets), and \(D(t)\) apply. Let \(b\) be the number of inactive vertices.

**Theorem.** At every even order,
\[
 b+\#\{t:D(t)\ge n/2\}\ \ge\ n/8008.
\]
At every odd order, either the polygon is regular or
\[
 b+\#\{t:D(t)>(n-1)/2\}\ \ge\ n/8008.
\]
In particular, if a nonregular odd polygon has \(D(t)\le(n-1)/2\) everywhere, the same positive lower density of inactive vertices is necessary, even with equality allowed at all pins.

## 1. A local conclusion from the event argument

Put \(r=n/2-1\) at even orders and \(r=(n-1)/2\) at odd orders. Call an index exceptional if it is inactive or \(D(t)>r\). Suppose the exceptional set \(S\) has fewer than \(n/8008\) elements. Apply the covering argument of uniform-20261215.md, Section 3, to \(S\) instead of \(B\). We obtain the same four centres with at most \(s/500\) exceptional indices within radius \(s\) of each. We retain the original active vertices as **targets**, and use only nonexceptional indices as **test pins**.

The following changes to that proof suffice.

* Farthest intervals, gaps, strict records and the angular obstruction are unchanged. Discard inactive targets as before, even if another active target is exceptional as a pin. Inequality (2) in that note is needed only at test pins. It holds there for the new \(r\le h=n/2\).
* In (3) use preceding and following test pins. Interlacing applies between any two ordered pins, so (4) follows just as before. All rank comparisons at the central test pin still apply to every active target.
* If any pin of circular distance at most four from the chosen integer centre \(z\) has an event, its span is at least \(500-4\). Such a pin is nonexceptional. Among events at test pins with \(\rho(t)\le2D\), choose one of maximum span \(D\). The estimates in Sections 3 and 4 of the original note use only the count of inactive targets within the indicated arcs and the availability of test pins. The stronger density condition on \(S\) gives both. In particular the total discards at a test pin \(v\) with \(\rho(v)\le4D\) are at most \(11D/500\), and a test pin exists within \(1+4D/500\) steps of a position with \(\rho\le3D\), on either side if required. The two comparison pins and \(q\) in (9) can be selected as test pins, and the angular contradiction follows verbatim. The witness \(Q\) only certifies a farthest target and need not be a test pin.

Thus the nine consecutive indices from \(z-4\) to \(z+4\) are test pins with \(E=0\). Their incident gaps are empty since no index within 500 steps (strictly) of the centre is exceptional. One may use periodic extensions if the order is small. When \(S\) is empty all pins are already test pins with \(E=0\), so no use of an event is needed.

At even orders two consecutive such pins already contradict interlacing by \(n-r>1+r\).

## 2. Odd closure

Let \(n=2m+1\) be odd, relabel \(z=0\) and denote the periodic sequence by \(w_j\). At a pin \(j\) in the nine-index run, (2) gives \(\ell_j\le j+m,\ H_j\ge j+m+1\). At the seven inner indices \(-3\le j\le3\) interlacing with both neighbours forces equalities. The forward and backward walks of length \(m\) at each such pin are both strict and together have at most \(m\) values. They agree term by term, giving
\[
 |w_j-w_{j+s}|=|w_j-w_{j-s}|\quad(-3\le j\le3)
 \tag{1}
\]
for all integer \(s\) by periodicity.

The case \(n=3\) follows directly. In larger orders the edges from \(w_{-4}\) through \(w_4\) all have equal length by (1) at \(s=1\). The positive exterior turns at the indices from \(-3\) through 3 alternate between two values. Indeed the length of a two-edge chord with equal edge lengths \(\ell\) and exterior turn \(\theta\in(0,\pi)\) is \(2\ell\cos(\theta/2)\), and (1) at \(s=2\) equates turns two positions apart.

Extend this local chain to a doubly infinite chain \(z_j\) with those alternating turns and fixed edge length. It has (1) at every pin and offset, since the two chains of any common length on opposite sides of a pin have reverse sequences of turns and are congruent after reflection and reversal. Starting with the agreed positions \(|j|\le4\), suppose \(j\ge5\). For each of \(k=1,2,3\), the distance from \(w_j\) to \(w_k\) equals the distance from \(w_{2k-j}\) to \(w_k\). Since \(|2k-j|<j\), these are the corresponding distances in the extended chain by induction. The three pins are noncollinear, so \(w_j=z_j\). The same argument with \(-1,-2,-3\) gives the negative step. Thus \(w_j=z_j\) for every integer \(j\). The turns have both period two and odd period \(n\), forcing a single value. The polygon is equilateral and equiangular, hence regular.

These statements leave the regime of many inactive targets unresolved. All inferences use the finite geometric proof in uniform-20261215.md, independently of the proposed large-order proof.
