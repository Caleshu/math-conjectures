# Nine convex points suffice for the ordinary mobile bound

**Result (December 20, 2026).** Let $P$ be a finite planar point set in general position, containing a nine-point subset in convex position. Write $N=\binom{|P|}{2}$, and let $D(P)$ be its closed-segment disjointness graph. Then

$$\operatorname{Mob}_{\mu}(D(P))\ge N-9.$$

This strengthens the ten-convex-point sufficient condition in Theorem 7.5(a) of [Ndjatchi et al., arXiv:2612.29284v1](https://arxiv.org/html/2612.29284v1#S7.SS3). The nine points need not lie on the full convex hull of $P$. This is a scoped answer to their Question 7.7, not a resolution for point sets without a convex nonagon. It concerns ordinary mobile mutual visibility, not complete mobility.

## Proof

Label the nine points $v_0,\ldots,v_8$ in cyclic order and write $ij$ for the closed segment $v_iv_j$. Let $H$ be the nine sides of the convex nonagon. Initially place a robot on every segment outside $H$.

A set of holes is admissible if its complement is a mutual-visibility set. For admissibility it suffices that each intersecting pair of occupied segments have a hole disjoint from both. This follows from [Lemma 2.2(a) of the source](https://arxiv.org/html/2612.29284v1#S2.SS2): disjoint segments are adjacent, and an intersecting pair has a length-two path through that hole.

Every segment not itself a side meets at most four sides of the nonagon, with equality only if both endpoints are its vertices and the segment is a diagonal. Indeed, by general position its supporting line cannot contain a side. It meets the convex boundary in at most two points, each contributing one incident side unless it is a vertex, when it contributes two; a boundary vertex on the segment must be one of its endpoints. A side meets only its two adjacent sides besides itself. This is also the source's Lemma 7.2. Therefore $H$ is admissible: no pair of occupied segments can meet all nine sides.

It remains to visit the nine holes. By cyclic relabeling it suffices to visit $80$ and restore the initial arrangement. Slide the robot on $15$ to $80$. These two segments are disjoint since a diagonal with neither endpoint on a given side lies strictly on the interior side of its supporting line. The new set of holes is

$$H'=(H\setminus\{80\})\cup\{15\}.$$

Suppose two distinct occupied segments intersect and meet every hole in $H'$. They must jointly meet all eight retained sides $01,12,\ldots,78$. Each can meet at most four, since any side other than $80$ is a hole, and the newly occupied side $80$ meets only two retained sides. Thus both segments must be diagonals of the nonagon with four distinct endpoints; each must meet four distinct retained sides and the sets of sides hit must be disjoint. Each endpoint must be an internal vertex of the path $v_0v_1\cdots v_8$, because both sides incident with it must be retained. Covering the eight edges with four such vertices, without overlap, forces the vertex set $\{v_1,v_3,v_5,v_7\}$: the first edge forces $v_1$, the third forces $v_3$, and then the fifth and seventh force $v_5,v_7$. There are only three pairings of these four vertices. Since the vertices appear in convex cyclic order, the unique intersecting pairing is $15,37$. But $15$ is now a hole, a contradiction.

Hence $H'$ is admissible. Reverse the slide to restore $H$, and perform the same two moves for each of the other eight sides after cyclic relabeling. Every segment outside $H$ was occupied at the beginning; every side in $H$ is occupied at some moment. The number of robots is $N-9$ throughout. This proves the claim. ∎

No computation or assumption about the positions of points outside the chosen nonagon is needed. The result is AI-assisted and has not undergone external peer review. The general Question 7.7 remains unresolved; the completely mobile classification in the accompanying manuscript is a separate result.


## Sharp six-hole bound from eleven convex points

**Theorem.** If \(P\) contains an eleven-point subset in convex position, then
\[
\operatorname{Mob}_{\mu}(D(P))\geq N-6.
\]
This is sharp as a uniform bound over such point sets: [Table 1 of Ndjatchi et al.](https://arxiv.org/html/2612.29284v1#S6) gives 49 robots out of 55 for the pure convex eleven-gon. The new assertion allows arbitrary additional points, including outside the chosen polygon. The source's Theorem 1.1(b) gives \(N-5\) for twelve convex points.

**Side-run lemma.** Choose a proper subset of the sides of a convex polygon with vertices in \(P\) as holes. Split the chosen sides into maximal cyclic runs of consecutive sides, with lengths \(k_1,\dots,k_r\). If
\[
\sum_{j=1}^{r}\lceil k_j/2\rceil\geq 5,
\]
the holes are admissible.

Indeed, a segment not lying along a polygon side meets its boundary in at most two points. General position excludes a segment overlapping a polygon side unless it is that side itself; in that case, if the side is occupied, only its two endpoints can meet selected sides. Any such contact point can meet at most two selected sides, and when it meets two, they belong to the same run. Meeting every selected side in run \(j\) therefore takes at least \(\lceil k_j/2\rceil\) contact points belonging to that run. An occupied pair supplies at most four contact points in total and hence cannot meet every hole. Lemma 2.2(a) of the source now gives admissibility.

**Proof of the theorem.** Number the eleven sides \(0,\dots,10\) cyclically. Initially leave the six sides \(0,1,2,4,6,8\) empty, and occupy every other segment. In each row slide the robot on the first side to the second; sides are disjoint exactly when they are neither equal nor consecutive cyclically.

| Slide | Holes after slide | Run lengths |
|---|---|---|
| initial | 0,1,2,4,6,8 | 3,1,1,1 |
| 7 to 1 | 0,2,4,6,7,8 | 3,1,1,1 |
| 9 to 6 | 0,2,4,7,8,9 | 3,1,1,1 |
| 3 to 8 | 0,2,3,4,7,9 | 3,1,1,1 |
| 5 to 2 | 0,3,4,5,7,9 | 3,1,1,1 |
| 1 to 4 | 0,1,3,5,7,9 | 2,1,1,1,1 |
| 2 to 0 | 1,2,3,5,7,9 | 3,1,1,1 |

Each origin is occupied and each destination empty immediately before its slide; each pair of sides is nonconsecutive. The sum in the side-run lemma equals five at every step, so every placement is admissible. The destinations are exactly the six initial holes. All other segments were visited initially. Thus \(N-6\) robots achieve ordinary mobile mutual visibility. ∎

The entire certificate is explicit, with no search needed. This stronger bound does not assert complete mobility or settle Question 7.7 for every point set.
