# Classification of the four-direction case

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use (1) of FourCubes.md on four forbidden differences, with
a nonempty pullback to the four-dimensional grid. This result
does not assume a transversal direction in their span. The
arguments about elementary cubes and empty boxes there work on
this grid without any density assumption. In particular the
indicator g of a nonempty cube satisfies

    2g=∏_(i=1..4) (I+T_i) f,

where T_i adds the i-th unit and f denotes the pullback.
The set C of empty cubes has disjoint boxes, a point outside C
is on at most one coordinate line meeting C, and distinct boxes
are at Hamming distance at least three. Both C and its complement
are nonempty. Indeed the density of g is eight times that of f,
so g cannot be identically one on a grid of odd size.
All box sides are proper subsets of odd size and the gaps between
successive positions in a side have even numbers of missing
positions. The latter follows along a line through the box by
the formula g(r)=b(r)+b(r+1) of FourCubes.md, using b binary.

## Every point outside C is one change from C

On any i-line with no point of C, suppose h_i=0 in the notation
of FourCubes.md. The successive perpendicular three-faces have
zero or two hits, so again g(r)=b(r)+b(r+1), impossible on the
odd line with g constant one. Thus h_i=0 exactly on lines through
C in direction i. The identity Σ h_i=3g now shows that every
point outside C differs in one coordinate from some point of C.
The box reached this way is unique.

## Every two-coordinate projection covers

If values a,b in coordinates 3,4 are missed by C in that
projection, the plane of points with these fixed values must
be covered by boxes after changing just one of 3,4. Hence the
box projections on 1,2 partition that entire plane, with each
participating box containing a on its third side or b on its
fourth side. These two alternatives are exclusive. Among boxes
with the same alternative, their first sides are disjoint, as
the boxes already meet in one coordinate. Thus a line in direction
2 on this plane must be partitioned by at most two sides.
Each side is proper and odd, impossible. All pairs of coordinates
therefore have full projections. The projections of the boxes
onto a pair of coordinates partition that plane.

## Three parts in every coordinate

Fix a coordinate i and a value x_i. The boxes through this
coordinate value partition each of the other three coordinate
alphabets by their sides. Their number is odd, and at least
three since each side is proper.

Write j,k,l for the other coordinates. Take different boxes B,C'
through x_i and choose x_j in B_j, x_k in C'_k, using subscripts
for sides. The triple x_i,x_j,x_k does not lie in a common box.
Let D be the unique box on the pair x_j,x_k. To cover every x_l
within one change the three sets B_l,C'_l,D_l must cover the
alphabet. They are disjoint by the distance property. Thus

    D_l = complement of (B_l ∪ C'_l).

There cannot be four boxes B,C',F,G through x_i. Indeed choose
x_l in F_l. It belongs to D_l and the pair x_j,x_l uniquely
determines D. Replace x_k by any point of G_k. The same D is
forced by x_j,x_l but the right-hand side in the display changes,
which is impossible. Thus each coordinate value is in exactly
three boxes.

All values of the same side B_i belong to the same three boxes.
To see this let B,C',F be the three through x_i and change it to
x'_i in B_i. For any x_j in C'_j and x_k in F_k their pair lies
in a box D with D_l=B_l by the display. It cannot contain x'_i,
as it already meets B on coordinate l. Thus x_j and x_k are in
different boxes among the two other than B through x'_i.
Let U,V be those two boxes. Fixing x_k and varying x_j, then
conversely, gives after naming them

    C'_j ⊂ U_j,     F_k ⊂ V_k.

Swapping the roles of C' and F gives the same type of separation
for F_j and C'_k. There are two possibilities. Either C'_k⊂U_k,
so U=C' by the unique pair projection, or C'_k⊂V_k and F_j⊂U_j.
The latter would put both C'_j and F_j in U_j, leaving no
positions for V_j since B_j,C'_j,F_j partition the alphabet.
Thus the former holds, and V=F too by the same pair argument.

Consequently sides within one coordinate are identical or
disjoint. They form a partition into three sets, since the
three boxes at any fixed other coordinate value exhibit such
a partition. There are exactly nine boxes, indexed by a set
K of nine words of length four over three symbols. Each two
positions give every ordered pair once. These words have
pairwise distance at least three and their radius-one Hamming
balls partition the 81 words. This is a ternary perfect code.

## Recovering the original hits

For one side A in an axis let B_A be the subset in that axis
satisfying

    1_A = 1 − (I+T) 1_(B_A).

Existence follows from the even gaps above, or directly from
b along a line through the box. Uniqueness follows because I+T
is invertible over the rationals on a cycle of odd length.
The three sets B_A in that axis partition the axis by summing
the displayed identity, and each has size (53−|A|)/2 between
1 and 26. Consecutive positions have different symbols in this
partition. Let φ_i take a position in axis i to its symbol for
the partition by the sets B_A, named by their corresponding A.

Apply the inverse of ∏(I+T_i) to the formula for 2g, using
g=1−1_C. Each inverse sends the constant one to 1/2 and a side
indicator to 1/2 minus its corresponding new indicator. Thus

    8 f(x)=1−Σ_(w in K) ∏_i (1−2 [φ_i(x_i)=w_i]).

For a word in K all other eight codewords have distance exactly
three. Indeed each position agrees with two other words and
these eight others are distinct. For a word outside K there
is one codeword at distance one. Among the rest, the six
coordinate pairs of agreements give three from that nearest
word and three distinct words at distance two. Counting the 12
individual coordinate agreements then gives three words at
distance three and two at distance four. Hence the right side
of the display is eight on K and zero elsewhere. We have proved

    f(x)=1     exactly when     (φ_1(x_1),...,φ_4(x_4)) ∈ K.

For example the ternary linear Hamming code with any four
nonzero, pairwise nonproportional syndrome columns in F3² has
the required properties. This explains why an elementary cube
argument alone does not exclude four forbidden differences.

## Independence of the four directions

Any period of f is a period of C, so it permutes the nine
boxes. A translation has order dividing 53, so the permutation
must be trivial. Each side is nonempty and proper, leaving only
zero as a period in each coordinate. Therefore f on the grid has
no nonzero period. The kernel of the pullback map is a period
group, so the four differences must be linearly independent.
In particular any set of four forbidden differences of rank
below four is avoided simultaneously by some Fourier support
character, without a density requirement.
