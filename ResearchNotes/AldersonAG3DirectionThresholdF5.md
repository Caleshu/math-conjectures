# Exact line-of-directions threshold in AG(3,5)

**Every 12-point set in $\operatorname{AG}(3,5)$ determines every point of some projective line of directions, and 11 does not suffice.** Consequently a 25-point set in $\operatorname{AG}(4,5)$ satisfies [Alderson 8.1(i)](https://arxiv.org/pdf/2607.22297#page=22) if some affine hyperplane contains at least 12 points. The unrestricted conjecture is not resolved here.

## Lower bound: an 11-point witness

Write coordinates as three digits in $\mathbf F_5$. The set
`000, 442, 431, 403, 330, 314, 243, 222, 133, 120, 013`
does not determine a line of directions. One can verify this directly by taking the difference of every pair, normalizing by the first nonzero coordinate, and checking the 31 projective lines. The [standalone checker](check_alderson_ag3_f5_threshold.js) performs this check.

## Upper bound: exhaustive projective reduction

If the directions realized by a set contain no full projective line, its omitted directions meet every line of $\operatorname{PG}(2,5)$. They therefore contain an inclusion-minimal blocking set $B$. On the 125 affine points make a graph by joining distinct points when their difference direction is **outside** $B$. The original set is a clique. Conversely a clique in this graph omits every direction of $B$ and cannot determine a whole line.

The checker enumerates all minimal blocking sets without external data. Starting with no chosen directions, take an uncovered projective line and branch on the first selected point in it, excluding earlier choices in later branches. A chosen point already having no tangent line cannot regain one as more points are added, so the associated branch can be pruned. A completed choice with a tangent for each point is a minimal blocking set. The branch convention represents each completed set once.

Apply coordinate permutations, one elementary shear and scaling of one coordinate by 2; these generate the full projective linear action. They partition the 506,106 minimal blocking sets into the nine orbits below, agreeing with [Bartoli, Table 9.1](https://cage.ugent.be/geometry/Theses/55/PhDBartoli.pdf#page=190) after including the trivial line orbit. A projective basis change induces an isomorphism of the affine difference graph. For each representative we translate a potential clique to contain the origin, then search its neighbors. For the upper bound, greedily color each candidate subgraph: a clique uses at most one vertex of each color, including in each prefix of the color-ordered list. Branching on inclusion from the end of that list is exact with these prefix bounds. I also ran an independent ordered-subset decision search with no coloring bound; it agreed on all nine maxima.

| Size of block set | Orbit size | Maximum clique |
|---:|---:|---:|
| 6 | 31 | 5 |
| 9 | 15,500 | 9 |
| 10 | 46,500 | 10 |
| 10 | 186,000 | 10 |
| 10 | 186,000 | 10 |
| 10 | 18,600 | 10 |
| 10 | 31,000 | 10 |
| 11 | 18,600 | 11 |
| 12 | 3,875 | 9 |

Run `node ResearchNotes/check_alderson_ag3_f5_threshold.js`. The computation uses exact arithmetic and bit sets, and independently verifies that each witness avoids all 31 projective lines. The 12-point sufficient condition sharpens the plane-occupancy method; it does not show that a 25-point set with only 11 points in one hyperplane can fail Alderson's assertion. No priority claim is made.
