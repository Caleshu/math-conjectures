# Exact quasiperiods of antimagic counts on a family of trees

AI-assisted research note · 27 December 2026

## The question and the answer

Beck and Farahmand ask what can be said about the quasiperiod of the number of ways to assign distinct edge labels from $[k]=\{1,\ldots,k\}$ so that all vertex sums are distinct. See [Section 4, final paragraph, p. 10 of the 2017 paper](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2017/86%20Beck%20Farahmand.pdf#page=10) and [p. 7 of their preprint](https://arxiv.org/pdf/1511.04154#page=7).

**Theorem.** Let $r\ge3$ and form $T_r$ by subdividing one edge of the star $K_{1,r}$ once. Put $L_m=\operatorname{lcm}(1,2,\ldots,m)$. Count assignments to the specified edges with all vertex sums distinct. Their least quasiperiods as functions of $k$ are

| Edge labels | Count | Least quasiperiod |
|---|---|---|
| Distinct, in $[k]$ | $I_r(k)$ | $L_r$ |
| Repetitions allowed, in $[k]$ | $W_r(k)$ | $L_{r-1}$ |
| Repetitions allowed, in $\{0,\ldots,k\}$ | $U_r(k)$ | $L_{r-1}$ |

A quasiperiod $p$ means the count on each residue class modulo $p$ agrees with a polynomial in $k$. The periods are unbounded even on trees of diameter three. The first row answers the open-ended question with an exact infinite family. The other rows contradict [Theorem 2, p. 3](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2017/86%20Beck%20Farahmand.pdf#page=3), which gives an upper bound of two and polynomiality for bipartite graphs. We give both conventions because the paper's Section 3 uses positive edge labels while its general definition of a $k$-labeling permits zero. These conclusions concern periods only. They do not disprove an existence statement about antimagic labelings.

## A six-vertex check

Use edges $01,02,03,04,45$. With their labels in that order written $a,b,c,x,y$, require the six numbers
$$a,b,c,y,\quad a+b+c+x,\quad x+y$$
to be distinct. Direct enumeration with repetitions allowed gives

| $k$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $W_4(k)$ | 0 | 0 | 420 | 4530 | 22260 | 74034 | 194538 |
| $U_4(k)$ | 0 | 18 | 1122 | 8694 | 36312 | 109584 | 269916 |

On the odd integers, a quasipolynomial with quasiperiod 1 or 2 would restrict to a single polynomial, of degree at most five by the bound $(k+1)^5$. In **each** row the sixth difference, obtained by dotting with $(1,-6,15,-20,15,-6,1)$, is $-66$. The following proof establishes the exact periods for every $r$ without depending on these computations.

## 1. Counting the collisions

Write $j=r-1$. Label the short leaf edges $a_1,\ldots,a_j$ and the long arm $x,y$ from the center out. Put $S=\sum a_i$. The leaf labels $a_i,y$ must be distinct. Also $x>0$, since $x=0$ would give two vertex sums equal to $y$. For each of our conventions the only remaining collisions are

1. $S+x=y$,
2. $S=y$ (the two internal sums coincide),
3. $x+y=a_i$ for some $i$.

These are disjoint. Indeed $x>0$, and either of the first two gives $x+y>S\ge a_i$ for all $i$. The leaf labels prevent two different indices in the third.

Let $(t)_m=t(t-1)\cdots(t-m+1)$. Define $F_m(k)$ as the number of ordered tuples of $m$ distinct positive integers with sum at most $k$. Define $G_m(k)$ analogously for distinct nonnegative integers. In particular, $G_m(k)=F_m(k+m)$.

**Injective positive labels.** The first collision determines $y$ from $r$ distinct positive labels. The second determines $y$ from the $j$ short labels, leaving $k-r$ choices for $x$. In the third, choose $i$ and an ordered distinct pair $x,y$ with sum at most $k$, then fill the remaining $r-2$ positions. Every determined sum strictly exceeds each summand. Hence
$$
I_r(k)=(k)_{r+1}-F_r(k)-(k-r)F_j(k)-j(k-3)_{r-2}F_2(k). \tag{1}
$$

**Weak positive labels.** Choose the $r$ distinct leaf labels and then $x$ independently. For the first collision fix $x$ and count the $j$ short labels. For the second, $x$ has $k$ choices. For the third, the positive pair $x,y$ may repeat, and only $y$ and $a_i$ are now excluded for other leaves. Thus
$$
W_r(k)=k(k)_r-\sum_{t=0}^{k-1}F_j(t)-kF_j(k)-j\binom{k}{2}(k-2)_{r-2}. \tag{2}
$$

**Weak nonnegative labels.** Now $x$ still runs from 1 to $k$. There are $\binom{k+1}{2}$ pairs $x>0,y\ge0$ with $x+y\le k$. In the second collision $S$ exceeds every short label if $j\ge3$ because at most one is zero. For $j=2$ a zero short label would make $S$ equal to the other short label, which is forbidden. Put $B_j=G_j$ for $j\ge3$ and $B_2=F_2$. We obtain
$$
U_r(k)=k(k+1)_r-\sum_{t=0}^{k-1}G_j(t)-kB_j(k)-j\binom{k+1}{2}(k-1)_{r-2}. \tag{3}
$$

## 2. Detecting least quasiperiods

Sorting the entries and using successive gaps gives the ordinary generating functions
$$
H_m(z)=\sum_{k\ge0}F_m(k)z^k=\frac{m!\,z^{m(m+1)/2}}{(1-z)\prod_{i=1}^m(1-z^i)},\qquad
J_m(z)=\sum_{k\ge0}G_m(k)z^k=z^{-m}H_m(z).
$$
In increasing order the minimum positive tuple is $(1,\ldots,m)$. A unit increase in a gap raises all following entries and adds one of $1,\ldots,m$ to the total. The extra factor $1/(1-z)$ allows slack, and $m!$ restores the ordering.

A proper rational function whose poles are $p$th roots of unity has a quasipolynomial coefficient sequence of quasiperiod $p$, by partial fractions. Conversely, summing a polynomial separately on each residue class modulo $p$ gives poles only at $p$th roots of unity. This also proves that the least quasiperiod divides any quasiperiod. Multiplication of the sequence by $k$ acts on its generating function by $D=z\,d/dz$, preserving properness and introducing no new poles. A sequence of partial sums through $k-1$ multiplies the generating function by $z/(1-z)$. Thus (1) has quasiperiod $L_r$ and (2) and (3) have quasiperiod $L_j$.

Fix a primitive $d$th root $\zeta$ for $d\ge2$, and write $w=1-z/\zeta$. Both $H_m$ and $J_m$ have pole order $\lfloor m/d\rfloor$ there, where order zero means regular and nonzero. If the leading term is $Cw^{-q}$ with $q\ge1$, then $D$ gives leading term $qCw^{-q-1}$.

**Weak counts.** For $2\le d\le j$ the derivative from $kF_j(k)$ in (2) has pole order $\lfloor j/d\rfloor+1$, strictly greater than that of the partial sum. The other terms are polynomial sequences. In (3) the same argument holds because $B_j$ has generating function $J_j$ or $H_2$ with the same pole order as $J_j$. Thus every such $d$ divides every quasiperiod, proving the two weak claims.

**Injective count.** For $3\le d\le r$, only $H_r+(D-r)H_j$ among the subtracted terms in (1) can be singular. If $d\nmid r$, then $H_r,H_j$ have the same positive pole order and the derivative dominates. If $d\mid r$, set $q=r/d$ and write $H_j\sim Cw^{1-q}$ with $C\ne0$. Since
$$
\frac{H_r}{H_j}=\frac{r z^r}{1-z^r}\sim \frac{1}{w},
$$
the coefficient of $w^{-q}$ in the sum is $C+(q-1)C=qC\ne0$. When $q=1$, $H_j$ is regular and the derivative contributes zero at this order.

At $-1$, the last subtracted term has pole order $r-1$, because $H_2$ has a simple pole and the multiplier is a polynomial of degree $r-2$ in $k$. For $r\ge4$ the first two subtracted terms have order at most $\lfloor(r-1)/2\rfloor+1<r-1$. For $r=3$ the last two subtracted terms combine to $3(D-3)H_2$ with pole order two, while $H_3$ has pole order one. This accounts for $d=2$ and proves the exact period $L_r$. $\square$

## Where the proposed inclusion–exclusion fails

Equation (3.1) in the 2017 paper combines counts in which the sums agree on one specified vertex subset. Inclusion–exclusion for all equal-sum pairs requires simultaneous equality within *each block* of a set partition. For example, intersecting $s(u)=s(v)$ with $s(w)=s(t)$ for four distinct vertices allows two different common values. Requiring equality on their union drops these cases. The family above shows the effect on periods without relying on the earlier proof.

## Checks and scope

The [accompanying Python checker](check-antimagic-periods.py) uses only the standard library. It evaluates all $13^5$ positive and $14^5$ nonnegative assignments on $T_4$ at the largest cap and bins by maximum to recover all smaller caps. A separate symmetry reduction verifies all three formulas for $r=3$ through $k=35$ and $4\le r\le13$ through $k=13$. Finite differences check least periods through $r=10$ using the proved upper bounds.

Bayer, Burcroff, McAllister and Pai prove unbounded least quasiperiods for **magic** labelings, in which every vertex has the same sum. See [Theorem 2.6 and the introduction](https://arxiv.org/pdf/2403.04129). Their obstruction to the general period argument should be credited separately. Here the sums are pairwise different, and the examples are trees.

A targeted search on 27 December 2026 of the literature and public GitHub repositories, including [Hughes](https://github.com/mathdiscoveries/hartsfield-ringel-antimagic), [antimagic-exhaustive](https://github.com/Patrick-9936/antimagic-exhaustive) and [antimagic-lab](https://github.com/LyLyTM/antimagic-lab), did not locate the two exact period formulas or this tree counterexample. This search cannot establish priority. The result does not classify periods for all graphs or resolve the Hartsfield–Ringel existence conjecture.

The proof is mathematical; the checker is an independent finite illustration. Not Lean-formalized or externally refereed. No priority claim.
