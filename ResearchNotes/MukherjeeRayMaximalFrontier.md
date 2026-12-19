# Maximal connected zero forcing polynomials for six, seven and eight leaves

This gives the complete coefficientwise maximal frontier at **every order** with (p=6,7,8) leaves, including the number of nonisomorphic trees attaining it. It establishes the corresponding fixed-leaf cases of Problem 6.3 and Conjecture 6.4 of [Mukherjee–Ray, arXiv:2611.10985v4](https://arxiv.org/html/2611.10985v4#S6). The authors already give finite ranges in Remark 5.21 and Example 5.22. The contribution here is the classification at all orders, including a certificate for the infinite tail. The frontier tables concern only these three leaf counts. The final section gives a polynomial-equality criterion for arbitrary leaf count at sufficiently large orders.

## Lists and counts

A profile `g:l` records the sizes of the leg groups and, respectively, the number of longer legs in each group. For example, `24:04` has two stem vertices, with 2 and 4 legs; the four legs in the second group have length one larger than the common base. With (s) groups, the base is `floor((n-s)/p)`. Every displayed profile gives a maximal polynomial. Distinct profiles in the periodic tables always give distinct polynomials.

| Leaves | Periodic from order | Distinct maximal polynomials, in residue order 0 through p−1 | Nonisomorphic maximal trees, in the same order |
|---:|---:|---|---|
| 6 | 11 | 3, 3, 2, 2, 2, 3 | 3, 3, 2, 2, 2, 3 |
| 7 | 13 | 4, 3, 2, 2, 2, 3, 4 | 4, 3, 2, 2, 2, 3, 4 |
| 8 | 15 | 6, 6, 3, 3, 3, 4, 4, 6 | 9, 9, 4, 4, 5, 5, 6, 7 |

### 6 leaves

| Residue of n modulo 6 | Profiles in the periodic range |
|---:|---|
| 0 | `24:04`, `33:22`, `6:5` |
| 1 | `24:14`, `33:23`, `6:0` |
| 2 | `33:00`, `6:1` |
| 3 | `33:01`, `6:2` |
| 4 | `33:11`, `6:3` |
| 5 | `24:03`, `33:12`, `6:4` |

Earlier orders: 7: `6:0`; 8: `33:00`; 9: `33:01`; 10: `33:11`.

### 7 leaves

| Residue of n modulo 7 | Profiles in the periodic range |
|---:|---|
| 0 | `25:05`, `34:14`, `34:23`, `7:6` |
| 1 | `25:15`, `34:24`, `7:0` |
| 2 | `34:00`, `7:1` |
| 3 | `34:01`, `7:2` |
| 4 | `34:02`, `7:3` |
| 5 | `34:03`, `34:12`, `7:4` |
| 6 | `25:04`, `34:04`, `34:13`, `7:5` |

Earlier orders: 8: `7:0`; 9: `34:00`; 10: `223:000`, `34:01`; 11: `34:02`; 12: `34:03`, `34:12`.

### 8 leaves

| Residue of n modulo 8 | Profiles in the periodic range |
|---:|---|
| 0 | `233:023`, `233:122`, `26:06`, `35:15`, `44:33`, `8:7` |
| 1 | `233:033`, `233:123`, `26:16`, `35:25`, `44:34`, `8:0` |
| 2 | `233:133`, `44:00`, `8:1` |
| 3 | `233:000`, `44:01`, `8:2` |
| 4 | `233:001`, `44:11`, `8:3` |
| 5 | `233:011`, `35:03`, `44:12`, `8:4` |
| 6 | `233:012`, `35:04`, `44:22`, `8:5` |
| 7 | `233:022`, `26:05`, `35:05`, `35:14`, `44:23`, `8:6` |

Earlier orders: 9: `8:0`; 10: `44:00`; 11: `233:000`; 12: `233:001`; 13: `233:011`, `35:03`; 14: `233:012`, `35:04`, `44:22`.

In the earlier range, the two seven-leaf profiles at order 10 give the same polynomial; the other displayed profiles at a given order give distinct polynomials. Every maximal stem in these lists has at most three vertices. For one or two groups, there is one graph per profile. For three, the stem is a path and every group has at least two legs, so any group can occupy the center. The number of nonisomorphic choices is exactly the number of distinct (group size, longer-leg count) pairs in that profile. Distinct profiles cannot be isomorphic, since the stem and its leg lengths are intrinsic.

## Reduction to profiles

Use the stem product formula (Theorem 3.5 of Mukherjee–Ray) and the strict uniformization of Theorem 5.7. Write `[a]=1+x+...+x^(a-1)`. For one support group with a selected leg of length `a`, put `R` equal to the product of the other leg factors and `Q` equal to the sum of products omitting one of those other factors. Its factor is `F=x R [a]+R+[a]Q`.

If a stem vertex has no attached leg, contract a stem edge incident with that vertex and use the saved vertex to lengthen the selected leg. Contraction preserves the number of leaves and the groups. In fact a stem endpoint must support at least two legs, so the vertex being removed is not a stem endpoint. Replacing its factor of `x` by the leg extension strictly increases the polynomial: the new group factor minus `x F` is `R+Q`. Uniformization can then be applied without decreasing any coefficient. Consequently every maximal tree has all stem vertices supporting legs and is uniform.

For a stem with more than one vertex there must be two groups of size at least two, because its endpoints require them. Conversely every such profile is realized by a path stem with two such groups at its ends. The polynomial depends only on the groups, not the shape of the stem. Thus the finite list of possible uniform profiles is exact.

## Certificate for all orders

Write `n=pt+r`, `0≤r<p`, `y=x^t`. Each leg has length `t+c` for `c=-1,0,1`, and its factor is `(1-x^c y)/(1-x)`. After dividing out `x^p`, the profile polynomial has denominator `(1-x)^p` and an integer numerator in `y` with Laurent coefficients in `x`. A numerator term `v x^b y^a` contributes `v*binom(j-at-b+p-1,p-1)` to the coefficient of degree `j` if `j-at-b≥0`, and zero otherwise.

Take `B=p+4`. Every shift satisfies `|b|<B`: if the base length is `t-1`, the shifts from leg factors are nonpositive and there is at most one extra `x` per group. If the base length is `t`, at most `r-s` legs have positive shift, and the at most `s` group factors can contribute at most one extra `x` each. Negative shifts never go below `-p`. For each coefficient write `j=kt+q`, `0≤q<t`. Above `t=2B`, use the two margins `q<B` and `t-1-q<B`, and the interior `q=B+u, t=2B+u+v` with `u,v≥0`. These cover all relevant indices, with harmless overlap at the interior's right endpoint. In each chamber the active numerator terms are fixed. Thus the coefficient difference is a polynomial of degree at most `p-1` in the varying integer parameters.

Newton's forward-difference formula expresses each chamber polynomial in the binomial basis. Nonnegative differences at zero certify coefficientwise domination throughout each chamber. A line of positive differences (positive constant, remaining differences nonnegative) witnesses strictness for every order in the tail. Such a line in each direction proves incomparability for every pair of retained profiles. The [standalone exact-integer checker](check_mukherjee_ray_maximal_frontier.js) verifies these certificates and compares all smaller orders directly. It certifies 63, 171, and 401 discarded profiles across the residues for six, seven, and eight leaves, respectively. A separate cross-check compared direct products with the numerator extraction at 269,567 coefficient positions.

The greatest-tree threshold is treated separately in [this note](MukherjeeRayGreatestTreeThreshold.md). Failure of a greatest tree does not specify the number of maximal polynomials.

## Equal maximal polynomials at large orders, for every leaf count

**Theorem.** Let $p\ge5$ and $n=pt+r$ with $0\le r<p$ and $t>2p$. Two compact uniform trees with these parameters have the same connected zero forcing polynomial if and only if their multisets of leg groups, including the lengths within each group, agree. In particular this holds for all coefficientwise maximal trees, by the strict reductions above. Stem arrangements can differ. This settles the equality criterion in [Problem 6.3](https://arxiv.org/html/2611.10985v4#S6) at large orders, but does not identify or count the maximal profiles for general $p$.

For the nontrivial direction, encode the numerator as above in $x,y$, with $y=x^t$. Set $E_c=1-x^c y$, where a leg of length $t+c$ has normalized factor $E_c/(1-x)$. A group with shifts $c_1,\ldots,c_g$ contributes the numerator
$$
x\prod_j E_{c_j}+(1-x)\sum_i\prod_{j\ne i} E_{c_j}.
$$
The exponents $b$ in the full numerator's monomials $x^b y^a$ lie between $-p$ and $p$. Indeed, with $k$ groups the shorter length is $t-1$ or $t$, since $1\le k\le p$. In the former case all leg shifts are nonpositive and the group prefactors supply at most $k$ positive powers. In the latter there are only $r-k$ legs of positive shift and at most $k$ extra positive powers from prefactors. In either case at most $p$ leg factors can contribute a negative power. The intervals $[at-p,at+p]$ are disjoint for $t>2p$, so equality after the substitution forces equality of the two-variable numerators.

Work in the unique factorization ring $\mathbb Q(x)[y]$. A homogeneous group of size $g$ and shift $c$ gives
$$
E_c^{\,g-1}\big[g-(g-1)x-x^{c+1}y\big].
$$
A mixed group with $u$ shorter and $v$ longer legs, $u,v>0$ and $g=u+v$, has shorter shift $c$. Put $z=x^c y$; its factor is
$$
(1-z)^{u-1}(1-xz)^{v-1}\big[x^2z^2-M(x)z+g-(g-1)x\big],
\qquad M(x)=v+(1+u-v)x+(1-u)x^2.
$$
The bracket is irreducible. Otherwise $M^2-4x^2[g-(g-1)x]$ is a square in $\mathbb Q(x)$, hence a polynomial square $H^2$. Choose $H(0)=v$. Then $M+H$ is nonzero at zero, so $(M-H)(M+H)=4x^2[g-(g-1)x]$ forces $M-H$ to be a constant multiple of $x^2$, and $M+H$ a constant multiple of $g-(g-1)x$. Comparing the constant and linear terms in $M$ gives $1+u-v=-v(g-1)/g$, or $1+u=v/g$, impossible.

Normalize irreducible factors to constant coefficient one in $y$. The quadratic coefficient of a mixed factor is $x^{2c+2}/[g-(g-1)x]$. Its nonzero pole determines $g$, and its numerator exponent determines $c$. The linear coefficient then determines $M$, hence $v$ and $u$. Likewise the normalized linear factor for a homogeneous group of size $g\ge2$ has linear coefficient $-x^{c+1}/[g-(g-1)x]$ with a nonzero pole, which determines $g$ and $c$ and separates it from all elementary factors $E_d$. Remove the elementary factors supplied by the recovered groups. The residual elementary factors are exactly $E_{c+1}$ from the size-one groups, so their shifts are recovered too. This recovers the entire multiset. The reverse direction is the stem product formula.

This sufficient threshold need not be sharp. An exact enumeration across all residues at $t=2p+1$, for $5\le p\le12$, checked 13,788 realizable profiles without a collision; the proof does not depend on the enumeration. The [small-order equality classification below the greatest-tree cutoff](MukherjeeRayGreatestTreeThreshold.md#equality-classification-every-greatest-tree-below-the-cutoff) is separate.

## Pointwise monotonicity in the leaf count fails

Let $m_{n,p}$ count the different maximal polynomials at order $n$ and leaf count $p$. Distinct maximal polynomials are incomparable. [Conjecture 6.5](https://arxiv.org/html/2611.10985v4#S6) predicts an increasing tendency as $p$ grows. It cannot be strengthened to eventual pointwise monotonicity at fixed $n$: for each of three consecutive leaf-count comparisons there are arbitrarily large orders at which increasing the leaf count reduces the number of maximal polynomials.

| Leaf counts compared | Orders, for integers $j\ge0$ | Counts before and after |
|---|---|---|
| $5\to6$ | $20+30j$ | $3\to2$ |
| $6\to7$ | $18+42j$ | $3\to2$ |
| $7\to8$ | $27+56j$ | $4\to3$ |

The first row uses the authors' Proposition 5.17 for five leaves (three at residue zero, two at every other residue), together with the six-leaf table above. The other rows use the tables above directly. Each progression preserves both residues of its first order, and all orders are in the stated periodic ranges. In contrast, the averages over all residues for $p=5,6,7,8$ are $11/5,5/2,20/7,35/8$, respectively, which are increasing. This observation rules out the pointwise reading only; it does not settle a residue-averaged or asymptotic-growth interpretation of Conjecture 6.5.
