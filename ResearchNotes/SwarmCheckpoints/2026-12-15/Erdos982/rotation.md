# Pinned distances under a rotation of high order

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research draft, 13 December 2026. This is a sufficient condition for Erdős problem 982. It leaves the general problem open. No claim of priority or external review is made.

## Statement

Let \(P\) be the vertices of a strictly convex plane polygon. Write \(n=|P|\) and \(D(p)=|\{|p-q|:q\in P,\ q\ne p\}|\). Suppose the polygon has a rotation of order \(h\ge 2\), and put \(t=n/h\). Then
\[
\max_{p\in P}D(p)\ \ge\ \lfloor n/2\rfloor
\]
in each of the following circumstances.

1. \(h\) is even.
2. \(h\) is odd and \(t\le 2\).
3. \(h\) is odd and \(h\ge 4t+4\).
4. \(h\) is odd, \(h\ge391\), and \((h-7)^2\ge96t\).

In particular, part 4 applies when the order grows at least as fast as a sufficiently large constant times \(n^{1/3}\). One need not assume that the displayed rotation generates the full rotation group.

The main point is that, as one follows copies of a non-reflected target orbit, its possible matches on the other side of a pin must move through the ordered list of targets in just one direction, relative to the rotation. Two orbits moving in opposite directions with many matches require quadratically many unmatched targets. If no such pair exists, almost every orbit has a reflected partner at every pin. A finite group argument then recovers one or two nearly full regular polygons and bounds the remaining errors a second time.

## 1. Setup and two elementary cases

The rotation centre is interior, by averaging the orbit of a vertex. Each orbit consists of \(h\) points. Each ray from the centre contains at most one vertex. For even \(h\) the polygon is centrally symmetric. The endpoints of a diameter of its centred circumdisk are vertices. On either boundary chain from one endpoint \(A\) to the other \(B\), distances from \(A\) strictly increase. Indeed, for \(X\) followed by \(Y\), the angle \(AXY\) contains \(AXB\), which is at least a right angle by containment in the diameter disk. One chain has at least \(n/2\) steps.

For odd \(h\), normalise the largest radius to 1. Set \(\phi=\pi/h\), \(c=\cos\phi\). The regular orbit of radius 1 implies that the polygon contains the disk of radius \(c\). All vertices therefore have radii in \([c,1]\). Write
\[
g_u(\alpha)=r^2+u^2-2ru\cos\alpha
\]
for squared distance from a pin of radius \(r\) to a target of radius \(u\) at unsigned angle \(\alpha\) about the rotation centre.

**Angular gap.** For \(r>1/2\), \(0\le\alpha\le\pi-2\phi\) and \(\beta\ge\alpha+\phi\), with \(\beta\le\pi\), we have \(g_u(\alpha)<g_v(\beta)\) for every \(u,v\in[c,1]\). In fact \(g_v(\beta)\ge g_c(\alpha+\phi)\), since \(\cos\beta\le c\). Convexity in \(u\) puts the maximum at \(c\) or 1. The case \(c\) follows by monotonicity in angle, and
\[
g_c(\alpha+\phi)-g_1(\alpha)
=\sin\phi\big(2r\sin(\alpha+\phi)-\sin\phi\big)>0.
\]

If \(t=1\) the polygon is regular. For \(t=2\), the two phases are either separated by half a rotation step or they are not. In the latter case the \(h\) distances across the two orbits are distinct from any pin. In the former case take a pin in the smaller orbit of radius \(r\le1\). Strict convexity gives \(r>c\), since the pin lies beyond a side of the larger regular polygon. Angles to its own orbit are even multiples of \(\phi\) between \(2\phi\) and \(\pi-\phi\), and angles to the other orbit are odd multiples between \(\phi\) and \(\pi\). These lists give respectively \((h-1)/2\) and \((h+1)/2\) values. A collision would require the outer target angle \(\alpha\) to be smaller than the inner target angle \(\beta\), since \(g_u(\alpha)\) increases strictly for \(u\ge r\) at positive angle. Then \(\beta\ge\alpha+\phi\) and \(\alpha\le\pi-2\phi\), impossible by the angular gap. This also supplies a short proof of the half-step case related to [Lee's two-ring argument](https://github.com/Paulee314/erdos982/blob/main/theory/two_ring_and_local_symmetry.md).

## 2. The two ordered lists

Assume now \(h\ge7\) odd. Fix a pin of radius \(r\), at polar angle zero. Let \(G\) be the other vertices with unsigned polar angle at most \(\pi-3\phi\). The discarded open arc has length \(6\phi\), so contains at most three vertices of each orbit. In \(G\) make two lists, one on either side of the pin axis, each in order of increasing unsigned angle.

**Monotonicity.** Distances from the pin strictly increase along each list. For the counterclockwise list, traverse the boundary from the pin at increasing polar angle \(\theta\). At an interior point \(q\) of any edge let \(s=|q|\) and let the outward normal make angle \(\eta\) with the radial direction there, measured counterclockwise. The supporting line is at distance \(s\cos\eta\ge c\), whence \(|\eta|\le\phi\). For \(\theta\le\phi\), the normals to all edge portions so far lie in the angular interval \([-\phi,2\phi]\), of width \(3\phi<\pi/2\). The dot product of the displacement from the pin with the current unit tangent is positive away from the pin, by integration of the earlier tangents. For \(\phi\le\theta\le\pi-3\phi\) the same dot product is
\[
r\sin(\theta+\eta)-s\sin\eta.
\]
For \(\eta\le0\) this is positive (if the first sine vanishes, the second is negative). For \(0<\eta\le\phi\), divide by \(\sin\eta\) and use
\[
r(\sin\theta\cot\eta+\cos\theta)-s
\ \ge\ c\,\frac{\sin(\theta+\phi)}{\sin\phi}-1
\ \ge\ 2c^2-1>0.
\]
This proves the assertion along edges and hence at vertices, and reflection proves it on the other list.

Equal distances in \(G\) consequently form an order-preserving partial matching between the two lists. A singleton means a vertex of \(G\) with no match. Write \(S\) for the number of such vertices. If \(D(p)<\lfloor n/2\rfloor\), then
\[
S\le2D(p)-|G|\le n-2-(n-1-3t)=3t-1. \tag{1}
\]

A label means one rotation orbit, described by its phase modulo \(2\phi\) and its radius. A label is *unpaired at the pin* if reflecting it in the pin axis does not give a label of the set. Let \(m_p\) be their number. A match involving an unpaired label must involve another unpaired label. Indeed a reflected label has its own equal-distance partner in \(G\), leaving no place for a third target. Two unpaired labels in a match have different radii, since equal radii would imply reflection. An unpaired label cannot include the pin.

## 3. How a match changes under rotation

Consider a positive-list target of an unpaired label of radius \(u\) at angle \(\alpha\in[2\phi,\pi-3\phi]\). If it has a match at negative angle \(-\beta\) of radius \(v\), then \(|\beta-\alpha|<\phi\) by the angular gap, and \(\beta>\phi\). Put
\[
d=(\beta-\alpha)/2,\quad x=(\beta+\alpha)/2,\quad K=(u+v)/(2r).
\]
For fixed labels, the signed difference \(2d\in(-\phi,\phi)\) is unique, since it is prescribed modulo \(2\phi\). An exact identity gives
\[
\frac{g_u(x-d)-g_v(x+d)}{2r(u-v)\sin x}
=\frac{K-\cos x\cos d}{\sin x}-\frac{u+v}{u-v}\sin d. \tag{2}
\]
The right hand side strictly increases as \(x\) increases while both angles are in \((\phi,\pi)\). Its derivative is
\((\cos d-K\cos x)/\sin^2x>0\), since \(K\le1/c\) and \(x>\phi+|d|\) gives \(\cos x<c\cos d\). Thus a given pair of positive and negative labels matches at most once in this range. The same statement holds interchanging the two lists.

For part 3, if \(m_p>0\), take one unpaired label. At least \(h-5\) of its targets in \(G\) have unsigned angle at least \(2\phi\), since two open arcs of lengths \(6\phi,4\phi\) remove at most five. Each other label can match at most one of these targets **in both lists combined**. To see this, fix \(u,v\) and require the target of radius \(u\) to be the first argument of (2). As both angles exceed \(\phi\), squared distance is strictly increasing in the radius on \([c,1]\) at either angle. Thus the sign of \(\beta-\alpha\) is the sign of \(u-v\), and is nonzero. Changing which side has the target of radius \(u\) negates the prescribed residue of \(\beta-\alpha\) modulo \(2\phi\), so only one side can work. Consequently \(S\ge h-5-(t-1)=h-t-4\), contrary to (1) if \(h\ge4t+4\).

If all \(m_p=0\), every radial reflection at a vertex is a polygon symmetry. The rotation group of this finite polygon has some order \(H\). Composing two such reflections gives rotations, so all vertex rays lie on the equally spaced grid of step \(\pi/H\) starting at any one vertex. They form one or two full regular orbits under the rotations of order \(H\). Part 1 or 2 applies. This proves part 3.

## 4. The opposite movements force singletons

We prove part 4 by contradiction. Suppose all pins fail the desired bound. Put
\(L=(h-7)/2\), so \(L\ge192\) and \(L^2\ge24t\).
For \(j=1,\ldots,L\) use the disjoint positive sectors
\[
I_j=[2j\phi,2(j+1)\phi).
\]
Each contains exactly one occurrence of every label. Their union ends at \(\pi-5\phi\), with the endpoint excluded.

For a match of the positive occurrence of label \(a\) in \(I_j\), define the integer offset \(e_a(j)\) as the position of the partner in the negative list minus the position of the occurrence in the positive list. Consider only labels unpaired at the pin.

**Movement rule.** For each such \(a\) with a match in these sectors, either every partner has smaller radius and \(e_a(j)\) strictly increases over its matched sectors, or every partner has larger radius and the offset strictly decreases.

To prove it, transport one matched pair from sector \(j\) to sector \(k\) by adding \(2(k-j)\phi\) to both unsigned angles. Both transported occurrences exist by rotation. They stay in the two lists with unsigned angles strictly between \(\phi\) and \(\pi-3\phi\), because the original difference of angles has absolute value less than \(\phi\). Both list positions increase by exactly \(t(k-j)\), interpreted with sign. If the positive radius exceeds the negative one and \(k>j\), (2) shows that the transported positive target is farther than the transported negative one. Thus any actual match at \(k\) is later in the negative list, with larger offset. If \(k<j\) the conclusion reverses. For a positive radius less than the negative one all these inequalities reverse. Applying the comparison from both ends of any two matched sectors precludes different signs, and proves the rule.

Call an unpaired label frequent if it has at least \(3L/4\) matches in these sectors. Suppose two frequent labels have opposite movements. They are both matched in at least \(T\ge L/2\) common sectors. In these sectors the differences of their offsets, increasing one minus decreasing one, grow by at least two at each step. The sum of their absolute values is at least \(\lfloor T^2/2\rfloor\), by pairing the first and last values, then the second and penultimate, and so forth. In a given sector the absolute difference of offsets is at most the number of singletons between the two positive occurrences and between their two negative partners combined. Indeed the intervening matched entries correspond bijectively by order preservation. These intervals are disjoint across the common sectors in each list. Hence \(S\ge\lfloor L^2/8\rfloor\ge3t\), contradicting (1).

If frequent labels exist and all their partners have smaller radius, the frequent label of least radius needs at least \(3L/4\) **distinct** lower-radius partners by (2). They are unpaired and none can be frequent. Each has more than \(L/4\) unmatched positive occurrences. This contradicts (1), since \(3L^2/16>3t-1\). With partners of larger radius take instead the largest frequent radius.

No unpaired label is frequent. Write \(F_p\) for the number of singleton positive occurrences of unpaired labels in the sectors \(I_j\). For any \(p\) with \(m_p>0\) we have
\[
m_p L/4 < F_p\le S\le3t-1.
\tag{3}
\]
In particular \(M=\max_p m_p<12t/L\le t/16\). If \(M=0\), the reflection argument in Section 3 finishes the proof, so take \(M>0\).

## 5. From approximate reflections to a grid of phases

Rescale phases by \(2\phi\), so they form a set \(A\subset\mathbb R/\mathbb Z\) of \(t\) elements, each marked by its radius. Translate phases to have \(0\in A\). For a translation \(u\) let \(R(u)\) count elements mapped to elements of the same radius. The sum of all \(R(u)\) over the circle is at most \(t^2\), since every contribution is an ordered pair. Let \(T=\{2a:a\in A\}\) and \(B=T-T\). Write \(kB\) for the \(k\)-fold sumset.

Since reflection about each \(a\) fails on at most \(M\) elements, composing two reflections gives
\[
R(u)\ge t-2kM\qquad(u\in kB). \tag{4}
\]
This follows by discarding at most \(M\) more inputs at each reflection, using injectivity.

The subgroup \(H\) generated by \(B\) equals \(2B=B+B\). First, if \(|B|<3|T|/2\), any \(u\in B\) gives \(|T\cap(T+u)|>|T|/2\), by intersecting the two translates \(T-a,T-b\subset B\) for \(a,b\in T\) with \(a-b=u\). For \(u,v\in B\) these two large intersections inside \(T\) meet, hence \(u-v\in B\). This makes \(B\) itself a subgroup.

Otherwise \(|B|\ge3|T|/2\ge3t/4\). If \(H\ne2B\), there is \(w\in3B\setminus2B\), since \(0\in B\) and stabilisation of the sumsets is permanent. The sets \(B,w+B\) are disjoint, with \(w+B\subset4B\). By (4),
\[
t^2\ge\sum_u R(u)\ge |B|(2t-10M)>t^2,
\]
a contradiction. This proves the asserted description of \(H\).

Write \(d_0=|H|\). This is finite, \(H\) is the subgroup of equally spaced multiples of \(1/d_0\), and \(2a\in H\) for every \(a\in A\). The labels thus lie in two cosets of \(H\), on a grid of \(2d_0\) positions. In each coset split labels by radius into classes of sizes \(s_i\). Averaging \(R(u)\) over \(H\) counts pairs in the same class and yields
\[
\sum_i s_i(1-s_i/d_0)\le4M. \tag{5}
\]
Call a class large when \(s_i>d_0/2\). There are one or two large classes, since otherwise the sum in (5) is at least \(t/2\). The total number \(k\) of labels outside the large classes satisfies \(k\le8M\).

If there are two large classes, then \(B=H\). In fact each class has difference set the whole subgroup \(H\) by size, and their cross-differences fill the other coset. Doubling these differences gives the whole \(H\). Hence (5) improves to \(2M\) on its right, by (4) with \(k=1\) there. For the two large classes the numbers of missing slots \(\delta_1,\delta_2\) satisfy
\[
\delta_1+\delta_2\le4M,
\]
since \(s_i(1-s_i/d_0)\ge(d_0-s_i)/2\) for each large class. We have \(8M<t/2\le d_0\). Thus on the alternating grid there is a consecutive triple of large-class labels of either prescribed parity of the middle slot. At most \(2\delta_1+\delta_2\) or \(2\delta_2+\delta_1\) of the \(d_0\) choices fail.

## 6. Restoring the discarded arc

Call vertices from the large classes ordinary. In the original plane all vertices are on rays of angular spacing \(\gamma=\pi/(d_0h)\). The two large classes, if both present, have radii \(U\ge V\) with \(V>U\cos\gamma\). Indeed take the consecutive triple with the smaller radius at the middle. The middle vertex lies beyond the chord joining the two neighbours of radius \(U\) by strict convexity and the counterclockwise order.

For any pin, among ordinary targets other than an exact antipode in direction, every distance occurs at most twice. This is immediate for a single radius. For two radii, an equality \(g_U(\alpha)=g_V(\beta)\) across the classes would give
\[
|\cos\alpha-\cos\beta|
=\frac{U-V}{U}\left|\frac{U+V}{2r}-\cos\beta\right|
\le (1-\cos\gamma)(1+1/c).
\]
The two angles are distinct multiples of \(\gamma\) of opposite parity in \([\gamma,\pi-\gamma]\), since the pin itself is on the grid. Their cosine gap is at least
\(\cos\gamma-\cos(2\gamma)=(1-\cos\gamma)(1+2\cos\gamma)\), a contradiction since \(2\cos\gamma>1/c\).

Now take a pin with \(m_p=M\). Retain all ordinary targets except a possible exact antipode, and all other targets with angle at most \(\pi-5\phi\). At most \(1+5k\) targets are lost, as each nonordinary orbit contributes at most five to the open arc of length \(10\phi\). Within \(G\) the retained distances have multiplicity at most two by monotonicity. Any retained target outside \(G\) is ordinary and cannot tie a retained nonordinary target, by the angular gap. Thus throughout the retained set every distance has multiplicity at most two.

Moreover the \(F_p\) positive singleton occurrences from (3) are still present and singleton. They were unmatched in \(G\), and the angular gap separates them from every newly included target. Therefore
\[
2D(p)\ge n-2-5k+F_p.
\]
A failing pin would require \(F_p\le5k\le40M\), whereas (3) gives \(F_p>ML/4\ge48M\). This contradiction proves part 4.

## Checks and scope

All estimates are symbolic. No numerical realisation, SAT assertion, or assumption that an order table is realisable is used. The accompanying arithmetic checks test the finite inequalities and identities independently of the geometric argument. The order hypothesis excludes generic polygons, and this draft provides neither a counterexample nor a proof for all strictly convex polygons.

Background sources include [Erdős and Fishburn, question C2](https://doi.org/10.1007/BF02573998), [the problem catalogue](https://www.erdosproblems.com/982), and [P. J. Lee's two-ring note](https://github.com/Paulee314/erdos982/blob/main/theory/two_ring_and_local_symmetry.md). The two-ring and diameter cases are included for completeness.
