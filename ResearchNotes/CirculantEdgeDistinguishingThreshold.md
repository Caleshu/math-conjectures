# Edge-distinguishing thresholds of two-generator circulants

**Scope:** the threshold half of Souad Slimani's [open direction 4, §12](https://arxiv.org/html/2612.30180v1#S12) (December 18, 2026). The second half is now resolved in [the companion counting proof](CirculantEdgeDistinguishingCounts.md). AI-assisted proof; independently checked by an automorphism enumeration below. No claim of priority or formal verification.

Let the connected graph be \(C_n(a,b)\), \(1\le a<b\le n/2\), with either neither direction subdivided or one direction subdivided according to the source's conventions. A path in direction \(g=a,b\) has \(L_g\) edges and multiplicity \(p_g\) per unordered original edge. Initially both parameters equal one. For the source's antipodal subdivision \(b=n/2\), \(p_b=2\) when \(L_b>1\), since there is one path starting at each endpoint. Put \(r_g=|\{g,-g\}|\), \(e_g=L_g\bmod 2\), \(D=\gcd(n,2)\), and \(M=(n/2)\sum_g r_gp_gL_g\).

## Formula

By the source's automorphism classifications (CL1–6, Theorems 14–15, 28–30, ultimately Cockburn–Loeb), except the unsubdivided exceptional families below, the induced action on original vertices consists of affine maps \(x\mapsto ux+t\), where \(u\) is a unit preserving the inverse pairs and path data (interchanging the pairs is permitted only when their data coincide). The antipodal double paths additionally have independent path exchanges. Let \(H\) denote the multiplier group.

Write brackets for indicators. Define
\[
F_-=\max_{0\le t<D}\frac D2\sum_{g=a,b}r_gp_g\big(L_g[2g=0\bmod n][t=0]+e_g[t\equiv g\bmod D]\big).
\]
Let \(F_0=(n/2)p_be_b\) when \(2b=n\) and \(0\) otherwise. For each ordered pair \((g,h)=(a,b),(b,a)\) with both nonantipodal, if a multiplier \(u\in H\) fixes \(g\) and negates \(h\), take the candidate 
\[
F_{g,h}=d(L_g+e_h[d\mid h]),\qquad d=\gcd(n,u-1).
\]
Let \(F\) be the maximum of these available candidates and \(F_-,F_0\). Then
\[
\theta'(G)=1+(M+F)/2
\]
in the affine single-path cases, and \(\theta'(G)=1+\max\{(M+F)/2,M-L_b\}\) in the double-path case.

The exceptional unsubdivided values are:
- \(K_r\), \(r=4,5\): \(\binom r2-r+3\).
- \(K_{r,r}\), \(r=3,4\): \(r^2-r+1\).
- \(K_{5,5}\) minus a matching: 14.
- \(W_m=C_m[\overline{K_2}]\), \(m\ge3,m\ne4\): \(4m-3\). (The \(m=4\) case is \(K_{4,4}\).)

## Proof

An edge coloring fixed by a permutation is constant on its edge cycles. As all degrees are at least two, the edge action is faithful: two incident edges determine their common vertex. Hence the threshold is one plus the largest edge-cycle count among nonidentity automorphisms. This is the edge-cycle criterion of Alikhani–Shekarriz ([DOI](https://doi.org/10.26493/2590-9770.1504.f7a)). A nonidentity prime-order power of an automorphism has at least as many cycles as that automorphism. In the affine cases the multiplier group is a 2-group, and so is the double-path kernel. An odd-prime-order automorphism must therefore induce a nontrivial translation of that order. This translation fixes no unordered original edge (a nonzero translation fixing its endpoints as a set would have order two). Its edge-cycle count is \(M/p\le M/3\), whereas the involution lifting \(x\mapsto-x\) has at least \(M/2\). It suffices to maximize fixed edges of involutions.

For an involution \(x\mapsto ux+t\), write \(d=\gcd(n,u-1)\), with \(u^2=1\), \((u+1)t=0\pmod n\). Consider the directed representation \((x,s)\) of an original edge, for \(s\in\{\pm a,\pm b\}\), with repetitions removed. Its endpoints are fixed precisely when \(us=s\) and \((u-1)x=-t\); they are exchanged precisely when \(us=-s\) and \((u-1)x=s-t\). Each solvable congruence has \(d\) solutions. Divide by two to count unoriented original edges. A fixed path with endpoints fixed contributes \(L_g\) fixed edges, whereas one whose endpoints are exchanged contributes exactly \(e_g\). For a pair of parallel paths choose the lift returning each path to itself on each fixed original edge. This maximizes fixed edges and extends to an involution by choosing inverse bijections on exchanged pairs.

For \(u=-1\) the two congruences reduce to parity modulo \(D\), giving \(F_-\). For \(u=1,t\ne0\) the involution is translation by \(n/2\), giving \(F_0\). Direction-swapping multipliers fix no original edge. Otherwise the remaining nonidentity multiplier must fix one nonantipodal direction and negate the other (connectivity determines a multiplier by its values on the generators). The fixed-edge count is \(d(L_g[d\mid t]+e_h[d\mid t-h])\). If \(d\mid h\), both are attained at \(t=0\); otherwise at most one term is nonzero, and \(L_g\ge e_h\) shows \(t=0\) is again maximal. This proves the claimed maximum among nontrivial induced involutions. In the double-path kernel an exchange of one pair loses \(L_b\) cycles, the minimum possible loss for a nonidentity element. Combining these maxima proves the affine formulas.

For an arbitrary automorphism moving \(q\) edges, at least \(q/2\) cycles are lost relative to the identity. In \(K_r\), sending \(x\) to \(y\ne x\) moves all \(2(r-2)\) edges at either vertex except \(xy\); a transposition attains the corresponding loss \(r-2\). In \(K_{r,r}\) a nontrivial part-preserving automorphism moves at least \(2r\) edges, and one exchanging the parts fixes at most \(r\), hence moves at least \(r(r-1)\ge2r\). Transposing two vertices in a part attains loss \(r\). In the crown, represent edges as ordered pairs \(i\ne j\) of five indices. Automorphisms simultaneously permute the indices, optionally exchanging the coordinates. A nonidentity simultaneous permutation fixes at most six edges; a coordinate-exchanging one fixes at most five (the second coordinate is determined by the first). An index transposition fixes six and loses seven cycles, giving 14. Finally in \(W_m\) any nontrivial within-fiber flip moves all four edges in both incident blocks. A nonidentity dihedral permutation moves at least two blocks of four edges (the cycle has faithful edge action). One fiber flip is an involution moving exactly eight edges. This gives the last formula. ∎

## Reproducible cross-check and remaining direction

[check-circulant-edge-threshold.js](check-circulant-edge-threshold.js) independently exhausts every adjacency/path-length-preserving permutation of the original vertices for 574 small graph/subdivision parameter combinations (orders 4–14, lengths through 4 in either direction). It counts cycles of induced path-block permutations by tracking the composed direction reversal; double paths additionally permit kernel flips. All 21,522 enumerated base automorphisms agree with the formula. These checks are supplementary to the all-orders argument.

The counting half requires more than threshold information. In the twin family \(W_m\), removing nontrivial fiber flips and then removing periodic rotations still leaves colorings fixed by reflections: for \(m=3\), label each fiber's vertices by bits, assign the same four distinct colors to the two blocks incident to fiber 0 according to ordered endpoint bits (fiber 0 first), and assign three new colors to the block between fibers 1 and 2 according to the unordered bit pair. There is no nontrivial stabilizing independent flip or rotation of the flip orbit, but interchanging fibers 1 and 2 preserves the coloring. Any exact counting recurrence needs to handle those reflection-fixed flip orbits and the larger \(K_{4,4}\) automorphism group separately. These obstacles are now resolved by the local partition and dihedral formulas in [the counting companion](CirculantEdgeDistinguishingCounts.md).
