# Odd extreme fibres on concentric circles

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This continues angular-extremes-20261215.md. It makes no use of the proposed large-order result and does not prove the full conjecture. The finite checks use Python integers and rational enclosures. Claims are provisional pending independent review.

## 1. Result and accounting

Use the notation there. In particular \(n=2m,\ R>1,\ D=R^2-1,\ a=|A|,\ b=|B|,\ \delta=b-a\). Suppose every vertex sees fewer than \(m\) distances. Suppose a nonconstant real solution of the same-layer midpoint equations has an extreme fibre containing \(k=\delta+3\) inner points \(K\). This note derives a contradiction. Together with the earlier result this gives
\[
 k\ge\delta+4\quad\text{at every extreme},\qquad
 a\le b\le 2a-8,\qquad
 2\le d\le\left\lfloor b/(\delta+4)\right\rfloor .
\]
Here \(d\) is the real dimension of the label space, including constants. Only the conclusion that some nonconstant solution exists uses rational-rings-20261215.md.

Write \(k=2h+1\). The other extreme gives \(b\ge2k,\ a\ge k+3\). Put \(B'=B\setminus K\), of size \(a-3\). A pin with the chosen extreme label can see a tie between targets of the same layer only if both have the chosen label. Thus every pin in \(K\) has at least \(h-1\) disjoint pairs in \(K\setminus\{p\}\). Call it saturated if there are exactly \(h-1\), so two targets remain unpaired. Denote these pins by \(S\). They see \(m-1\) inner distances. All outer distances at them must therefore match inner distances, and each outer point is within distance two of all of \(S\). At each remaining pin of \(K\) there are \(h\) pairs and at most one unmatched outer distance. Each outer point in the extreme fibre, in the set \(A_0\) say, must have \(h\) inner pairs in \(K\). Thus every other outer distance there must match an inner distance.

At \(p\in S\), let \(j\) be the number of distinct levels from \(K\) matched by an outer target and \(l\) the number of pairs of equidistant outer targets. Then
\[
 j+l\ge 3,                                                        \tag{1}
\]
since at most \(a-3\) other values can be supplied by \(B'\). When equality holds every distance to \(B'\) must be matched. In particular if there are no outer pairs and only three possible matching levels from \(K\), the difference of the two distance multisets from \(p\) to \(A\) and to \(B'\) is exactly those three levels, each once. Call these **determined pins**.

For variable unit \(p\), set \(Z=\sum_A x-\sum_{B'}y,\ t=aD\). Then
\[
 F(p)=\sum_A |p-x|^2-\sum_{B'}|p-y|^2=6+t-2\Re(\bar p Z).
\]
The difference \(H(p)\) for fourth powers has trigonometric degree at most two with constant term \(18+(6+D)t\). These follow by expansion, since the mean fourth power for radius \(R\) is \(6+6D+D^2\). Thus three determined pins recover \(t\), which must be positive. Five recover the constant term of \(H\), which must exceed \(18+6t\). Other pins give consistency tests.

We also use the local strict-convexity inequality (1) in angular-extremes-20261215.md, Section 4. In angles from unit \(p\), orient the positive side towards an outer point at unsigned angle \(\beta\) matching a unit target distance of unsigned angle \(\alpha\). We have
\[
 0<\beta<\alpha\le\pi,\qquad
 2(\cos\beta-\cos\alpha)=D-2(R-1)\cos\beta .
\]
If unit points at \(\alpha,\tau\) on this side are present, with \(\alpha<\tau<\pi\), then
\[
 D>L(\alpha,\tau)=
 8\sin(\alpha/2)\cos(\tau/2)\sin((\alpha+\tau)/2)
 =4\cos(\tau/2)[\cos(\tau/2)-\cos(\alpha+\tau/2)].                \tag{2}
\]
When two outer points are tied, either sign for the matching unit target can be used by choosing the outer point on that side.

## 2. Classifying the possible \(K\)

**Claim.** For odd \(k\ge7\), a circular set with at most two singletons among the other \(k-1\) points at every pin is a regular \(N\)-gon with \(d_0\) deletions and \(e_0\) additions on the intervening halfsteps, where \(d_0+e_0\le2\). For \(k=5\) there are seventeen possible shapes up to rotation and reflection. The proof includes the finite parameter and difference-set checks in check_odd_shapes.py.

First, for \(k\ge5\) all angular differences in \(K\) are rational in turns. The same-layer reflection equations on \(K\) alone admit only constant real labels, since each extreme of a nonconstant solution would need \(k-2\) points. Apply the integer lifting argument of angular-extremes-20261215.md. For \(k=5\), choose one pair at each vertex. Four independent equations have, after dropping the common rotation coordinate, determinant at most 16 in absolute value. Indeed each row \(2e_p-e_x-e_y\) is a sum of two differences. After expansion the sixteen determinants of incidence minors are \(0,\pm1\), by expansion on a column with at most one entry or the zero row sums when none exists. The four rows span the zero-sum space so deleting one coordinate preserves independence. Thus \(K\) lies on a regular grid of size at most 16. The routine five() checks all five-subsets containing 0, reduced by rotations, reflections and common factors, and returns seventeen.

For \(k\ge7\), translate in turns and let \(N\) be the order of the group generated by \(2(K-K)\). Use indices modulo \(2N\) so \(K\) consists of even indices \(2A_1\) and odd indices \(2A_2+1\), with \(A_i\subset\mathbb Z/N\) and sizes \(u\ge v\). Let \(F\) be the set of indices reduced modulo \(N\), \(r=|F|\). Then \(F-F\) generates \(\mathbb Z/N\), \(r\ge(k+1)/2\), and the \(k-r\) doubled residues \(J\) represent antipodal pairs. For \(j\in F\), reflection acts on \(A_1,A_2\) by \(x\mapsto j-x,\ j-1-x\), respectively. It loses at most two points total, at most one when \(j\in J\), since the fixed antipode uses one singleton.

Let \(M=|F-F|\). Composing two reflections gives
\[
 M(k-4)+\begin{cases} k+2,&r<k,\\4,&r=k\end{cases}
 \ \le u^2+v^2.                                                 \tag{3}
\]
Indeed every translation in \(F-F\) has total overlap at least \(k-4\), and all translations together have overlap sum \(u^2+v^2\). If \(J\ne\emptyset\), add one for each residue of \(F-J\), another for each of \(J-J\) and two for zero. Otherwise add four for zero.

Here are two ways to bound the ambient order.

* If \(M<3r/2\), the difference set is a subgroup. In general if \(|X-X|<3|X|/2\), every difference translates \(X\) to a set with more than half overlap, by intersecting \(X-x,X-x'\) in \(X-X\). Two such overlaps intersect, proving closure under differences.
* If \(r<u\), then \(N\) is even, and \(v>0\) by generation. Set \(F_0=2A_1,\ F_1=2A_2+1\) modulo \(N\). If \(M<5\lceil u/2\rceil/2\), the odd part of \(F-F\) has size at least \(|F_0|\). The even part thus has size less than \(3|F_0|/2\). So \(F_0-F_0\) is a subgroup \(H_0\). The set \(F_1\) must lie in one coset of \(H_0\), since otherwise there are at least \(2|F_0|\) odd differences. Likewise the cosets containing \(F_1-F_0\) and its negative must coincide. Hence the union of \(H_0\) with that coset is a subgroup containing \(F-F\). In the quotient, the two cosets differ by an element of order two. By generation \(N=2|H_0|\), so \(M\ge N/2+|F_0|\). In particular \(N\le2(M-\max(\lceil u/2\rceil,r-v))\), using \(|F_0|\ge r-v\). We have allowed for the possibility that the odd differences fill only part of their coset.

Set \(d_0=N-u\), \(e=\min(v,N-v)\). Reflection deficits are unchanged on passing to a complement, so summing the overlaps of the two sets of sizes \(d_0,e\) under these \(r\) reflections gives
\[
 r(d_0+e-2)+(k-r)\le d_0^2+e^2.                               \tag{4}
\]
Each size \(z=d_0,e\) separately satisfies \(r(z-2)\le z^2\).

For \(k\ge41\), \(u\ge21\) and each translation in \(F-F\) has overlap at least \(u-4\) in \(A_1\) alone, so \(M\le\lfloor u^2/(u-4)\rfloor\le u+4\). Either \(r\ge u\) and the first argument applies, or the second applies. Both give \(u\le M,\ N\le u+8\). By (3), \(v(u-v)\le4u\), hence \(\min(v,u-v)\le8\) and \(e\le16\). Since \(r\ge21\), neither \(z=d_0,e\) can be in \([3,16]\). Then (4) gives \(d_0+e\le2\). If \(v\) is near \(N\), this is the full \(2N\)-grid with at most two deletions. Otherwise it is the \(N\)-grid with \(d_0\) holes and \(v\) extra midpoints. In either case rename the base order \(N\) and the number of added points \(e_0\).

For \(7\le k\le39\) the routine parameters() loops over \(u,r\), applies (3), the two bounds on \(N\) just proved and (4). For odd \(N\) use \(r\ge u\), for even \(N\) use \(v>0,\ r\ge\lceil u/2\rceil+\lceil v/2\rceil\). The only residual case apart from the special families below is \(k=9,\ u=N=6,\ v=3\). There the three odd indices on a 12-grid would need a reflected pair at each of the three even axes, since every even pin has a fixed antipode. Every pair used would have to sum to a multiple of four, impossible for all three pairs of odd numbers. The script also checks this directly.

* For \(v=1\), the odd point cannot pair with an even point at an even pin. So the even points have the one-singleton property of angular-extremes-20261215.md, Section 2. The additional point needs at least two pairs among them, so at least one pair in their regular part. Its axis must be a grid axis. This gives the claimed forms, including the possibility of filling a hole.
* For \(v=0,\ k=7,9\), \(N\) is odd. The difference support \(E\) of the angles in turns is invariant under doubling. In fact the two-reflection overlap \(k-4>0\) gives \(2E\subseteq E\), and doubling is injective here. By (3) its size is \(M\le15\). Orbits under negation and doubling on nonzero differences have size \(2j\le14\), so all denominators divide some \(2^j\pm1\), \(1\le j\le7\). The routine odd_supports() forms every union of these orbits with 0 of size at most 15, and tests all \(k\)-subsets of this support containing 0. It checks the reflection bound and the exact difference support, leaving only ambient orders \(k,k+2\). For \(k=7,9\) the respective numbers tested are 150,986 and 140,024.

## 3. The regular case, including \(k=3\)

Let \(K\) be regular and \(s=\pi/k\). All its pins have slack one. Any point of \(A_0\) must have an axis through a member of \(K\) and thus must be its antipode in direction. We claim \(D<4\sin^2(s/2)\). Otherwise each outer point has distance greater than two to at least one pin, using the pin nearest its opposite direction. As \(a>k\), some pin has two such targets. They must be tied, so belong to \(A_0\). Their angles from the pin are odd multiples of \(s\), at most \(\pi-2s\). Every outer point would then be farther than two from at least two pins, by using the two nearest pins to its opposite direction. This gives more than \(2k\) incidences, impossible because each pin has only one unmatched level and outer multiplicity at most two.

At any pin a matched outer pair would have \(s\le\beta\le\pi-2s\). The matched angle is \(<\pi-s\), since
\(\cos\beta-\cos\alpha\le D<2(1-\cos s)\le\cos s-\cos2s\).
Choosing the next grid ray after that matching target in (2) gives a contradiction. Likewise a matched level belonging to \(K\) with \(\alpha<\pi-s\) is impossible, since the matching target in \(K\) is available on the same side. In both applications \(s\le\alpha<\tau\le\pi-s,\ \tau-\alpha\le2s\). Then
\(\sin(\alpha/2)\cos(\tau/2)\ge\sin(s/2)\cos(3s/2)\)
by minimizing at fixed gap and taking endpoints, and \(\sin((\alpha+\tau)/2)\ge\sin s\). This suffices for \(k\ge5\) as \(4\cos(s/2)\cos(3s/2)>1\). For \(k=3\) use instead \(\sin(\alpha/2)\cos(\tau/2)\ge\sin^2(s/2)\) and \(2\sin s>1\).

If \(A_0\ne\emptyset\), the inner antipode of a member has its one unmatched level occupied by that unique outer point. Otherwise choose any pin of \(K\). At this pin all outer distances are distinct, so at least \(a-1-(a-3)=2\) levels of \(K\) must be used. Only \(\pi-s\) remains.

## 4. Grids of order \(N\ge15\) with changes

Write \(s=\pi/N\), call the base grid the core, and restrict \(S\) for this section to saturated core pins. By parity the possibilities are one change for even \(N\), two changes for odd \(N\). A core pin is unsaturated precisely when its reflection preserves \(K\). For even \(N\) with a deletion the pin opposite the hole is the only such core pin, and with an addition there is none. For odd \(N\) two holes or two additions give at most one preserving core reflection, the one exchanging them. With a hole and an addition the pin on the core axis of the hole is itself absent. Thus at most three core positions are absent from \(S\).

For every outer point,
\[
 D<4\sin^2 s.                                                     \tag{5}
\]
If its opposite direction is within \(2s\) of \(S\), this follows from distance at most two. The only way to have a wider gap is with two holes in an odd grid. Indeed the absent positions are the two holes and their midpoint modulo the odd grid. Consecutive absent positions force the two holes to be one or two steps apart. In the former case the missing midpoint lies opposite the short arc and only the two holes are consecutive. In the latter case the three absent positions are consecutive. In either case a direction in a wider gap is within \(6s\) of both holes. Hence in the direction of the outer point itself, the closest core point and its next neighbour on the side away from the outer point are both present. Their supporting line gives \(R\cos(2s)<\cos s\). This implies (5) by
\[
 \frac{\cos^2s}{\cos^22s}-1
 =\frac{\sin3s\sin s}{\cos^22s}\le4\sin^2s
 \qquad(s\le\pi/10),
\]
equivalently \(16\cos^4s-20\cos^2s+5\ge0\).

Keep only pins of \(S\) with the final nonantipodal grid position present on both sides. Its angle is \(L_*=\pi-s\) for odd grids and \(\pi-2s\) for even grids. Discarding at most \(2d_0\) pins suffices. At such pins the following obstruction applies. If a match has a same-side inner target of angle \(s\le\alpha<L_*\), take the next core point \(\tau\) on that side. We have \(\tau-\alpha\le6s,\ \tau\ge2s,\ \tau\le L_*\). For core target angles \(\alpha\le L_*-2s\), or for arbitrary \(\alpha<L_*\) in an even grid,
\[
 \sin((\alpha+\tau)/2)\ge\sin(3s/2),\qquad
 \sin(\alpha/2)\cos(\tau/2)\ge\sin(s/2)\cos(7s/2).
\]
The second bound follows by fixing the gap as in Section 3. These contradict (2) and (5), because \((1+2\cos s)\cos(7s/2)>1+\cos s\) for \(s\le\pi/15\). For instance \(\cos s>0.97,\ \cos(7s/2)>0.74\) there.

Thus the possible matching levels from \(K\) are the distance to each added point, the distance to each hole (if its reflected counterpart remains), and the one or two final levels. There are at most three in all. We still need to rule out duplicates from \(A_0\) at five such pins.

Every point of \(A_0\) reflects at least one pair of core points, since \(h>e_0\). Its ray is a grid ray or a halfstep. For even \(N\) retain only pins for which the opposite pin also passed the preceding exclusions. This keeps at least \(N-6\), because \(S\) is antipodally symmetric and there was at most one hole. An outer duplicate at one member would be a duplicate at both, hence matched at the end where the unsigned angle satisfies \(s\le\beta\le\pi/2\). Then \(\cos\beta-\cos\alpha\le D<4\sin^2s<\cos2s\) gives \(\alpha<L_*\). Choose the same-side target to obtain the obstruction above.

For odd \(N\), at most three outer rays can occur in \(A_0\). With two holes a reflection leaving only one singleton must preserve the two holes as a set or fix a hole (otherwise a remaining core point is fixed and two more are unmatched). This gives three axes. With two additions these additions must pair with one another, because a core point is already fixed. With one hole and one addition the addition is the singleton and the reflection must fix the hole. Each axis contributes at most one outer point because there are no outer antipodes. So there are at most three outer pairs, each tied at at most one core pin as the grid order is odd. We retain at least \(N-3-4-3\ge5\) pins without duplicates.

Equation (1) now forces all three listed levels and all of \(B'\) at each of the retained pins. The expressions for \(F,H\) therefore agree identically on the unit circle with the corresponding sums of the three listed squared and fourth powers. This uses five distinct pins and trigonometric degree at most two. For odd \(N\) write \(f=2+2\cos s\). There are two virtual unit targets (the changes) and the constant squared distance \(f\). Taking constant terms gives
\[
 6+t=4+f,\qquad 18+(6+D)t=12+f^2,
\]
impossible since \(-6+6f-f^2>0\) on \([2,4]\). For even \(N\), put \(f=2+2\cos2s\). There is one virtual target and constant levels \(f,4\), giving
\[
 6+t=2+f+4,\qquad 18+(6+D)t=6+f^2+16,
\]
impossible since \(-4+6f-f^2>0\) on \([2,4]\).

## 5. Small geometry checks

The companion check_odd_geometry.py reads check_odd_shapes.py. Together they test the seventeen five-point shapes and all changes on core grids \(N<15\) with \(k\ge7\). With at most two changes only one relative displacement matters, modulo rotation and reflection. The routine small_shapes() enumerates them. These are checks on a single extreme fibre. There is no size bound on the rest of the polygon.

For each geometry input \(n_0,K_0\), the input uses a regular \(n_0\)-grid. Double the indices of \(K_0\) and measure angles in units \(\pi/n_0\) modulo \(2n_0\), so all potential axes through reflected pairs are available. We write \(c_j=\cos(j\pi/n_0)\), \(f_j=2-2c_j,\ g_j=2+D-2R c_j\). Form \(S\) exactly and the set \(T\) of unoccupied rays giving \(h\) pairs of \(K\), which contains all \(A_0\) directions. Here \(S\) again includes all saturated pins of \(K\).

For clarity these are the necessary tests used by inspect().

1. An outer direction with cosine \(c\) from a saturated pin has \(D\le C(c)=(c+\sqrt{c^2+3})^2-1\) by distance at most two. This function is increasing. The largest gap \(G\) of \(S\) also gives \(D\le C(-c_{G/2})\). Bound \(D\) separately on each unit angular interval using the maximum of the endpoint cosines for every pin. For any successive points \(q,q+g\) of \(K\) with gap less than a half circle and with this interval outside that arc, the outer point satisfies \(R\cos(\theta-q-g/2)\le c_{g/2}\) by convexity. Use the smaller endpoint cosine whenever positive to get a further upper bound. These endpoint extrema are valid since the relevant axes and their antipodes are integral indices. Also take the largest interval bound as an additional bound on all of \(D\). At an exact candidate ray the same procedure uses an interval of length zero.
2. For a target level \(f_\alpha\) from \(K\), try both signs for the matching outer ray. When the signed inner target is present and there is a subsequent signed point \(\tau\) before the half circle, use the lower bound (2). On each angular interval \([j,j+1]\) from the pin on the chosen side with \(0\le j<\alpha\), use its upper bound \(M\) for \(D\). The distance increases in both angle and outer radius. Require \(M+2c_\alpha\ge2\sqrt{1+M}c_{j+1}\). This gives an upper list of matchable levels.
3. For a putative duplicate from \(A_0\) at \(\pm\beta\) around a pin, both rays must belong to \(T\) and cannot be antipodes. Use the smaller of their upper bounds for \(D\). For each sign of the matched unit target, take the first point \(\tau\) of \(K\) beyond \(\beta\) on that side. If \(\tau\) is before the half circle and \(M+2c_\tau<2\sqrt{1+M}c_\beta\), the matched angle is strictly below \(\tau\). Then \(M\) must reach the smaller of \(L(\beta,\tau)\) and \(4\sin^2\tau\). These are the endpoint values of \(L(\alpha,\tau)\) for \(\beta\le\alpha\le\tau\), and its only possible interior critical point is a maximum. Finally the same pair must survive at any antipodal saturated pin too.
4. Reject by (1) if the two list sizes sum to less than three. At every determined pin use the listed values of \(F,H\). Three values interpolate \(F\) and test positivity of \(t\) and all other first moments. Five recover the constant of \(H\). If \(k=5\) and four pins are determined, also check the fifth pin \(p_0\) if no outer duplicate is possible there. It has two inner \(K\) levels and one spare distance, so all of \(B'\) and both levels are used and exactly one outer value \(w\) is unmatched. Recover \(w\) by subtracting both squared levels from \(F(p_0)\), require \(w>0\), then use both fourth powers plus \(w^2\) for \(H(p_0)\).

The implementation uses intervals of integers scaled by \(10^{65}\), rounding out on every multiplication, division and root. Machin's formula and the first 60 terms of the arctangent series give the enclosure for \(\pi\), with error bounded separately for each inverse tangent by \(1/(121\cdot5^{121})\). The cosine series through degree 90 is used on \([0,\pi/2]\), with error at most \((\pi/2)^{92}/92!\). Each error is below one scaled unit. Discarding requires a strict sign on an interval, and divisions check exclusion of zero.

The 83 inputs give 9 capacity contradictions, 59 inconsistent first moments, 1 negative \(t\), 5 second-moment contradictions, 4 at a fifth pin, and 1 regular case already covered. The four further cases are treated next. The script records and checks the exact lists and interval constants used there.

## 6. Four residual shapes

**One seven-point set.** Here \(n_0=18\) and the determined pins are \(20,24,28,32\), with lists \((4,12,16),(8,12,16),(8,12,16),(4,12,16)\). In this paragraph only, halve all indices and write \(c_j=\cos(j\pi/9)\). The four prescribed values are given by
\[
 F(p)=6+\rho\cos((p-4)\pi/9),\qquad
 \rho=4(c_2+c_6+c_8).
\]
Indeed use \(2c_i c_j=c_{i+j}+c_{i-j}\) and \(1+2(c_2+c_4+c_6+c_8)=0\). This would give \(t=0\).

**Consecutive five on a grid of size six or seven.** Now \(n_0\in\{6,7\},\ K=\{0,2,4,6,8\}\) in doubled indices. All pins except \(p_0=4\) are determined with levels \(f_2,f_4,f_6\), whose sums are \(8,7\) respectively. Thus \(t=2,1\) respectively, and \(D=t/a\le t/8\). Write \(w=f_6\) and
\[
 \Delta=H(p_0)-(f_2^2+f_4^2+w^2).
\]
The constant term of \(H\) and its four known values give \(\Delta>11\) for six, \(\Delta>3.8\) for seven. For example if \(\lambda\) is the mean of the degree-two trigonometric cardinal function which is 1 at \(p_0\) and 0 at the four known pins, then
\[
 \lambda\Delta=18+(6+D)t-(f_2^2+f_4^2+w^2).
\]
The script verifies \(\lambda>0\) and the lower bounds at \(D=0\).

The only possible duplicate at \(p_0\) has cost \(g=g_1\) or \(g_{n_0-1}\). These choices are incompatible by the outer antipode prohibition. If there is no duplicate, all the inner distances at \(p_0\) and one extra value \(w\) are used, contradicting \(\Delta>0\). With one duplicate, the lists of distinct outer and inner distances have equal lengths and may differ by at most one entry on either side. Write \(U\) for the unmatched outer squared distance, \(V\) for the unused inner squared distance, allowing \(U=V=0\) if all match. The first and second sums give
\[
 w=g+U-V,\qquad \Delta=2(w-g)(V-g)=2(w-g)(U-w).
\]
For \(n_0=6\), \(w=4,\ U,g\le(1+R)^2<4.5\). If \(g\le w\) the second expression is at most 4, and if \(g>w\) the first is at most \(2(0.5)(4.5)\). For \(n_0=7\), \(3.8<w\le4,\ U,g<4.25\). If \(g\le w\) the second is at most \(2(4)(0.45)=3.6\), otherwise \(g-w\le2D\le1/4\) and the first is at most \(2(1/4)(4.25)\). These contradict the lower bounds.

**Split five on a grid of size seven.** Now \(K=\{0,2,4,8,10\}\), and \(p_0=2\). The pins at angular offsets \(\pm6\) from \(p_0\) are determined, with \(F=7,\ H=21\). Those at offsets \(\pm2\) also have the same three available inner levels \(f_2,f_4,f_6\). Their sole possible duplicate costs \(g=g_5\). If there is one duplicate, one inner value \(V\) is omitted, giving
\[
 F=7+u,\quad H=21+u(2g-u),\qquad u=g-V .
\]
Without a duplicate the same formulas hold with \(u=0\). As the two pins at offsets \(\pm6\) have equal \(F\), the affine expression for \(F\) is symmetric about \(p_0\). Thus the same \(u\) applies to both offsets \(\pm2\), and \(t=1+Cu\), \(C=-c_6/(c_2-c_6)\).

At \(p_0\) the two possible outer duplicate angles 3 and 4 cannot both occur, by antipodes. With no duplicate, \(H(p_0)\) is positive. With one, it is at least \(f_2^2+f_6^2+f_3^2-16>0\), since \(g_3,g_4>f_3\) and at most one inner value is omitted.

On the other hand, symmetrize \(H\) about \(p_0\) and interpolate the resulting quadratic in the cosine at \(1,c_2,c_6\). Its constant Fourier coefficient gives
\[
 A(H(p_0)-21)=3+D+[(6+D)C-2Bg]u+Bu^2,
 \qquad
 A=\frac{1/2+c_2c_6}{(1-c_2)(1-c_6)},\quad
 B=\frac{1/2+c_6}{(c_2-1)(c_2-c_6)} .
\]
Here \(-0.087<A<0,\ 0.698<B<0.699,\ 0.590<C<0.592\). The left side is below \(21(0.087)=1.827\). For \(u=0\) the right side is at least three. Otherwise an outer duplicate is matched, so \(3.24<f_5<g\le4\), implying \(D<0.76\). The linear coefficient of \(u\) is negative. For \(D\le1/4\), \(g\le f_5(1+D/2)<3.66\) by \(R\le1+D/2\). Thus its absolute value is below \(1.59\), giving right side at least \(3-1.59^2/(4\cdot0.698)>1.827\). For \(D>1/4\) its absolute value is below \(1.91\), giving at least \(3.25-1.91^2/(4\cdot0.698)>1.827\). Both are impossible.

## 7. Three inner points in the extreme fibre

Here \(a=b\). A nonregular triple has a saturated pin. Each saturated pin must have an outer pair by (1). Write the three angles in turns as \(\theta_i\). Any outer member of the fibre lies on an axis of one of the three inner pairs. These axes are distinct and have at most one outer point each. At a saturated pin \(i\), an outer pair uses two such axes, say sharing inner point \(j\). Thus
\[
 4\theta_i=\theta_1+\theta_2+\theta_3+\theta_j\pmod1 .
\]
If \(j=i\), the other two inner points are paired there, contrary to saturation. After rotation and relabelling write \(K=(0,x,-2x)\). At \(x\) either the other two points are paired, giving \(4x=0\), or the same saturated relation gives \(5x=0\) or \(7x=0\). Thus up to a change of the primitive step the orders are \(4,5,7\). At order four the two choices are mirror images. At order five the cyclic gaps are \(1,2,2\) or \(1,1,3\). At order seven the three positive gap sizes are \(1,2,4\).

Use doubled indices and \(f_j,g_j\) as before.

**Order four.** Take \(K=\{0,2,4\}\) on eight rays. At the antipodal pins 0 and 4, there must be an outer pair at unsigned step 1 or 3. These two choices cannot coexist, and there are no other possible duplicates. The lists of distinct outer and inner distances therefore agree at each pin. Project onto the axis pointing to index 0. Write \(U\) for the distinct outer projections and \(V\) for the projections of \(B'\), with no repetitions. The equalities are
\[
 U=(V\cup\{-1,0\})+D/2=(V\cup\{0,1\})-D/2.
\]
Thus starting at \(-1\) or 0 in \(V\cup\{-1,0\}\), steps of length \(D\) through \(V\) terminate at 0 or 1 respectively. Indeed the two starts and two ends are disjoint as directed roles, every inner node has one predecessor and one successor, and all steps increase strictly. The start 0 must lead to 1. Hence \(D=1/j\) for a positive integer \(j\), and each \(U\) value is a half-odd multiple of \(1/j\). The duplicate has projection \(\pm R/\sqrt2\), giving \(2j(j+1)=(2i+1)^2\), impossible.

**Order five, consecutive.** Take \(K=\{0,2,4\}\) on ten rays. The pair axes and the ties required at 0 and 4 force outer points at \(1,3,7\). At 2, strict convexity between the two nearby outer points gives \(R\cos(\pi/5)<1\), so \(D<0.53\). At 0 the duplicate angle is 3 and \(g_3<f_4\) (use \(R<1.237\)). A same-side matched angle must lie between steps 3 and 4. With the next ray 4, (2) gives \(D>\min(L(3,4),4\sin^2(4\pi/5))>1\), impossible. Here the arguments of \(L\) are in steps.

**Order five, separated.** Take \(K=\{0,2,6\}\). The forced outer points are \(1,3,9\). The saturated pin 0 sees the level \(g_3\le4\), so \(R<1.5\). Each of 0 and 2 has exactly one outer duplicate, at step 1, and both K levels are used. Thus \(F=7+D-2R c_1\) at both pins, and \(Z\) lies on the line of ray 1. Let \(z\) be its signed coordinate there. The outer pin at 3 has no outer duplicate, so its distinct outer and inner lists agree. Its two inner \(K\) levels are \(g_1,g_3\), of sum \(4+2D-R\). At radius \(R\) the expression for \(F\) gains \(3D\) in its constant term and its linear term is multiplied by \(R\). Consequently
\[
 6+t-2c_1 z=7+D-2R c_1,\qquad
 6+t+3D-2R c_2 z=4+2D-R.
\]
The second gives \(z>0\), whereas subtraction gives
\(2(R c_2-c_1)z=3+2D+R(1-2c_1)>0\), impossible.

**Order seven.** Take \(K=\{0,2,10\}\) on fourteen rays. All three pins are saturated, hence require three outer pairs, one for each axis. The candidate rays are \(1,5,6,8,12,13\). At pin 0 only step 6 survives the necessary geometric checks of Section 5, as checked by inspect() for this triangle. Thus \(6,8\) occur. The tie at 2 forces 12 and that at 10 is then automatic. Each pin uses both of its inner levels and has a duplicate at respective steps \(6,4,2\). Put \(W=\sum_K y\), with \(|W|=\sqrt2\) since \(f_2+f_4+f_6=7\). For each pin its duplicate at step \(j\) has \(f_j=7-\sum_{y\in K}|p-y|^2=1+2\Re(\bar p W)\). Since \(g_j=R f_j+(R-1)^2\), comparison of \(F\) at the three pins gives
\[
 t=R+(R-1)^2,\qquad Z=(1-R)W.
\]
Also \(g_6\le4\) implies \(D<0.2\). At the outer pin 12 there is no outer duplicate, so the expression \(6+3D+t-2\Re(\bar p Z)\), now for \(|p|=R\), must equal \(g_2+g_4<4+2D\). This is impossible as \(2R|Z|<2\sqrt2 D\).

This concludes exclusion of all odd extreme fibres of size \(\delta+3\). The remaining range on two circles still permits \(\delta=0\) and arbitrarily large fibres. The argument does not supply any reduction from arbitrary convex polygons to concentric layers.

## Reproduction

Run in the draft directory with Python 3:

    python3 -B check_odd_shapes.py
    python3 -B check_odd_geometry.py

The parameter checks report [959, 66]. The orbit checks report 29 and 46 successful patterns respectively, all belonging to the listed forms. The geometry checks give 59 first, 9 capacity, 5 second, 4 fifth, 2 consecutive, and one each regular, split, negative and zero by roots. The three order-four, separated order-five and order-seven triangles are checked additionally before printing those totals.
