# The exact first transition in odd carousel coefficients

Let P(q) enumerate the backward edges of linear orders of the singleton carousel on n=2d+1 vertices, d≥3; a vertex beats the next d labels modulo n. Write L=d(d+1)/2. Then
- for 0≤k≤d−2, [q^(L+k)]P(q)=n binom(n+k−1,k);
- [q^(L+d−1)]P(q)=n binom(n+d−2,d−1)+n²(d−2).

Thus the first departure from the affine binomial formula occurs **exactly** at excess d−1, for every odd order at least seven. Reversing orders gives the upper tail. This closes the precise first-transition problem, not full carousel or general Bressoud–Goulden unimodality.

## A winding identity rules out higher winding

Consider a circular order with no downhill adjacent swap, so all its circular adjacent edges point forward. Its successive positive natural label steps have lengths at most d, and their sum is wn with 1≤w≤d. Winding one forces all steps equal to one. Write S=L+E for the backward-edge count of any cut of the order; regularity makes B independent of the cut.

For each directed tournament edge v→u take its forward path along the circular order. Each gap belongs to exactly S chosen paths: cutting at that gap gives exactly that many edges whose tail is after their head. Root the order at v and label the remaining positions A or B according to whether they are out- or in-neighbors of v. In the natural label lift relative to v (the accumulated sum of positive label steps), A_i is the set of visits with displacement in [(i−1)n+1,(i−1)n+d], and B_i the set with displacement in [(i−1)n+d+1,in−1], for i=1,…,w. No intermediate displacement is a multiple of n since the vertex v appears only once. Each interval contains d consecutive integer sites, so a step of length at most d cannot jump over it. Thus every block is nonempty. Write a_i(v), b_i(v) for their sizes.

The number I_v of B-before-A pairs is the sum of positions of the outneighbors (numbering from 1 after v), minus 1+⋯+d=L. Summing over roots counts each gap S times and gives Σ_v I_v=n(S−L)=nE.

For edge v→u let r_vu in [1,d] be its natural forward label distance and D_vu the total of the positive lifted steps on its path. The integer m_vu=(D_vu−r_vu)/n counts the extra whole turns. All edges have total r_vu equal to nL; summing D_vu gives S times the total of all step lengths, wnS. Thus Σ m_vu=wS−L. An outneighbor in A_i contributes m_vu=i−1; an inneighbor in B_j contributes m_uv=w−j, by taking the complementary path. Therefore each of Σ_(v,i)(i−1)a_i(v) and Σ_(v,j)(w−j)b_j(v) is wS−L.

Since I_v=Σ_(j<i)b_j(v)a_i(v), expand b_j a_i as a_i+b_j−1+(a_i−1)(b_j−1). Summing gives
(n−2w)E = (w−1)d(d+1) − n w(w−1)/2 + R,
where R=Σ_(v,j<i)(a_i(v)−1)(b_j(v)−1)≥0.

If 3≤w≤d, subtract (n−2w)d from the right-hand side without R. This is a concave quadratic in w with endpoint values d−3 at w=3 and d(d−3)/2 at w=d, both nonnegative. Since n−2w≥1, every order in this winding range has E≥d.

## Count the first transition

The [companion note](CarouselTailCoefficients.md) proves that any winding-two descent-free order has excess at least d−1 and that exactly n(d−2) circular orders attain equality with winding two. Combining that classification with the new identity shows that every noncanonical circular order of excess ≤d−2 has a downhill adjacent swap, and every descent-free order at excess d−1 is one of those n(d−2) orders.

Also by the companion note, the projection from type-A affine permutations to circular orders preserves length through d−1, is injective there, and all its positive-length images have a downhill swap. Thus for k≤d−2 every circular order of excess k projects from a unique affine permutation, by reversing a descent path from the canonical order. At k=d−1 every order having a descent also projects from an affine permutation: descend once to k=d−2, lift a path from the canonical order to that lower order, and then lift the final swap back. The final length cannot be less than k, by length preservation in the affine ball. There are no other orders at k=d−1 except the n(d−2) descent-free ones, disjoint from the affine image. The [affine growth series](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r18/pdf/#page=23) gives binom(n+k−1,k) elements of length k<n. Multiply by n to recover linear orders.

The winding identity was developed in the first Bressoud–Goulden Proof Swarm. The nonnegative remainder and endpoint calculation give the higher-winding exclusion above. An independent direct calculation checked the identity and bound on 3,739 rooted directed orders with d=3,…,11; the proof does not depend on that sample. No priority claim. The [unrestricted conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open.

An independent Claude Code Opus 5.5 review checked the winding identity, including the cut counts and the block-index weights. It did not certify the full conjecture or substitute for the separate coefficient argument above.

A subsequent [transitive-prefix argument](CarouselTransitivePrefixTails.md) proves monotonicity much farther into the tails, without an exact coefficient formula there.
