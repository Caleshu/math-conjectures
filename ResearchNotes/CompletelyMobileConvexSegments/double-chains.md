# Completely mobile mutual visibility on double chains

**Theorem (all double chains).** Let $C_{p,q}$ be a double chain in the sense of [Ndjatchi et al., Section 5.1](https://arxiv.org/html/2612.29284v1#S5), with $1\le p\le q$, $n=p+q\ge5$, and $N=\binom n2$. Write $h$ for the number of holes in an optimal completely mobile configuration, so its completely mobile mutual-visibility number is $N-h$.

* For $n\ge14$, $h=5$.
* For $n=12,13$, $h=6$ if $p=1$, and $h=5$ otherwise.
* For $5\le n\le11$, the complete values of $h$ are:

| $n$ | $p=1$ | $p=2$ | $p=3$ | $p=4$ | $p=5$ |
|---:|---:|---:|---:|---:|---:|
| 5 | 6 | 6 | | | |
| 6 | 7 | 7 | 7 | | |
| 7 | 7 | 7 | 8 | | |
| 8 | 7 | 7 | 7 | 8 | |
| 9 | 6 | 6 | 6 | 7 | |
| 10 | 6 | 6 | 5 | 6 | 6 |
| 11 | 6 | 5 | 5 | 5 | 6 |

The proof is analytic for all $n\ge19$ and uses exact finite certificates for smaller orders. In particular, when $\min(p,q)\ge4$ and $\max(p,q)\ge8$, complete mobility costs exactly one more hole than ordinary mobility, by their Theorem 1.3.

This is an exact answer for the entire double-chain family to the completely mobile variant in their Section 8(4). It uses the exchange mechanism from the [convex classification](README.md), but not the hypothesis that the clean edges lie on the full convex hull. The general arbitrary-point-set problem remains open.

## Upper bound for $n\ge9$

By Lemma 5.3 of the source, when $n\ge9$ every admissible set of at most four holes has exactly four holes and contains no segment joining opposite chains. Consequently any robot initially on an opposite-chain segment cannot leave: its old position would become such a hole. Since such segments exist, four holes cannot provide complete mobility. Neither can fewer holes.

## Analytic construction for $n\ge19$

### Clean-cycle transfer lemma

Call an edge clean when no spanned segment crosses its interior; in general position a distinct segment can meet it only at a common endpoint. The source's Lemma 5.5 gives a cycle of clean segments following $a_1,\ldots,a_p,b_q,\ldots,b_1,a_1$. This cycle is Hamiltonian on the point set, not a cycle in the disjointness graph. Five pairwise vertex-disjoint clean segments form an admissible hole set: a pair of occupied segments can meet at most four of them through its endpoints, and a hole missing both gives a shortest path of length two if the pair intersects.

Any matching of five cycle edges can be transferred to any other matching of five cycle edges by legal robot moves, without touching a specified set of at most two reserved cycle edges that are occupied at both ends of the transfer. Here a matching is a set of edges with disjoint endpoints in the point cycle. To see this, fix target edges one at a time. If a desired missing edge $f$ conflicts with an existing hole $e$, neither $e$ nor any other conflicting hole is a fixed target edge. The ten endpoints of the five current holes forbid at most fifteen cycle edges (each hole forbids itself and its two neighbors). Since $f$ shares an endpoint with a current hole, at most one additional edge is forbidden by the requirement to avoid the endpoints of $f$. The at most two reserved edges plus these forbidden edges exclude at most eighteen edges. At $n\ge19$ a spare occupied cycle edge $g$ exists, disjoint from every current hole and from $f$, and not reserved. Slide its robot into $e$, replacing hole $e$ by $g$. Repeat until $f$ conflicts with no current hole. Then slide the robot on $f$ into any hole not belonging to the target. Each move preserves a five-edge matching of clean holes and every fixed target hole. The new target edge is fixed. This terminates in finitely many moves; the entire transfer is reversible.

### Exchanging a robot off the cycle

Take any segment $x$ not in the clean cycle. In the cycle order delete the two endpoints of $x$ and split the remaining points into runs lying in the same open half-plane of its supporting line. Each sign has at most two runs:

* For a segment within the upper cup, the points of that cup outside the interval of its endpoints lie above its line, while the points strictly between them lie below. The entire lower cap lies below. Thus each strict side has at most two runs, including the cyclic junctions. Reflection handles the other chain.
* For a segment $a_i b_j$, orient its line from $a_i$ to $b_j$. The determinant is positive for each later $a_k$ and later $b_l$, and negative for each earlier point of either chain. Indeed the determinant for the later upper point is the negative of the orientation of $a_i,a_k,b_j$; for the later lower point it equals the orientation of $b_j,b_l,a_i$. The double-chain defining inequalities give both positive signs. Earlier points reverse the signs. The cycle follows the upper chain forward and the lower chain backward, so each strict side has at most two runs (in fact the nonempty runs of a common sign join at an extreme junction).

Exactly $n-2$ points lie off the line. A larger open side contains at least nine points in at most two path runs. Their total matching capacity, the sum of the floors of half their lengths, is at least four. Choose four disjoint cycle edges $f_1,\ldots,f_4$ there by pairing vertices from the beginning of each run, stopping after four pairs. Removing these eight vertices leaves the remaining vertices in at most four runs, because only prefixes have been removed. At least $n-10\ge9$ vertices remain, giving matching capacity at least $\lceil(9-4)/2\rceil=3$. Choose two more disjoint cycle edges $a,h$ among these. All six chosen edges are clean and pairwise disjoint, and their endpoints avoid those of $x$, so they also miss $x$.

Transfer the five holes to $a,f_1,\ldots,f_4$. The robot on $x$ was unmoved by this transfer. Perform the three slides
$
x\to a,\qquad h\to x,\qquad a\to h.
$
The middle resulting hole set $h,f_1,\ldots,f_4$ is a clean matching. The first resulting hole set $x,f_1,\ldots,f_4$ is admissible as well: any intersecting occupied pair meeting all four $f_i$ must use all four of its endpoints to meet them, because the $f_i$ are clean and disjoint. Those endpoints lie in the same open half-plane of the line of $x$, so both occupied segments miss $x$. Thus all three moves are legal. They restore the hole set and exchange the robots from $x$ and $h$. Reversing the preliminary transfer gives a return permutation transposing $x$'s initial robot with some initially occupied cycle position, with all other robots unchanged.

### Connecting the cycle robots

For any two initially occupied cycle edges $u,v$, deleting their endpoints from the cycle removes at most four vertices and leaves at most four paths, containing at least $n-4\ge15$ vertices. Their matching capacity is at least six. Choose six disjoint edges there, called $a,h,f_1,\ldots,f_4$. Transfer holes to $a,f_1,\ldots,f_4$, reserving $u,v$. With those holes fixed between swaps, the three slides $u\to a,h\to u,a\to h$ exchange $u,h$: every intermediate hole set consists of five pairwise disjoint clean edges. The same operation exchanges $v,h$. Repeat the $u,h$ exchange to obtain just the transposition $u,v$, even if $u,v$ share an endpoint. Reverse the transfer to restore the original holes.

Thus at the initial configuration the attainable return permutations are transitive on all occupied positions, using the off-cycle and cycle exchanges. Every original hole is reachable, too: some occupied cycle edge avoids the endpoints of all five initial holes, because at most fifteen cycle edges meet those endpoints. Its robot can slide to any of the holes and back, preserving admissibility. For each robot and each desired segment, first use return permutations to place the robot at the desired occupied position or a position that can visit the desired original hole. A finite concatenation covers every robot–segment pair. This proves complete mobility and hence the theorem.

## Finite orders: exact certificates

By the source's (F3), the disjointness graph depends only on the two chain sizes. For finite checks, take integer points
$$
a_i=(2i,M+4i^2),\quad b_j=(2j+1,-M-(2j+1)^2),\quad M=10^7,
$$
with $0\le i<p$, $0\le j<q$. These form a double chain: the upper and lower chains are respectively strictly convex up and down, and the vertical gap is much larger than any variation of their secant lines over the chosen horizontal interval. The integer determinants used in the programs have absolute value below $2^{53}$ and are exact. Each segment has two endpoints and a pair intersects exactly when they share an endpoint or their two orientation tests show a proper crossing.

### Lower bounds

For orders 5–11, Table 2 in the source provides the lower bounds on the number of holes for ordinary mobility, hence for complete mobility. The listed completely mobile values equal those bounds except at $(p,q)=(1,10)$. For $n\ge12$, five holes are necessary by Lemma 5.3 as explained above. There is one additional family of exceptions: when $p=1$ and $n=11,12,13$, some segment cannot be a hole of any admissible five-hole configuration. With the points enumerated in clean-cycle order (upper singleton followed by lower points in reverse horizontal order), it is the segment with zero-based endpoints $(2,2+\lfloor n/2\rfloor)$. It must therefore be permanently occupied if there are five holes, which precludes complete mobility.

The certificate for these three exclusions is direct. For each intersecting pair of segments $s,t$, a set of holes must meet the constraint consisting of $s,t$ and every segment disjoint from both. The diameter is two, so the constraints are necessary and sufficient. Fix the designated segment as a hole, discard constraints it already meets, and test all four-element supplements to that hole against every remaining constraint. The following exact counts yield no admissible supplement:

| $n$ | fixed hole | supplements |
|---:|:---:|---:|
| 11 | (2,7) | 316251 |
| 12 | (2,8) | 677040 |
| 13 | (2,8) | 1353275 |

The same conclusion follows independently by branching on an unmet constraint instead of enumerating every supplement. Both checks are in the companion code.

### Upper bounds and labeled-robot verification

For the small orders, a state is a hole set. A slide of an occupied segment into a disjoint hole is legal precisely when the resulting occupied set is mutually visible; the code checks shortest-path lengths even when the diameter exceeds two. For distance two, it uses the constraints above. For larger distances, it enumerates all shortest paths and demands that at least one path's internal vertices be holes. For every reached state it saves the labels of the robots along a first path from the initial state. Any further legal edge to a previously reached state supplies a return permutation by following the saved path, taking the edge, and reversing the saved path of the destination state. Unioning pairs of labels identified by such permutations finds the orbits of the generated return permutations. A single orbit, together with ordinary coverage of all holes, certifies complete mobility. Each positive run below found a single orbit, not only ordinary coverage.

* Orders 5–11, and the six-hole upper bounds for $(p,n)=(1,12),(1,13)$: `check-double-chain-small.js` reproduces the table by explicit exploration. The five-hole case $(1,10)$ in chain sizes is also exhaustively rejected: 812 admissible states in 587 components without complete coverage by all robot orbits. (The designated-hole obstruction above is a simpler independent exclusion.) Each positive run gives an initial hole set and the number of visited states and moves.
* All splits $2\le p\le q$ for $12\le n\le18$, and $p=1$ for $n=17,18$: `check-double-chain-clean-exchanges.js` begins with the five alternate clean holes on cycle edges $0,2,4,6,8$. It explores legal transfers among clean matchings, maintaining the actual first-route label assignment. For a reached matching, choose one hole $a$ and let $F$ be the other four clean holes. If occupied segments $x,y$ are mutually disjoint, each misses $a$, and $F\cup\{x\}$ and $F\cup\{y\}$ are admissible, the slides $x\to a,y\to x,a\to y$ give a transposition. The checker verifies both intermediate states against every intersecting occupied pair each time an exchange joins previously separate label orbits. All initial holes can be visited via a spare clean edge and back. The number of certified orbit-merging exchanges across the indicated splits is 300, 360, 510, 594, 798, 1040, and 1323 at orders 12 through 18 respectively; every split achieves one orbit.
* For $p=1$, $n=14,15,16$: `check-double-chain-five-hole-bfs.js` explores general admissible five-hole states, starting from the same five alternate cycle edges. To find possible replacements of one hole, it intersects the allowable replacement sets for all constraints missed by the other four holes. Unions from return permutations produce a single orbit in all three cases, with all original holes visited. The runs process 3308, 6247, and 12768 states respectively, discover 9996, 21776, and 50121 states, and certify 85, 99, and 114 orbit merges. This proves the five-hole upper bound even though the restricted clean-matching transpositions alone need not connect all positions.

These finite certificates close every order omitted by the analytic construction. The geometric and abstract sign-run checks for $19\le n\le24$ remain independent sanity checks, not prerequisites for the analytic proof.

## Scope and reproducibility

Run the four finite-check programs with Node.js; no third-party packages are required. The proof solves the exact completely mobile number for all double chains of order at least five, but not for all planar point sets. The ordinary arbitrary-point-set Question 7.7 in the source is separate. This is AI-assisted written mathematics and exact computation, not peer review or Lean formalization.
