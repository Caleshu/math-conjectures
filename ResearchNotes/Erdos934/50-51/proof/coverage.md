# How to reproduce the finite search

**Result.** The main and supplementary searches yield 122 classes
at 50 and none at 51. The 122 positive certificates are independently
checkable in the included standalone Python script. Exclusion of further
classes depends on the following reductions and on the code. This work is AI-assisted and has no claim of formal
verification, external review or priority.

Start with the proposition in reduction.md. All cases except the quartic
case apply at both counts. Every original graph is considered up to deleting
isolated vertices, permutations of vertices and a choice of a root or core.

## 1. The sum-six edge

In low.cpp label the four triples of B as branches and put the first one or
two branches on the first side of the edge. Write R = e(B) and D = 53 − m − R.
Choose R of the 66 possible pairs and D deficit marks with repetition among
the twelve vertices. Factor by permutations inside each branch, permutations
of branches on each side, and side exchange when both sides have two branches.
The generator closes each orbit under adjacent swaps and the side exchange.
There are 160,054 labeled placements in total, and 708 orbits. For each parent
subtract its deficit and existing degree from four to obtain its capacity for
contacts with the last layer T. Negative capacity or degree below two fails.

Every vertex of T is specified by a row of two to four distinct parents.
Rows may repeat. For each parent z in the row and every opposite branch i,
either the row meets i or a link from z enters i. Compare the contact at z
with the central spoke to branch i. Neither end of the contact reaches the
opposite root within two, and the neighbor of that root can be reached only
through its triple. For parents z,w in opposite branches, compare their edges
to their respective branch vertices. Unless z has a link into w's branch, w
has a link into z's, or they have a common link neighbor, z,w must occur
together in a row. These required pairs are stored in both directions.

At each stage pick a parent with positive remaining capacity and try every
nondecreasing multiset of rows through it filling that capacity. Every
further row must use only active parents. A parent with c places left can
meet at most 3c further required partners. Each required partner must be
available in an eligible row. A new row can shorten the distance between
two old vertices to at most two only for two active parents. Temporarily
allow every such pair, then discard any pair of old edges still failing.
When capacities vanish this is the exact endpoint check. There are 108
successes, all at 50 edges with a 1+3 split, R=1 and D=2, giving two classes.

## 2. The independent cubics

Use the notation of reduction.md. Choose a cubic maximizing (K,D,R)
lexicographically. If K=0 the Cauchy bound strengthens to 9F ≤ (3+D)(n−F).
If K=2 a single parent is shared by branches 1 and 2. All other parents
are private. The number of outer vertices, contacts and outer edges are

    h = n − 13 + K/2,    C = 27 − 2K − D − 2R,    t = m − 39 + 2K + D + R.

Choose the cubic marks and R internal links on B, where D ≤ 5, R ≤ 3 and
7(K+D)+10R ≤ 237−4m. Take orbit representatives as before, allowing
permutations of equal-size branches and fixing the shared parent. In
irregular.cpp the type of a vertex in H specifies internal degree f,
cubic mark c and shared contact s. Then b=4−c−f, p=b+s. Try sorted type
multisets with sums 2t, F−1−D and the residual shared capacity for f,c,s,
respectively. Include the vertex charges in the budget. On H edges require
p+p' ≥ 3 and forbid adjacent cubic marks. Vertices with p≤1 are independent.
Vertices with p=0 need neighbors with p≥3. Test these degree supplies and
the number of available neighbors of each vertex.

Generate outer graphs as below. For each vertex distribute b−s ordinary
contacts across the three branches, requiring the branch capacities and
the union of supports on every H edge to cover all branches. Order columns
only for branch swaps preserving the entire base. Within a column try each
parent's child set at the prescribed size, forcing vertices needing all
remaining parents. Order sets only for interchangeable parents.

Every partially fixed graph must satisfy independence, the prohibition on
triangles through cubics and the bounds on (K,D,R) at all known cubics.
A two-step path from a cubic to another vertex cannot acquire a shortcut
edge since that would create a triangle through the cubic. Thus repeated
paths, cubic marks and edges inside its known second layer persist. For
distance tests allow every not-yet-assigned branch contact with the chosen
support. If two fixed edges fail in this overgraph the completion is
impossible. The last test is exact. All twelve cases give zero hits.

## 3. Outer graph generation and the quartic bound

In irregular.cpp with type classes and regular.hpp with degree classes,
take the lexicographically greatest upper adjacency triangle obtainable by
permuting inside classes. After each row split each remaining cell into
neighbors first and nonneighbors last. A row of a maximum uses an initial
segment of each current cell, since swapping a missed earlier entry with
a used later one would improve the row and preserve the preceding rows.
The program tries all such segment sizes subject to degree and adjacency
conditions. Any greater prefix certified using only fully known rows as
the new leading vertices is a valid reason to stop that branch. The cells
give a permutation extending that prefix. Twins can be exchanged in the
comparison. This covers at least one labeling of every possible graph.

At a quartic root the same charge proof as in reduction.md uses
w(0),w(1),w(2),w(≥3) = 0,0,1,2, vertex charge 3p−2b−f w(p), and edge
charge w(p)+w(p')−2. The endpoints must cover four branches. With q=12−2a
and zero degree deficits, cancellation gives

    20a + 3(K+J) + 4R + L = 40.

All charges are nonnegative by substitution. Thus every vertex is on at
most two triangles. The following cases cover all quartic graphs.

**Two triangles through a vertex.** Here K=J=R=L=0. There are eight private
parents, 12 outer vertices and 24 contacts. Only b=0,2 have zero vertex
charge. A zero would need neighbors with b≥4, so all have two contacts.
Every H edge has complementary two-branch supports. Each branch therefore
has six contacts by counting along the edges of this 2-regular graph.
It has two parents, so the two links among the root neighbors form a
matching. Try all three matchings of the four rows in cross.cpp mode 2.

**An ordinary triangle.** If triangles are vertex-disjoint, take one as
core S. It has six different private parents (two per vertex), and the
remaining H has 16 vertices. With r links among parents there are 18−2r
contacts. Write N_j for the number of outer vertices with j contacts.
The endpoints of each H edge must reach a vertex cover of S using contacts.
No zero can use a neighbor having fewer than two contacts. Hence
4N_0 ≤ 2N_2+N_3 and 8r+2N_2+7N_3+12N_4 ≤ 8. Using the two totals and
requiring four distinct eligible neighbors of every zero gives exactly

    r=0    (0,14,2,0,0), (0,15,0,1,0), (2,10,4,0,0)
    r=1    (0,16,0,0,0).

Use cross.cpp mode 0 with the exact row search described below.

**Triangle-free with four common neighbors.** At one of the two vertices,
K=12 and there can be no other repetition in B. Eight parents are private,
the twin has no contact, and h=11. If R=1 then L=0 and b=2 throughout,
impossible on 11 vertices because complementary supports alternate on
every cycle. At R=0 no b=0 vertex can have a neighbor with four contacts
and positive internal degree. With 24 contacts, vertex charges 1,0,1,4
for b=1,2,3,4 and budget four, the rows (N_1,N_2,N_3,N_4) are
(0,10,0,1), (0,9,2,0) and (1,7,3,0). In cross.cpp mode 2 each of the
four rows must meet each outer edge.

**Triangle-free with maximum common-neighbor count three.** No vertex
shares three neighbors with two different vertices. Otherwise K=12 at
that vertex, the two triple parents have no link by the J bound, and R=0
since their children incur positive charge. Each triple parent has one
child. They must be distinct and have no other contacts. A single shared
contact costs one, a shared and private pair costs four and two shared
contacts cost ten. No vertex with zero contacts can find a neighbor
with p≥4. The other ten outer vertices have 18 private contacts. The
remaining charge of two forces two singles and eight doubles. A single
requires three different neighbors with p≥3, but there are just two.

Take a core K(2,3) on the pair and the three common neighbors. The two
high vertices have one private parent each. The three low vertices have
two positions each. A parent meeting all three positions from different
groups violates the preceding observation at a high vertex. Two repeated
pairs give either four common neighbors or two triple overlaps through
a low vertex. Thus there are w=0 or 1 shared parents. Now h=12+w,
C=24−4w−2r, t=12+4w+r. Every H edge reaches either both high vertices
or all three low ones. At most nine edges reach both high vertices
and at most 6w use a shared parent. Consequently

    3t−9−6w ≤ Σ j(4−j)N_j ≤ 2h+C,    5r ≤ 21−8w.

No zero can meet a single. In shared.cpp choose the high child sets,
then three unordered pairs of low parents, or the shared parent and
its companions with one ordinary pair. Try all exact contact sums.
When w=0 a two-contact edge reaches both high vertices and a
three-contact edge cannot reach just one. When w=1 a two-contact
edge cannot reach just one. If it reaches neither or a three-contact
edge reaches only one, it must use the shared parent.

**Triangle-free with maximum common-neighbor count two.** A square
has eight private parents. Then h=13,C=24−2r,t=14+r. Each H edge must
reach a vertex cover of the square. This gives the same zero condition
and 2t ≤ Σ j(4−j)N_j = 2h+C−2N_0−2N_3−6N_4. Hence
2r+N_0+N_3+3N_4 ≤ 11. Adjacent singles belong to opposite rows. A
two-step walk of singles returns to the same row. In cycles.cpp join
two adjacent row pairs with complementary contact counts, testing both
relative orientations up to reflection. Each adjacent pair must meet
every H edge. Three-bit digits store sums ≤4 with no subtraction
until the digitwise comparison. The same check in shared.cpp uses
four-bit digits with a guard bit.

**Girth at least five.** A root has four private triples, h=8 and
36−2r contacts, hence t=r−2. No vertex can touch a branch twice.
Adjacent supports cover the four branches so internal degrees on an
edge sum to at most four. The components are isolated vertices, paths,
three-leaf stars and even cycles of length at least six. Thus 2≤r≤10.
In long.cpp choose a root maximizing its number r of pentagons. Generate
the outer graphs and all supports, factoring by components, path reversal
and branch permutations. The internal links between any two triples
form a matching by girth. A branch with u outer contacts needs 9−u link
ends. These and each H edge with both ends using the branch give distinct
pentagons at its branch vertex. Their total cannot exceed r. Try links
by branch pairs with new parent labels assigned in order of first use.
Split support sets into three child sets with the required residual sizes.
Reject edges closing a triangle or square. Allow all other individually
possible contacts for the partial distance test. Independently paths.cpp
tries all supported components as multisets, with no maximum condition,
and partitions the positions of links into blocks at each branch.
Both searches give zero hits.

## 4. Exact row tests

For a core, group its parents by incident core vertex. Each H edge needs
its contacts to reach a vertex cover of the core, by comparison with
each core edge. For a parent p with child set A_p in H let D_p be the
H edges meeting A_p and R_p the H edges within one step of A_p. Let
F_u be the H edges within two steps in H of u. An edge from a core
vertex i to p sees all of H precisely if the union of R_p with D_q
for all parents q meeting i or linked to p covers every H edge.
For a contact pu, replace the parents meeting i by those meeting u,
and add F_u. This lists every possible route of at most two steps from
the endpoints. If u is a single, its only parent is already accounted
for. A parent q linked to p has at most two children, so each remaining
link of p can add at most six H edges. This justifies the capacity
filters on these tests.

The exact-cover search cross.cpp tries each possible child set, combines
two such sets as an unordered row, and consumes the remaining contact
multiplicities by rows. The next row contains the least vertex with an
unfilled contact. Sort rows by first child and then by their two sets.
Empty rows come last. The last row is determined up to the choice of
two child sets with the prescribed union and intersection. Two parents
in one row cannot be linked since this makes a forbidden triangle, so
their combined deficit is at most r. A triangle core with r=1 has all
outer vertices single, so linked parents there cannot share a child
either. For squares all three cyclic orders are tried. Any two rows
missing the same H edge must be opposite. For a triple core try the
two high parents first. For every case fill all remaining link slots
by choosing the remaining neighbors of one unsaturated parent in
increasing order. Finally test all degrees and every edge pair.
In cross.cpp this uses two rounds of propagating incident-edge bits.

## 5. Verification and current scope

The file order for the primary prefix of all.maps is low.txt, cross0.txt, cross2.txt,
cycles.txt, shared.txt. The 15,849 successful labelings have the following
numbers of distinct images respectively, with disjoint sets of classes.

    108 → 2      9 → 7      634 → 13      1,950 → 69      13,148 → 31

The zero files for independent cubics and high girth are separate. For
each positive record classes.cpp checks every edge pair using intersection
of endpoint neighborhood unions, then finds an actual permutation into
the catalogue. It searches among all representatives with the same
sorted diagonal closed-walk counts through length ten. Two pairs have
coincident diagonal data. The standalone checker uses a different,
stronger invariant. For each starting vertex sort the vectors of walk
counts of lengths one through five to all destinations, then sort these
lists over starting vertices. These 122 signatures are distinct. The
checker also builds each line graph, runs breadth-first search there and
in the original graph, and checks both distances on every edge pair.

Appending triangle.txt, centers.txt, cross3.txt, cross4.txt and cross1.txt
to that list gives all.maps. These five additional files contain 9, 1804,
13148, 0 and 975 hits respectively, giving exactly the same 120 quartic
classes. The separate Python program records.py checks every image and
all possible core orbits. The supplementary cubic enumeration tested
150,755,159 full assignments, with no accepted graph. No earlier counts from 52 upwards are
needed or re-enumerated. Many of the C++ files adapt the prior
52–53 proof package. The code and the mathematical reductions should
both be reviewed before public use.
