# Two prescribed edges and the gcd of cycle-length differences

Private mathematical draft for Erdős #64, 13 December 2026. The result concerns fixed residues. It does not by itself force a power of two.

**Theorem.** In a finite simple 3-edge-connected cubic graph with no cycle of length four or eight, choose any two distinct edges. The differences between lengths of all simple cycles containing both edges have greatest common divisor one or two. In particular those cycle lengths cannot all agree modulo an integer \(q\ge3\).

We prove the more general following assertion about one tile.

**Linkage lemma.** A finite connected simple graph carries two left and two right external half-edges, with degree three at every vertex when counting the half-edges. Each nonempty set of vertices has at least three incidences to the outside, counting half-edges. There are two vertex-disjoint paths joining the left ends to the right ends in some permutation. A path of length zero is permitted at a vertex carrying a left and a right end. Suppose there is no 4- or 8-cycle. If the tile has more than two vertices, then the differences between the total lengths of all such pairs of paths have gcd one or two. Both pairings are allowed.

To deduce the theorem for disjoint prescribed edges \(e,f\), delete the two edges, retaining their ends as the two left and two right half-edges. The tile is connected by 3-edge-connectivity and meets the incidence condition, including for the whole vertex set. There is a cycle using \(e,f\) by 2-connectivity, so there is a linkage. Cubicity and bridgelessness imply 2-connectivity. Adding back \(e,f\) to any linkage gives just one simple cycle, changing the total length by two. For two adjacent prescribed edges, delete their common vertex. The graph left over is 2-connected since a 3-edge-connected cubic simple graph is 3-vertex-connected, as recalled in [Section 2 of the modular note](modular-obstruction.md). It has three degree-two vertices. The fixed-residue bound in that note applied to the appropriate two of them proves the assertion in this case as well.

## 1. Choosing the two paths

Suppose for contradiction that all linkage lengths agree modulo an integer \(q\ge3\). This includes the possibility of a single length. Take a linkage of minimum total length and call its paths rails \(A,B\), ordered from left to right with integer coordinates increasing by one per edge. A path with ends on the same rail and interior off both rails may replace the intervening segment while keeping the other rail fixed. It therefore has length at least the coordinate distance, and congruent to that distance modulo \(q\).

There is no chord on either rail by minimality. Each rail vertex has exactly one remaining edge after the rail edges and the external half-edges have been used. Each component \(Z\) off the rails has attachments at distinct rail vertices, colored according to the rail. No vertex of \(Z\) can be adjacent to two vertices on one rail. Their rail distance would be at most two. Distance one disagrees with the congruence, and distance two gives a 4-cycle.

## 2. Excluding cyclic components off the rails

Suppose \(Z\) contains a cycle. Take a 2-connected block \(D\) containing a cycle such that at most one branch off it contains another cycle. Such a block exists by taking an end among the cyclic blocks. In a subcubic graph two distinct cyclic blocks cannot share a vertex, and contracting them leaves a tree. Work within \(Z\) with all its rail attachments added as separate leaves.

The degree-two vertices of \(D\) are its marks. Each has one edge outward, leading to one or more attachment leaves. Indeed a branch with none would violate the tile cut assumption. The number \(t\) of marks is at least three, by that assumption applied to \(V(D)\). All other vertices have degree three in \(D\).

No mark can lead to leaves of both colors. Otherwise use this mark as start in the [marked path lemma](marked-paths.md) on \(D\). For each comparison, extend the two paths at both ends by fixed routes to leaves of the same color, using the freedom of color at the starting mark. The routes at distinct marks are disjoint. Thus both differences \(d,d+2\) would be divisible by \(q\), contrary to \(q\ge3\). Each mark consequently has a well-defined color. Between two marks of one color all path lengths in \(D\) are constant modulo \(q\), by the same extension argument.

All but at most one mark are directly adjacent to a rail vertex. Indeed every branch without a cycle is a tree with a single color of attachments, and if it contained any intermediate vertex, a farthest such vertex would have two neighbors on that rail. At most two direct marks of each color can occur. If three such marks \(p,u,v\) occur in this order of their rail coordinates \(x_p<x_u<x_v\), take a simple \(p,v\)-path in \(D\) through \(u\), using two disjoint paths from \(u\) to \(\{p,v\}\) by 2-connectivity. Its length must be congruent to \(x_v-x_p-2\), but the two parts have sum congruent to
\[
 (x_u-x_p-2)+(x_v-x_u-2)=x_v-x_p-4,
\]
a contradiction.

Thus \(3\le t\le5\). Two marks have the same color. For \(t\le4\) the [modular obstruction](modular-obstruction.md) applied in \(D\) to those two marks excludes constant path length modulo \(q\). For \(t=5\) its bound
\[
 3\ge(b+2)/4+2
\]
leaves at most two degree-three vertices \(b\) in \(D\), with \(b\) even.

If \(b=0\), \(D\) is a pentagon. Three marks have one color, and some two of them are nonadjacent, giving lengths two and three. If \(b=2\), the block is a theta graph with three internally disjoint paths joining the degree-three vertices, by 2-connectivity. Their lengths sum to eight. Simplicity and exclusion of a 4-cycle leave only \((1,2,5)\) and \((2,3,3)\). No pair of degree-two vertices has constant path length modulo \(q\ge3\). For marks on the same arm, the two other arms have lengths differing by one. For marks on distinct arms of lengths \(a,b'\), at distances \(x,y\) from a common end, and third arm of length \(c\), the four possible paths give the necessary congruences
\[
 2c\equiv0,\qquad a-2x\equiv b'-2y\equiv c\pmod q.
\]
For the first theta \(c=1\) is impossible. For the second, \(c=3\) would require \(q\mid3\) by the mark on the length-two arm and then \(\pm1\equiv0\pmod q\) by the other mark. With \(c=2\), \(q\mid4\) and \(\pm1\equiv2\pmod q\) are impossible together. This excludes the last cyclic case.

## 3. Trees off the rails

Any such component \(Z\) is now a tree with at least two vertices. An isolated vertex off the rails would have two neighbors of the same color. Each leaf of \(Z\) has one neighbor on each rail.

Set \(r=q/\gcd(q,2)\). For any three attachments on the same rail, join them by their tripod through the tree. Order the attachments by their rail coordinates. The arm from the junction of the tripod to the middle attachment has length divisible by \(r\). Indeed, adding the first-to-middle and middle-to-last distances and subtracting the first-to-last distance gives twice this middle arm length. By the rail congruences the result is zero modulo \(q\).

We prove that \(Z\) has exactly two vertices. Suppose it is larger.

### The case \(r\ge3\)

Suppose a leaf \(m\) has a neighbor \(n\) of degree two in \(Z\). Say \(n\) also meets rail \(A\). The \(A\)-attachments of \(m,n\) are at distance three along \(A\) by minimality and the congruence, since the tree route has length three. Any further \(A\)-attachment must be in the remaining branch at \(n\). In the tripod with junction \(n\), the first two attachments have arm lengths two and one. Thus the additional attachment is the middle one in rail order. Its arm length is divisible by \(r\), so its rail distance to the attachment of \(m\) is two modulo \(r\), and hence exactly two. There is room for only one further \(A\)-attachment, and another leaf supplies it. Thus \(Z\) has exactly two leaves, hence is a path.

If \(n\) were the only internal vertex of this path, the middle arm just found would have length two, a contradiction. Otherwise the neighbor of the opposite leaf must attach to \(B\) since all three \(A\)-attachments have been accounted for. Applying the same argument there, the \(B\)-attachments of the two leaves are also at distance two. The two length-two cross paths through the leaves together with these two rail segments form an 8-cycle.

We are left with the possibility that every leaf has a degree-three neighbor in \(Z\). Some degree-three vertex \(n\) is adjacent to at least two leaves, since a finite tree of maximum degree three has two more leaves than degree-three vertices. Take two of these leaves. On either rail their attachments have distance at most four and congruent to four modulo \(q\). Any further attachment of that color must lie between them by the tripod rule, since their own arms from \(n\) have length two. There is a further attachment of each color from a leaf in the third branch, so the two rail distances are at least two and therefore exactly four. The middle attachment must be two modulo \(r\) units from the first and hence at their midpoint. Thus there is at most one further attachment per rail. The third branch at \(n\) has a leaf giving both, so it is just that leaf. Its arms from \(n\) have length two, again a contradiction.

### The case \(r=2\), so \(q=4\)

Two vertices of \(Z\) at tree distance two cannot both be attached to the same rail. The tree route between the attachments would have length four, forcing rail distance four and an 8-cycle.

Take a longest path \(u_0,u_1,\ldots,u_l\) of \(Z\), with \(l\ge2\). The vertex \(u_1\) must have degree two in \(Z\). A third branch would end at a leaf adjacent to \(u_1\) by maximality, contradicting the preceding observation with \(u_0\). Say \(u_1\) attaches to \(A\). The vertex \(u_2\) is at distance two from the leaf \(u_0\), so cannot attach to either rail and has degree three in \(Z\). A leaf in its branch off the chosen path has distance at most two from \(u_2\) by maximality. It cannot be adjacent to \(u_2\), since then it is at tree distance two from \(u_1\). Thus there is a leaf \(m\) in this branch at distance four from \(u_0\).

The \(A\)-attachments of \(u_0,m\) have rail distance two or six by the six-edge tree route. Distance two gives an 8-cycle. At distance six, the attachment of \(u_1\), which is at rail distance three from that of \(u_0\), would have to be at distance three or nine from that of \(m\). Neither can be at most five and congruent to five modulo four, as the five-edge route through \(Z\) requires. This proves the assertion about the trees.

Each two-vertex tree gives two length-two caps, one through each leaf. Their positions on each rail are at distance three by the three-edge route, minimality and congruence.

## 4. The last local configurations

Call a direct edge between the rails a rung of length one, and each cap through one leaf of a two-vertex tree a rung of length two. Every rail position now belongs to exactly one rung. Different rungs have disjoint vertices. The length-two rungs are paired by the extra edges between their two intermediate vertices. Call a paired rung the mate.

Write each rung as \((x,y,a)\), with coordinates on \(A,B\) and length \(a=1,2\). Two rungs \((x,y,a),(u,v,b)\) give a cycle of length
\[
 |x-u|+|y-v|+a+b. \tag{2}
\]
If they are in opposite orders on the rails, exchanging the two rail segments between them for the two rungs gives two disjoint through paths with their pairing swapped. The increase is
\[
 a+b-|x-u|-|y-v|.
\]
It lies between zero and two by minimality and distinct positions, and is divisible by \(q\), so it vanishes. Consequently an inversion requires the two coordinate distances to sum to \(a+b\). Rungs of the same length cannot invert, since then (2) would be four or eight. If all rungs have length one, their order-preserving bijection between the two rails gives consecutive rungs bounding a 4-cycle, unless there is just one rung and the entire tile has only two vertices. There must be a pair of mates.

Translate the coordinates to make that pair \((0,0,2),(3,3,2)\), using preservation of order and the distances proved in Section 3. Consider the two interior positions \(1,2\) on each rail. The list below gives every possible rung incident with at least one of those positions.
\[
\begin{array}{c|l}
 \text{length}&(x,y)\\ \hline
 1& (1,1),(2,2),(1,-2),(-2,1),(2,5),(5,2)\\
 2& (1,2),(2,1)
\end{array}
\]
Indeed a rung with one end outside the two interior positions inverts one of the mates. It must have length one and the inversion distances must sum to three. Test (2) also against the other mate. For example \(x=1,y>3\) would give \(y=4\) and an 8-cycle with \((0,0,2)\). For an interior-to-interior rung, the mate edge between intermediate vertices provides two more cycles of lengths \(6+a+x-y\) and \(6+a+y-x\). A direct rung must therefore be aligned, and a length-two rung must be misaligned.

Two interior length-two rungs would invert, and zero would require both aligned direct rungs. To see the latter, any direct \((1,-2)\) forces either \((-2,1)\), an inversion with it, or a length-two rung at \(y=1\). The other three outside possibilities are symmetric. The two aligned direct rungs give a 4-cycle.

Thus there is exactly one interior length-two rung. By symmetry take it to be \((1,2,2)\). The list forces direct rungs \((-2,1,1),(2,5,1)\). But the mate of \((1,2,2)\) must have position \((-2,-1)\) or \((4,5)\). The former repeats an occupied \(A\)-position and the latter an occupied \(B\)-position. This contradiction proves the linkage lemma, and hence the theorem.

The short checks for the theta graphs and the last rung list can also be run independently with [two_lanes_checks.py](two_lanes_checks.py).
