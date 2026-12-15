# All finite subgraphs of independence number at most seven

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Every finite induced subgraph X of B_211 with α(X)≤7
has a proper coloring with at most 212 colors. Equivalently any
finite obstruction to a 212-coloring contains eight independent
vertices. This deals with the chromatic number directly, while the
larger bound in SmallAlpha9.md concerns only certificates of the
particular form |X|>212α(X). Neither theorem rules out an arbitrary
finite obstruction.

We use the notation of SmallAlpha9.md. Here is a proof including
the list-coloring step. Suppose there is a counterexample with the
fewest vertices. Write k=α(X)≤7. Then X is connected, every proper
induced subgraph is 212-colorable and every closed neighborhood
contains at least 213 vertices. In one component write a vertex as
(z,x) with z on the 20 prime coordinates above 105 through 211 and
x on the 27 remaining coordinates. Write e_i for unit z vectors.
Edges change z by 0, ±e_i or e_i−e_j. A change of the last type,
a swap, requires equal x.

Call positions z with more than k vertices large and the other
occupied positions small. Let h_b count large positions of parity
b of the coordinate sum and W_b count vertices of small positions
of that parity. Write h=h_0+h_1, W=W_0+W_1. We have

    h_b≤k,     W_b≤20(k−h_b),     W≤20(2k−h).

For completeness, distinct positions of one parity can interact
only at equal x. We could select one vertex each from any k+1
large positions of the same parity with all x distinct. Also any
independent set on the small positions of the parity can be
extended at the large ones, choosing x distinct from all earlier
ones until size k+1. Thus the independence number on the small
positions of parity b is at most k−h_b. In the bipartite incidence
graph of these positions against x, a matching gives an independent
set. By König's theorem take a cover by a positions and c values
of x, with a+c equal to the matching number. A maximum matching
uses all cover members once, so in the a positions we can select
a distinct x outside the c values. All remaining positions use
only the c values, hence can be colored in 20 colors by assigning
the 20 axes distinct weights modulo 20 and adding distinct offsets
for the c values. Each color class can be added to the a selected
vertices. Consequently W_b≤ka+20(k−h_b−a), as required.

## Centers of the blocks

We can cover the positions by integer balls of radius one in the
l1 metric with the following centers. The large positions are
centers. For h≤3 at most one additional center may be used.
For h≥4 the large positions form a connected graph when positions
at distance at most two are joined.

Indeed let a position be exceptional when farther than one from
every large position. A vertex there has at most h large neighbors,
all by swaps. For h≥4 we have W+h≤280−19h<213, so there are none.
Otherwise any two exceptional vertices have at least
2(213−h)−W≥146+18h small vertices in the intersection of their
closed neighborhoods. With Q={0,e_1,...,e_20}, translates of Q−Q
by two positions whose difference is outside Q−Q have at most
four common positions. This follows by appending a coordinate to
make the sum zero. Nonzero steps are then roots e_i−e_j on 21
symbols. A displacement needing two steps has two positive and two
negative units with multiplicity, giving at most four possible
first steps. Four small positions contain at most 4k vertices,
so exceptional positions are pairwise at differences in Q−Q.
After translating one to zero, nonzero roots must share their
positive or share their negative index, the same choice throughout.
Thus these positions lie in a translate of Q or −Q, covered by
one more center. The case h=0 is impossible since a single such
translate contains at most 21k<213 vertices.

For h≥4, if the stated graph of large positions were disconnected,
partition X into nonempty parts by assigning each vertex to a
center within distance one and then taking the components.
A cross edge has both ends small since center distances across
parts are at least three. Color each part by minimality. As
W≤200, the total number of colors seen on the small vertices of
the separate parts, counted with multiplicity across parts, is
at most 212. Permute the palettes independently so these sets of
colors are disjoint. This colors X, a contradiction.

## Coordinates constant at every center

Let R be the set of indices on which all the centers agree,
and r its size. For h≤3 the at most four centers can be taken
connected by steps of length at most four by connectedness of X.
In fact every center is needed to cover some vertex or can be
discarded, and along an edge of X the assigned centers differ by
at most four. A spanning tree then uses at most 12 coordinates,
so r≥8>k.

For h≥4, consider first the length-one edges on the h centers.
Their number of connected components t is at most k. Otherwise
choose one large position per component up to k+1 and select
distinct x there. These form an independent set since the positions
do not differ by a unit. Joining the t components by steps of
length two gives a spanning tree using at most h−t+2(t−1)
coordinates. Consequently

    r≥22−h−t≥22−h−k>2k−h,

where 3k≤21. In particular r≥1 in both cases.

Translate the common center coordinates in R to zero. The
projection of all positions onto R is contained in 0 and ±e_i
for i in R. Every vertex with nonzero projection has the form
(z_j+σe_i,x) for a unique center z_j, sign σ and i in R. Use
the following incidence graph separately for each sign. The left
side is R and the right side consists of the pairs (j,x). Put
an edge for each such vertex. A matching of size m here gives
an independent set, because different i force a swap for adjacency,
which would require the same j and x. Hence m≤k. When h≥4 we
have in fact m≤2k−h. At least h−m large positions are unused
as centers of matching edges. Among those take the larger parity
class and extend the independent set by selecting distinct x
outside the previously selected values, up to size k+1. No unit
step from a matching vertex can reach an unused center, since
it would have to undo the change on R. Other possible conflicts
are swaps, avoided by the distinct new values. Therefore
k≥m+(h−m)/2, as claimed.

In both cases the matching number is strictly below r. By König
take a cover with a left and c right vertices, a+c<r. This cover,
which can depend on the sign, is used in the coloring.

## Coloring the center layers and the two sets of satellites

Use the discrete logarithm modulo the prime 211, with values in
C210. The labels 1,...,210 have different values. Of these, 191
are supported on the 27 x coordinates and the remaining 19 are
individual large primes. Use the log weights on x and assign
distinct weights from these remaining 19 to the 20−r axes outside
R. Write g for this additive map on the x and outside coordinates.
It gives a proper coloring on the zero projection. The r−1 still
unused weights form a set M. Enlarge the common palette by two
new colors.

There are no edges between the positive and negative satellites,
as the difference on R alone would have two units of the same
sign. For each sign σ do the following separately.

* Assign a distinct weight in M to each of the a left cover
  vertices. Color the corresponding satellites by
  g(z_j,x)+σ times the assigned weight. This is proper together
  with the zero projection by the distinct-label property.
* On the r−a remaining indices, the incidence graph has at most
  c<r−a right vertices of positive degree. Thus its maximum degree
  is at most r−a. For each edge (i,(j,x)) use the list consisting
  of the two new colors and g(z_j,x)+σw for each unassigned
  w in M. Its size is r−a+1. None can conflict with any previously
  colored neighbor. For an old color this follows by extending
  the log assignment to that particular i using w, which gives
  distinct labels for every tested edge to earlier vertices in
  the same sign or the zero projection.
* Color these edges from their lists with incident edges receiving
  distinct colors. The lemma below permits this. Same-index
  conflicts are now excluded, and a conflict at two distinct
  indices would require a swap with both j and x equal, excluded
  at the other end of the incidence edges.

This is a 212-coloring, the desired contradiction.

## Bipartite list edge coloring

For clarity here is the standard argument of Galvin for the simple
bipartite graph used above. A finite bipartite graph of maximum
degree d admits a proper d-edge-coloring. One may enlarge to a
d-regular bipartite multigraph by adding dummy vertices to equalize
the sides and matching missing degrees. Then Hall's theorem gives
a perfect matching, and iterate. At each left vertex prefer larger
numbers in this edge-coloring and at each right vertex smaller
ones. Direct each adjacency of edges toward the preferred edge
at their common endpoint. The outdegree of an edge numbered b is
at most (d−b)+(b−1)=d−1. In every subgraph on a subset of edges
there is a matching such that every unchosen edge points to a
chosen one. Use the stable marriage algorithm with the induced
preferences, proposing in descending preference order on the left
and retaining the best proposal so far on the right. It terminates
since proposals are never repeated. An unchosen edge is worse
than the match of its left endpoint or was rejected in favor of
a better match on the right.

Now take any color appearing on an edge list and use this matching
on the edges listing it. Give the color to the matching, remove
the matched edges and delete the color from remaining lists.
Every edge losing a list entry loses at least one outgoing edge
of the directed adjacency graph. Thus list size remains strictly
larger than outdegree, and induction finishes the coloring.
