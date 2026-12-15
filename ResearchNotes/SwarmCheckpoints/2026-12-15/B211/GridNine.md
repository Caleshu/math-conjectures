# Exactly nine nonempty patterns tile a four-coordinate grid

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let the grid be F53^4. Suppose a partition of the grid has n
nonempty parts, each satisfying (1) of FourCubes.md and containing
no two points at unit displacement in any coordinate. The parts
need not be translates or have equal size.

**Theorem.** We have n=9.

Use the description of each part from BoxCode.md. In particular
each consists of the preimage of a ternary nine-word code K under
four surjective symbol maps, one on each axis. The maps and K may
differ between parts. In each elementary four-cube a part occurs
either twice, at distance three, or not at all. Thus eight parts
occur twice. Some parts must be absent since a given part is absent
on a nonempty set of cubes. In particular n≥9.

## Counts on lines and faces

At a given four-cube let k_i count its pairs with the same i-bit.
These are the pairs differing in all three other bits. There are
8−k_i singletons in each perpendicular three-face. Each face thus
has k_i/2 doubled pairs. On the line of cubes running in direction i
the number of parts whose empty-cube boxes meet the line is
n−8+k_i, by the h_i criterion in BoxCode.md. Each of these parts
is absent on a proper subset of the line. Since n−8 parts must be
absent at every position, k_i>0. Hence k_i=2 for every i, as the
four even numbers sum to eight.

Each three-face has one doubled pair and six singletons. Along
a sequence of three-faces running in the perpendicular direction i,
the six singleton parts stay the same by h_i. Also the number of
parts whose empty boxes meet that line of cubes is always n−6.

Every coordinate line of actual grid points uses exactly

    L=(n+3)/4

different parts. For the proof let P_i be the indicator that a line
meets a given part, and Q_i the indicator that the line of cubes
with the same transverse positions meets its empty boxes. Use
the representation in BoxCode.md. Then

    Q_i=3−∏_(j≠i)(I+T_j) P_i.

Indeed P_i is the sum over K of the products of the three side
indicators 1_(B_A) in the transverse coordinates. For Q_i use
instead 1_A=1−(I+T_j) 1_(B_A). The constant, one-coordinate and
two-coordinate terms of this expansion give 9−18+12=3 since
each single symbol occurs three times and each ordered pair once.
The remaining term gives the display. Sum over the n parts and
use Σ Q_i=n−6 and invertibility of each I+T_j on the odd cycles.
This gives the stated L.

## Six singletons traveling along a line

Fix an axis i and fix an elementary three-face in the other axes.
Follow its 53 parallel copies in order. Identify the four pairs
of opposite corners of the three-face by elements of the group

    R=F2³ / ⟨(1,1,1)⟩.

Call them positions. Each has an even and an odd corner according
to the three bits. The doubled pair occupies a position j which
may vary from face to face. The six persistent singleton colors
occupy the other three positions in two groups, three on the even
corners and three on the odd corners. A given singleton keeps
its parity and changes position at every step, since its two hits
in consecutive faces differ in exactly two transverse coordinates.
Among the six changes each nonzero step of R occurs twice, by
k_l=2 for each other axis l. Indeed the two flipped bits are the
complement of l in the three transverse axes.

Each persistent singleton visits exactly three positions.
Its three-coordinate word determines the fourth symbol, by the
code property, so different symbols along axis i require different
corners. Conversely, if that symbol repeats, the same corners of
the three-face are in the part. Thus exactly three corners occur,
of fixed parity, since the axis symbol takes all three values.
We call the remaining position the excluded position of this
singleton.

Each color that ever doubles does so at a fixed position P.
Indeed its two opposite corners at that face have different
symbols in every transverse coordinate. Among codewords with the
same i-symbol each other coordinate runs through all three values.
Any pair of codewords with a different common i-symbol would use,
in each transverse coordinate, the same pair of available values
at the two face corners. To see directly that two doubled positions
are impossible for this color, project its code to any two transverse
coordinates. The two opposite pairs at different positions use
different pairings of the face values on at least one of the three
coordinate pairs and the same pairing on at least one other. On
the latter coordinate pair the same two codewords would be forced,
which cannot represent a second opposite pair of corners.

Let m_P be the number of colors that ever double at P. Let a_P
count the even singletons excluding P. The line of vertices at the
even corner of P has L colors, namely 3−a_P persistent colors and
the m_P possible doubles. The same holds at its odd corner. Thus
the counts a_P are the same for both parities and

    m_P=L−3+a_P,        Σ_P a_P=3.                                (1)

If n>9, then L>3 and all four positions must occur as j. We prove
this impossible.

## Transitions when the doubled position changes

Suppose j changes from 0 to a in R, naming the two remaining positions
b,c. Arbitrary relabeling of the four positions is legitimate here,
since it permutes the three perfect matchings of the four positions
by nonzero differences. In each parity the three singletons give
a bijection from {a,b,c} to {0,b,c} with no fixed point. The
choice a→0, b→c, c→b would use the same difference three times,
impossible. The other two choices are

    a→b, b→c, c→0       or       a→c, c→b, b→0.                 (2)

They must be used one in each parity, as one uses the difference c
twice and the other uses b twice.

If a position is excluded by all three singletons in one parity,
it must always be the doubled position. Suppose next that the
exclusion counts are 2,1,0,0 at positions 0,a,b,c respectively.
In each parity only the singleton excluding a can be at zero.
Thus two consecutive doubled positions cannot both be nonzero,
or that singleton would stay put. A change from 0 to b is also
impossible. By (2) with the names changed, one parity must send
a singleton from a to 0, impossible for the one excluding a.
The same holds for c. This rules out all four positions occurring.

## Three distinct exclusions

Name the positions 0,a,b,c so each nonzero position is excluded
by one singleton of each parity. In a given parity record a
permutation of these four names, sending 0 to the doubled position
and each of a,b,c to the current position of its excluding singleton.
No nonzero name is fixed.

When j=0 the permutation is a three-cycle on a,b,c. For a step
from 0 to a, if the three-cycle is a→b→c→a, only the first
choice in (2) avoids a fixed nonzero name after the step.
For the inverse cycle only the other choice works. Thus leaving 0
requires opposite cycles in the two parities. The new permutations
in the two parities, written as the images of a,b,c, are

    (c,0,b)      and       (b,c,0),

in one order or the other. Both are four-cycles, including 0→a.

For a step leaving j unchanged, the transport of the three positions
in each parity is a three-cycle, since it has no fixed point. It
preserves the permutation sign. At j=0 the permutation must then
switch to the other three-cycle. At j=a, when the state is as
displayed, it must switch to the other four-cycle since those
are the only odd permutations with 0→a and no nonzero fixed name.
By (2) a step changing j reverses the permutation sign. From this
state at a it cannot go to b. The only even permutation possible
at b is (0 b)(a c), which would leave a singleton stationary
in the parity with images (c,0,b). Going to c similarly leaves
one stationary in the other parity. Thus changes can go only
back to 0.

These arguments apply with any renaming of a,b,c. If all positions
occur, starting at a departure from 0 shows that all states along
the cycle have these forms. At 0 there are two possible ordered
states of opposite three-cycles. For each nonzero doubled position
there are two possible ordered states of opposite four-cycles.
A change from 0 to any specified nonzero position pairs the two
states at 0 bijectively with the two there by (2), and the reverse
step has exactly the inverse pairing. A stationary doubled position
switches the two states there. Thus this transition graph is
bipartite. Give the states at 0 opposite signs and give each state
at a nonzero position the sign opposite to its paired state at 0.
All steps reverse sign. There is no closed walk of length 53,
the required contradiction.

This proves n=9. The theorem only concerns a partition under
the stated four-direction condition. It does not impose a
nine-color palette on an unrestricted lattice coloring.
