# A linear cutoff for greatest connected zero forcing polynomials

[Sanjay Mukherjee and Papi Ray, arXiv:2611.10985v4](https://arxiv.org/html/2611.10985v4#S6), show in Theorem 5.16 that for each fixed leaf count $p\ge5$, sufficiently large trees with $p$ leaves have no coefficientwise greatest connected zero forcing polynomial. Write $N_s(p)$ for the least order from which this nonexistence holds at every larger order.

**Theorem.** For every $p\ge5$, there is no coefficientwise greatest tree on $n$ vertices with $p$ leaves when $n\ge2p-1$. In particular, $N_s(p)\le2p-1$. Furthermore, the predicted value $N_s(p)=p+3+\lfloor p/3\rfloor$ holds for every $6\le p\le20$, by the finite exact certificate below together with the bound. The formula for unrestricted $p$ remains open.

## Proof of the linear bound

The degree-$j$ coefficient of $Z_T(x)$ counts connected initial sets of $j$ blue vertices that turn all vertices blue under the unique-white-neighbor rule. The stem is the subtree joining the branching vertices. Outside it are the $p$ pendant paths (legs), whose lengths count vertices off the stem. A connected forcing set contains the stem, and chooses a prefix on each leg, with at most one empty prefix at each support. Indeed, an omitted branching vertex would block forcing into at least two initially white components, and hence the connecting stem is mandatory as well. After extending the nonempty prefixes, each support can force its last empty leg, if present.

By [Theorem 5.7](https://arxiv.org/html/2611.10985v4#S5.SS2), each tree is coefficientwise dominated by a uniform tree in the same $(n,p)$ class. Here uniform means that any two leg lengths differ by at most one. Thus it suffices to rule out uniform greatest trees; no strict form of this theorem is required.

Let $S$ be the uniform tree with one stem vertex. Its degree-$p$ coefficient is $p$: omit one entire leg and take exactly one vertex on each other leg, besides the center. A two-vertex stem with $2$ legs at one end and $p-2$ at the other has degree-$p$ coefficient $2(p-2)>p$, since it can omit one leg at each end. Such a tree exists since $n-2\ge p$. Thus $S$ is not greatest.

Consider any other uniform candidate $U$, with stem order $k\ge2$ and shortest leg length $t=\lfloor(n-k)/p\rfloor\ge1$. The tree $S$ has $k-1$ more total vertices on its legs, so it has strictly fewer length-$t$ legs: while its shortest length remains $t$, each extra vertex removes one such leg, and once the minimum rises none remain.

* If $t\ge2$, count the ways to omit $t+1$ vertices from leg suffixes. There are $\binom{t+p}{p-1}$ ways without upper bounds on the omissions. Subtract one for each leg of length $t$, corresponding to placing all $t+1$ omissions there. There is no further restriction, as two legs cannot both be omitted in full with at most $t+1$ omissions. The same argument applies to $S$, whose legs are at least as long. Since $S$ has fewer length-$t$ legs, it wins in degree $n-t-1$.
* If $t=1$, count the ways to omit two vertices. From $\binom{p+1}{2}$ subtract one for each one-vertex leg, and one for each pair of one-vertex legs at the same support. The first penalty rules out omitting two from a leg of length one; the second rules out simultaneously emptying two one-vertex legs sharing a support. These are disjoint and all other omissions work. When $n\ge2p$, $S$ has at most one one-vertex leg and strictly fewer than $U$, so it incurs strictly less penalty. When $n=2p-1$, $S$ has two one-vertex legs and incurs penalty three. The tree $U$ has $k+1$ such legs, so its penalty is at least four when $k\ge3$. If $k=2$, its three one-vertex legs are on two supports, so at least two share a support and the penalty is again at least four. Thus $S$ wins in degree $n-2$.

This rules out all greatest trees for $n\ge2p-1$.

## Exact thresholds at fixed leaf count

Here is the finite reduction used by [the exact checker](check_mukherjee_ray_threshold.js). For a uniform tree of order $n$, let $k$ be the stem order, and let $g_1,\ldots,g_s$ be the positive numbers of legs incident to its support vertices. With a one-vertex stem there is just one support; otherwise at least two supports (at the stem endpoints) have at least two legs each. These requirements and $s\le k$ are also sufficient: realize the stem as a path, put two eligible supports at its endpoints, and distribute the rest inside. Consequently the profile enumeration covers all uniform trees and never introduces an unrealizable polynomial.

The leg lengths are $t$ or $t+1$, where $t=\lfloor(n-k)/p\rfloor$. The total number of longer legs is $n-k-pt$. For a group of leg lengths $a_1,\ldots,a_g$, write $[a]=1+x+\cdots+x^{a-1}$. The allowed choices of prefixes give the polynomial $x^{g-1}F$, where
$$
F=x\prod_i[a_i]+\sum_i\prod_{j\ne i}[a_j].
$$
Thus $x^{-p}Z_T$ is $x^{k-s}\prod_i F_i$. Its constant term is zero unless $k=s$, when it is $\prod_i g_i$.

For each proposed cutoff $N=p+3+\lfloor p/3\rfloor$ the checker does two things:

1. At order $N-1$, it computes the coefficientwise envelope of all uniform profiles and exhibits one profile attaining the whole envelope. The uniformization theorem makes it greatest among all trees.
2. At each order $N,\ldots,2p-2$, only profiles with $k=s$ and maximal $\prod_i g_i$ can be greatest, since some compact profile has a positive constant term. For every such candidate the checker finds a strictly larger coefficient in the envelope of the compact profiles. The analytic bound handles all larger orders.

Run with Node.js as `node check_mukherjee_ray_threshold.js`. It enumerates 29,233 profiles at the lower boundaries and rules out 1,232 candidates above them. Coefficients are integer counts of subsets on fewer than 40 vertices, so the integer arithmetic in the checker is exact. The exact thresholds, for $p=6,\ldots,20$ in order, are
$$
11,12,13,\;15,16,17,\;19,20,21,\;23,24,25,\;27,28,29.
$$
The authors give finite data for $p=6,7,8$; the linear bound closes the larger-order tail for those values, and the finite certificate covers the remaining leaf counts through 20. The argument uses their uniformization and stem–leg formulas; see also [True Turing’s earlier eventual nonexistence bound](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Graph/ZeroForcing/GreatestTreeObstruction.html).
