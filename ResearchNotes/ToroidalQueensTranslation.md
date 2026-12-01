# Nonaffine full queen placements on prime tori

On the three-dimensional torus of side 29, there are exactly **60,552 nonaffine full placements invariant under some nonzero translation whose direction has a zero coordinate**. Together with the 15,312 affine placements, this gives at least **75,864 unrestricted full placements**. The analogous subclasses at sides 23 and 31 contain only affine placements. These are constructions and exact counts within a specified class for the [full-placement counting question](https://arxiv.org/html/2611.14754v1#S4).

A formula producing one explicit board of 841 queens is z=2x+11yχ(y) in F_29, where χ is the quadratic character extended by χ(0)=0. The formula also yields nonaffine full placements in every fixed dimension for all sufficiently large prime sides.

## Translation-invariant boards in dimension three

A full placement is the graph of a height function z=h(x,y), because every vertical line contains exactly one queen. A nonzero period direction with one zero coordinate has two nonzero coordinates, since an axis-parallel period would cause an attack. Permute the coordinates to make the direction (1,0,a). Then h(x,y)=a x+g(y). Here a cannot be 0 or ±1. For an attack step in which y is unchanged, this condition on a suffices. For attacks with nonzero y component, change the sign of the common step if needed to make the y direction +1. Then a collision is equivalent to a secant slope of g belonging to F={v−a u: u,v in {-1,0,1}}. Thus the board is valid exactly when g(y)−s y is a permutation for every s in F. The set F stays the same when a changes sign.

The complete finite check fixes g(0)=0. At a chosen argument y with assigned value z, it removes all z+s(y'−y) from the domain at each unassigned y', for s in F. It then visits every remaining value of an unassigned argument. These are exactly the pairwise inequalities in the slope criterion, so the procedure is exhaustive. The number of affine normalized solutions at each a must be p−|F|, a control for the enumeration. The checker compares the full set of surviving nonlinear functions with the character family below, checks its secants directly, and checks the explicit side-29 board against all step directions. [Runnable checker](./check-toroidal-queens-translation.cjs), run with `node ResearchNotes/check-toroidal-queens-translation.cjs` from the repository root

At p=29, the full nonlinear list for the displayed |a| values is g(y)=c(y−t)χ(y−t)+k, with t,k arbitrary and c either sign of the entry in the table. All other |a| give zero nonlinear functions.

| Representative of ±a | Representative of ±c |
| ---: | ---: |
| 2 | 11 |
| 8 | 6 |
| 9 | 6 |
| 11 | 8 |
| 13 | 9 |
| 14 | 9 |

These give 12·2·29²=20,184 boards for the specified zero coordinate. A nonaffine board cannot have two linearly independent periods. Their span would put a full affine plane of order p² inside the board, making it affine. Consequently the three possible zero coordinates give disjoint classes of nonaffine boards. The affine boards counted once number 29(4·22+22·20)=15,312. In general here |F|=7 at a=±2 and ±1/2 and is 9 at all other a apart from the already excluded 0 and ±1. At sides 23 and 31 the finite check gives only the 6,624 and 19,344 affine placements in the stated class. These finite classifications leave unrestricted placements with other period directions or no period unresolved.

## An explicit family in every fixed dimension

Let d≥3 and use the graph

    z = 2x_1 + 4x_2 + ... + 2^(d−2)x_(d−2) + g(y).

For a step with zero y component, the binary coefficients and the possible height increments 0, ±1 rule out a collision. A nonzero signed sum in these coefficients and 1 cannot vanish as an integer, since each power of two exceeds the sum of the smaller ones. Its magnitude is less than p when p>2^d. For steps with nonzero y component the forbidden secant slopes of g are all integers s in [−W,W], where W=2^(d−1)−1. The signed sums of the powers of two from 2 through 2^(d−2) fill the even part, and the height increment supplies 0 or ±1.

Set g(y)=b y+c(y−t)χ(y−t)+k, with c≠0. The criterion at s is equivalent to the equality of the two nonzero signs χ(s−b−c)=χ(s−b+c). To see this, after translating y and subtracting the value at the translate center, g(y)−s y multiplies the nonzero squares by b−s+c and the nonsquares by b−s−c. Their image cosets partition the nonzero residues precisely when the two multipliers have matching, nonzero character. Thus any b,c passing the displayed character test gives a full placement. As a polynomial function g has degree (p+1)/2, so it is nonaffine. For example, d=4 and p=139 work with b=69 and c=7. Direct comparison verified the permitted secants at all 9,591 distinct pairs of y values. Both examples also give ordinary placements because ordinary attacks are a subset of toroidal attacks.

## All sufficiently large prime sides

Put m=2W+1 and take p>2m. The factors (b−s−c) and (b−s+c) for s in [−W,W] have distinct roots in b provided 2c is outside [−2W,2W] modulo p. There are p−(2m−1) such c. For any one of these choices, consider the sum over b of

    2^(−m) ∏_(s=−W)^W (1+χ((b−s−c)(b−s+c))).

Away from the 2m roots this is the indicator that all m equalities hold. At each root its value is at most one half, because exactly one factor inside the product equals one and all others are at most two. On expanding, each nonempty subset of k factors gives the quadratic character sum of a squarefree polynomial of degree 2k. The complete Weil bound makes its absolute value at most (2k−1)√p. Therefore the number of b passing the test is bounded below by

    p/2^m − (m−1+2^(−m))√p − m.

Here the coefficient follows by summing (2k−1) binom(m,k) over all k≥1. The lower bound is positive for sufficiently large p for fixed d. Multiplying it by p²[p−(2m−1)] bounds the size of the displayed family from below whenever the bound on b is positive. The p² choices of t,k and the various b,c produce distinct polynomials: degree (p+1)/2 is less than p, and its leading and next coefficients determine c and t. Subtracting that term then determines b and k. The result supplies a family of order p⁴ for sufficiently large p in each fixed dimension. [Weil’s character sum bound](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/) · [Published toroidal counting question](https://arxiv.org/html/2611.14754v1#S4)

The previously checked exact unrestricted counts at sides 11, 13, 17 and 19 are [recorded separately](./ToroidalQueensSmallPrimes.md). This note makes no priority claim.

## Consequences for composite sides

For any admissible prime p>2^d and e≥2, digit lifting also gives nonaffine full boards at side p^e. Choose a full low-digit board modulo p. In each occupied residue fiber choose a full board modulo p^(e−1), using two distinct affine slope vectors in two of the fibers. Such slopes exist by the signed binary-power construction. An attack would either project to a low-digit attack (if its step is not divisible by p) or to an attack inside one fiber (if its step is divisible by p). An affine graph modulo p^e has the same slopes modulo p^(e−1) in every fiber, proving nonaffinity of this lift. See [the side-289 example](./ToroidalQueens17Rigidity.md) for the exact count of one such class.

More generally, the Chinese remainder theorem combines full height graphs on the prime-power components of an admissible side n. A nonzero attack step would project to a nonzero attack step in at least one component. If one component is nonaffine, the resulting graph is not affine, because reduction of an affine function is affine. Thus, for fixed d≥3, every admissible side with a squared prime divisor or a sufficiently large prime divisor has a nonaffine full board. This construction does not classify all nonaffine placements at composite sides.

The subsequent [all-period census](./ToroidalQueensAllPeriods.md) strengthens the earlier side-29 unrestricted lower bound to 196,968.
