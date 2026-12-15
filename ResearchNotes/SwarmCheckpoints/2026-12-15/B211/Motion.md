# Rounding only on the image lattice

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Theorem in a special case. Take W,H>1 with WH=212. Suppose
x,y are homomorphisms on the exponent lattice into circles of the
respective circumferences. Consider simultaneous coordinatewise flooring,
tested only on the exponent lattice. Let K be the closure of the pair
of fractional phases modulo one. If the pure phase subgroups
K∩(circle × 0) and K∩(0 × circle) have respective finite orders a,b≥2
and a x ≡ b y modulo one, this rule cannot give a proper 212-coloring.

The coordinatewise floor is taken without extra fixed offsets in this
statement. The infinite linked phase case also permits a x ≡ −b y by
reflecting y at generic phases. An integral y at an isolated endpoint
need not give the same reflected color, but density at generic phases
suffices in that case.

Here are the reductions and the geometric check.

* If the closure of the phases is a product of its two projections,
  any open overlap of unit squares at two input labels would yield a
  collision. In fact for a finite coordinate projection all endpoints
  are grid multiples so phases giving a collision can be chosen on the
  grid. For an infinite projection use an open interval. The product
  condition and density give the two phases together. Thus
  RectangleComplete.md excludes this case, also covering an infinite
  pure phase subgroup.
* In the linked case above, the image of K under (a,b) scaling is the
  diagonal, on the whole circle or on a finite nontrivial cyclic group.
  For an attainable generic common phase θ, the lower-left corners

      (floor(a x(n)+θ), floor(b y(n)+θ)) mod (aW,bH)

  give a packing of 211 discrete a by b rectangles. Indeed both pure
  shifts are available independently, and on each axis integer starts
  at distance less than the tile width can be rounded to the same cell
  after a suitable pure shift. With infinite K, use density on a
  neighborhood where the displayed integers do not change.
* As θ increases to the next threshold, one nonempty set of labels
  changes both coordinates by +1 and all others are stationary.
  For finite phases choose two consecutive available θ, allowing the
  second to be 1. For infinite phases work just before and just after
  the threshold. Since label 1 has zero phase and some prime has a
  different scaled phase, such a set is a proper subset.

## A rigidity fact about the discrete packing

In any packing as above, draw an arrow i→j when translating tile i by
(1,1) makes it intersect tile j in a grid cell. The set of moving
tiles must be closed under the arrows. We claim the graph is strongly
connected, which gives the desired contradiction.

Divide the two coordinates by a,b when applying the slicing and phase
arguments of Rectangles.md and RectangleComplete.md. The uncovered
cells form X × Y for deficits of a and b columns and rows respectively.
First suppose X is a single cyclic interval. Call the strip over X the
special column.

If all horizontal starts have the same phase mod a, the ordinary
columns are completely filled with H tiles each. Any moving tile there
forces the next tile above it to move, since a≥2. Hence the whole
column moves, forcing all tiles in the next column to move because the
shifted stack meets every height. Even in the special column there
are H−1≥1 tiles, and any such moving tile forces a tile in the next
ordinary column to move. Going around once proves the claim.

Otherwise, by the contact argument in RectangleComplete.md all tiles
except those with horizontal span exactly X have a common vertical
phase mod b. Partition heights into b-cell strips of that phase.
In each strip, the nonspecial tiles form either a full cyclic row of
W or an aligned row of W−1 tiling the complement of X. This follows
by slicing at each height and using that all columns outside X must be
covered. There is at least one full row with a different horizontal
phase. A mover in any full row forces the whole row by horizontal
arrows, since b≥2. A mover in an aligned row forces an ordinary tile
in the strip above, since a≥2 and its rightward shift retains a cell
outside X. A special mover forces an ordinary mover to its right, by
the same overlap at a height of the special tile, using b≥2.
Thus a nonempty moving set reaches a moving full row. Its upward
motion forces all ordinary tiles in the next strip. Continuing through
aligned rows, every ordinary tile in the following aligned row is
forced by the tile directly beneath it, and a full row encountered
next propagates through horizontal arrows. Thus all ordinary tiles
move. The last grid column immediately left of X is covered by ordinary
tiles at every height, so its translation forces every special tile
as well. If Y is connected instead, exchange axes.

If neither factor is connected, Rectangles.md gives the four forced
rectangles of starts with W=4 and H=53, where the two runs have lengths
k,3−k and l,52−l for k=1,2 and l=1,...,51. After translation the two
horizontal phases are 0 and r with 0<r<a and the vertical phases are
0 and s with 0<s<b. Intersections after a one-cell step on one axis
depend only on whether r=1 and whether a−r=1, by comparing distances
a i or a i ± r, shifted by ±1, with a. The four representatives (a,r)
are (2,1),(3,1),(3,2),(4,2), and similarly for the vertical phases.
The program moves.cpp tests all 1632 configurations by reachability
from one tile both forward and backward. The inverse graph is obtained
by shifting by (−1,−1). All are strongly connected. Reproduce with

    clang++ -O3 -std=c++17 moves.cpp -o moves
    ./moves

See moves.log. This reasoning alone does not cover a pure subgroup of
order one or a general finite linked slope u with b y ≡ u a x.
