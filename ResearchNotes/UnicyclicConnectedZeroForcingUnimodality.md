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

## Arbitrary bundles of leaves around the cycle

**Theorem.** Start with a cycle and, at each vertex independently, attach either no leaves or at least two leaves. The connected zero forcing polynomial is unimodal, with no restriction on the lengths of gaps or the sizes of the leaf bundles.

Call cycle vertices with leaves occupied. An occupied vertex must initially be selected, since otherwise the connected initial set leaves its two pendant leaves unseeded, and that vertex cannot force either. The bare cycle and the case of one occupied vertex were treated above or in the single-attachment note. Assume at least two occupied vertices. Let $m$ be the cycle length and $L_i$ the lengths of the maximal nonempty runs of bare vertices. The normalized local factor of a bundle of $g$ leaves is $g+x$ after removing $x^{g-1}$ (the root itself is counted in the cycle degree). The constant term corresponds to omitting one leaf, the $x$ term to selecting all leaves. Set $P=\prod(g+x)$, and let $Q_i$ be the product $P$ with the two factors bounding run $i$ replaced by their constants. True Turing’s arc formula gives the normalized polynomial
$$
W=x^mP+\sum_i\left(P\sum_{t=1}^{L_i}(L_i-t+1)x^{m-t}-Q_i x^{m-L_i}\right).
$$
Indeed an omitted interval lies inside one bare run. The only forbidden local choices have both selected endpoints blocked, possible only when the entire run is omitted. The bounding occupied vertices are distinct. The retained arc always has at least two vertices.

Consider the first-difference polynomial $(1-x)W$. Below degree $m$, each run contributes $P$ on the shifts $m-L_i$ through $m-1$, less $Q_i$ on shift $m-L_i$ and plus $Q_i$ on the next shift. These terms are coefficientwise nonnegative after combining the first two since $P\ge Q_i$. Write $B=\sum_i L_i$. At degree $m+j$ with $j\ge0$ the coefficient is
$$
(1-B)P_j-P_{j-1}+
\sum_i\left(\sum_{\ell=1}^{L_i-1}P_{j+\ell}
 +P_{j+L_i}-(Q_i)_{j+L_i}+(Q_i)_{j+L_i-1}\right).
$$
All polynomials are padded by zero outside their support. For $0\le j\le\deg P$, divide by the positive $P_j$. Then $-P_{j-1}/P_j$ and each $P_{j+\ell}/P_j$ are nonincreasing in $j$ by log-concavity. For endpoints with sizes $g,h$, put $R=P/((g+x)(h+x))$. The last three terms in each summand combine to $(g+h+gh)R_{j+L_i-1}+R_{j+L_i-2}$. If $L_i\ge2$, both are forward offsets of $R$. For every $a\ge0$, $R_{j+a}/P_j$ is nonincreasing: multiply through by $P_jP_{j+1}$, expand $P_j=ghR_j+(g+h)R_{j-1}+R_{j-2}$, and apply log-concavity of $R$ to each term. The inequalities extend across end zeros because its support is an interval.

For $L_i=1$, the numerator weights on $(R_j,R_{j-1},R_{j-2})$ are $(g+h+gh,1,0)$ and the denominator weights are $(gh,g+h,1)$. The ratios of corresponding weights decrease. For $u<v$ in $\{0,1,2\}$, log-concavity gives $R_{j+1-u}R_{j-v}\le R_{j-u}R_{j+1-v}$. Pairing the $(u,v)$ and $(v,u)$ terms in the cross-product proves the desired ratio is nonincreasing, also with end zeros. Thus the entire normalized difference is nonincreasing across $0\le j\le\deg P$. The final difference at $j=\deg P+1$ is negative and all later differences are zero. It follows that $W$ is unimodal, and the removed monomial does not affect this.

**Extension.** Orient attached trees away from the cycle. The same conclusion holds if each nonbare cycle root has an attached rooted tree that is not an endpoint-rooted path, and each of its children whose descendant tree is an endpoint-rooted path is a leaf. Every nonbare vertex must then be selected; an unseeded branching attachment cannot be forced through its root from outside. Every non-path child at such a cycle root must also be selected. Its rooted polynomial factors out of every admissible local state: select its root, every branching descendant (a vertex with at least two children), and the paths connecting them; then at each such selected vertex select prefixes on terminal paths with at most one empty prefix. The resulting factors are monomials and the log-concave restricted path or starlike factors of [Mukherjee–Ray, §3–4](https://arxiv.org/html/2611.10985v4#S4). For a one-child terminal factor they are just geometric sums. Their product has no internal zeros. Convolving a unimodal nonnegative sequence with a log-concave nonnegative sequence with interval support preserves unimodality: the first differences of the former have a positive part to the left of their negative part, and the log-concavity cross-product inequalities show that the ratio of these convolved parts is nonincreasing wherever both are positive. The convolution therefore cannot rise again after a decline.

After removing this common factor, a mandatory root has either $g\ge1$ leaf children (exactly the two states already used) or no leaf children (permanently free). A bare run bordered by a permanently free root has $Q_i=0$; in that case its contribution to the normalized first-difference ratio is a sum of forward ratios of $P$, still nonincreasing. This gives the stated extension. If there is only one nonbare root we can instead use the single-attachment result.

The [direct checker](check_unicyclic_leaf_bundles.js) compares formula counts to exact subset enumeration and forcing simulation, and checks unimodality, for 296 profiles on at most 12 vertices. This is an independent check of the formula, not a premise of the proof.
