# An explicit finite reduction for the convex pinned-distance problem

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This is a proposed quantitative version of asymptotic.md, with several arguments replaced. It needs independent mathematical review. It would reduce Erdős 982 to an explicitly bounded finite range. **The bound is enormous and the finite range has not been checked. No solution for every order is claimed.**

The problem at [Erdős 982](https://www.erdosproblems.com/982) asks for some vertex \(p\) of each strictly convex \(n\)-gon to have \(D(p)\ge \lfloor n/2\rfloor\), where \(D(p)\) counts distinct positive distances to its other vertices. The proposed result here concerns the maximum. For a proposed asymptotic average version see average-20261215.md.

## 1. Bound and proof dependencies

The following integers specify the cutoff by recursion. No expansion is needed.
\[
 \begin{gathered}
 m=83526,\quad t=4m,\quad
 \lambda=2^{-300},\quad\theta=\lambda^{20},\quad
 R=2/\theta,\\
 B(d)=2^{100000}d^{16},\quad
 D(d)=B(d)^{\,2^{4t}},\\
 d_0=2,\qquad d_{j+1}=d_j+D(d_j)^2,\qquad
 N_0=d_R^{100}.
 \end{gathered}                                                    \tag{1}
\]
We propose that the desired vertex exists whenever \(n\ge N_0\).

Here are the precise dependencies, each a private note in this directory.

* For the unrestricted blocks, use free_targets.md, §§3–7, with the first-order reconstruction of audit-20261215.md, §1 in place of the moving family in §6, and rich-motions-20261215.md in place of §2. The product and block counts will be made quantitative below. The part concerning mixed divisors in free_targets.md, §5 uses standard function-field facts and is particularly important to check independently.
* For free pins facing two algebraic targets use four-directions-20261215.md, §§1.3–1.4. Section 2 there is unnecessary for the maximum.
* For three algebraic components use paired-incidences-20261215.md, including the local analytic lemma in algebraic_arcs.md, §1 and the circular-target observation of incidences-20261215.md, §3. In fact only an effective bound negligible at fixed degrees is needed, so the earlier external incidence theorem with the degrees in algebraic_arcs.md could serve with a suitably specified constant and a larger cutoff.
* For near-regular grids use the elementary comparison for a complete grid in equal-steps-20261215.md, §1. Below we include the proof for independent deletion and insertion counts. There is no appeal to a theorem on cyclotomic points, a theorem on product sets or the earlier argument concerning composed families of curves.

## 2. A quantitative independent-product step

Fix \(d\ge2\). For this and the next section write \(B=B(d)\), \(D=D(d)\), \(b_*=B^{2^t}\), \(\beta=B^{-2^{3t}}\), and assume \(n\ge D^{100}\). Call \(A\subseteq P\) sparse at this stage if every nonzero real plane polynomial of degree at most \(D\) has fewer than \(n/D\) zeros in \(A\). Say that the vertices \(Y\) are assigned to a union of distinct nonlinear absolutely irreducible real curves of total degree at most \(d\), with smooth real arcs. When using such a union, take only points smooth on it and belonging to one component. For this section and the next, there is no assumption that \(A\) and \(Y\) cover \(P\).

Use two collections of tuples, each with at most \(n\) tuples. Each tuple consists of at most \(m\) plane entries from prescribed positions of a block, and the original blocks within a collection have disjoint vertex sets. We may retain only the specified positions including repetitions. Suppose at least \(B^{-(6m+10)} n^2\) pairs of tuples satisfy specified polynomial equations of degrees at most \(B\). Then one can choose irreducible complex varieties \(S,T\) for the two tuple spaces, defined over the reals with Zariski dense real smooth points, degrees at most \(b_*\), retaining at least \(\beta n^2\) of those actual pairs, so that the equations hold identically on \(S\times T\).

Here is a degree check for the selection. Start with the ambient spaces, whose dimension sum is at most \(t\). If an equation fails identically on the current product, write \(g n^2\) for the number of retained edges. Sum over first vertices the number of edges from all first vertices to the neighbours of each. This counts squared second degrees, hence is at least \(g^2n^3\). If at least half comes from first vertices where the equation is nonidentical on the second variety, a proper fibre cut retains at least \(g^2 n^2/2\) edges. Otherwise the first vertices where it is identical retain at least \(g^2 n^2/2\) edges because each neighbour has degree at most \(n\). This latter set lies in a proper cut on the first variety obtained by evaluation at one fixed point of the second. Choose an irreducible component carrying at least the average number of the surviving edges.

If a current component is nonreal, intersect it with its conjugate without losing real points, and choose an irreducible component again. If it is real but has no smooth real point, one can cut it properly by a hypersurface of degree at most its degree containing the singular locus. To see this for an irreducible \(k\)-dimensional variety of degree \(r\), take a generic linear projection to \(k+1\) coordinates, with image closure an irreducible hypersurface of degree at most \(r\). At one chosen point of each irreducible component of its singular locus in the source, the tangent space there has dimension at least \(k+1\). The same generic projection can be made surjective on each of these finitely many tangent spaces, hence on a dense open of each singular component. For this last assertion choose the points generic on their components so that the ranks of the defining Jacobians are maximal there, and use the tangent kernels on those opens. Differentiating the pullback of the hypersurface equation then shows that all its first derivatives vanish at the images of the singular locus by closedness. Pull back any nonzero partial derivative, which is nonzero generically in characteristic zero. This gives the desired cut. The full ambient space needs no such cut. A real irreducible variety with a smooth real point has Zariski dense smooth real points by the real analytic implicit function theorem.

At each cut the dimension sum drops by at least one. A degree bound initially \(B\) can be squared at each step, including the sum of the degrees of the available components. Thus it stays at most \(b_*\). The new density is at least \(g^2/(2b_*)\). After at most \(t\) steps the retained density is at least
\[
 \left(\frac{B^{-(6m+10)}}{2b_*}\right)^{2^t}\ge\beta.
\]
Equations involving only one collection can be included. Which of the original inequalities and distinctness conditions hold generically is decided by their nonvanishing at actual retained pairs, as in the cited arguments.

Two projection observations will be used. A plane entry of tuples in \(A\) is dominant on its variety. Indeed at least \(\beta n\) different values occur since the blocks are disjoint. A nondominant linear projection has image closure of degree at most \(b_*\), giving a forbidden plane polynomial, using a point equation if necessary. Also the rational intersection of two bisectors has numerator degrees at most 3 and denominator degree at most 2. On a slice fixing one tuple, a nondominant image where the map is defined lies on a curve of degree at most \(3b_*\), or is constant. For a curve image, pull back a generic line by the rational formula. The proper cut has degree at most \(3b_*\) and at least one component meeting the domain per point of the generic line section, since a component meeting the domain maps to a point of that section. This proves the assertion. Even doubling these degree bounds to take conjugate products is harmless. Here \(D>6b_*\) and \(\beta D>4d\).

## 3. Two finite incidence conclusions

Put \(\sigma=\theta/16,\ \epsilon=\theta/32,\ K=B,\ h=B^2\). Choose for each vertex an outward supporting unit normal \(\nu_x\) and corresponding counterclockwise supporting tangent \(\tau_x\).

**First conclusion.** Fewer than \(\sigma n^2\) ordered pairs \(p,x\in A,\ p\ne x\) satisfy both
\[
 |(x-p)\cdot\tau_x|\ge \epsilon|x-p|,\qquad
 |p-x|=|p-y|\quad\text{for some }y\in P\setminus\{p,x\}.          \tag{2}
\]
The other target is arbitrary.

We check the finite parameters of the proof in free_targets.md. If (2) holds on at least \(\sigma n^2\) incidences, orient disjoint distance-tied adjacent pairs at each pin as in its §3 to retain at least \(\sigma n^2/4\) triples. Use blocks of \(h\) consecutive \(A\)-points in their induced cyclic order as both pins and first targets. For ranks use all \(P\), including the pin, and a fixed tie breaking. From each pin to its block's first pin the total absolute rank change summed over the pins and targets is at most \(4 h n^2\). Indeed each comparison changes at most four times along the full cycle by the perpendicular-bisector bound, and each inversion costs at most two in the sum of absolute rank changes. Disjointness of the matched pairs permits discarding at most \(4n^2/K\) triples to ensure both changes within each matched pair are \(\le Kh\).

The angular variations seen from a first target cost at most \(10 h n/\epsilon\) triples, including omission of incomplete blocks. This uses a total angular variation at most \(\pi\) on the open chain cut at the target, and discards the pin block containing that target and blocks with variation at least \(\epsilon/2\). For the first pin of a pin block use tangent and radial angle bins of width \(\epsilon/10\) as in free_targets.md, §3. At most \(110/\epsilon\) consecutive pieces suffice, since the two angle ranges total at most \(3\pi\). The rank spans at that pin of the eligible first targets summed over the target blocks are at most \(220n/\epsilon\), by monotonicity within pieces and charging crossing blocks separately. Omitting block pairs with span greater than \(Kh\) costs at most \(220n^2/(\epsilon K)\) triples. The definition of \(B\) gives
\[
 4/K+10h/(\epsilon n)+220/(\epsilon K)<\sigma/8 .
\]
Within each surviving block pair the second targets lie in at most \(6 Kh\) ranks of that first pin. A second target occurs at most once per pin. Pairs lacking a second target at \(m\) distinct matches contribute at most \(6Km n^2/h<\sigma n^2/16\) triples. Hence at least \(\sigma n^2/(16h^2)\) block pairs give such matches.

Selecting the repeated target and the \(m\) pin and first-target positions, then pigeonholing the at most \(h^{2m}\) patterns, gives the density required in §2. The repeated target \(w(s,t)\) is rationally recovered from the first three pins by their noncollinearity and lies in \(P\) at all actual edges. Substitute into the match equations and clear denominators, of degree well below \(B\). The result is exactly the product of free_targets.md, §4, with all pin entries \(p_i(s)\) and first-target entries \(q_i(t)\) dominant. The unused block entries are unnecessary.

For clarity about finiteness in §§5–7 of that argument, the parallel case at one index yields a reflection at each rich first tuple, and the separated constant-rotation-factor case yields a nonidentity isometry fixing the pin at that index. Both cases hold at the actual first tuples, using the regular formula with two fixed auxiliary second samples in the latter case. There are at least \(\beta n/2\) first tuples with at least \(\beta n/2\) neighbours. Each such motion sends at least that many distinct points of \(A\) into \(P\), and can fix at most two different polygon vertices. For \(c=\beta/8\), rich-motions-20261215.md yields a circle with at least \(2^{-281}c^{198} n> n/D\) points of \(A\), impossible. Its size condition \(n\ge2^{75}c^{-53}\) follows from (1) and \(n\ge D^{100}\).

In the remaining case the infinitesimal reconstruction in audit-20261215.md, §1 has at most \(17^4=83521\) exceptions. At least five moving decompositions remain. The mixed-divisor separation of free_targets.md, §5 and the linear span argument of its §7 then give a fixed nonzero directed difference between two different positions in every retained first tuple. At least \(\beta n>2\) such tuples occur, contrary to the directed-difference bound there. This proves the first conclusion subject to the cited algebraic steps.

**Second conclusion.** There are fewer than \(\sigma n^2\) triples of distinct points \(p\in A,\ x,y\in Y\) satisfying \(|p-x|=|p-y|\), excluding pins at centres of circular components and pairs with both targets on the same circle.

For a proof by contradiction use the ordered target lists on the union in paired-incidences-20261215.md, §§3–4. Those sections' counts of reflection axes and target derivatives do not use an algebraic condition on the pin. Remove the exceptional axes for each pair of target components and critical targets at total cost at most \((8d^2+4d^3)n\). At each remaining pin each direction of a bisector can occur at most \(d^2\) times. There are at most \(16d^4\) monotone lists per pin. Block the ordered targets at size \(h\), using a final short block if needed. The sum of numbers of occupied block pairs over lists and pins is at most \(64d^4 n^2/h\). Those without four matches at one pin in distinct bisector directions contribute at most \(192d^6 n^2/h\). Together these costs are less than \(\sigma n^2/2\).

Each pair of blocks has at most \(2h^2\) triples over all pins by the perpendicular-bisector bound. There are therefore at least \(\sigma n^2/(4h^2)\) pairs of blocks with the four required matches. Pigeonhole their positions and component choices in at most \((hd)^8\) ways. Use the product selection of §2 with the specified component conditions and the matched equations after substituting the intersection \(w\) of the first two bisectors. Each of the four first targets lies on a fixed component as does each of the four second targets.

At a fixed actual second tuple with at least \(\beta n\) first neighbours, each pin permits at most \(2d\) first neighbours by circle intersection with the component of its first target. Thus \(w\) takes at least \(\beta n/(2d)> n/D\) distinct values of \(A\) on this slice. Section 2 gives dominance. The same proof applies with the tuple roles exchanged. Both differential ranks are two generically on the product. On suitable real smooth neighbourhoods the four directions are distinct, the target derivatives noncritical, and the four-direction proof of four-directions-20261215.md, §§1.3–1.4 applies. That proof needs only the individual component condition for each position. It forces the first pair of components to be the same circle, which is excluded. This proves the second conclusion.

## 4. A finite circular-layer lemma

We use azimuths in turns modulo 1 when forming subgroups, and radians for angle estimates. Suppose \(0<\ell\le2^{-15}\), \(n\ge\ell^{-6}\). Let \(C\subseteq P\) be a nonempty set on a circle, and \(U\subseteq P\) a set of at least \(\ell n/2\) pins away from its centre. For each pin in \(U\) suppose reflection through its line with the centre sends all but at most \(\ell^4 |C|\) points of \(C\) back into \(C\).

Normalise the circle to the unit circle. Write \(T\) for the doubled phases of \(U\) and \(F=T-T\). Each line contains at most two pins, so \(|T|\ge |U|/2\). Each shift in \(kF\) preserves all but at most \(2k\ell^4 |C|\) points of \(C\) by composition and the union bound. Summing overlaps over all shifts gives exactly \(|C|^2\), hence for \(k\le\lceil30/\ell\rceil+1\)
\[
 |kF|\le |C|/(1-2k\ell^4).
\]
The subgroup \(H\) generated by \(F\) equals \(kF\) for \(k=\lceil30/\ell\rceil\). Otherwise a shortest path of length \(k\) from zero exists using members of \(F\), by taking a prefix of a longer shortest path. Translates of \(F\) by points at steps \(0,3,6,\ldots\) on this path are disjoint, since an intersection would shorten it. They lie in \((k+1)F\) and contain in total at least \(k|T|/3\ge 2.5 n\) elements, impossible.

Thus \(H\) is finite, of order \(r\), consisting of the shifts by multiples of \(1/r\). We have
\[
 |U|/2\le r\le |C|/(1-64\ell^3).
\]
The pins of \(U\) lie on a grid of \(2r\) equally spaced rays. If \(s_i\) count the points of \(C\) by phase coset of \(H\), averaging the overlaps over \(H\) gives
\[
 \sum s_i(r-s_i)\le64\ell^3 r |C|.                       \tag{5}
\]
Consequently some such coset has at least \((1-64\ell^3)r\) occupied slots. Its angular gaps between consecutive occupied rays are at most \(2\pi(64\ell^3+1/r)\le500\ell^3=:G\) radians.

The polygon contains the disk of radius \(\cos(G/2)\) and lies inside the disk of radius \(\sec G\). For the latter assertion at a retained unit point the outward supporting normal differs by at most \(G/2\) in angle from the radius by disk containment. For any given direction choose the retained point nearest in angle within \(G/2\) and use its supporting half-plane. In particular the centre is interior, there is at most one vertex per ray, every vertex has radius within \(10^6\ell^6\) of 1, and its supporting normal differs in angle from the radius by at most \(2000\ell^3\). The normal estimate follows from \(\nu_x\cdot x\ge\cos(G/2)\), \(|x|\le\sec G\), and the elementary cosine bounds.

## 5. Partition with a small discarded set

Suppose \(n\ge N_0\) and all pins fail. Write \(P\) for the polygon's vertex set. Start with no covered points. At stage \(j=0,\ldots,R-1\), greedily remove from the current remainder all points on any nonzero real polynomial of degree at most \(D(d_j)\) carrying at least \(n/D(d_j)\) remaining points. Continue the stage until no such polynomial exists. At most \(D(d_j)\) removals are made, so the previously covered points together with the removals still have a covering polynomial of degree at most \(d_{j+1}\). The remainder now satisfies the sparseness assumption of §2 for \(d=d_j\).

There is a stage with at most \(n/R=\theta n/2\) newly removed points, since these batches are disjoint. Let \(A\) be its remainder and use just the covering polynomial of degree at most \(d=d_j\) from **before** that stage. Pass to distinct absolutely irreducible nonlinear real components with real arcs. Remove singularities and intersections, real points on nonreal components or on components without real smooth points, points on lines, and all vertices at circular component centres, placing them with the newly removed batch in an exceptional set \(E\). For centres this includes any in \(A\), which may be removed without losing sparseness. These additional omissions cost at most \(10d^2\) by Bézout and strict convexity. Denote the remaining covered set by \(Y\). Then
\[
 P=A\sqcup Y\sqcup E,\quad
 a=|A|,\ b=|Y|,\ e=|E|\le \theta n .
\]
Write \(Y=N\sqcup C\) for the noncircular and circular parts, \(u=|N|, v=|C|\), and \(C_i\) for the separate circular layers. Empty layers are ignored. Every incidence estimate in §3 applies since \(n\ge D(d)^{100}\). Also the bound (1) of paired-incidences-20261215.md for the admissible triples on the union is less than \(\theta n^2\), by the same size condition.

For each pin \(p\) let \(m_i(p)\) count the points of \(C_i\) with no partner there under reflection about the line through the pin and the circle centre. This is used only at pins away from the centre. In counting the list of distances to \(C_i\) including zero if present, its number of values is at least \((|C_i|+m_i(p))/2\) since a target at a nonmatched position gives a singleton and multiplicities are at most two. A fixed target of the reflection also gives a singleton. Omit the pin itself, if counted, by subtracting one per row at the end. For merging different lists an upper bound on losses is the number of pairs in different lists yielding equal values. For a list with no special multiplicity bound, its internal loss is at most its own number of tied pairs. These rules suffice throughout.

## 6. Excluding a significant sparse remainder

Let \(S\) be the number of ordered distinct pairs in \(A\) at which the distance is a singleton even among all targets of \(P\). We have
\[
 S\ge a^2/2-\theta n^2.                                   \tag{6}
\]
For detail, when the first inequality of (2) fails, the unit direction from \(p\) to \(x\) is within \(2\epsilon\) of \(\nu_x\) by support. A failure in one direction thus gives \(1-\nu_p\cdot\nu_x\ge1-2\epsilon\), since \(\nu_p\) has nonpositive dot product with that unit direction. Two failures give \(1-\nu_p\cdot\nu_x\ge2-4\epsilon\). The sum of these weights over unordered pairs of \(A\) is at most \(a^2/2\), by expanding \(|\sum\nu_x|^2\). So at most \(a^2/(2(1-2\epsilon))\) ordered pairs fail the first inequality, and fewer than \(\sigma n^2\) of the others are repeated by §3. Subtracting these and the diagonal gives (6).

Assume \(a\ge\lambda n\). If \(b<\lambda n\), then \(a\ge(1-\lambda-\theta)n\). The \(a(n-1)-S\) remaining incidences at pins in \(A\) after their singleton reserve are at least \(a(n/2-1)>.45 n^2\) by failure. They occupy at most \(an/2-S\le(\lambda+3\theta)n^2\) classes. But the sum of squared sizes of all classes at all pins is at most \(3n(n-1)\), since a pair can tie at only two pins by its perpendicular bisector. Cauchy–Schwarz gives a contradiction.

So \(b\ge\lambda n\). The second bound of §3 and the list-counting rules give
\[
 an/2\ \ge\ S+ab/2+au/2+\tfrac12\sum_{p\in A,i}m_i(p)-\sigma n^2 .
\]
In combination with (6), this yields
\[
 au+\sum_{p\in A,i}m_i(p)\le5\theta n^2,\qquad
 S\le a^2/2+2\theta n^2 .                                 \tag{7}
\]
In particular \(v\ge\lambda n/2\), and some circular layer satisfies
\(\sum_{p\in A}m_i(p)\le 10\theta n |C_i|/\lambda\).
All but at most \(10\lambda^{15}n\) of the \(a\) pins have \(m_i(p)\le\lambda^4 |C_i|\). Apply §4 with \(\ell=\lambda\) and those pins as \(U\).

At each of these pins, at most \(4(\lambda/100)r/\pi+4<.03\lambda n\) pins of \(U\) have unsigned angular separation within \(\lambda/100\) of 0 or \(\pi\), since all are on the \(2r\) grid with at most one per ray. For all the other ordered pairs in \(U\) the unit chord has absolute tangential component at the target at least \(\lambda/1000>\epsilon\). Indeed using the radial tangent the numerator is at least \((1-10^6\lambda^6)\sin(\lambda/100)\), the chord length at most 3, and replacing the tangent costs at most \(2000\lambda^3\) in the unit projection. By the first bound of §3 we obtain \(S\ge.8 a^2-\sigma n^2\), contradicting (7). Thus \(a<\lambda n\).

## 7. Extracting one or two full orbits up to small errors

Put \(\ell=2^{-15}\), so \(\lambda=\ell^{20}\). At the noncircular covered pins the three-component incidence bound in §5 and the list-counting rules imply
\[
 un/2\ \ge\ u(b-1-v/2)-\theta n^2.
\]
Thus \(u^2\le u((\lambda+\theta)n+2)+2\theta n^2\), giving \(u<2\lambda n\) and \(v\ge(1-4\lambda)n\). At the circular covered pins use just the circular target lists. The same incidence bound covers all losses between those lists, so
\[
 vn/2\ \ge\ v^2/2-v+\tfrac12\sum_{p\in C,i}m_i(p)-\theta n^2,\qquad
 \sum_{p\in C,i}m_i(p)\le 5\lambda n^2.
\]
Call a layer good if \(\sum_{p\in C}m_i(p)\le\ell^6 n |C_i|\). The other layers have at most \(5\ell^{14} n\) points in total. For each good layer, at least \((1-2\ell^2)n\) pins \(U_i\) in \(C\) have \(m_i(p)\le\ell^4 |C_i|\). Apply §4 with this \(U_i\), obtaining integer \(r_i\ge(1/2-\ell^2)n\) and hence \(|C_i|\ge(1/2-2\ell^2)n\). There are one or two good layers.

For each good layer, all but \(2\ell^2 n\) of its points are on the stated grid of \(2r_i\) rays, since its good pins cover all but that many vertices. On the two phase cosets of that grid, round each occupancy \(s\) to 0 or \(r_i\), whichever is nearer. By (5) the sum of the changes is at most \(128\ell^3 n\), since \(\min(s,r_i-s)\le 2s(r_i-s)/r_i\). Including points off the grid, the resulting set and the layer have symmetric difference at most \(3\ell^2 n\). The resulting set consists of one or both full regular \(r_i\)-orbits. With one good layer this is a regular polygon. With two, each has exactly one full orbit, since its size is at most \((1/2+2\ell^2)n\).

Suppose there are two. We give the centre comparison without a roots-of-unity theorem. Write \(r,r'\) for their orders, each between \((1/2-\ell^2)n\) and \((1/2+4\ell^2)n\), using §4. The two disk containments there imply, upon normalising the first circle to the unit circle, that the other centre \(z\) in complex notation satisfies \(|z|\le 3\cdot10^6\ell^6\). Indeed if the two radii are \(1,R'\) and \(\delta=10^6\ell^6\), inclusion of each inner disk in the other outer disk gives \(R'\le(1+\delta)/(1-\delta)\) and \(|z|\le\delta(1+R')\) by adding the inequalities.

At least \((1/2-6\ell^2)n\) points of the first retained orbit belong to \(U_2\). For their first-circle angles \(\alpha=\alpha_0+2\pi j/r\) taken on a common interval of length \(2\pi\), the function
\[
 H(\alpha)=\arg(e^{\mathrm i\alpha}-z)-(r/r')\alpha
\]
with the argument lifted close to \(\alpha\) takes values in one translate of \((\pi/r')\mathbb Z\), because all are second-grid rays. The range length on that interval is at most \(4|z|+2\pi|1-r/r'|\le 100\ell^2\). If \(0<|z|<1\), its derivative is
\[
 \frac{1-\Re(ze^{-\mathrm i\alpha})}{1-2\Re(ze^{-\mathrm i\alpha})+|z|^2}-\frac r{r'}.
\]
This has at most two zeros on a half-open turn, as the fraction is strictly monotone in \(\Re(ze^{-\mathrm i\alpha})\). If \(z=0,\ r\ne r'\) the derivative is a nonzero constant. In either case each level has at most three preimages in a half-open turn by Rolle's theorem. At most \(3(1+100\ell^2 r'/\pi)\) pins could satisfy the lattice condition, much too few. Thus \(z=0,\ r=r'\).

The two grids now coincide by a common good pin. The two orbits use opposite parities, since otherwise there would be two retained points in the same ray or a point assigned to both layers. We obtain an alternating-radius grid, denoted \(Q\). With one good layer take the regular model above as \(Q\). In both cases with \(q=|Q|\),
\[
 |P\mathbin\triangle Q|\le 7\ell^2 n,\qquad
 q\ge10^7,\quad |P\setminus Q|,\ |Q\setminus P|\le 10^{-6}q.             \tag{8}
\]
In the two-radius case normalise the larger radius to 1. The smaller exceeds \(\cos(2\pi/q)\), since among the retained vertices there is a triple of consecutive slots with the smaller radius in the middle and the origin is interior. The middle vertex must be strictly beyond the chord of its neighbours by strict convexity.

## 8. Final exact comparison at a perturbed grid

For clarity we prove a slightly stronger finite lemma. Suppose a regular or alternating-radius model \(Q\) with the radius condition of §7 satisfies (8) with a strictly convex set \(P\). Then
\[
 \sum_{p\in P} D(p)\ge \binom{|P|}2,
\]
strictly if \(P\ne Q\). Write \(f=|Q\setminus P|,\ g=|P\setminus Q|\), so \(n=q-f+g\). Normalise the larger radius to 1, and set \(\psi=2\pi/q\).

For the complete model \(Q\), the sum is at least \(\binom q2\) and every model pin sees at most \(q/2\) values as in equal-steps-20261215.md, §1. For the alternating case, positive nonantipodal angular steps give distinct increasing distances, by the identity
\[
 h_c(\alpha+\psi)-h_1(\alpha)
   =\sin\psi(2r\sin(\alpha+\psi)-\sin\psi)>0
\]
for \(h_u(\alpha)=r^2+u^2-2ru\cos\alpha,\ c=\cos\psi,\ \psi\le\alpha\le\pi-2\psi\), and target radii between \(c\) and 1. Here \(r>c\) is the pin radius. The antipode supplies another value at least at the pins facing radius 1. Every nonantipodal step has two targets, and every pin has at most one singleton, at its antipode. Removing \(f\) model pins thus costs at most \(fq/2\) in total. Removing those targets at retained pins costs at most \(f+2\binom f2=f^2\), since a disappearing value requires an antipode or a whole reflected pair, and a pair can tie at no more than two pins.

We show that each extra target \(X\in P\setminus Q\) has a new value at more than \(.8q\) retained pins even in comparison with their complete model lists. The angular gaps between retained radius-1 points are at most \(G=2(f+1)\psi<.00002\). The disk argument of §4 gives all radii in \(P\), including \(u=|X|\), within \(10^{-8}\) of 1. The model radii satisfy the same bounds. There are at least \((1-.5/\pi)q-2-f>.83q\) retained pins with unsigned angular separation \(\alpha\) from \(X\) between \(.25\) and \(\pi-.25\). If at such a pin of radius \(r\) the distance to \(X\) agrees with a model distance to radius \(s\) at unsigned separation \(\beta\), then
\[
 |\cos\beta-\cos\alpha|
 \le\frac{|u-s|}{s}\left|\frac{u+s}{2r}-\cos\alpha\right|<5\cdot10^{-8}.
\]
It follows that \(|\beta-\alpha|<10^{-5}\), since the sine on the intervening segment exceeds .2. On each fixed angular side of \(X\), offsets \(c=\beta-\alpha\) lie in a single translate of \(\psi\mathbb Z\). For each of the at most \(1+2\cdot10^{-5}/\psi\) offsets and each pair of pin and target radii, the equation
\[
 u^2-s^2=2r\big(u\cos\alpha-s\cos(\alpha+c)\big)
\]
has at most two roots, unless \(u=s,c=0\). In the latter case \(X\) would be a model point or its reflection in the pin line through the centre, again a model point. Hence at most \(16(1+2\cdot10^{-5}/\psi)<.01q\) of these pins have a collision. This proves the claim.

Merging the \(g\) extra targets at retained pins costs at most \(2\binom g2\) values from internal ties. Every extra pin sees at least \(q/4-f/2\) values on the retained part of a largest circular orbit, by the two-intersection bound and the disk containment. Thus the sum is at least
\[
 \binom q2-fq/2-f^2+.8gq-g(g-1)+g(q/4-f/2).
\]
Subtracting \(\binom{q-f+g}2\) leaves
\[
 f(q/2-1/2-1.5 f)+g(.05q+1.5-1.5g)+fg/2,
\]
strictly positive unless \(f=g=0\) by (8). In either case integrality gives a pin with at least \(\lfloor n/2\rfloor\) positive distances. This contradiction completes the proposed proof for \(n\ge N_0\).

## Scope and unresolved part

Even assuming every cited local step is valid, this leaves every possible exceptional size below \(N_0\) outside the argument unless covered by some other theorem. It is logically a finite reduction: for each fixed \(n\) one may express a counterexample by strict determinant inequalities for cyclically ordered triples and a finite disjunction of systems of squared-distance equalities at each vertex, hence by an existential formula over the real closed field. The number in (1) makes direct iteration unrealistic. There is no known amplification of a single exceptional polygon to orders beyond this cutoff here. A different structural argument or a single exact witness is still needed for the full question.
