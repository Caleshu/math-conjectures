# No finite density obstruction through independence number nine

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let X be any finite set of vertices of B_211. Then

    α(X)≤9    implies    |X|≤212 α(X).

Thus a certificate of χ≥213 consisting solely of a finite X with
|X|>212 α(X) must use at least 2121 vertices. This strengthens
SmallAlpha.md by a different method. It does not give a size bound
for general uncolorable subgraphs. The only arithmetic coloring
used in the proof is the ordinary discrete logarithm modulo 211.

Suppose the assertion fails for a least k=α(X)≤9. By deletion take
|X|=212k+1, still with α(X)=k by minimality. Every closed neighborhood
in X has at least 213 points since its deletion leaves independence
number at most k−1. Also X is connected by minimality, so we work in
one copy of the prime exponent lattice.

Write vertices as (z,x) where z is the vector of the twenty prime
exponents above 105 through 211, and x comprises all other axes.
Let e_i be unit vectors on z. If two vertices are adjacent their
z-vectors agree, differ by ±e_i, or differ by e_i−e_j with i≠j.
In the last case their x-vectors are equal. Call these last edges
swaps of type {i,j}.

**For each of the 190 types there are at least 2k+1 swap edges.**
To see this, use the 210-color discrete logarithm on the labels
through 210 modulo 211. Keep its weights on x, and permute its 19
remaining weights among the twenty z axes, repeating one weight
on the specified pair. Now all labels through 211 have different
residues except that pair. Thus the only monochromatic edges are
swaps of this type. Deleting one vertex per such edge must leave
at most 210k vertices.

## Large and small blocks

For fixed z call the block of vertices of X there large if its size
exceeds k, and small otherwise. For b=0,1 group blocks by the parity
of the sum of z-coordinates. Write h_b for the number of large blocks
of parity b, W_b for the number of vertices of small blocks there.
Set h=h_0+h_1, W=W_0+W_1. We have

    h_b ≤ k,       W_b ≤ 20(k−h_b),       W ≤ 20(2k−h).       (1)

In fact within one parity and distinct blocks an edge requires equal
x. Choosing one point each in k+1 large blocks with different x would
be independent. Likewise any independent set on the small blocks of
one parity can be extended by a point of each large block of that
parity until size k+1, by avoiding the x values already chosen.
Therefore the independence number on those small blocks is at most
r_b=k−h_b.

Make the bipartite graph of those small blocks versus x-values,
with an edge for every vertex (z,x). A matching is independent in X,
so by König's theorem there is a vertex cover by a blocks and c
values of x with a+c equal to the maximum matching size, at most r_b.
A maximum matching must cover every member of this cover once,
with no matching edge between two cover members. Thus in the a
blocks one can select a vertices with distinct x outside the c
chosen values. All remaining blocks use only these c values.
Their vertices can be colored with 20 colors by giving the z
coordinates distinct weights modulo 20 and adding a distinct
offset for each of the c values of x. This separates all swaps
and all pairs within a block. Any one of these color classes can
be added to the a selected vertices without conflict. Thus the
remaining blocks have at most 20(r_b−a) vertices. The a small
blocks have at most ka vertices. This proves (1). In particular
h≥1 since |X|>40k.

## Projected positions of the small blocks

All occupied z positions are at integer l1 distance at most one
from one of the h large positions, with possibly one additional
center. If h≥8, no additional center is necessary.

Indeed a small vertex whose position is not so close to a large
one can have at most h large neighbors, all by swaps. Its closed
neighborhood has at least 213−h small vertices. Thus there is no
such vertex if W+h<213, which holds for h≥8 by (1).
For h≤7 take any two such exceptional vertices. Their closed
neighborhoods have at least

    2(213−h)−W ≥ 66+18h > 4k

small vertices in common. In z-space put Q={0,e_1,...,e_20}.
If the two positions do not differ by a member of Q−Q, the two
translates of Q−Q have at most four points in common. To see this
append a coordinate making the vector sum zero, so the nonzero
allowed differences are roots e_i−e_j on 21 symbols. A difference
reachable in two steps but not one has two positive and two negative
units, counted with multiplicity. Its first step has at most four
choices. At most k small vertices occur at any position, a
contradiction.

Thus the exceptional positions form a clique of the root graph.
After translating one to zero, distinct nonzero roots in that
clique share their positive index or their negative index. If
there are two or more, all must share the same chosen index.
Undoing the extra coordinate and translation, these positions lie
in a translate of Q or −Q. Its center suffices. A single exceptional
position causes no problem. This proves the claim.

## Count swaps on unused coordinates when h≤12

Let s be the number of centers above, h or h+1. Choose a set of
at most s−1 coordinate indices distinguishing the centers. Such
a set exists by successively refining the partition into equal
projections until it is discrete. Call these coordinates B, and
the other indices R, with r=|R|≥21−s.

Count swaps having both indices in R. Such a swap preserves the
B-coordinates and the total coordinate sum. At each fixed projection
to B there is at most one center with that projection. If present,
call it z0. Aside from z0, classify positions z0+e_i and z0−e_i
for i in R as the two stars. All other positions in this fiber
will be called outlying. In a fiber with no center all positions
are outlying. Each outlying position comes from a center with a
unit change on B, so each such center supplies at most one position
in the fiber. Every vertex except possibly those at z0 is small.

Within a star each vertex has at most r−1 swap neighbors there,
since a swap fixes x. The two stars and the center have different
total sums. At a fixed total an outlying vertex has at most two
swap neighbors in a star. For example to meet the positive star,
its difference from z0 has sum one and, since it is outside that
star, consists of two positive units and one negative unit. The
neighboring unit position must be one of the positive units.
The negative case follows by reflection. At the total of the
center itself the outlying vertex has at most one neighbor there.

For counting twice the number of swap edges, charge both units of
an edge from an outlying vertex to the stars or center to the
outlying end. Other edges charge one at each end. With a center in
the fiber, at most s−1 positions are outlying, so the outlying
charge per vertex is at most s−2+4=s+2. Without a center it is at
most s−1. For 9≤h≤12 improve the bound to k+2 as follows. There is
no additional center. At any total, all outlying positions come
from large positions of the opposite parity, at most k. At the
total of a star the center z0 itself has that opposite parity, so
at most k−1 of the large positions can supply outlying ones. Thus
the charge there is at most k−2+4; at the center's total it is at
most k−1+2, and at other totals at most k−1.

It follows by the lower bound on each type that

    (2k+1) r(r−1) ≤ W max(r−1,C),

where C=s+2 for h≤8 and C=k+2 for 9≤h≤12. For h≤8 we have s≤9,
r≥20−h and C≤r−1. But (2k+1)(20−h)>20(2k−h) by k≤9,
contradicting (1). For 9≤h≤12 use r≥21−h and C≤11. The expression
r(r−1)/max(r−1,11) increases with r, and (2k−h)/(2k+1) increases
with k. The strongest possible right side therefore still requires

    19(21−h)(20−h) ≤ 20(18−h)·11.

The pairs of sides for h=9,10,11,12 are respectively
(2508,1980), (2090,1760), (1710,1540), (1368,1320), impossible.

## Many large positions

Finally take h≥13. At most Σ_b binom(h_b,2) swap types can occur
between large positions. Each other type requires at least 2k+1
edges with a small endpoint. Here W≤100. The average degree in
the graph of swaps among small vertices is less than 43. To see
this, any two distinct nonadjacent vertices have at most four
common neighbors, by the same root calculation, now on 20 symbols
at fixed x and total. If adjacent they have at most 36 common
neighbors, by sharing the positive or negative index of that root.
Counting ordered two-step paths with distinct endpoints and using
convexity gives for average degree d when W>0

    d(d−1) ≤ 4(W−1)+32d,

which fails for d≥43. Each small vertex has at most h_b large
swap neighbors in its parity. Therefore

    (2k+1)(190−Σ_b binom(h_b,2))
        ≤ Σ_b W_b (43/2+h_b)
        ≤ 20(2k−h)(43/2+h/2).

The last step uses (1) and Σ h_b²≥h²/2. For k≤8 the left side
is at least 15(190−56)=2010 and the right side is at most
60(43/2+8)=1770. For k=9 and h=13, the left side is at least
19(190−36−6)=2812 and the right side is 2800. For h=14 these
bounds are 19(190−36−10)=2736 and 2280. For h≥15 the bounds are
19(190−72)=2242 and 1830. This last contradiction proves the theorem.
