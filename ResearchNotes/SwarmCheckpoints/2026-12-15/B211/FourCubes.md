# Four forbidden differences and the Fourier support of one color

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let V be a finite-dimensional vector space over F53. Let Y be
nonempty, let f=1_Y, and suppose d_1,...,d_m are forbidden
differences, meaning f(x) f(x+d_i)=0 for all x and i. Put H equal
to their linear span. A transversal direction of Y is a nonzero
vector v such that every affine line in its direction contains
one point of Y.

**Theorem.** If m≤3, or if m=4 and H contains a transversal
direction, there is a linear form λ:V→F53 in the complex Fourier
support of f with

    λ(d_i) ≠ 0      for every i.

The case m=4 only needs some H-coset on which the relative size
of Y is 1/53. The differences need not be independent. This
applies for example to a full row in Cylinders.md and up to four
differences from the deficient row that lie in the full-row
lattice after passage to its finite vector space. Each nonconstant
frequency of Y is already injective on every full row. Thus a
short list as in the theorem cannot suffice to account for a
collision at every such frequency.

## Elementary cubes

Write T_d f(x)=f(x+d). A failure of the conclusion is equivalent
by Fourier inversion to

    ∏_i (I−T_(d_i)) f=0.                                         (1)

Pull f on an H-coset back along (x_i) ↦ Σ_i x_i d_i to the grid
F53^m, adding a fixed origin in that coset. We retain the name f.
The pullback has the same relative size by surjectivity. Adjacent
vertices in any coordinate cannot both be hits, meaning points
where f=1. By (1), in every elementary cube with two consecutive
cyclic positions in each coordinate, the numbers of hits of
the two parities agree. One may orient any of the steps negatively
as well, by translating the cube. Parity here means parity of
the number of selected steps from its chosen corner.

For m≤2 a cube with one hit cannot be balanced. For m=3 each
cube at a hit must contain the opposite corner. Thus the hit set
is preserved by translation by each signed sum of all three units.
Differences of these translations include twice any unit, and
53 is odd, so this is impossible. In these cases we used a coset
with a hit.

Assume m=4. In an elementary cube with a hit, every hit of the
other parity has to be at Hamming distance three. Two hits at
distance four leave no such location. Two hits at distance two
are impossible as well. Indeed, after permuting and reversing
coordinates, let them be 0000 and 1100. The only two possible
opposite-parity hits are 1011 and 0111, and both are forced.
Thus on varying the last two coordinates by a step (1,1), the
occupied diagonal of that same two-by-two square in the first two
coordinates switches to the other diagonal. Repeating this
implication 53 times forces both diagonals in the initial square,
contrary to independence. Consequently each elementary four-cube
has no hits or exactly two, at distance three.

## The empty cubes form boxes

Index the four-cubes by their starting vertices x and put g(x)=1
for a nonempty cube, zero otherwise. Let h_i(x) indicate that
the lower three-face perpendicular to coordinate i has exactly
one hit. When g=1 the two hits differ in precisely three
coordinates. In those coordinates both corresponding faces
have one hit each. In the remaining coordinate one face has
two and the other has none. Therefore

    Σ_i h_i(x)=3g(x),            h_i(x+e_i)=h_i(x).

Write C={x:g(x)=0}. A point outside C can be on at most one
coordinate line meeting C. In fact along any line meeting C in
direction i the function h_i vanishes, and exactly one such
function vanishes at a point outside C.

Consequently if two points of C differ in two coordinates, both
other corners of their coordinate rectangle belong to C. Regard
points of C differing in any one coordinate as joined. Each
connected component of C is a Cartesian box A_1 × ... × A_4.
To see this, consecutive changes of different coordinates in a path
can be interchanged by the rectangle property. Thus from any
point one may change just one coordinate to its value at any
other point of that component. Doing this successively constructs
the whole box. Distinct boxes have Hamming distance at least
three and in particular disjoint projections onto any two
coordinates.

## Sizes of the sides

On a coordinate line meeting C in direction i, every perpendicular
three-face in the running sequence has either zero or two hits.
Write b(r) for half that count at position r. The corresponding
g values are b(r)+b(r+1), since each cube has either zero or two
hits. The number of positions outside C on this line is even.
The line meets only one box, so each side size of every box is odd.

No box has a full side when both C and its complement are nonempty.
If side i were full, take one proper side j, put its coordinate
outside the box, and hold the two other coordinates in their
respective sides. Every point on the resulting i-line is outside C
and has a j-line through it meeting C. At each such point the
unique zero h is h_j. Consecutive perpendicular three-faces along
the i-line each have a single hit. Between them that hit changes
its bits in exactly the two coordinates other than i,j, since
the two hits in the intervening four-cube differ in all coordinates
except j. This cannot continue around an odd cycle. Hence every
side size is at most 51.

## The density calculation

Use the assumed coset with relative hit density 1/53. Each hit
is in sixteen elementary cubes and each nonempty cube has two.
Thus g has density 8/53 and C has density 45/53.

Write c_B for the density of a box B in the grid. Disjointness
of projections onto the first two and onto the last two coordinates,
followed by Cauchy–Schwarz, yields

    Σ_B sqrt(c_B) ≤ 1.

Let r=max_B sqrt(c_B). Thus r≥Σ c_B=45/53. Also

    45/53 ≤ r² + (1−r)².

It follows that r≥(1+sqrt(37/53))/2>0.917. On the other hand
if a largest box has any side of size at most 49 then

    r² ≤ 49·51³ / 53⁴ < 0.83,

which is impossible. All its sides must therefore have size 51.
But 51⁴=6765201 exceeds 45·53³=6699465, the entire size of C.
This proves the theorem.

The argument gives no obstruction for an unrestricted number
of forbidden differences. In particular the entire deficient row
has many more pairs than four.
