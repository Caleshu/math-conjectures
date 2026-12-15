# Linked fractional phases, any finite slope

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This strengthens Motion.md. Under its hypothesis on the floor coloring
without fixed offsets and pure phase subgroup sizes a,b≥2, the two
scaled phases may be linked by ANY isomorphism. There is no need for
the finite linkage to be the identity.

Take the closed group K of original fractional phases. If a or b is
infinite, one factor is a full pure circle and K is a product, a case
excluded in Motion.md. Otherwise K contains the product of the pure
subgroups, of orders a and b. The image after multiplying the
coordinates by a,b modulo one is the graph of an isomorphism between
the two projected closed subgroups, since a point having one scaled
coordinate zero can be translated by a pure phase to make its original
coordinate zero as well. Thus the two scaled fractional parts of
a label are either both zero or both nonzero.

For finite K take the initial grid packing at base (0,0) from Motion.md.
Write f_i,g_i in [0,1) for the fractional parts of the scaled coordinates
at a label i. For any i with nonzero parts, the phase base

    (1−f_i,1−g_i)

is attained because it is the group inverse after scaling. At that
base tile i shifts by (1,1), while every tile having zero fractional
parts is stationary. Thus in the directed graph of Motion.md there
is no arrow from a nonzero tile to a zero tile. Label 1 is a zero tile.
Strong connectivity implies that all labels have both parts zero.
The grid packing is then the true continuous packing in scaled units,
which is excluded by RectangleComplete.md.

In the infinite linked case the scaled graph is of the form (θ,±θ)
by the continuous circle automorphism theorem. Reflect one coordinate
if needed. At generic phases reflection changes the floor colors by
a fixed bijection. The argument by moving a threshold set in Motion.md
then applies. This proof covers a,b≥2 and uses only the geometric part
of Motion.md and moves.cpp besides the all-translation packing result.
The earlier transition and order experiments in triangle.cpp, tri2.cpp,
orders.cpp, ord2.cpp, ord3.cpp and wind.cpp are not needed.
