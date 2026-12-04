# A completion rule that freezes the Aztec diamond

The random greedy maximal matching in Lionel Levine’s 2024 MIT conference problem admits two deterministic completion rules using augmenting paths with opposite macroscopic behavior. The alternating-rim rule has a positive density of each axis of dominoes throughout the interior. The all-horizontal reference rule below agrees with the standard all-horizontal tiling on both open halves away from the seam and boundary, with probability tending to one. In particular the two output distributions have total variation distance tending to one. This establishes that the existence of freezing depends on which augmenting paths are chosen. The behavior under globally shortest-path selection is still open. [Conference problem, pp. 3–4](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Published initial matching law](https://github.com/Caleshu/math-conjectures/blob/bc99b426a2186bf75cc272b633517968a6890e66/ResearchNotes/ProppAztecRandomMaximalMatching.md) · [Unfrozen completion proof](./ProppAztecUnfrozenCompletion.md)

## Statement and algorithm

In an order-n Aztec diamond take the reference perfect matching H that pairs every row from its left end. Given the greedy maximal matching M, flip all alternating paths in M△H and retain M’s edges on alternating cycles. Since H is perfect, every path component is augmenting. The paths are disjoint, so they can be flipped in any deterministic order. Call the resulting perfect matching Q. It differs from H exactly on nontrivial cycle components of M△H.

Fix any exponent 0<α<1. Then with probability tending to one, Q agrees with H at every black site whose lattice distance from both the boundary and the horizontal seam is at least n^α. In particular the exceptional sites lie within sublinear strips around the seam and boundary. In each half-diamond H pairs black sites in the same horizontal direction, so this proves freezing in every fixed interior rectangular window strictly above or below the seam.

## Alternating cycles drift while they stay in one half

Use integer cell coordinates (x,y), for centers (x+1/2,y+1/2). The seam separates y≥0 from y<0. In row y of the order-n diamond the columns are −a through a−1, where a=n−floor(|y+1/2|). On the black sites x+y is even. A black site is paired to its right precisely when x+a is even. This depends only on the half of the diamond and n. Orient the horizontal coordinate z as x or −x for the chosen half so that H sends its black sites one step toward increasing z.

Trace any nontrivial cycle in M△H from a black site, taking the M edge followed by the H edge, and continue. If two successive black sites are in the same chosen half, their z increment is −1 or −2 and their y increment has absolute value at most one. The only M direction that would instead give increment zero is the common H edge, which is not part of a nontrivial cycle. The unmatched case stops the walk. All increments are local.

## Recover a walk prefix from the marks to its right

Give black sites independent uniform continuous priority marks and independent uniform rankings of the four neighbor directions. Explore the original random greedy matching in increasing priority. Each black site’s choice is determined by the earlier black sites that compete for a white neighbor, recursively. This is the decreasing-priority localization from the initial theorem. Extend the marks to the full square lattice for the following conditional probability argument, even though only the diamond is used in the matching.

Let r=ceil(8 log n/log log n) for sufficiently large n, with natural logarithms, and set R=2r+2. Let E_n be the event that no black site in the diamond is the start of a decreasing-priority path of r steps in the competition graph on its black sites. Degree at most 12 and the probability 1/(r+1)! for each such descending path give

    Pr(E_n^c) ≤ n(n+1)·12^r/(r+1)! = o(1).

Each step of the competition graph moves by lattice distance at most two. On E_n, if all black sites with z<X are omitted but the full white set is retained, the greedy choices for b with z(b)≥X+R agree with the original process. In fact every recursive priority ancestor of b lies among the retained black sites, and deleting black sites cannot create a new chain.

## A wall in fresh columns stops the walk

Fix a black starting site b with distance at least n^α from both the boundary and the seam, and put K=floor(n^α/8). Use trial thresholds a=z(b)−1,z(b)−11,z(b)−21,… down to z(b)−K; for each set X=a−R. Let the revealed information at that trial be all black marks in columns z≥X. From these marks run the truncated greedy matching and follow the alternating walk from b until its first black site with z<a. Only observations at z≥a are required up to that point. If the walk stops, fails to drift as in the chosen half, leaves the half, or takes more than K+2 steps before entry, use the fixed fallback row y(b). Otherwise write y₀ for the row of the computed entry. This choice is measurable in the revealed marks.

In columns X−6 and X−5, designate all black sites with rows within R+8 of y₀. Prescribe to each its east neighbor in the z coordinate as a distinct white target. Require each designated black to have priority below 1/2 and rank that target first. Require all other black competitors for those targets to have priority above 1/2. These restrictions involve only columns X−6 through X−3 and rows within R+9 of y₀. Conditioned on the revealed marks they have probability at least q=2^(−20R−200): each participating priority condition costs a factor 1/2, and each designated preference costs 1/4. The rectangle has at most 4(2R+19) sites and at most 2(2R+17) can be designated, so the stated q is a conservative bound. At the next trial the entire current wall’s mark set is revealed, since X decreases by ten. The thresholds are deterministic; only the center row of the wall depends on earlier marks.

Suppose E_n holds and b is on a nontrivial cycle. The actual walk from b can proceed in the chosen half and inside the diamond for at least K+R+10 black steps, because the step distance is at most two and the initial margins are n^α. These steps drift toward decreasing z. Therefore each computed entry agrees with the actual entry, whose z is a−1 or a−2. The walk must cross one of the two wall columns within at most R+5 more steps, since z decreases by at least one and at most two. Its row is then within R+8 of y₀. All prescribed local sites lie in the board and chosen half for sufficiently large n. On a successful wall event, every designated site gets its own H partner: its target is distinct and all other competing black sites are later, apart from designated sites already choosing their own distinct targets. A cycle walk cannot enter a black site whose M and H partners coincide. This excludes success at any trial if E_n holds and b is on a cycle.

The wall choice can be defined using the extended marks even on histories where the prescribed rectangle is not contained in the board. Only the implication on E_n and a true cycle uses its containment. Thus the conditional lower bound q is unconditional on future localization, and successive wall failures have probability at most (1−q)^T, where T=floor((K−1)/10)+1. This separation is important because conditioning first on E_n could bias the fresh marks. Since R=O(log n/log log n), q=n^(−o(1)) and T is of order n^α. A union bound over the O(n²) eligible black sites gives

    Pr(some eligible b lies on a nontrivial cycle) ≤ Pr(E_n^c) + n(n+1)(1−q)^T → 0.

This proves the claimed freezing for the horizontal-reference rule. A fixed rectangle whose closure stays inside the diamond and in one open half is all horizontal with probability tending to one here. Under the alternating-rim reference rule the same rectangle has a positive vertical fraction with probability tending to one. This is a separating event for the two laws.

## Replay and scope

The standalone replay checks the all-horizontal completion, references and directional drift on 48 reproducible greedy inputs of orders 8 through 256. Every retained cycle crosses the seam. The deepest observed difference was three rows from the seam, which is a sample result and does not sharpen the proved strip estimate. The theorem requires the reference-path rule and gives neither freezing nor nonfreezing for globally shortest paths. Priority of this application remains unverified. [Standalone checker](./check-propp-aztec-frozen-completion.cjs)

The quantitative refinements prove [linearly many disagreements](./ProppAztecFrozenLinearDisagreements.md) and [a positive limiting seam density](./ProppAztecFrozenSeamDensity.md).
