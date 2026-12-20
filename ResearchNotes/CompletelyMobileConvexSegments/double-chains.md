# Completely mobile mutual visibility on double chains

**Theorem.** Let $C_{p,q}$ be a double chain in the sense of [Ndjatchi et al., Section 5.1](https://arxiv.org/html/2612.29284v1#S5), with $p,q\ge1$, $n=p+q\ge19$, and $N=\binom n2$. Its completely mobile mutual-visibility number is $N-5$. If $\min(p,q)\ge4$ and $\max(p,q)\ge8$, this is one fewer than the ordinary mobile mutual-visibility number, by their Theorem 1.3.

This is an analytic answer for an infinite nonconvex family to the completely mobile variant in their Section 8(4). It uses the exchange mechanism from the [convex classification](README.md), but not the hypothesis that the clean edges lie on the full convex hull. Orders below 19 and the general arbitrary-point-set problem are not decided here.

## Upper bound

By Lemma 5.3 of the source, when $n\ge9$ every admissible set of at most four holes has exactly four holes and contains no segment joining opposite chains. Consequently any robot initially on an opposite-chain segment cannot leave: its old position would become such a hole. Since such segments exist, four holes cannot provide complete mobility. Neither can fewer holes.

## Clean-cycle transfer lemma

Call an edge clean when no spanned segment crosses its interior; in general position a distinct segment can meet it only at a common endpoint. The source's Lemma 5.5 gives a cycle of clean segments following $a_1,\ldots,a_p,b_q,\ldots,b_1,a_1$. This cycle is Hamiltonian on the point set, not a cycle in the disjointness graph. Five pairwise vertex-disjoint clean segments form an admissible hole set: a pair of occupied segments can meet at most four of them through its endpoints, and a hole missing both gives a shortest path of length two if the pair intersects.

Any matching of five cycle edges can be transferred to any other matching of five cycle edges by legal robot moves, without touching a specified set of at most two reserved cycle edges that are occupied at both ends of the transfer. Here a matching is a set of edges with disjoint endpoints in the point cycle. To see this, fix target edges one at a time. If a desired missing edge $f$ conflicts with an existing hole $e$, neither $e$ nor any other conflicting hole is a fixed target edge. The ten endpoints of the five current holes forbid at most fifteen cycle edges (each hole forbids itself and its two neighbors). Since $f$ shares an endpoint with a current hole, at most one additional edge is forbidden by the requirement to avoid the endpoints of $f$. The at most two reserved edges plus these forbidden edges exclude at most eighteen edges. At $n\ge19$ a spare occupied cycle edge $g$ exists, disjoint from every current hole and from $f$, and not reserved. Slide its robot into $e$, replacing hole $e$ by $g$. Repeat until $f$ conflicts with no current hole. Then slide the robot on $f$ into any hole not belonging to the target. Each move preserves a five-edge matching of clean holes and every fixed target hole. The new target edge is fixed. This terminates in finitely many moves; the entire transfer is reversible.

## Exchanging a robot off the cycle

Take any segment $x$ not in the clean cycle. In the cycle order delete the two endpoints of $x$ and split the remaining points into runs lying in the same open half-plane of its supporting line. Each sign has at most two runs:

* For a segment within the upper cup, the points of that cup outside the interval of its endpoints lie above its line, while the points strictly between them lie below. The entire lower cap lies below. Thus each strict side has at most two runs, including the cyclic junctions. Reflection handles the other chain.
* For a segment $a_i b_j$, orient its line from $a_i$ to $b_j$. The determinant is positive for each later $a_k$ and later $b_l$, and negative for each earlier point of either chain. Indeed the determinant for the later upper point is the negative of the orientation of $a_i,a_k,b_j$; for the later lower point it equals the orientation of $b_j,b_l,a_i$. The double-chain defining inequalities give both positive signs. Earlier points reverse the signs. The cycle follows the upper chain forward and the lower chain backward, so each strict side has at most two runs (in fact the nonempty runs of a common sign join at an extreme junction).

Exactly $n-2$ points lie off the line. A larger open side contains at least nine points in at most two path runs. Their total matching capacity, the sum of the floors of half their lengths, is at least four. Choose four disjoint cycle edges $f_1,\ldots,f_4$ there by pairing vertices from the beginning of each run, stopping after four pairs. Removing these eight vertices leaves the remaining vertices in at most four runs, because only prefixes have been removed. At least $n-10\ge9$ vertices remain, giving matching capacity at least $\lceil(9-4)/2\rceil=3$. Choose two more disjoint cycle edges $a,h$ among these. All six chosen edges are clean and pairwise disjoint, and their endpoints avoid those of $x$, so they also miss $x$.

Transfer the five holes to $a,f_1,\ldots,f_4$. The robot on $x$ was unmoved by this transfer. Perform the three slides
$
x\to a,\qquad h\to x,\qquad a\to h.
$
The middle resulting hole set $h,f_1,\ldots,f_4$ is a clean matching. The first resulting hole set $x,f_1,\ldots,f_4$ is admissible as well: any intersecting occupied pair meeting all four $f_i$ must use all four of its endpoints to meet them, because the $f_i$ are clean and disjoint. Those endpoints lie in the same open half-plane of the line of $x$, so both occupied segments miss $x$. Thus all three moves are legal. They restore the hole set and exchange the robots from $x$ and $h$. Reversing the preliminary transfer gives a return permutation transposing $x$'s initial robot with some initially occupied cycle position, with all other robots unchanged.

## Connecting the cycle robots

For any two initially occupied cycle edges $u,v$, deleting their endpoints from the cycle removes at most four vertices and leaves at most four paths, containing at least $n-4\ge15$ vertices. Their matching capacity is at least six. Choose six disjoint edges there, called $a,h,f_1,\ldots,f_4$. Transfer holes to $a,f_1,\ldots,f_4$, reserving $u,v$. With those holes fixed between swaps, the three slides $u\to a,h\to u,a\to h$ exchange $u,h$: every intermediate hole set consists of five pairwise disjoint clean edges. The same operation exchanges $v,h$. Repeat the $u,h$ exchange to obtain just the transposition $u,v$, even if $u,v$ share an endpoint. Reverse the transfer to restore the original holes.

Thus at the initial configuration the attainable return permutations are transitive on all occupied positions, using the off-cycle and cycle exchanges. Every original hole is reachable, too: some occupied cycle edge avoids the endpoints of all five initial holes, because at most fifteen cycle edges meet those endpoints. Its robot can slide to any of the holes and back, preserving admissibility. For each robot and each desired segment, first use return permutations to place the robot at the desired occupied position or a position that can visit the desired original hole. A finite concatenation covers every robot–segment pair. This proves complete mobility and hence the theorem.

## Checks and scope

The analytic proof above covers every order type of a double chain. The companion `check-double-chain-sign-runs.js` independently enumerates the abstract sign patterns of all noncycle segments for all splits up to order 24, checking that the required matchings exist. The integer-coordinate check `check-double-chain-five-hole-swaps.js` repeats the check geometrically. These sanity checks are not a replacement for the proof. The result is AI-assisted, not peer-reviewed or Lean-formalized.
