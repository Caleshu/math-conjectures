# At least 627 vertices in any finite chromatic obstruction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Any induced subgraph of B_211 on at most 626 vertices
admits a 212-coloring. This makes no assumption on its independence
number or on the form of any hypothetical coloring of the whole
graph. The argument gives a necessary size for an obstruction, and
does not imply that an obstruction exists.

Take a smallest counterexample X with N≤626 vertices. It is connected
and every closed neighborhood has at least 213 vertices, by minimality.
We work on one exponent lattice. Write z for the 20 prime coordinates
above 105 through 211. As in SmallChi.md, every edge changes z by
zero, a signed unit or a swap e_i−e_j. A swap fixes every coordinate
off z. Every z coordinate must vary in X, or one could omit that
prime and use the ordinary 210-color discrete logarithm modulo 211.
For a prime other than 211 omitted here, replace it by 211 in that
assignment of weights. No edge within a layer of the omitted prime
needs its label.

## At least 13 coordinates have a common center

Two vertices at l1 distance at least three in z have at most four
common closed neighbors. Append a coordinate to z to make its sum
zero. In these coordinates each nonzero step is a root e_i−e_j on
21 symbols. A two-step displacement not available in one step has
two positive and two negative units counted with multiplicity, so
there are at most four intermediate positions. At least one step
must be a swap in the original 20 coordinates, so at each such
position the remaining coordinates are fixed. Consequently three
vertices pairwise at z distance at least three would have at least

    3·213−3·4 = 627

vertices in the union of their closed neighborhoods.

When there is a pair at distance at least three, choose positions
z_1,z_2 of occupied vertices with distance three or four. These
exist by connectedness and steps of length at most two. Every
occupied position is within distance two of one of these centers.
Remove the at most four coordinates on which the centers differ,
calling the remaining coordinate set I. Translate the common
projection of the centers to zero. When there is no such pair
use any single occupied center and take all coordinates for I.

In the two-center case, a position within distance two of z_i
and with nonzero projection to I has distance at least three from
the other center. Indeed if the projected norm is b≥1 then the
distance to the other center is at least 3−(2−b)+b. Thus all such
positions at the same center have pairwise distance at most two,
by the prohibition of triples. The same holds with just one center.

At one center, consider the supports of projections to I of norm
two. These are sets of size one or two, and any two intersect since
disjoint supports would give distance four. Such a family either
can be hit by one coordinate or consists of the three pairs on
three coordinates. Indeed a singleton must occur in every other
set, and for pairs meeting at a point, a pair avoiding that point
is forced. An empty family requires no coordinates. The three-pair
case requires two coordinates to hit it. Both centers cannot have
the three-pair case. At such a center any projection of norm one
must also have its support within those three coordinates, since
it would otherwise have distance three from a norm-two projection.
This would leave at most six varying coordinates within I, which
has size at least 16.

Remove a total of at most three more coordinates hitting all the
families. In the single-center case at most two removals suffice.
Retain any 13 of the remaining coordinates, calling this set R.
The projection of X there is contained in 0 and the signed units.

## A list extension

Call the zero projection the base and put C equal to its size.
The other projections are satellites. For fixed sign σ, sort their
13 sizes as n_1≤...≤n_13, including zeros. If for each sign there
is a j (possibly different for the two signs) with n_j≤j+1, a
212-coloring exists.

In fact use g, the 210-color discrete log on the coordinates
outside R, with distinct weights on all their 198 labels through
211. As in SmallChi.md, the remaining 12 weights can be assigned
to any 12 different coordinates of R. Use g on the base. For each
sign separately give 13−j distinct available weights to the larger
satellites. A vertex with projection σe_i and other coordinates u
then has color g(u)+σw_i. These choices are proper together with the
base. For the j smaller satellites use the list at u consisting
of two extra colors and g(u)+σw for each of the j−1 unassigned
weights w. All choices are safe relative to earlier vertices by
extending the log to that particular axis. A conflict among these
satellites can happen only at equal i or equal u. The bipartite
incidence graph i versus u has maximum degree at most j+1, so
Galvin's list edge coloring theorem applies. See SmallChi.md for
the proof. Opposite signs have no edges between them.

It follows that for at least one sign we have

    n_j ≥ j+2 for every j,        Σ_j n_j ≥ 117.                (1)

Fix that sign.

## How many base vertices are needed

In one of these satellites of size h every vertex needs at least
201−h base neighbors, since there are at most h vertices of its
own satellite including itself and at most 12 swap neighbors in
the others. Its available neighbors in the base lie in a translate
of the 198-label set or its reflection, with the same choice of
sign throughout.

Suppose we use m distinct vertices of that satellite, each with
at least L>0 neighbors in the base. Sort their other coordinates
by the positive rational numbers they represent. For a pair with
ratio a/b>1 in lowest terms, the two available translates intersect
in at most floor(211/a) points. Each common point would require a
representation of that ratio by a pair of labels through 211.
At a fixed earlier vertex the ratios to later vertices are all
different. Consequently an upper bound on the ordered sum of
intersection sizes over all distinct pairs is m K_m, where

    m K_m = 2 Σ_(j=1 to m−1) (m−j) w_j,
    w = (105,70,70,52,52,42,42,42,42,35,35,30,30,...).

Indeed for a=2,...,6 there are respectively 1,2,2,4,2 reduced
choices for b, and for a≥7 each bound is at most 30.
If the total number of actual incidences to the base is D, the
sum of squared degrees there is at most D+m K_m. Cauchy–Schwarz
and D≥mL therefore give

    C ≥ D²/(D+m K_m) ≥ m L²/(L+K_m).                          (2)

For 14≤h≤60 use m=h, L=201−h. In this range
K_h=30h+484−1876/h, by summing the eleven excesses over 30 in w.
Equation (2) gives C>525−h. To check this last inequality multiply
out the positive denominator and multiply by h. The required
polynomial is

    F(h)=h^4−373h³+25861h²−361501h+984900 > 0.

We have F(14)=7546, F(60)=4786440, F'(14)=154259 and F'''<0
throughout. Hence F' is concave, is initially positive and can
change to negative at most once. The minimum of F is at an endpoint.
By (1) the other 12 satellites have total size at least 102, so
C+h+102>627, a contradiction.

Thus every h is either at most 13 or at least 61. If all were at
least 61 this would already exceed N. If at most six were small,
the total on the chosen sign would be at least 7·61+3+4+5+6+7+8=460,
and just one small satellite gives C≥201−13=188, again too many.
Otherwise there are between seven and eleven small satellites
by (1). There are at least two large ones, so the total is at least
2·61+3+4+...+13=210. The seventh satellite has size between 9 and
13. Use m=9, L=188 in (2) with 9 K_9=4940. This gives C>430,
which again exceeds the available space together with the satellites.
This proves the theorem.
