# Unimodality through order eighteen and for cycles with equal pendant paths

For a connected simple graph $G$, let $Z_G(x)$ enumerate connected zero forcing sets by cardinality. Mukherjee and Ray ask in [Problem 6.6](https://arxiv.org/html/2611.10985v4#S6) whether $Z_G$ is always unimodal when $G$ is unicyclic. **The general question remains open.** Here we prove unimodality for every cycle with the same length pendant path attached at each vertex, and certify it for every unicyclic graph on at most eighteen vertices. We use and credit [True Turing's arc formula](https://www.trureturing.org/research/mukherjee-ray-2026-unicyclic-connected-zero-forcing-polynomial/), which already determines the full polynomial. The [single-attachment note](UnicyclicConnectedZeroForcingSingleAttachment.md) separately treats arbitrary single attachments and triangles with one path at each vertex.

## Equal pendant path lengths

A bare cycle has polynomial $m(x^2+\cdots+x^{m-1})+x^m$, and the triangle case with paths is covered in the single-attachment note. Let the cycle length be $m\ge4$ and let the length of each off-cycle path be $L\ge1$. Set $H=1+x+\cdots+x^L$ and $K=1+x+\cdots+x^{L-1}$. A connected forcing set that contains the whole cycle contributes to $x^mH^m$. If it omits one cycle vertex, at most one of the two selected endpoints may omit its attached path; thus the contribution is $m x^{m-1}(H^{m-1}-H^{m-3})$. If it omits two consecutive cycle vertices, both selected endpoints must include a nonempty prefix on their paths, giving $m x^{m-2}(H-1)^2H^{m-4}$. Omitting a larger gap places two nonadjacent blocked vertices in that gap, which is impossible by the arc formula. The three terms sum to
$$
Z_G(x)=x^mH^{m-4}(F+mG_0),\qquad F=H^4,\quad G_0=H^2K+HK+K^2.
$$
Multiplication by $H$ preserves unimodality: the difference of successive coefficients of the product is the difference of the entering and leaving coefficients of the original sequence over a sliding window of length $L+1$. Before the window crosses the mode the difference is nonnegative, afterward it is nonpositive, and during the crossing the entering coefficient decreases while the leaving coefficient increases.

For $L=1$, the residual has coefficients $(1+3m,4+3m,6+m,4,1)$. For $L\ge2$, write $\Delta f_k=f_k-f_{k-1}$ with zero padding. By symmetry and unimodality $\Delta F_k\ge0$ through $2L$ and $\Delta F_k\le0$ after $2L$. From $H=(1-x^{L+1})/(1-x)$ and $K=(1-x^L)/(1-x)$, expansion of $(1-x)G_0$ gives nonnegative differences through $k=L-1$, then $L-1$ at $L$, then $3L-2k-2$ for $L<k<2L$, and $-L-1$ at $2L$. After $2L$ the three symmetric unimodal products in $G_0$ are past their centers. For $L<k<2L$, expansion of $(1-x)^2H^4$ gives $\Delta F_{k+1}-\Delta F_k=4L-3k-2$. Once $\Delta G_{0,k}<0$ before $2L$, one has $k>(3L-2)/2$, and therefore $4L-3k-2<1-L<0$. From there through $2L$, both differences are nonincreasing, including the final step of the $G_0$ differences. Thus the residual cannot increase again after a decrease. This proves unimodality.

## Exact finite certificate

The [standalone checker](check_unicyclic_unimodality.js) generates all unlabelled rooted trees recursively by sorted multisets of smaller rooted trees, then all cyclic lists of such roots up to rotations and reflection. It gives 1,363,817 graphs at orders 3 through 17, including 880,840 at order 17. Its arc sum implements the prior formula: omitted rooted components must be paths, and at most two blocked positions can appear along the gap including selected endpoints; if two appear they must be adjacent.

For order 18 the checker instead identifies rooted trees with the same order, path status, and two rooted-state generating polynomials (containing every child or omitting one path child). These data determine the root polynomials of every parent, by multiplication over included children and summation over an omitted path child. They determine every arc term as well. Thus checking one representative per state at each recursive step retains every possible polynomial, without requiring that the represented graphs be isomorphic. The compact run covers 1,382,310 cycle profiles at order 18. There was no strict increase after a strict decrease in any case. Counts are exact in JavaScript: each coefficient is at most the number of subsets of an 18-vertex set. Run both modes with Node.js:

```sh
node check_unicyclic_unimodality.js
node check_unicyclic_unimodality.js --compact
```
