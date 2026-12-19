# The exact cutoff for greatest connected zero forcing polynomials

[Sanjay Mukherjee and Papi Ray, arXiv:2611.10985v4](https://arxiv.org/html/2611.10985v4#S6), show in Theorem 5.16 that for each fixed leaf count $p\ge5$, sufficiently large trees with $p$ leaves have no coefficientwise greatest connected zero forcing polynomial. Write $N_s(p)$ for the least order from which this nonexistence holds at every larger order.

**Theorem.** For every $p\ge5$, there is no coefficientwise greatest tree on $n$ vertices with $p$ leaves when $n\ge2p-1$. In particular, $N_s(p)\le2p-1$. For every $p\ge6$, the exact value is $N_s(p)=p+3+\lfloor p/3\rfloor$. This proves Conjecture 6.2. The proof establishes existence one vertex below this cutoff and nonexistence at all larger orders.

## Proof of the linear bound

The degree-$j$ coefficient of $Z_T(x)$ counts connected initial sets of $j$ blue vertices that turn all vertices blue under the unique-white-neighbor rule. The stem is the subtree joining the branching vertices. Outside it are the $p$ pendant paths (legs), whose lengths count vertices off the stem. A connected forcing set contains the stem, and chooses a prefix on each leg, with at most one empty prefix at each support. Indeed, an omitted branching vertex would block forcing into at least two initially white components, and hence the connecting stem is mandatory as well. After extending the nonempty prefixes, each support can force its last empty leg, if present.

By [Theorem 5.7](https://arxiv.org/html/2611.10985v4#S5.SS2), each tree is coefficientwise dominated by a uniform tree in the same $(n,p)$ class. Here uniform means that any two leg lengths differ by at most one. Thus it suffices to rule out uniform greatest trees; no strict form of this theorem is required.

Let $S$ be the uniform tree with one stem vertex. Its degree-$p$ coefficient is $p$: omit one entire leg and take exactly one vertex on each other leg, besides the center. A two-vertex stem with $2$ legs at one end and $p-2$ at the other has degree-$p$ coefficient $2(p-2)>p$, since it can omit one leg at each end. Such a tree exists since $n-2\ge p$. Thus $S$ is not greatest.

Consider any other uniform candidate $U$, with stem order $k\ge2$ and shortest leg length $t=\lfloor(n-k)/p\rfloor\ge1$. The tree $S$ has $k-1$ more total vertices on its legs, so it has strictly fewer length-$t$ legs: while its shortest length remains $t$, each extra vertex removes one such leg, and once the minimum rises none remain.

* If $t\ge2$, count the ways to omit $t+1$ vertices from leg suffixes. There are $\binom{t+p}{p-1}$ ways without upper bounds on the omissions. Subtract one for each leg of length $t$, corresponding to placing all $t+1$ omissions there. There is no further restriction, as two legs cannot both be omitted in full with at most $t+1$ omissions. The same argument applies to $S$, whose legs are at least as long. Since $S$ has fewer length-$t$ legs, it wins in degree $n-t-1$.
* If $t=1$, count the ways to omit two vertices. From $\binom{p+1}{2}$ subtract one for each one-vertex leg, and one for each pair of one-vertex legs at the same support. The first penalty rules out omitting two from a leg of length one; the second rules out simultaneously emptying two one-vertex legs sharing a support. These are disjoint and all other omissions work. When $n\ge2p$, $S$ has at most one one-vertex leg and strictly fewer than $U$, so it incurs strictly less penalty. When $n=2p-1$, $S$ has two one-vertex legs and incurs penalty three. The tree $U$ has $k+1$ such legs, so its penalty is at least four when $k\ge3$. If $k=2$, its three one-vertex legs are on two supports, so at least two share a support and the penalty is again at least four. Thus $S$ wins in degree $n-2$.

This rules out all greatest trees for $n\ge2p-1$.

## The conjectured upper bound for every leaf count

**Theorem.** For every $p\ge6$, no coefficientwise greatest tree exists at any order $n\ge p+3+\lfloor p/3\rfloor$. For the reverse inequality it suffices to exhibit a greatest tree at order $p+2+\lfloor p/3\rfloor$. The argument below does not assume existence there.

The exact certificate later in this note covers $p=6,7,8$, so let $p\ge9$ and write $p=3q+r$, $0\le r\le2$. The earlier linear bound handles $n\ge2p-1$. In the remaining interval, uniformization and the degree-$p$ coefficient reduce any greatest candidate to a uniform tree with every stem vertex supporting a leg. Indeed, a two-group stem already has positive degree-$p$ coefficient, whereas an unsupported stem vertex shifts the minimum degree above $p$. Each leg now has length one or two, and a tree with $s$ groups has $n-p-s$ longer legs.

### Maximizing the first three coefficients

The degree-$p$ coefficient is the product of the group sizes. Its unconstrained maximum among integer partitions of $p$ is attainable: the partitions below all have $s\le q+1$, fewer than $n-p$, and all parts are at least two. To obtain the list, absorb any part of size one, split any part $g\ge5$ as $3+(g-3)$, replace size four by two twos with equal product, and replace three twos by two threes with larger product. This leaves:

- $r=0$: $q$ threes;
- $r=1$: $q-1$ threes and one four, or $q-1$ threes and two twos;
- $r=2$: $q$ threes and one two.

A group of size $g$ with $b$ longer legs contributes
$
F_{g,b}(x)=(1+x)^{b-1}\big(g+(g-b+1)x+x^2\big).
$
For $b=0$ the factor is $g+x$. Divide the product by its constant term. Its linear coefficient is the sum across groups of
$\frac1g+b(1-1/g).$
So at fixed groups longer legs must be assigned to the largest groups first. For $r=1$ put $L=n-p-q$. The four-group option places $\min(L,4)$ longer legs on its size-four group; the two-twos option has only $L-1$ longer legs and can charge at most $2/3$ apiece. The difference in normalized linear coefficients, four minus two twos, is at least $(\min(L,4)-1)/12>0$, since $L\ge3$. The size-four option is therefore forced. For $r=2$ all longer legs go to the threes, since there are fewer than $3q$ longer legs in this interval.

Within the size-three groups, the quadratic coefficient in the formal logarithm of $F_{3,b}/3$ is $-(b^2+b+1)/18$. The total linear coefficient is already fixed, so maximizing the next coefficient of the product amounts to minimizing the sum of the squares of the longer-leg counts. A greatest candidate therefore distributes its longer legs as evenly as possible among the threes. In the interval under consideration their counts are all in $\{0,1,2\}$: the total among threes is at most $2q-2$ for $r=0$, at most $2q-5$ for $r=1$ when $L\ge4$ (and zero otherwise), and at most $2q-1$ for $r=2$.

### A competitor always wins at a high coefficient

Reverse the polynomial, writing $x^nZ_T(x^{-1})$. Its local reversed factor for a size-$g$ group with $b$ longer legs is
$
(1+x)^b+(g-b)x(1+x)^b+b x^2(1+x)^{b-1},
$
where the last term is zero when $b=0$. The following exact replacements each keep the number of leaves and the order fixed. A pair $(g,b)$ describes one group. The listed power is the first nonzero term in the reversed product difference (replacement minus original); its coefficient is $+1$ in every row. These entries follow by multiplying the displayed local factors through degree three. Since all unchanged factors have constant term one, the leading positive difference persists in the entire reversed polynomial.

| Original groups | Replacement groups | First positive degree |
|---|---|---:|
| (3, 1), (3, 1), (3, 1) | (6, 4), (3, 0) | 3 |
| (3, 1), (3, 2) | (6, 4) | 2 |
| (3, 2), (3, 2) | (6, 5) | 2 |
| (4, 3), (3, 0) | (2, 0), (5, 3) | 2 |
| (4, 4), (3, 0) | (2, 0), (2, 1), (3, 2) | 2 |
| (4, 4), (3, 1) | (2, 1), (5, 4) | 2 |
| (4, 4), (3, 1), (3, 1) | (2, 0), (2, 1), (6, 5) | 2 |
| (2, 0), (3, 1), (3, 1) | (3, 0), (5, 3) | 3 |

If there are at least three longer legs among the threes, either three groups have one apiece or two positive groups have counts $(1,2)$ or $(2,2)$. One of the first three rows applies. This includes every candidate for $r=0$. For $r=1$ with at most two longer legs among the threes, the size-four group has three longer legs and the others have none, or it has four and the others have zero, one, or two in total. The next four rows handle these cases, using the balanced distribution and $q\ge3$. For $r=2$, the only leftover case is two longer legs among the threes, one on each of two groups, handled by the last row. All replacement groups have size at least two and hence can be realized on a path stem; the number of length-two legs changes by exactly the negative of the change in the number of groups. Each candidate loses a high coefficient to a valid competitor, contradicting greatestness. This proves the theorem.

## The unique possible winner at the boundary

Write $p=3q+r$. At order $n=p+q+2$, the low-coefficient argument already determines every possible greatest polynomial when $p\ge9$. For $r=0$, it has $q$ groups of size three and two of them each have one longer leg. For $r=1$, its groups are $q-1$ threes and one four, with the two longer legs both at the four: the normalized linear-coefficient gap over the two-twos option is at least $(2-1)/12$. For $r=2$, its groups are $q$ threes and one two, with the sole longer leg at a three. For $r=0$, balancing the squared longer-leg counts fixes the pattern across the threes, just as in the upper-bound proof. These are necessary profiles; the proof in the next section shows that they dominate every competitor.

### Exact boundary verification through 32 leaves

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

For the additional leaf counts 21–32, the checker compares the explicit candidate above to every compact uniform profile at order one below the cutoff. Compact profiles suffice by the [strict stem contraction argument](MukherjeeRayMaximalFrontier.md#reduction-to-profiles): any unsupported stem vertex can be removed and its saved vertex used to lengthen a leg, strictly improving the polynomial. After finitely many such contractions, uniformization yields a compact uniform dominator. The candidate passed **1,432,153** compact-profile comparisons across these twelve boundaries. The largest boundary has 44 vertices, so each coefficient is an integer less than $2^{53}$ and the exact integer comparisons fit in JavaScript numbers. The analytic upper theorem handles all orders above the boundary.

## Proof of boundary greatestness for arbitrary leaf count

Use the compact uniform profiles and the local polynomial $F$ defined above. The following argument was developed with GPT-6.3 Astra and checked independently. Here “strict improvement” means coefficientwise nonnegative difference with at least one strictly positive coefficient. An independent finite check is linked at the end; it is not used in this argument.

### 1. Setup and elementary exchanges

Put

$$
s=q+2\ge5,\qquad d=3s-p\in\{4,5,6\},\qquad
\delta(g,b)=3(1+b)-g.
$$

Thus the total defect is $d$. Write

$$
L_j=x+j,\quad (u,v,t,w)=(L_1,L_2,L_3,L_4),
\quad A=F(3,1)=x^2+3x+3,\quad B=F(4,2)=u(A+1).
$$


Relax the compact-profile problem by dropping the stem-realizability condition, retaining both conserved sums and $g\ge1,\ 0\le b\le g$. This is a finite family, so every product is dominated by some maximal product. Fix an arbitrary maximal product. We will show it necessarily equals the proposed winner.

All exchanges below preserve both sums. A nonzero coefficientwise nonnegative local gain contradicts maximality, since all other factors have nonnegative coefficients. Also, choose a representation without $(4,1)$, possible because $F(4,1)=v^2$.

For $b\ge1$, write

$$
c=g-b,\qquad Q=x^2+(c+1)x+g,\qquad F(g,b)=u^{b-1}Q.
$$

For $c\ge4$, replace $(g,b)$ by $(3,0),(g-3,b-1)$. The new product minus the old is $2g-9$ when $b=1$, and $u^{b-2}[(2g-9)+(2g-2b-7)x]$ when $b\ge2$. Thus it is strictly improving. Consequently

$$
c\le3,\qquad b=1\implies g\le3.
\tag{1}
$$


Call the $b=0$ factors singles. Balancing two singles $L_hL_k$ to $L_{h-1}L_{k+1}$ gains $h-k-1$ when $h\ge k+2$. Thus their indices differ by at most one.

Moreover, if $b\ge1$ and $h>g$, then

$$
L_{h-1}F(g+1,b)-L_hF(g,b)
=u^{b-1}\big[(h-1-g)+(h-1-c)x\big]\ge_{\mathrm{coeff}}0.
$$

Hence every positive-$b$ group has $g$ at least as large as every single index.

### 2. The key exchanges: eliminate large singles

Suppose a single $L_h$ with $h\ge4$ occurs. There must be a positive-$b$ group, since otherwise balancing would imply $p\ge3s$. Choose such a group $F(g,b)$. By the preceding conclusions,

$$
g\ge h\ge4,\qquad b\ge2.
$$


The following two exchanges are the main step. The last column gives the new product minus the old one, divided by $u^{b-2}$.


$$
\begin{array}{c|c|l}
\text{Old}&\text{New}&\text{Gain}/u^{b-2}\\ \hline
L_hF(g,b),\ h\ge5
&tL_{h-2}F(g-1,b-1)
&4Q-t^2+(h-5)(2Q-t)\\
w^2F(g,b)
&t^3F(g-1,b-1)
&(3x+11)Q-t^3
\end{array}
$$


These identities follow immediately from $F(g-1,b-1)=u^{b-2}(Q-1)$.

Both gains are coefficientwise nonnegative and not zero. Indeed, $2Q-t\ge_{\mathrm{coeff}}0$, and

$$
\begin{aligned}
4Q-t^2&=3x^2+(4c-2)x+4g-9,\\
(3x+11)Q-t^3
&=2x^3+(3c+5)x^2+(3g+11c-16)x+11g-27.
\end{aligned}
$$

For $c\ge1$ this is immediate. For $c=0$, we have $b=g\ge4$, so a factor $u$ is available from $u^{b-2}$. The two displayed polynomials are respectively coefficientwise bounded below by

$$
3x^2-2x+7,\qquad 2x^3+5x^2-4x+17,
$$

both of which have coefficientwise positive products with $u$.

It follows that **no single has index greater than four, and at most one single has index four.**

### 3. Exhaust the bounded-defect residuals

We use the following small exact exchanges, each verified by expansion:


$$
\begin{array}{c|c|l}
\text{Old}&\text{New}&\text{New}-\text{Old}\\ \hline
v^3&tA&1\\
F(5,2)&vA&1\\
F(6,3)&A^2&2x+3\\
wB&tvA&x^2+x+2\\
wF(5,3)&tA^2&x^3+2x^2+6x+7\\
tF(3,2)&A^2&x^2\\
v^2A&tB&x\\
vB&A^2&1
\end{array}
\tag{2}
$$

The exchanges preserve both conserved sums and give a nonzero coefficientwise nonnegative difference. Thus none of the old subprofiles can occur.

**First exclude a remaining $w$.** All other singles must then be $t$. Every positive-$b$ group has $g\ge4,\ b\ge2$, and by (1),

$$
\delta(g,b)=3+2b-c\ge2b\ge4.
$$

Their total defect is $d+1\le7$, so there is exactly one such group. Its defect lies between five and seven, leaving only

$$
(g,b)=(4,2),(5,3),(6,3).
$$

All three are excluded by (2), using the accompanying $w$ for the first two. Therefore all singles are now among $u,v,t$.

**Next, at least one $t$ must occur.** Otherwise consider each group's contribution to

$$
d-s=\sum_i\big[\delta(g_i,b_i)-(1+b_i)\big]\le1.
$$

For singles $u,v$, these contributions are respectively $1,0$. For positive-$b$ groups the contribution is

$$
2+b-c\ge1,
$$

with equality possible only for $A$: this follows from (1) and the exclusion of $F(5,2)$ in (2).

Thus there is at most one non-$v$ group, necessarily $u$ or $A$. There are at most two $v$'s by (2). Consequently $s\le4$, contradicting $s\ge5$.

**Finally classify the remaining groups.** The presence of $t$ excludes $u$ by balancing and forces $g\ge3$ for every positive-$b$ group. All defects are nonnegative, so each is at most six. By (1):

- $b\ge4$ is impossible.
- $b=3$ requires $(6,3)$, excluded by (2).
- $b=2$ allows $g=3,4,5$, but $tF(3,2)$ and $F(5,2)$ are excluded by (2).
- $b=1$ requires $g=3$.

The only remaining factors are therefore

$$
\begin{array}{c|rrrr}
\text{Factor}&t&v&A&B\\ \hline
\text{Defect}&0&1&3&5
\end{array}
$$

with $v^3,v^2A,vB$ forbidden by (2). Solving the total-defect constraint now gives exactly

$$
\boxed{
P_{s,d}=
\begin{cases}
t^{s-4}A^2,&d=6,\\
t^{s-3}B,&d=5,\\
t^{s-3}vA,&d=4.
\end{cases}}
$$


### 4. Greatestness and the cutoff

Every maximal product in the relaxed finite family equals $P_{s,d}$. It is therefore a **greatest** product, not merely a maximal one. Each displayed product is realized by the admissible path-stem profile described above.

Multiplying by $x^p$ and using the compact reduction above proves greatestness at

$$
n=p+\lfloor p/3\rfloor+2
$$

for every $p\ge9$.

The upper-bound proof above excludes greatest trees at every larger order. The earlier exact certificates cover $p=6,7,8$. Together these prove the cutoff for every $p\ge6$. The argument for $p\ge9$ is uniform and uses no finite screen.

The [independent reduced-profile checker](check_mukherjee_ray_reduced_profiles.js) checks 149,408 exact polynomial comparisons, covering all boundary profiles through 59 leaves under the separate normal-form reduction. This provides corroboration rather than a premise of the general proof.


### Reduction used by the independent finite checker

Write $k$ for the number of groups and $B_0$ for the number of length-two legs, so $k+B_0=q+2$. With $y=1+x$, $z=1/y$ and $a=g-b-1$, the factor is $y^{1+b}(1+az+bz^2)$, including $b=0$. The following transformations preserve the overall exponent of $y$.

* If $b>0$ and there are at least three short legs, split $a=a_1+a_2$ with both $a_i\ge1$, and split $b-1=b_1+b_2$ with both $b_i\ge0$. The new groups have $g_i=a_i+b_i+1$. The gain after removing the common power of $y$ is $(a_1a_2-1)z^2+(a_1b_2+a_2b_1)z^3+b_1b_2z^4$. Terms above the common power have zero coefficient. These groups both have at least two legs, so no required endpoint is lost.
* Balance two unmarked groups whose sizes differ by more than one. For a marked group $(g,b)$ and an unmarked group $(h,0)$, moving a short leg from marked to unmarked when $g>h+b$ gives normalized gain $(g-b-h-1)z^2+bz^3$. When $h>g$, move in the reverse direction: the normalized gain is $(h-g+b-1)z^2-bz^3$, nonnegative after multiplying by the removed power $y^{b+2}$ since $h-g+b-1\ge b$. If the donor drops from size two to one, the receiving group becomes size two, so endpoint eligibility is preserved.
* Each move strictly improves the product or reduces $B_0$ in case of a tied split. Hence a dominant reduced profile exists, with at most two short legs in each marked group, balanced unmarked sizes, and $h\le g\le h+b$ in every mixed pair.

For fixed $B_0$, if $q>\max(10,5B_0+1)$, there are at least $q+2-2B_0$ unmarked groups. Their smallest size cannot be at least four: then $p\ge4k$ would imply $q\le4B_0+r-8$ where $r=p-3q$. If $B_0\ge3$, a smallest size at most two would force unmarked sizes at most three and marked sizes $g\le2+b$, giving $p-3k\le B_0-m$ for the positive number $m$ of marked groups, contrary to $p-3k=r+3B_0-6$. For $B_0\le2$ a smallest size one would give $p\le2k+B_0\le2q+4$; with smallest size two there are at most six unmarked twos, since marked excess over three is at most $B_0$. If the smallest size is three, the number of unmarked fours is at most $r+3B_0-6$. In all cases in this range a removable unmarked triple exists: the number of unmarked groups exceeds both two and the number of nontriples. Removing that group preserves realizability and divides both the competitor and the proposed greatest product by $3+x$. It reduces $q$ by one. The checker compares only the finite reduced cores remaining after such removals, using exact BigInt arithmetic. For $p\le59$, $B_0\le q+1\le20$, so its bound covers the stated range.

## No gaps below the cutoff: Conjecture 6.1

In fact a greatest tree exists at **every** feasible order $p+1\le n<N_s(p)$, not just at $N_s(p)-1$. The source examples handle $p=6,7,8$. For $p\ge9$, put $p=3q+r$ with $0\le r\le2$, and $s=n-p$. The theorem above handles $s=q+2$, so assume $1\le s\le q+1$. Work in the same finite relaxed profile family as in the boundary proof. Uniformization and compactness apply unchanged in this range. For $s=1$ the star is the only tree; below we may allow this case in the relaxed calculation as well.

Use the exchanges above, including the equality $F(4,1)=L_2^2$. In any maximal product, singles are balanced, marked factors have $c=g-b\le3$ and (if $b=1$) $c\le2$, and their sizes are at least those of all singles. If any marked factor occurs, the large-single exchanges remove all singles of index above four and leave at most one $L_4$; the arguments for those exchanges use only the mixed-factor inequalities, not the value of the total defect. Each marked factor contributes at least three to the total defect $d=3s-p$: for $b=1$ use $3+2b-c\ge3$, and for $b\ge2$ use $3+2b-c\ge4$. The only possible negative contribution is a single $L_4$, with defect $-1$.

* **If $s\le q$**, then $d\le0$, so no marked factor can occur. The only maximal product is the balanced product of $s$ singles with total size $p$, namely $L_a^{s-e}L_{a+1}^{e}$, where $a=\lfloor p/s\rfloor$ and $e=p-as$. Its groups have size at least three, so it is realizable.
* **If $s=q+1$**, then $d=3-r$ is one, two, or three. If there were an $L_4$ and no marked group, balancing would give $p\ge3s$, impossible. If there were an $L_4$ with a marked group, there could be only one marked group because the available marked defect is at most $d+1\le4$. Its size is at least four, so $b\ge2$. Defect four forces $b=2,c=3$, hence $F(5,2)$, excluded by the exchange $F(5,2)\to L_2F(3,1)$. There is therefore no $L_4$ or larger single, and there must be an $L_3$: in its absence every group's contribution to $d-s$ is nonnegative (singles of sizes one and two give one and zero; marked groups give $2+b-c\ge0$), but $d-s<0$. Balancing then excludes $L_1$. Since each marked group has size at least three and must have defect at most three, its only possibility is $(3,1)$. The exchange $L_2^3\to L_3F(3,1)$ excludes three $L_2$ factors. Thus for $d=1,2$ the unique possible maximal product is $L_2^dL_3^{s-d}$, and for $d=3$ it is $F(3,1)L_3^{s-2}$. Both forms are realizable on a path stem since all group sizes are at least two.

In each case every maximal product in the finite relaxation equals the displayed realizable product, so it is greatest. Multiplying by $x^p$ and combining with the previous cutoff theorem proves Conjecture 6.1. These comparisons were also checked against all 14,777 relaxed profiles at $9\le p\le20$, $1\le s\le q+1$; the proof itself is uniform.

## Equality classification: every greatest tree below the cutoff

The existence statement can be strengthened to a classification of the trees attaining the greatest polynomial. Let $p=3q+r\ge6$, with $0\le r\le2$, and write $s=n-p$. A group $(g,b)$ means $g$ legs attached to one stem vertex, with $b$ of length two and $g-b$ of length one. Use
$T=(3,0)$, $V=(2,0)$, $A=(3,1)$, $B=(4,2)$, and $C=(4,1)$ as profile symbols.

| Order parameter | Remainder | All attachment multisets |
|---|---:|---|
| $1\le s\le q$ | any | $(a,0)^{s-e}(a+1,0)^e$, where $a=\lfloor p/s\rfloor$ and $e=p-as$ |
| $s=q+1$ | $0$ | $AT^{q-1}$ |
| $s=q+1$ | $1$ | $V^2T^{q-1}$ or $CT^{q-1}$ |
| $s=q+1$ | $2$ | $VT^q$ |
| $s=q+2$ | $0$ | $A^2T^{q-2}$ |
| $s=q+2$ | $1$ | $BT^{q-1}$ |
| $s=q+2$ | $2$ | $VAT^{q-1}$ |

For each multiset take **any** tree on the corresponding number of stem vertices and assign one group to each vertex. Every group has size at least two, so every vertex of a nonsingleton stem has degree at least three in the constructed tree. The singleton stem in the first row is the star center. The stem and the attached legs are recoverable from the resulting tree, so repetitions come exactly from isomorphisms of the vertex-colored stems.

**Necessity.** Strictness in [Theorem 5.7](https://arxiv.org/html/2611.10985v4#S5.SS2) excludes nonuniform maximizers. The greatest polynomial has nonzero degree-$p$ coefficient, excluding any unsupported stem vertex. The normalized product of any maximizer is greatest even in the relaxed profile family, by the proofs above; it therefore cannot admit any of their strict exchanges. The sole equality used in reaching the displayed normal forms is $F(4,1)=(x+2)^2$: replace every $C$ by two $V$ before applying the strict exchanges. Conversely the normalized multiset can be undone only where it has at least two $V$ factors. This happens solely at $r=1$, $s=q+1$, with exactly one possible pair. Both profiles are realizable and have the same polynomial. The argument covers $p\ge9$; for $p=6,7,8$ the same table follows by the finite profile calculation below.

**Finite certificate for the small leaf counts.** Enumerate the sorted lists $(g_i,b_i)$ with $g_i\ge1$, $0\le b_i\le g_i$, $\sum_i g_i=p$, $\sum_i(1+b_i)=s$. Retain one-group lists and those with at least two groups of size at least two, exactly the compact realizable lists by the path-stem criterion above. For each list multiply the displayed local factors by exact integer convolution and retain every product equal to the componentwise coefficient maxima. In increasing order $s=1,2,3,4$, the numbers of lists compared are $(1,3,6,11)$ for $p=6$, $(1,3,8,16)$ for $p=7$, and $(1,4,10,23)$ for $p=8$. Applying the same certificate through $p=24$ compared 162,479 lists, and gave exactly the profiles in the table. These extra checks are not needed for the argument for $p\ge9$.

For example, at $p=10$, $n=14$, the profile with two $V$ groups gives four inequivalent placements on the four-vertex path and two on the four-vertex star. The alternative $C$ profile gives two placements on the three-vertex path. Thus there are exactly eight nonisomorphic greatest trees at this order. The classification is restricted to the existence range; it does not classify merely maximal trees above the cutoff (Problem 6.3).
