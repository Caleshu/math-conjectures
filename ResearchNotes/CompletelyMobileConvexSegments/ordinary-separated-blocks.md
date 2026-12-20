# Improved universal bounds for ordinary mobile mutual visibility

**Scope:** For every set (P) of (n) points in general position, putting $N=\binom{n}{2}$, we obtain
$$
\operatorname{Mob}_{\mu}(D(P))\ge
\begin{cases}
N-5,&n\ge965,\\
N-7,&124\le n<965,\\
N-9,&33\le n<124.
\end{cases}
$$
The first bound is sharp uniformly over point sets, by the convex examples in Theorem 1.2 of [Ndjatchi et al., arXiv:2612.29284v1](https://arxiv.org/html/2612.29284v1). Their universal nine-hole bound began at 412 and their five-hole bound at 80,940. Question 7.7 is thus reduced to orders 10 through 32 (orders 5–9 were already established). This is ordinary mobility, not complete mobility of each labeled robot.

## A separation lemma

Rotate the coordinates so all point x-coordinates are distinct. Suppose (k) disjoint blocks of points have disjoint, ordered x-intervals, and block (i) initially contains (1+(s_i-1)2^r) points, where $r=\binom{k-1}{2}$. We can retain (s_i) points in each block so that **no line meets the convex hulls of any three distinct retained blocks**.

Process each triple of blocks in increasing x-order, once. For the current left and right blocks, the medians of the values (y-tx) are continuous functions of (t). Their difference takes opposite signs for sufficiently negative and sufficiently positive (t), because the blocks are separated in x. Hence some line (y=tx+b) passes through their median points. At this stage the block sizes are odd: before the last thinning each has the form (1+(s_i-1)2^d) with $d\ge1$. The median line contains one point from each outer block and no other point, by general position. The middle block has a strict majority on one side of that line. Retain exactly ((m+1)/2) points from that side in the middle block of size (m), and the closed opposite half of each of the two outer blocks, including its median point. The new middle convex hull is strictly on one side of the line, both outer hulls on the other. A line meeting both outer hulls has its segment between those intersections lying in their closed half-plane; because the middle block's entire x-interval is between the other two, this line cannot meet the middle convex hull. Vertical lines cannot meet multiple block intervals. Thinning preserves all earlier separation properties. Each block participates in precisely (r) triples, yielding the sizes claimed.

## Holes and legal moves

Use (k=3,4,5) blocks. Designate (5-k) *heavy* blocks, at the extremes of the x-order (both extremes if two are needed; the left extreme if one is needed), and (2k-5) *light* blocks. The heavy blocks have final size seven, and the light blocks final size four. Thus the separation lemma requires
$$
\sum_i(1+(s_i-1)2^r) = k+15\cdot2^{\binom{k-1}{2}},
$$
giving 33, 124 and 965 respectively. Ignore any surplus points for choosing blocks; the conclusions below apply to **all** segments of (P).

In each heavy block choose a convex quadrilateral among the five points closest in x to the other blocks. Existence follows from the elementary five-point convex-quadrilateral lemma: if the five-point hull has fewer than four vertices, its hull is a triangle with two points inside, and two outer vertices on the same side of the line through the interior pair form a convex quadrilateral with that pair. Take the four sides of the chosen quadrilateral as holes, and the segment between the remaining two outermost points as a spare, disjoint from every side by x-separation. In a light block choose the segment between its first two points as a hole and between its last two as a spare.

Let (H) be the resulting set of (4(5-k)+(2k-5)=15-2k) holes. The same argument will apply to (H) and to the sets obtained by replacing any one hole by its block's spare.

For each such hole configuration, any segment intersects holes in at most two groups, by the separation lemma. Furthermore no segment meeting a hole of another block can meet all four holes in a heavy block. To see this initially, a line meeting all four sides of a convex quadrilateral must pass through two opposite vertices (a side line meets at most three sides). General position means the segment meeting all four is that diagonal, confined to the block. In the replacement configuration a segment meeting all four heavy holes must meet three sides of the quadrilateral and the spare. A line meeting three sides must pass through a quadrilateral vertex, including the possibility that the line is a side. By general position, the relevant segment has a quadrilateral vertex as an endpoint (for a side line both endpoints are vertices). All points of the spare lie strictly farther outward in x than every quadrilateral vertex, while all other blocks lie strictly inward. Such a segment cannot meet both the spare and another block: starting at its vertex endpoint its x-coordinate is monotone, and the spare and other blocks lie on opposite sides. This establishes the assertion also after replacement.

To cover all holes with two segments would require at least five units as follows. Assign each segment at most two units, one to each block it meets if it meets two, or two to its only block if it meets one. A light block needs at least one unit. A heavy block needs at least two, since a segment allocated only one unit cannot meet every hole in it; two such segments need one each. The total needed is (2(5-k)+(2k-5)=5), whereas two segments have at most four units. Consequently **every pair of segments has a hole disjoint from both**. In particular any two occupied vertices representing disjoint segments are adjacent, and any occupied pair that intersects has a length-two path through an unoccupied vertex representing their common disjoint hole. This proves mutual visibility directly.

Place robots on all vertices other than (H). For every initial hole, slide the robot on its block's spare into that hole; the spare is disjoint and initially occupied. The new state is one of the replacement configurations just proved mutually visible. Reverse the slide to restore the initial configuration. Doing this once for each hole visits every originally vacant vertex, while every other vertex was occupied at time zero. This proves ordinary mobility with (N-15+2k) robots and gives the three asserted universal bounds.

## Status

Written AI-assisted construction from the Research Lab, independently checked by Dot against the primary paper on December 20, 2026. No exhaustive search or paid API run was needed for this argument. The new bounds are scoped improvements; neither the remaining orders of Question 7.7 nor complete mobility for arbitrary sets are claimed resolved. No peer review or Lean formalization.
