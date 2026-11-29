# Exact modular queen packings and colorings at side lengths 4 and 6

Let Q_d(n) be the maximum number of pairwise nonattacking queens on (ℤ/nℤ)^d. Two distinct cells attack when their difference is t v for some nonzero t modulo n and nonzero v∈{−1,0,1}^d. Let χ_d(n) be the chromatic number of this attack graph. For every d≥2,

| Side length n | Q_d(n) | χ_d(n) |
|---|---:|---:|
| 4 | 2^(d−1) | 2^(d+1) |
| 6 | 2^d | 3^d |

Also Q₃(5)=7 by a finite exact count, and there are exactly 102,000 maximum subsets of the fixed board, without identifying placements under symmetries. These are partial results on the packing problem in Section 4 of Halberstam, Lee and Schildkraut. Priority for the formulas remains unverified.

## Side length 4

Each point x has a unique representation x=p+2q with p,q∈{0,1}^d. Points with the same p attack, since all coordinate differences lie in {0,2}. Points with complementary p attack, since all coordinate differences are odd and hence ±1. There are 2^(d−1) complementary pairs of parity vectors, and each can contribute at most one queen.

Take p_d=0 and q_i=p_{i+1} with subscripts cyclic. For two distinct choices p and p′, the set A={i:p_i≠p′_i} is nonempty and proper. Some cyclic edge i→i+1 has i outside A and i+1 in A. At i the coordinate difference is 2 modulo 4, while at any index in A the difference is odd. No move has both an odd and a nonzero even coordinate. This gives 2^(d−1) nonattacking queens.

For the coloring, use the label (p_d, (q_i ⊕ p_{i+1})_{i=1}^d), where ⊕ is addition modulo 2. Each color has the same nonattack proof and contains 2^(d−1) points. The 2^(d+1) labels realize the lower bound 4^d/Q_d(4).

## Side length 6

Points of the same parity attack, since each coordinate difference is 0 or ±2. Thus Q_d(6)≤2^d. Here are witnesses that attain this bound for d=2 and d=3, in zero-based coordinates.

- d=2. (0,0), (2,1), (5,2), (1,3).
- d=3. (0,0,0), (2,1,0), (5,2,0), (1,3,0), (4,0,1), (3,3,1), (5,4,1), (2,5,1).

Both are verified by pairwise differences. A pair is compatible exactly when its nonzero cyclic coordinate distances include two different numbers. The two-dimensional value is already part of Monsky's toroidal result. The Cartesian product of nonattacking sets on the same side length is nonattacking, since any differing block already has two distinct nonzero cyclic distances. Every d≥2 is a nonnegative integer combination of 2 and 3, so these witnesses give Q_d(6)=2^d.

Any such maximum set uses each parity vector once. Its translates by the even-coordinate subgroup partition the board. Indeed, on each fixed parity the subgroup acts freely and transitively, so exactly one translate contains each point. There are 3^d translates, and the bound 6^d/Q_d(6) proves they form an optimal coloring.

## The three-dimensional board of side length 5

A translation brings one queen in a nonempty placement to the origin. Exhaustively enumerate independent sets through the origin by recursively appending compatible cells in increasing order. A cell's candidate successors are those cells still available that are compatible with it. This visits each such set exactly once. The counts at sizes 1 through 8 are 1, 72, 1452, 10504, 28458, 25824, 5712, 0. One maximum witness is (0,0,0), (2,1,0), (4,2,0), (1,3,1), (3,4,1), (1,1,2), (2,3,4). A separate maximum-clique search used an explicitly generated move table and greedy coloring upper bounds and also returned seven.

The number of incidences between labeled cells and maximum placements is both 125·5712 and seven times the number of placements. This yields 102,000 distinct subsets on the fixed board before quotienting by symmetries. The included checker is a standalone Node script. The all-dimensional results above are proofs independent of the search. The packing problem for general n and d remains open in this work.

- [Halberstam, Lee and Schildkraut, Modular n-queens in higher dimensions, Section 4](https://arxiv.org/html/2611.14754#S4)
- [Williams v3, Appendix and Monsky's two-dimensional result](https://arxiv.org/html/2404.18237v3)
- [Exact checker](check-modular-queens-small-boards.cjs)

Run `node check-modular-queens-small-boards.cjs` from this folder to reproduce the count.

See also the [constant line-sum theorem](ModularQueensLineSums.md).
