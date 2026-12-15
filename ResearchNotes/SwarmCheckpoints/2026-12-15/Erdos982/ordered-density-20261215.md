# A uniform reduction by long ordered matches

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This concerns [Erdős 982](https://www.erdosproblems.com/982). All orders are allowed in the sufficient condition. There is still a gap for unrestricted polygons. The proof uses two finite earlier arguments in this folder. Its analytic portion, in particular the separate finite rectangle proposition, needs independent review.

## 1. Statement

Let \(P\) be the \(n\ge3\) vertices of a strictly convex polygon. Write \(K=\operatorname{conv}P\). Fix **any** cyclic order of these vertices, common to the pins, and for each pin \(p\) read the other vertices starting just after \(p\) in that order. Let \(b_p\) be the minimum number of entries to delete so that the distance list becomes an initial strictly increasing list followed by a strictly decreasing list. Either list can be empty, and the last value of the first and first of the second need not be compared. Write \(D_p\) for the number of distinct positive distances from \(p\).

**Theorem.** If
\[
                      \sum_p b_p\le 10^{-48} n^2,                  \tag{1}
\]
then \(\max_p D_p\ge\lfloor n/2\rfloor\).

The cyclic order need not be a boundary order. There is no assumption here of radial, arithmetic, algebraic or symmetry structure. The constants are generous. The proof also yields the following consequences.

* Count a target in a row if both earlier and later in the row there are vertices at least as far from the pin as this target. If the total count is at most \(10^{-48}n^2\), the same conclusion holds. Indeed the other vertices are strict prefix or suffix records and can be split as required, by cutting at a maximum.
* A polygon with any rotation of order \(h\ge 3\cdot10^{48}\) satisfies the desired result, **regardless of the number of orbits**. A proof is in §7. Parts 1–4 in the older rotation.md give much smaller sufficient orders when the number of orbits is controlled.

Both statements are about the maximum. They do not imply a sharp sum bound in every order. The proof in fact uses a more flexible criterion. Take any two fixed cyclic orders \(U,Y\) of all vertices. At pin \(p\) take disjoint intervals of positions in \(U\). On each interval require a single shift \(s\) with distinct targets \(U_j\ne Y_{j+s}\) and \(|p-U_j|=|p-Y_{j+s}|\) throughout. Different intervals can have different shifts. Write \(e_p\) for the number of positions left uncovered and \(k_p\) for the number of intervals. Then the same conclusion follows if
\[
                       \sum_p(e_p+k_p)\le10^{-47}n^2.               \tag{2}
\]
No order among the distances along the intervals is required. The argument uses no large-order incidence or stability theorem.

### Two finite inputs

The following are used precisely in the forms indicated.

1. The proposition of rectangles-20261215.md on 65 consecutive shifts. In particular, a block \(X_0,\ldots,X_{M-1}\) of \(M\ge132\) targets with matches
\[
     |P_i-X_j|=|P_i-Y_{j+i}|,\qquad X_j\ne Y_{j+i},
         \qquad 0\le i<65,\quad 0\le j<M
\]
has two possibilities, provided all three lists have distinct entries internally and all points are vertices of the polygon. In the first, all \(X_j\) and \(Y_u\) for \(2\le u\le M+61\) lie on one circle. In the second,
\[
 X_j=C+A\lambda^{2j}+B\lambda^j,\qquad
 P_i=C+D\lambda^{-i},
\]
where \(A,B,D\ne0,\ |\lambda|=1,\ |A|=|D|\), allowing at most one pin to depart from the prediction. Departure requires \(D\lambda^{-i}=-\bar A B/\bar B\). These are the formulas of that proposition after translation, rotation and scaling. Its proof uses only the local analytic parts of algebraic_arcs.md §1 and incidences-20261215.md §3, with finite recurrences. No claim about asymptotic incidence counting is used.
2. The elementary inequality of maximum-stability-20261215.md. If \(P\) differs in at most \(10^{-6}q\) vertices, counting removals and additions, from a regular \(q\)-gon or a grid of \(q\) equally spaced rays with radii alternating between \(U\ge V>U\cos(2\pi/q)\), with \(q\ge10^5\), then some vertex has \(\lfloor n/2\rfloor\) distances. The alternating case has even \(q\).

## 2. Large single circles and a finite group observation

Measure angles in turns in \(\mathbb R/\mathbb Z\) unless radians are specified. For finite nonempty \(F\) write \(B=F-F\). If \(|B|<3|F|/2\), then \(B\) is a subgroup. Indeed for any \(a-b\in B\) the two sets \(F-a,F-b\subset B\) intersect in more than \(|F|/2\) elements. Thus every \(w\in B\) has more than \(|F|/2\) witnesses \(u\in F\) with \(u+w\in F\). For \(w,v\in B\) a common witness gives \(w-v\in B\).

Set
\[
     u=10^{-11},\qquad M=10^{24}.
\]
Suppose throughout that every \(D_p<\lfloor n/2\rfloor\) and that (1) or (2) holds. In particular \(b_p\ge1\) for every pin in (1), else two strict lists would see at least \(\lceil(n-1)/2\rceil\) different distances. In (2) always \(e_p\ge1\), since the position of \(p\) itself cannot be covered. Hence \(n\ge10^{47}\).

We first show that a circle containing \(a=n-s\) vertices with \(s\le200un\) is impossible. Let \(A\) be their set of angles, translated to contain zero. For each angle \(a_0\in A\), reflection \(x\mapsto2a_0-x\) retains all but at most \(s\) elements of \(A\). Indeed the distances to the other circle targets come in classes of at most two at this pin. The number of singleton targets is at most \(2D_p-(a-1)\le s\).

Put \(F=2A\) (pointwise doubling), \(B=F-F\), and let \(kB\) be a \(k\)-fold sumset. For \(w\in kB\) the number \(R(w)=|A\cap(A+w)|\) is at least \(a-2ks\) by composing reflections. Also \(\sum_w R(w)=a^2\). The subgroup generated by \(B\) equals \(2B\) in sumset notation. For small \(B\) this follows from the observation above. Otherwise \(|B|\ge3a/4\). If \(3B\ne2B\), take \(w\in3B\setminus2B\). Then \(B,w+B\) are disjoint and \(w+B\subset4B\), giving
\[
             a^2\ge|B|(2a-10s)>a^2.
\]
Equality \(3B=2B\) implies the assertion because the sumsets then stabilize and \(B=-B\) contains zero.

Write \(H_0\) for this finite subgroup of size \(d\). Since \(0\in A\), \(2a_0\in H_0\) for every \(a_0\in A\). The preimage under doubling consists of two cosets of \(H_0\), with populations \(s_1,s_2\) in \(A\). Every finite subgroup of size \(d\) is the grid of multiples of \(1/d\). Averaging \(R\) over \(H_0\) shows
\[
                     \sum_i s_i(1-s_i/d)\le4s .
\]
Retain each coset with \(s_i>d/2\). The omitted points and the holes in retained cosets together number at most \(8s\) by the last bound, and at least one coset is retained. The resulting regular polygon of order \(q=d\) or \(2d\) differs from \(P\) by at most \(9s\). This is less than \(10^{-6}q\), contradicting input 2. This step also works when the circle misses no point of \(P\).

## 3. A long matched block for most starting positions

First reduce (1) to (2). At pin \(p\), after the \(b_p\) deletions use the two strict lists. At most \(2D_p-(n-1-b_p)\le b_p-1\) surviving targets have no partner in the other list. Delete these too. Including \(p\) itself, at most \(2b_p\) vertices are excluded. The two remaining lists are matched exactly in reverse order.

Use the original cyclic order as \(U\) and its reverse as \(Y\). On each of the two surviving lists start a new interval whenever the successive entries are not consecutive in \(U\), or their partners are not consecutive in \(Y\). There are at most \(e_p\) breaks of the first kind together, each involving an excluded point. The same holds for the second kind because matching is a bijection of the lists in opposite order. Thus \(e_p+k_p\le3e_p+2\le 8b_p\), proving (2).

Now use (2). At a starting position in \(U\), take the list of \(M\) consecutive targets \(X_0,\ldots,X_{M-1}\). A pin is usable if the whole block belongs to one of its intervals. Thus it has a specified match to \(Y_{s+j}\) for some shift \(s\bmod n\) in the block indices. Each matched pair is distinct. At most \(M(e_p+k_p)\) starts fail at the pin, from uncovered positions or ends of the intervals.

Consequently all but at most \(M\,10^{-47}n/u<un\) starts have at least \((1-u)n\) usable pins. Call these starts good, and assign the start to its middle target \(X_{M/2}\). This assignment is injective.

## 4. The case of almost all shifts

Fix a good start. Each shift has at most two pins, since the pin lies on the perpendicular bisector of \(X_0,Y_s\) and no three vertices are collinear. Suppose there are fewer than \(un\) shifts with two usable pins. Then fewer than \(2un\) shifts are missing. List the shifts linearly from 0 to \(n-1\) and choose one pin for each occupied shift. This lists distinct pins. There are at most \(2un+1\) runs of consecutive occupied shifts.

Apply input 1 on every window of 65 shifts within a run. The requisite \(Y\)-list has length \(M+64<n\). All windows must be of the same type. In fact a genuine two-frequency \(X\) cannot lie on a circle, since the coefficient at \(\lambda^{2j}\) in \(|X_j-C'|^2\) would force \(C'=C\) and the coefficient at \(\lambda^j\) would then contain \(A\bar B\ne0\). The order of \(\lambda\) is at least \(M\), or infinite, by distinctness. This argument uses only independence of five exponentials on five consecutive indices.

In the circular case, shifts in runs of length at least 65 supply corresponding \(Y\)-entries on the same circle, for example \(Y_{s+2}\) for each such \(s\), by any window containing \(s\). At most \(2un+64(2un+1)<200un\) entries are missed. This contradicts §2.

In the other case the known \(X_j\) uniquely determine \(C,A,B,\lambda\). Indeed the exponentials on the union of two proposed spectra have at most five distinct bases, so Vandermonde independence applies. Interchanging the two nonconstant bases would require \(\lambda^3=1\). In any run of length at least 65, the pin predictions \(C+D\lambda^{-i}\), indexed from the start of the run, agree from window to window. Two successive windows have 64 common pins, at least one agreeing with both predictions, which fixes the relative phase. A pin can differ only at an index where its predicted position is \(C-\bar A B/\bar B\), independent of the window. Such positions are separated by at least \(M\). The total number of polygon vertices lost from the circle of centre \(C\) and radius \(|A|\) is at most
\[
      2un+65(2un+1)+n/M <200un .
\]
This counts missing shifts, short runs, and exceptions in the long runs. The pins of occupied shifts are distinct, which is why a count by shifts suffices. This again contradicts §2.

Thus **every good start has at least \(un\) shifts with two pins**. No further analytic classification is needed.


## 5. Double shifts give a large circle through each good middle target

At a double shift \(s\), reflection \(F_s\) across the line of the two pins maps \(X_j\) to \(Y_{s+j}\) for every \(0\le j<M\), since the line is their common perpendicular bisector. Among the double shifts take two at forward cyclic distance \(d\le1/u\), choosing the shorter available forward gap by averaging. Composition of their reflections gives
\[
                       F_sF_{s+d}(X_j)=X_{j+d}\qquad(j+d<M).
\]
A translation is impossible because \(X_0,X_d,X_{2d}\) are noncollinear. Hence this is a rotation about a point \(O\), with complex multiplier \(\lambda\) of order at least \(\lfloor M/d\rfloor\) or infinite. On every residue class of \(j\bmod d\) the \(X_j\)'s form a rotation sequence about \(O\) with nonzero radius.

Partition the linear shifts into intervals of length \(M/4\), allowing one shorter interval. Group the usable pins by the interval of their shifts and the residue modulo \(d\) within that interval. Delete groups of fewer than three pins. At most \(10dn/M\) pins are deleted since there are at most \(5n/M\) intervals.

Take any remaining pin \(p\) with shift \(s\) and two others in its group. Use the three matches on the common \(Y\)-block. At the indices
\[
                 s+M/2+kd,\qquad -2\le k\le2
\]
all three matches apply, since shifts in one interval differ by less than \(M/4\). The three corresponding lists of \(X\)-points have the form \(O+A_i\lambda^k\), with \(|A_i|=R=|X_{M/2}-O|>0\) independent of \(i\).

Put \(Z_k=Y_{s+M/2+kd}\). Each of the three pins \(p_i\) supplies the equality
\[
 |Z_k|^2-2p_i\cdot Z_k=|O+A_i\lambda^k|^2-2p_i\cdot(O+A_i\lambda^k).
\]
The right side belongs to the span of \(1,\lambda^k,\lambda^{-k}\). Since the pins are noncollinear, the two coordinates of \(Z_k\) and its squared norm all belong to that span. Write \(Z_k=E_0+C\lambda^k+D\lambda^{-k}\) in complex coordinates. The five distinct powers of \(\lambda\) at frequencies \(-2,-1,0,1,2\) give independent sequences at the five indices. Hence \(C\bar D=0\) from the norm. The five distinct \(Z_k\) form a circle sequence of positive radius \(S\). Comparing constant terms gives
\[
          |E_0-p_i|^2+S^2=|O-p_i|^2+R^2
\]
at all three pins. Thus \(E_0=O,\ S=R\), again by noncollinearity.

In particular \(x=X_{M/2}\) and \(Y_{s+M/2}\) lie on the same circle of centre \(O\). They are distinct and equidistant from \(p\). Except for the at most one pin \(p=O\), they are reflections across \(Op\). We have proved the following.

> Every good middle target \(x\) can be assigned to a circle through it such that for at least \((1-2u)n\) distinct pins \(p\ne O\), reflection in \(Op\) carries \(x\) to another polygon vertex on that circle.

Indeed \(10d/M+1/n\le u\). A particular image of \(x\) occurs at most twice, since at most two pins lie on its bisector line with \(x\). Thus every assigned circle contains at least \((1/2-u)n\) polygon vertices.

## 6. Two large circles

At most two circles can be assigned because distinct circles meet in at most two points. One circle would include all good middle targets, impossible by §2. Suppose there are two with centres \(O_1,O_2\). For each circle let \(A_i\) be the angles of the good middle targets assigned to it (measured about its own centre). The assignments are disjoint as point sets. Write \(a_i=|A_i|\). The bound in §5, at most two shared points and fewer than \(un\) unassigned points give
\[
              (1/2-3u)n\le a_i\le(1/2+2u)n .                     \tag{7}
\]

Fix one such circle, writing \(A,O,a\) for its data. Put
\[
          B=\{\,2\arg(p-O):p\in P,\ p\ne O\,\}
\]
in turns modulo one. For each \(v\in A\), at least \((1-2u)n\) pins reflect its point to another vertex of the circle. At most \(un+2\) points of the circle are outside the assigned set, and each is an image for at most two pins. Therefore all but \(5un\) pins have doubled angle in \(v+A\). In particular
\[
       |B\cap(v+A)|\ge(1/2-3u)n,\qquad |B|\le a+5un.
\]
Consequently any \(v+A,w+A\), \(v,w\in A\), have intersection size at least \(a-20un\). Summing multiplicities over the difference set gives
\[
             |A-A|\le \frac{a^2}{a-20un}\le a+21un<3a/2.
\]
By §2 this difference set is a subgroup \(H_i\) of order \(d_i\), so \(A_i\subset\alpha_i+H_i\) for any \(\alpha_i\in A_i\). On its own circle the assigned set misses at most \(21un\) slots of a regular \(d_i\)-gon. Also all but at most \(5un\) pins of the **whole polygon** have doubled angle about \(O_i\) in \(2\alpha_i+H_i\).

### Excluding two different centres

Both centres are interior to \(K\), since the points assigned to each circle have maximum angular gap less than \(0.01\) radians by (7) and the missing-slot bound. Their convex hull contains even the closed concentric disk of half their radius.

Suppose \(O_1\ne O_2\), with separation \(L\). Choose one of the two regular grids, denoting its radius by \(R\), with \(L\ne R\). Such a grid exists. If both radii equalled \(L\), a retained point of the first grid in direction within \(0.01\) of the second centre would lie strictly inside the half-radius disk of the second, impossible for a vertex. Call the chosen centre \(O_i\), the other \(O_j\).

At least \(d_i-2(21un+5un)\) consecutive grid pairs have both endpoints assigned and both doubled angles about \(O_j\) in \(2\alpha_j+H_j\). These pairs occupy disjoint angular interiors about \(O_j\) because \(O_j\) is interior to \(K\) and the assigned points occur in their circular boundary order. To make the angle choice explicit, the assigned vertices occur in that order in \(P\) by convexity. Their positive angular increments about \(O_j\) over the whole list add to \(2\pi\). An increment for a selected pair is neither zero nor \(2\pi\) since every ray from \(O_j\) contains just one vertex. Each selected increment is a positive integral multiple of \(\pi/d_j\) radians.

Put \(H=\pi/d_i\), and measure the midpoint angle \(\beta\) of a selected consecutive pair on its grid relative to the direction from \(O_i\) to \(O_j\). By the dot product and determinant at \(O_j\) the cotangent of the positive increment is
\[
 \frac{R^2\cos(2H)+L^2-2RL\cos H\cos\beta}
      {2R\sin H(R\cos H-L\cos\beta)}.                              \tag{8}
\]
This can also be read projectively at zero denominator. It is an injective fractional linear function of \(\cos\beta\), since its determinant is a nonzero factor times \(L(L^2-R^2)\). Thus any one increment occurs at most twice on the grid. If there are \(m\) selected pairs their total increment is at least \(m^2\pi/(4d_j)\). This exceeds \(2\pi\), since \(m>0.49n,\ d_j<0.51n\). The contradiction proves \(O_1=O_2\).

### Recovering a full model

With the same centre, at least \((1-10u)n\) pins have doubled direction in both \(2\alpha_i+H_i\). Each value comes from at most two pins. Thus the intersection has more than half the size of either coset. A nonempty intersection is a coset of the intersection subgroup, so the two subgroups and cosets agree. Write \(d=d_1=d_2\). The original angular cosets \(\alpha_1+H_1,\alpha_2+H_2\) are different, since the two assigned populations together exceed \(d\), and each ray from the common interior centre contains at most one vertex. Their union is the grid of order \(2d\), by doubling.

Fill in all missing slots with their assigned circle radii \(U\ge V\). Some grid triple of successive slots of radii \(U,V,U\) is fully occupied, since at most \(42un\) slots were missing, each spoiling at most two such triples. The middle vertex is strictly beyond the chord through its neighbors, as the common centre is interior to the hull of the assigned vertices and the angular order is the boundary order. Thus \(V>U\cos(\pi/d)\). With \(q=2d\) the resulting model differs from \(P\) in at most \(43un<10^{-6}q\) points. Input 2 gives the desired contradiction. This proves (2), hence (1).

## 7. Rotation corollary

For a rotation of even order there is a central symmetry. An antipodal pair of vertices of largest radius bounds a diameter disk containing the polygon. The two chains from one of the pair to the other have strictly increasing distances from their starting vertex, by the obtuse-angle test. This already gives the result.

Use the actual boundary order in (1). For odd \(h\ge 3\cdot10^{48}\) put \(\phi=\pi/h,\ c=\cos\phi,\ t=n/h\). Normalize the largest radius to 1. The largest-radius orbit contains the disk of radius \(c\) in its convex hull. By the monotonicity proof of rotation.md, §2, from every pin the two lists out to unsigned angle \(\pi-3\phi\) about the rotation centre have strictly increasing distances. For completeness, at an edge point of radius \(s\) and angle \(\theta>0\) from the pin's ray, let the outward unit normal have argument \(\theta+\eta\). Since \(s\cos\eta\ge c\), we have \(|\eta|\le\phi\). Up to \(\theta=\phi\) the tangent directions traversed are in an interval of length at most \(3\phi<\pi/2\), so the displacement from the pin has positive dot product with the current tangent. For \(\phi\le\theta\le\pi-3\phi\) that dot product is
\[
              r\sin(\theta+\eta)-s\sin\eta,\qquad r\ge c
\]
where \(r\) is the radius of the pin. It is positive for \(\eta\le0\). For \(\eta>0\), divide by \(\sin\eta\) and use
\[
 r(\sin\theta\cot\eta+\cos\theta)-s
       \ge c\,\sin(\theta+\phi)/\sin\phi-1\ge 2c^2-1>0.
\]
Reversal handles the other list. The removed open arc of length \(6\phi\) contains at most three targets from each orbit. Hence \(b_p\le 3t\) for all \(p\), and (1) applies.

## 8. Scope and controls

The numerical assumptions are sufficient. The argument forces a putative failure to have a positive proportion, at least \(10^{-48}\), of deletions in the sense of §1. There is no claim that this is impossible for arbitrary polygon shapes. For example, in polygons close to flat-sided triangles many rows can turn several times. Replacing equality by approximate matching would invalidate the reflection and recurrence steps.

See check_ordered_density.py for exact checks of the counting constants, the angular determinant, the five-term overlap argument and the finite group estimates. The tests complement the proof. They do not verify the full analytic and geometric arguments of the cited earlier drafts.
