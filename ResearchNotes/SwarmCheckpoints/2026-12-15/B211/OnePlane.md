# One transversal direction per plane through a forbidden difference

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Assume the four-difference obstruction of FourCubes.md. Thus Y in
a vector space V over F53 is nonempty, d_1,...,d_4 are forbidden
differences, and the product of the four difference operators kills
1_Y. Write H for their span. By BoxCode.md the differences are
independent. By FourCubes.md no transversal direction lies in H,
where a transversal direction meets Y once on every parallel line.

**Theorem.** Each plane through the direction of a d_i contains at
most one transversal direction. In particular at any transversal t,
normalizing the Fourier support forms λ of Y by λ(t)=1 gives
all 53 values for λ(d_i). Indeed every t+c d_i with c nonzero
must fail to be transversal, so some nonconstant support form
vanishes there by line summation. Also d_i itself is nontransversal.
All nonconstant support forms are nonzero on t, and their nonzero
scalar multiples remain in the support by Galois conjugation.

Suppose to the contrary that t and t+d_i are both transversal,
after rescaling t. On any coset of H+⟨t⟩ use t to identify each
of the 53 parallel H slices with the same four-dimensional grid.
The resulting Y patterns form a partition of this grid since t is
transversal. There are exactly nine nonempty patterns by GridNine.md.
Also, shifting each nonempty pattern in coordinate i by an amount
depending on its t level, we again have a partition, by using t+d_i
instead. The shift amounts for the nine patterns are distinct.

We will exclude such a pair of partitions. In each nonempty pattern
use its four ternary symbol maps and code K from BoxCode.md. In the
original partition, for any fixed three transverse coordinates the
line of coordinate i uses three patterns, by GridNine.md. Call this
its active triple. The portions on this line are three subsets of
the axis alphabet, one symbol class of each active pattern. In
the shifted partition we have the same three subsets translated
by the corresponding shift amounts.

## A triple determines a transverse box

First fix two of the transverse coordinates and vary the third,
called j. For each of the nine patterns its intersection with the
resulting i,j plane is a nonempty rectangle. In fact the two fixed
symbols determine the whole codeword. Let B_r be the portion on
axis i for pattern r in this plane, and B'_r its translate.
An active triple partitions the i axis by its three B_r and also
by its three B'_r.

Any two triples with both these partition properties and sharing
two members must be identical. The third subset and its translate
are forced by complements. The subset is nonempty and proper in
a group of prime order so its shift is determined, distinguishing
the pattern. Consecutive j positions give disjoint triples since
adjacent j symbols differ in every pattern. The remaining three
members of the nine give another triple with both partition
properties. Indeed any point on axis i belongs to exactly three
of the B_r, by the line count in direction j. The same holds
for the B'_r by applying GridNine.md to the shifted partition.

Thus these three triples partition the nine patterns. A new triple
disjoint from one of the three must be another of the three, since
it then meets one of the other two at least twice. Moving around
the j-cycle shows that all actual triples in this plane are these
three. All three are used because every rectangle is nonempty.
Consequently patterns active together at one point have identical
j symbol classes containing the j coordinate of this point.
This applies separately for each transverse axis. Therefore a
triple at a point has the same entire transverse box for each
of its members, meaning the product of their three current symbol
classes in the transverse coordinates.

## Coincidence of doubled positions

Use the parallel three-faces of GridNine.md perpendicular to i.
Exactly three colors ever occur doubled in this sequence. Each
does so at its own fixed position among the four opposite-corner
pairs. The counts m_P of these three colors at the four positions
equal the exclusion counts a_P of the six persistent singletons
in either parity by (1) of GridNine.md and L=3.

There cannot be two colors doubling at one position P and one
doubling elsewhere. Indeed on both opposite corners of P the two
doubling colors have the same respective axis-i subsets, since
whenever one of them occurs at one corner it doubles. Thus the
third subsets agree at the two corners and their translated subsets
agree as well. By distinct shifts these come from one and the same
color, which must then double at P too.

Nor can the three positions be distinct. We give the extra transition
argument for this case, continuing the notation of GridNine.md.
Write 0 for the position never doubled and a,b,c for the other three.
In each parity record the permutation sending 0 to the doubled
position j and each nonzero name to the position of the singleton
that excludes it. At j=a there is just one even possibility,
(0 a)(b c), and two odd possibilities, with images of a,b,c

    (c,0,b)    or    (b,c,0).

At a change of j each permutation reverses sign, and at an
unchanged j both keep sign. If the signs of the two permutations
differ, this persists and the even permutation precludes an
unchanged j, since it is unique and no singleton can stay put.
Every step would reverse both signs, impossible on an odd cycle.

So the signs agree. In a change between a and b, orient the step
from odd to even, renaming a,b as necessary. At b the two
permutations must both be (0 b)(a c). The first odd possibility
listed above cannot precede this since a singleton would stay put.
The second possibility would thus be required in both parities,
making the transports identical. This contradicts (2) of GridNine.md,
which requires different transports. Relabeling excludes all changes,
contrary to having three doubled positions.

We conclude that the three doubled colors for each sequence of
parallel faces always double at a single position.

## Entire groups of three

Consider one pattern r and two of its codewords with the same
i-symbol. They differ in every transverse symbol since any pair
of positions determines a codeword. In a proper ternary labeling
of an odd cycle every pair of symbols occurs on an edge, since
otherwise the cycle would map to a bipartite graph. We can thus
choose a transverse elementary three-cube in which these two
codewords occur at opposite corners as the i coordinate varies.
Pattern r doubles there. By the preceding argument the triples
on those two opposite corners coincide and the other two patterns
double there too.

In particular the three codewords of r with one fixed i-symbol
have the same active triple. The transverse-box argument shows
that in this triple all three patterns use identical partitions
of the three transverse axes, up to symbol names. In fact the three
codewords just compared exhibit all three classes in each axis.

Identify the symbols on these common transverse partitions with F3.
In each pattern the set of transverse words on which it is active
is an affine plane with all three normal coefficients nonzero.
Indeed it is the graph of a Latin square of order three, and such
a square is affine. After permuting rows, columns and symbols the
first row and column read 0,1,2 and the rest are forced by the
Latin property, giving addition modulo three. Every permutation
of three symbols is affine. This proves the assertion.

The three common words just found are a line, since each coordinate
uses three different symbols and hence is an affine bijection of
any one coordinate. Its direction has three nonzero entries. Only
one affine plane with all normal coefficients nonzero contains
that line. Indeed rescale the coordinates to make the direction
(1,1,1), when the only normals of the prescribed type are multiples
of (1,1,1). Thus all three active planes agree. In particular the
three patterns always occur as one entire group on that plane.

## Three proper words cannot take distinct shifts

There are three parallel lines in the common active plane in
the just identified direction, naming them 0,1,2. For each
pattern the other two fibers of its i-symbol are also such lines.
Indeed each is a line with three nonzero direction entries, so
is parallel to the first in the common plane. Give the pattern's
i-symbols the names of their lines. The three proper ternary words
on the i axis are now distinct from one another at every position
by partition, and the same holds after the three specified shifts.

Three proper ternary words that are pointwise a permutation differ
by constants modulo three. Consecutive permutations have no fixed
agreement, so their change is a three-cycle, a common translation.
Apply this argument before and after the shifts. Two distinct shift
amounts would make one proper word have constant increment under
a nonzero step on the 53-cycle. That increment is zero since 53
is prime to three, forcing a constant word. This contradiction
proves the theorem.
