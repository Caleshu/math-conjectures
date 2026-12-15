# No period quotient at order 1058

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Suppose a proper 212-coloring factors through an abelian quotient
G of order 1058=2·23². Let A be the injective image of the 211
labels. As in Period.md some color class U has size five, and
A+U is a packing. The differences of U generate G, since each
coset of a proper subgroup containing a translate of U would
need at least one hole, and at index two each would need four.

## The two triples of holes

Write V,V' for the holes of A+U and A−U. Both are triples.
They have the same difference multiset and

    V*(−U) = V'*U

in the group ring, by substituting V=J−A*U and V'=J−A*(−U)
with J the whole group, and using commutativity. In detail the
two autocorrelations of the packings coincide and subtracting
each packing from J preserves their equality.

Such triples are translates up to reflection. Orient the three
edges cyclically so their sum is zero. For a second triple with
the same differences up to signs, changing only one sign can
preserve zero sum only if that edge is an involution and thus
unchanged. Changing two signs is the same as changing the other
one followed by global reversal. Any permutation of three sides
recovers the same vertex set up to translation and reflection,
since the cyclic permutations only change the starting point
and reversal negates the set up to translation.

Convolution by V is invertible over the rationals. A zero sum
of three roots of unity would require a primitive third-root
ratio, impossible here. Thus if V' is a translate of V the
displayed equation makes U centrally symmetric, already excluded
in Cross1058.md. This includes any case with V symmetric. In
the remaining case V' is a translate of −V, so the sum of U with
W=−V is centrally symmetric with multiplicities. Neither U nor
W is symmetric.

## Lifting the symmetry

Translate so the center of this last reflection is zero. This
is possible since the sum list has odd length, hence a fixed
element. Pair opposite entries of its 5 by 3 array and retain
fixed entries as singles. Translate the two lists oppositely to
place the U term of one fixed entry at zero. Its W term may be
the involution, but both of these terms vanish after projection
to the odd-order factor G_o of order 529.

There are nonconstant rational coordinates for these same array
equations, pairing opposite entries to zero and putting the
fixed entries at zero. Indeed set the two terms of the chosen
fixed entry to zero, leaving six unknowns. A paired equation
has form x_i+x_j+y_l+y_m=0 and squared row norm at most eight.
A fixed equation has form x_i+y_l=0. If the rank were six,
choose six independent rows. The absolute determinant is at
most 8³=512 by Hadamard. But the group presented on six
generators by these six relations maps onto G_o by using the
projected entries, since the differences of U generate G.
Its order, the absolute determinant, must be at least 529.
Thus a nonzero rational solution exists. Lifting the entries
to these rational levels together with their original G values
preserves the full symmetry. When a fixed entry has nonzero
group value it is the involution and remains fixed at level zero.

If one real list is symmetric, the other is symmetric by
cancellation. Indeed the sums of the two extreme midpoints
give the midpoint of the product, and one can center both
real lists individually, then use the integral Laurent
polynomial identity after scaling. SymFiveThree.md now gives
a contradiction. This proof uses the parity component of G
in addition to the real levels.

## The three asymmetric cases

By RealFiveThree.md the five group terms must be one of the
following lists of multiples of a single element up to translation.
That element must generate G.

    0,1,7,9,13
    0,1,3,4,7
    0,2,3,6,9

In the first case distances 1,2,4,6,7,8,9,12,13 are forbidden
between points of A. The gap sum exceeds 5·211 by only three.
A gap three needs its successor to be at least eleven, since
sums 6,8,13 are forbidden and the only possible smaller gaps
are 3,5,10. Thus every gap three costs a net excess of at
least four together with its successor. Without such gaps
the first possible positive excess is five. Both are impossible.

In the other two cases distances 1 through 4,6,7 are forbidden.
The gaps must all be five except for one eight. Thus A is a
progression at the generating step five. As in Period1057.md
take an interval of 211 integer representatives containing
zero in those coordinates. The product identities become exact
integer equalities and yield a forbidden additive injection at
order 211. This contradiction completes the proof.

The result is purely a period restriction. The argument did
not enumerate group weights. The supporting files are GridCut.md,
Cross1058.md, RealFiveThree.md and SymFiveThree.md, together
with the earlier progression and local orientation arguments.
