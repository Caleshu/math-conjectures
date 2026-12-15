# A smaller explicit reduction and linear stability for the maximum

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This supersedes the cutoff of effective-20261215.md **for the maximum only** and adds a stability and equality analysis. The argument remains a research draft with substantial dependencies. It needs independent mathematical review. It does not check the residual finite range and therefore does not resolve [Erdős 982](https://www.erdosproblems.com/982).

## 1. Proposed statement and dependencies

Write \(M(P)\) for the greatest number of distinct positive distances at a vertex of a strictly convex \(n\)-gon and \(\Delta=M(P)-\lfloor n/2\rfloor\). The following are the proposed conclusions for
\[
 n\ \ge\ 2^{10^{40}}.                                           \tag{1}
\]
* We have \(\Delta\ge0\).
* If \(M(P)\le n/2+2^{-6008}n\), the polygon differs from a regular or alternating-radius model \(Q\) of order \(q\) by at most \((2\Delta+1)/0.99865\) points in symmetric difference. More precisely, if \(d=|P\triangle Q|\) then
\[
 0.99865d\le 2\Delta+(q\bmod2)-(n\bmod2).
\]
* The exact equality cases \(\Delta=0\) are those of maximum-stability-20261215.md, §3. For odd order these are just regular polygons. At even order they are complete models, deletions of one vertex from a regular \((n+1)\)-gon and additions to a regular \((n-1)\)-gon on a half-step ray within the stated strictly convex range.

The proof uses the following private notes in this directory.

* Use the geometric block counts in effective-20261215.md, §3, and the algebraic arguments listed in §1 there. In particular the arbitrary-block identities use free_targets.md, §§4–7, the infinitesimal reconstruction in audit-20261215.md, §1, the mixed-factor proof of tensor-separation-20261215.md and the explicit estimate of rich-motions-20261215.md. Four moving directions use four-directions-20261215.md, §§1.3–1.4.
* The three-curve estimate uses paired-incidences-20261215.md with the analytic exclusion in algebraic_arcs.md, §1 and the circular target exclusion of incidences-20261215.md, §3.
* Replace the product selection by power-product-20261215.md. The new input for controlling the number of decomposition stages is §4 below. The circular subgroup and centre comparison use effective-20261215.md, §§4,7. For the last step use maximum-stability-20261215.md.

All constants used in these dependencies are specified, or the corresponding steps are exact identities or qualitative implications on algebraic varieties. No asymptotic incidence constant is needed for this reduction. No claim about priority is intended.

## 2. Parameters

Set
\[
 L=2^{300},\quad \lambda=L^{-1},\quad \theta=\lambda^{20},\quad
 \sigma=\theta/256,\quad \epsilon=\sigma/2 .
\]
In this note call a set sparse at level \(D\) if every nonzero real plane polynomial of degree at most \(D\) has fewer than \(n/D\) zeros in it. We use three levels
\[
 D_0=L^{10^{17}},\qquad D_1=(D_0^2)^{10^8},\qquad
 D_2=(D_1^2)^{10^8}.
\]
Thus \(D_2=L^{4\cdot10^{33}}\). In particular \(n\ge D_2^{1000}\) follows from (1). At all levels we may take the union of curves of total degree at most \(2D_2^2\) in the three-curve estimate. Its bound
\[
 10^5(d^{45/7}n^{12/7}+d^{95/7}n^{9/7})
\]
is then less than \(\sigma n^2\). In applying geometric block estimates with a parameter \(v\ge L\) take \(K=v^{400}, h=v^{800}\) where \(h\) is the block size. Throughout \(n\ge v^{1000}\) and the parameters used below have the stronger indicated lower bounds on \(n\).

## 3. Two incidence estimates

**First estimate.** If \(A\) is sparse at level \(D_0\), fewer than \(\sigma n^2\) ordered pairs of distinct vertices \(p,x\) in \(A\) have
\[
 |(x-p)\cdot\tau_x|\ge\epsilon |x-p|,\qquad
 |p-x|=|p-y|\ \text{for some }y\in P\setminus\{p,x\}.             \tag{2}
\]
Here \(\tau_x\) is the positively oriented tangent chosen from any supporting line at \(x\).

Suppose there were that many pairs and use \(v=L,\ m=83526\). The disjoint adjacent matching, rank variation and angle variations of effective-20261215.md, §3 cost at most
\[
 (4/K+10h/(\epsilon n)+220/(\epsilon K))n^2<\sigma n^2/8
\]
after the initial retention of a quarter. The cost for block pairs lacking a target repeated \(m\) times is at most \(6Km n^2/h<\sigma n^2/16\). Pigeonholing the at most \(h^{2m}\) positions then gives a density of actual block pairs of at least
\[
 \alpha=\sigma/(16h^{2m+2})\ge v^{-1.4\cdot10^8}.
\]
These estimates refer to density in units of \(n^2\), not the smaller number of all block pairs.

By power-product-20261215.md, §§2–3 the repeated-target equations have a product of two irreducible varieties carrying at least \(\beta n^2\) actual matched pairs with
\[
 \beta=v^{-10^{14}}.
\]
Indeed \(U\le55+3m<251000,\ D\le12\) in that lemma, ambient dimensions at most \(2m\) on each side, and
\[
 (\alpha/4)^{U+2}/(4\cdot24^{4m})\ge\beta.
\]
Each component degree is at most \(2\cdot24^{2m}\le v^{3000}\). As in effective-20261215.md, §2, each prescribed pin or first-target position in these disjoint blocks takes at least \(\beta n\) distinct values. A nondominant projection would violate sparseness, because its image closure has degree at most \(v^{3000}\) and even a conjugate product of twice that degree suffices. Thus the independent distance identities on the product have exactly the dominance assumptions of free_targets.md.

The concluding algebraic alternatives of the first estimate in effective-20261215.md, §3 now apply with this \(\beta\). To check the quantitative issue, \(c=\beta/8\) gives \(n\ge2^{75}c^{-53}\) and \(2^{-281}c^{198}>1/D_0\), so the rich-motion alternative contradicts sparseness. In the other alternative \(m-17^4=5\) infinitesimally movable decompositions remain. The separation and linear-span steps give the fixed directed difference among more than two actual pin tuples, again impossible by strict convexity. This establishes (2) subject to the referenced algebraic arguments.

**Second estimate.** Let \(v\) be either \(D_0^2\) or \(D_1^2\). If \(A\) is sparse at level \(v^{10^8}\) and \(Y\) is assigned to a union of curves of total degree \(d\le 2v\) as in §3 of effective-20261215.md, fewer than \(\sigma n^2\) ordered triples of distinct vertices \(p\in A,\ x,y\in Y\) satisfy \(|p-x|=|p-y|\), after the exclusion of centre pins and pairs assigned to the same circle.

Indeed for the four-direction argument there, discards for exceptional axes, critical targets, and blocks without four matches in distinct directions cost at most
\[
 (8d^2+4d^3)n+192d^6n^2/h<\sigma n^2/2 .
\]
Pigeonholing gives density at least \(\alpha=\sigma/(4h^2(hd)^8)\ge v^{-10^4}\). By power-product-20261215.md, the equations have \(U\le495\) and use at most eight variables on either side. The prescribed individual component equations can be imposed separately on each side. Using \(D\le 2v\), the selected product has degree at most \(2(4v)^8\le v^9\) on either side and retains at least \(\beta n^2\) marked pairs with \(\beta=v^{-10^7}\), since \((\alpha/4)^{497}/(4(4v)^{16})\ge\beta\) in (1) of that lemma.

On a rich slice in either variable the intersection of the two bisectors takes at least \(\beta n/(2d)\) distinct pin values, by circle intersection as in effective-20261215.md. A nondominant image would have degree at most \(3v^9\) by the generic line argument there. The level \(v^{10^8}\) forbids this even on taking a conjugate product. The four-direction argument now applies and yields the excluded same circle. This proves the estimate.

## 4. Three decomposition stages suffice

Construct disjoint batches by three successive stages numbered 0,1,2. At stage \(j\) remove from the current remainder every set of zeros there of a nonzero real polynomial of degree at most \(D_j\) carrying at least \(n/D_j\) remaining vertices, greedily until none is possible. The remainder is sparse at level \(D_j\), and the batch has a covering polynomial of degree at most \(D_j^2\). Name the remainder after stage \(j\) by \(A_j\). The total covering degree over the three batches is at most \(2D_2^2\).

Take the distinct absolutely irreducible nonlinear components with real smooth arcs, omitting singular points, intersections, points covered only by lines, isolated real points or points covered by nonreal components, and pins at centres of the circular components. As in effective-20261215.md, §5 the total omission is at most \(10(2D_2^2)^2\), hence at most \(\sigma n\). A component removed at an earlier stage cannot contain any remaining point, since the removal includes all real zeros of the chosen polynomial in the remainder. Thus away from omissions the assignments are unambiguous. Write \(E\) for the omitted set, and \(C_j,N_j\) for the circular and noncircular points of batch \(j\) remaining after omission. Hereafter restrict all remainders to vertices not omitted.

Set
\[
 Y=C_0\cup N_0\cup C_1,\qquad A=N_1\cup C_2\cup N_2\cup A_2 .
\]
Thus \(A\subseteq A_0\) is sparse at level \(D_0\), and \(P=A\sqcup Y\sqcup E\).

For pins in \(A\) and two targets in \(Y\) the count of equal-distance triples excluding two targets on the same circle is at most **\(3\sigma n^2\)**. The following three bounds cover all such triples.

1. At pins in \(A_1\) with both targets from batch 0, use the second estimate at \(v=D_0^2\).
2. At pins in \(A_2\) with both targets in \(Y\), use that estimate at \(v=D_1^2\). The total covering degree needed is at most \(D_0^2+D_1^2\le2D_1^2\).
3. All remaining triples have a pin in \(N_1\), or a pin from batch 2 with a target on a circle of batch 1. In the first instance the pin is noncircular. In the second at least one target is circular. These are precisely admissible triples for the three-curve estimate on the combined union.

The key point in this three-stage argument is that the later circular batch added to the target list makes a new triple eligible for the three-curve estimate at **every** earlier removed pin, including circular ones. The later noncircular components need not be added to that list.

## 5. Stability from the counts

Assume \(M(P)\le(1/2+\sigma)n\). Write \(a=|A|,\ b=|Y|,\ e=|E|\). Split \(Y\) into noncircular and circular parts of sizes \(u,v\) respectively, and write its separate circular layers as \(C_i'\). The letter \(v\) here is a count rather than the degree parameter of §3. Let \(m_i(p)\) count points of \(C_i'\) whose reflection about the line joining \(p\) to that circle's centre is absent from \(C_i'\). All centre pins have already been omitted.

The number \(S\) of ordered pairs of distinct points of \(A\) which are singleton distances at their pins even among all \(P\) satisfies
\[
 S\ge a^2/2-\theta n^2.
\]
Indeed for a pair not meeting the angular threshold of (2), the unit direction from \(p\) to \(x\) is within \(2\epsilon\) of \(\nu_x\), an outward supporting unit normal at the target. One failure of the threshold gives \(1-\nu_p\cdot\nu_x\ge1-2\epsilon\) by support, and two give at least \(2-4\epsilon\). Over unordered pairs the sum of these weights is at most \(a^2/2\), by expansion of the squared norm of the sum of the normals. The claim follows after subtracting the first-estimate exceptions and the diagonal as in §6 of effective-20261215.md.

If \(a\ge\lambda n\) and \(b<\lambda n\), the remaining \(a(n-1)-S\) incidences at pins in \(A\) number at least \(a((1/2-\sigma)n-1)>.45 n^2\), but occupy at most \(a(1/2+\sigma)n-S\le (\lambda+3\theta)n^2\) classes. Since the sum of squared class sizes is at most \(3n(n-1)\) by the two-pin budget for every pair, Cauchy–Schwarz rules this out.

Suppose \(a,b\ge\lambda n\). Counting the singleton reserve, the noncircular targets and the separate circular layers at pins in \(A\), §4 gives
\[
 a(1/2+\sigma)n\ge S+ab/2+au/2+\tfrac12\sum_{p\in A,i}m_i(p)-3\sigma n^2.
\]
Indeed any loss other than internal pairings on one circle is at most the number of the counted triples. Using \(e\le\sigma n\) we obtain \(au+\sum_{p\in A,i}m_i(p)\le 4\theta n^2\) and \(S\le a^2/2+2\theta n^2\). Thus \(v\ge\lambda n/2\) and one circular layer has \(\sum_{p\in A}m_i(p)\le 8\lambda^{19}n |C_i'|\). At least \(a-8\lambda^{15}n\) pins have at most \(\lambda^4 |C_i'|\) missing reflections. Apply effective-20261215.md, §4 with \(\ell=\lambda\) to this set of pins. Its grid and disk estimates, exactly as in §6 there, give \(S\ge .8a^2-\sigma n^2\). This contradicts the stated upper bound.

Hence \(a<\lambda n\). At the noncircular pins in \(Y\), the three-curve bound gives
\[
 u(1/2+\sigma)n\ge u(b-1-v/2)-\sigma n^2 .
\]
It follows that \(u^2\le u((\lambda+3\sigma)n+2)+2\sigma n^2\), so \(u<2\lambda n\) and \(v\ge (1-4\lambda)n\). At the circular pins count just the circular target layers. The same three-curve estimate covers merges between different circles, so
\[
 v(1/2+\sigma)n\ge v^2/2-v+\tfrac12\sum_{p\in\bigcup C_i',i}m_i(p)-\sigma n^2.
\]
Thus the sum on the right before the factor \(1/2\) is at most \(5\lambda n^2\).

Apply the circular orbit extraction and centre comparison of effective-20261215.md, §7 with \(\ell=2^{-15}\), so \(\lambda=\ell^{20}\). This gives the model \(Q\) with \(q\ge10^7\) and \(d=|P\triangle Q|\le7\ell^2 n\le10^{-6}q\). The finite inequality of maximum-stability-20261215.md proves the assertions of §1. If the assumed upper bound for \(M(P)\) fails, the half bound is immediate.

## 6. Limitation

The new threshold is far smaller than the earlier recursion but still precludes a feasible exhaustive check. It does not cover the entire interval below (1). The dependence on the product separation, incidence and motion arguments is substantial and makes independent review important. No extension to all \(n\) by a limiting argument is implied.
