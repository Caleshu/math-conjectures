# Rectangular rounding, the case of two disconnected factors

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Here the hypothesis is an additive map into a rectangular torus of integer
side lengths W,H with WH=212, whose images of T are the lower-left corners
of 211 nonoverlapping half-open unit squares. This suffices for a coloring
by coordinatewise floors, since every translate remains a packing.
The following argument only rules out a particular geometry of such a packing.

Each vertical slice has uncovered length a nonnegative integer, since it
meets full unit intervals from all squares intersecting it. Fix a generic
fractional part of the horizontal coordinate and take all W vertical
slices with that fractional part. Each square is met once and their total
uncovered length is one. Thus every generic slice has deficit zero or one.
The horizontal statement is identical. Let X and Y be the coordinates
of slices with deficit one, respectively. Their lengths are each one.
The area-one uncovered set is contained in X × Y and thus equals X × Y,
up to boundary null sets.

The complement of X is a disjoint union of W−1 unit intervals, by slicing
at a generic height in Y. Their placements are unique up to endpoints
because each connected component is a proper interval. Likewise the
complement of Y consists of H−1 unit intervals. Group the starting points
of the former intervals by their phase r modulo one. Let I_r be the
corresponding subset of cyclic integer positions modulo W, of size a_r.
Write J_s and b_s for the analogous sets for Y, modulo H. Neither factor
is connected exactly when both lists have at least two phases.

Consider a pair of phases (r,s) from the two lists. Let M(i,j) be the
binary matrix of square placements with these phases, at integer positions
i,j. Its mixed cyclic difference equals that of −1_{I_r}1_{J_s}.
Indeed the mixed distributional derivative of each square indicator is
the signed four-corner measure. The sum is minus the mixed derivative
of 1_X 1_Y, and 1_X and 1_Y are each one minus a sum of interval indicators.
Separate the point masses by phase. A matrix of zero mixed difference
is a row function plus a column function. Consequently for any i in I_r,
i' outside I_r, j in J_s and j' outside J_s we have

    M(i,j')+M(i',j)−M(i,j)−M(i',j') = 1.

Thus either I_r × J_s^c consists entirely of ones or I_r^c × J_s
does. Otherwise take one zero in each indicated rectangle. Choose a
valid orientation for each pair. The first choice is possible for at
most one s at a fixed r. Indeed at a fixed starting x in I_r two such
choices would contribute 2H−b_s−b_t ≥ H+1 disjoint unit y intervals.
Likewise the second choice is possible for at most one r at fixed s.

If both factors are disconnected, the counts u,v of phases thus obey
uv≤u+v with u,v≥2, forcing u=v=2. There is exactly one choice of each
type in each row and each column. Label the two phases so that the first
orientation is used on the diagonal. The four forced rectangles already
give

    a_0(H−b_0)+a_1(H−b_1)+(W−a_0)b_1+(W−a_1)b_0 = WH−1.

There are no other placements. Necessarily W,H≥3, so take W=4,H=53.
On either circle the intervals of each phase form one consecutive run.
In fact switching between phases and back consumes at least one unit of
gap length, the whole available amount.

In the original coordinates one phase on each axis must be zero because
the label 1 has zero vector. If the second phase on an axis is neither
zero nor 1/2, all first six primes have zero phase there, by also taking
their squares. Each larger prime occurs only once in any input, and
with a cofactor from the first six primes. Thus the second phase can
be replaced by 1/2 on that axis by changing its larger prime weights,
preserving all integer position indices. If necessary do this on both
axes. We now have an additive realization on the doubled grid C8 × C106.

Translate to start the first run at index zero on each axis. With a=a_0,
b=b_0, in doubled indices the first horizontal run is at 2i for 0≤i<a
and the second at 2i+1 for a≤i<3. The vertical runs use b and 52 in
place of a and 3. The four rectangles determine the target set exactly.
Translation makes the map affine, so each of 211 possible origins
must be allowed. The program boxes.cpp checks all 2·51·211 placements.
Each horizontal index determines the parity of the vertical index, so
a vertical index is stored as that parity and a residue modulo 53.
At each new prime try every horizontal displacement, which determines
the parity change. Check the parity of each newly assigned label.
Intersect masks of vertical residues allowed by exponent-one labels,
then insert and check all labels for each surviving residue.
No branch assigns all primes through 11. See boxes.log and run

    clang++ -std=c++17 -O3 boxes.cpp -o boxes
    ./boxes 1 51 27 60

A DONE message is required. This leaves cases with at least one connected
hole factor as well as all colorings outside the torus hypothesis.
