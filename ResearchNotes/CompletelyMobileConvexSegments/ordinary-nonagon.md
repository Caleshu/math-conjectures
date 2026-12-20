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
