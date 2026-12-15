# No period quotient of order 847

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the lattice L, label set T, and notation for a period quotient
from Period.md. By counting, in a 212-coloring factoring through an
abelian group G of order 847, the injective image A of T packs by
a four-point set U. By Period847shape.md, G is cyclic and we may take

    U={0,a,b,a+b},

where a and b each generate G. Regard the grid of cells (i,j) in
the plane as mapping to ia+jb. Every element x of A anchors a tile
of two by two cells, with x its lower left cell. Lift the tiling
with holes to the plane via this map. There are three holes modulo
the period lattice. Translations of A made for normalization below
preserve its additive relations after subtracting the position of
the label t(1).

## Adjacent holes

If two holes are consecutive along a, set W=A ∪ (A+b). The sets W
and W+a are disjoint, omitting three points. Add the first of those
two consecutive holes to W. Now the enlarged set and its shift by a
leave one hole. Alternation on the odd cycle forces the enlarged set
to consist of 423 consecutive points of step 2a. Thus A and A+b are
disjoint inside an interval [0,422] in coordinates of step 2a.

Take integer representatives of A there. All relations for products
ij≤211 lift to integer equalities, as the discrepancy x_i+x_j−x_ij−x_1
has absolute value at most 844<847. The translation from A to A+b
uses the same integer displacement for every pair, since that
displacement lies in [−422,422]. Reduction modulo 423 now gives an
injective additive label map after subtracting x_1, packing with a
two-point set in order 423. This is impossible by Period.md. Exchange
the axes for the case of consecutive holes along b.

## Local geometry

Assume henceforth that no two holes are cardinal neighbors. At a
hole h the four cardinal neighbors are covered by four distinct tiles.
Each claims one of the four diagonal cells, so all four are claimed
exactly once. There are two possible orientations. Write c_h=1 if
the tile to the right extends upward, and c_h=0 otherwise. The lower
left cells of the four tiles, identified by the diagonals they claim,
are as follows relative to h, with c=c_h.

    NE     (c,1−c)
    NW     (c−2,c)
    SW     (−1−c,c−2)
    SE     (1−c,−1−c)

Connect tiles sharing a full side, thus connecting anchors differing
by two in a cardinal direction. If anchors (0,0),(2,0),(0,2) occur,
so must (2,2). Indeed a hole at cell (2,2) would have its southwest
diagonal occupied by the tile at (0,0), which covers no cardinal
neighbor of that hole. If covered, the cell must itself be an anchor
because its left and lower neighbors already belong to other tiles.
The same reasoning works in every orientation. Therefore each lifted
component is a full rectangle in the grid of step two. For example,
in a path of adjacent anchors one may interchange consecutive
perpendicular steps by this rule. This realizes the two mixed
coordinate pairs of any two anchors, and the projections are intervals.

No side can be infinite since 2a and 2b generate G separately and
A has size 211. Each component projects injectively to the quotient,
as a repeated anchor would give invariance of that component under
a nonzero period. Components whose projections meet are translates
by periods.

The NE tile of h is the southwest corner of its rectangle, by the
displayed offsets, and likewise in the other three quadrants. Conversely
each corner has a unique corresponding hole. For instance, for a
northeast corner tile at (0,0), cells (2,1) and (1,2) cannot both be
covered. The first would have to extend right and up, since there is
no aligned tile on the right. The second would have to extend up and
right, so the two tiles would conflict at (2,2). Both cells cannot
be holes either, as no hole has a diagonal hole. This proves the
correspondence in all orientations. In particular there are exactly
three rectangles modulo periods. Index them by the southwest corner
holes h and write m_h,n_h for their dimensions in tiles. We have

    Σ m_h n_h = 211.

## The corner permutations

Let α(h),β(h) be the southeast and northwest corner holes of the
rectangle beginning at h. These are permutations, and the same rules
define maps on the lifted holes. The offsets give

    α(h)−h = (2m_h+c_h−c_{αh}, 1−c_h−c_{αh}),
    β(h)−h = (c_h+c_{βh}−1, 2n_h−c_h+c_{βh}).

Here is a verification that the opposite corner is both αβ(h) and
βα(h) in the lift. Along the horizontal seam starting to the right
of h=(0,0), the rectangles of the NE and SE tiles have abutting rows
at y=1−c and y=−c respectively. Their leftmost cells have x=c and
x=1−c. Each is at least two cells wide. Their last x-coordinates
differ by an odd number. If the upper rectangle ends earlier, at E,
its southeast corner hole h' has coordinates

    (E+1−c_{h'}, 1−c−c_{h'}).

The choice c_{h'}=1 puts this hole in the lower rectangle. Thus the
hole is at E+1 on the upper row, with the cell immediately below it
in the lower rectangle. By the table this cell is at the northeast
corner of that rectangle. If the lower rectangle ends earlier, at F,
its northeast corner hole h' has coordinates

    (F+c_{h'},1−c−c_{h'}).

Now c_{h'}=0 would put it in the upper rectangle, and the other
choice forces the upper rectangle to end at F+1 by the same table.
Thus both rectangles end at the same corner hole. Reflection and
interchanging the axes prove the assertion for every seam.
In particular traversing the top and right sides gives the same
opposite hole. Also α and β generate a transitive action on the
three holes. Indeed across each such seam both rectangles have
corners in the same orbit. Every tile contact across a cell edge
is either within a rectangle or across one of those seams. The four
tiles about a hole are in the same orbit of corner labels as well.
The cell grid is connected.

Writing δ=αβ=βα, the displacement of the opposite hole is

    (2m_h−1+c_h+c_{δh}, 2n_h+1−c_h−c_{δh}).

Comparing the two paths in the lift gives

    m_{βh}=m_h+c_{δh}−c_{βh},
    n_{αh}=n_h+c_{αh}−c_{δh}.

## Three rectangles

Commuting transitive permutations here generate a cyclic group of
order three. If β is the identity on the quotient holes, c and n
are constant by the formulas. Then n divides 211 and the sum of the
three widths is at least three, so n=1. The β displacement gives
±a+2b=0 in G, making U an arithmetic progression with generating
step. Period.md excludes that case. Exchanging axes treats α equal
to the identity.

Otherwise both are three-cycles. By reflecting the vertical coordinate
if needed, take α=β on the quotient. This reflection inverts the
vertical successor and keeps the horizontal successor by the seam
property. It replaces b by −b and translates the anchor set by b.
Constant c would force both m,n constant, impossible as 3 does not
divide 211. Index h_i cyclically by the common successor and put
k=Σ c_i, hence k=1 or 2. The recurrences give

    m_i=M+c_{i+1},   n_i=N−c_{i+1},    M≥1, N≥2,
    211=3MN+k(N−M−1),
    (3M+k)(3N−k)=635=5·127.

For k=1 we get M=42,N=2, and for k=2 we get M=1,N=43.
Exchanging axes flips c, so take the former with c_0=1.
Normalize a=1 and translate to h_0=0. The α displacements yield
h_1=85, h_2=169+b, h_0=h_2+85, hence h_2=−85 and b=−254 modulo 847.

The rectangles now give five rows of step 2. Four have length 42,
starting at 1,340,678,170 respectively, and the last has length 43
starting at 508. Multiply by 5 modulo 847. In integer coordinates
these are rows of step 10 starting at 5,6,2,3,−1, all in [−1,419].
All product relations again lift after subtracting the t(1) position,
since 2·420<847. Reduce modulo 423. These 211 distinct residues are
disjoint from their shift by 5. Over the integers this follows from
the five residues modulo 10. A wraparound would require x−y=418
among the rows. The only entry x≥417 is 419, and 1 is absent.
This yields the forbidden order-423 packing again.

Together with Period.md and Period846.md this excludes all common
period quotients of order at most 847. This imposes no upper bound
on the period of a hypothetical coloring and does not exclude
aperiodic colorings.
