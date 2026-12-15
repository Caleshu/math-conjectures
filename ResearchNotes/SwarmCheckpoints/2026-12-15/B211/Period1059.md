# No period quotient at order 1059

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G be the cyclic group of order 1059=3·353, the only abelian
group of that order. A proper coloring through this quotient
would give an injective image A of the 211 labels and a class
U of size five, with A+U a packing as in Period.md. Differences
of U generate G, as noted in Cross1059.md.

The two sets V,V' of four holes of A+U and A−U have identical
difference multisets, and V*(−U)=V'*U, as in Period1058.md.
By the theorem of Berman and Rosenblatt on homometric four-sets,
V' is a translate of V or of −V. The nontrivial cases in that
theorem require the order divisible by four or by thirteen,
neither of which applies. A statement is Proposition 3.3 of
P. Jaming, The phase retrieval problem for cyclotomic crystals,
https://www.math.u-bordeaux.fr/~pjaming/exposes/2006-2010/marseille.pdf#page=8.

Convolution by V is invertible over Q. Four unit complex numbers
summing to zero must pair antipodally, which is impossible for
roots of odd order. Indeed the sum of two unit vectors when
nonzero determines the unordered pair uniquely. Thus V' a
translate of V implies U symmetric, excluded by Cross1059.md.
This also covers V symmetric. In the remaining case put W=−V.
The above convolution identity makes U+W centrally symmetric
with multiplicities. Both U and W are asymmetric.

## A rational lift preserving the large prime

Translate the two lists to make the reflection negate the sum,
possible since G has odd order. Pair terms of the five by four
sum array to their negatives, taking any fixed terms as singles.
In variables x_i for U and y_j for W the equations are

    x_i+x_k+y_j+y_l=0   or    x_i+y_j=0.

Any square minor of order s of this matrix has absolute value
at most 2^s. After negating the y columns each row is the sum
of at most two rows of an oriented incidence matrix, and the
claim follows by multilinearity and total unimodularity. For
the latter expand any column with at most one nonzero entry,
otherwise every row has both signs and the determinant vanishes.
The rank is at most eight, by the free shifts of the two lists
in opposite directions. All nonzero minors therefore have
magnitude at most 256.

As a result the given solution modulo 353 lifts to a rational
solution with denominators prime to 353. Choose a maximal
independent square minor, lift the remaining coordinates as
arbitrary integers with the prescribed residues and solve for
the pivot coordinates. The inverse of that minor is defined
modulo 353 and the remaining equations follow by rational row
dependence. Keep both these rational levels and the original
group coordinates. Symmetry now holds in their product, and
every coincidence of rational levels is also a coincidence
in the 353-coordinate. Neither list is constant, since each
contains more distinct group entries than can fit in a single
353-fiber.

If one rational list is symmetric so is the other, by centering
both and canceling a common nonzero Laurent polynomial after
scaling. If neither is, RealFiveFour.md lists the possibilities
and LiftFiveFour.md excludes each. It remains to handle symmetric
rational levels.

## Symmetric levels in the two lists

Center the rational levels and scale to integers. Their mirror
pairings still yield mirror pairings of 353-coordinates, using
the original rational positions to read these coordinates.
If the levels of U have a repeated entry then they have either
a triple at the center or two doubles. A double in a fiber of
the projection G→C353 makes A injective under that projection,
since all three elements of the kernel are differences of the
double. In the two-double case the two doubled positions have
different projections since no fiber holds four points. Their
differences fill the entire fiber above the projected difference,
by adding two pairs in a group of order three. A triple together
with any entry projecting differently has the same effect.
In either case the projected A cannot have size 211, since it
must be disjoint from a nontrivial translate in 353 positions.

Thus the levels of U are 0,±s,±r with 0<s<r. The levels of W are
±c,±b with 0≤c≤b. If b=c then W has two pairs above opposite
levels. They are translates of each other's negatives, since
any two pairs in C3 are so related. This makes W symmetric in G.
Assume b>c.

Shift C3 coordinates of W to make its endpoint sum zero and
likewise for U. The total reflection is then negation in C3
by comparing extremes. The sum of the two inner C3 coordinates
of W must be nonzero, otherwise W itself is symmetric. Normalize
it to one. Write h for the sum of the C3 coordinates of U at
±s, and k for twice its central C3 value.

Put R_j=x^j+x^(−j), so R_0=2. In F3 Laurent polynomials comparing
sums of C3 entries at all opposite levels gives

    (k+h R_s)(R_b+R_c) + (1+R_s+R_r)R_c = 0.                 (1)

Indeed each pair of mirror positions in the array contributes
the sum of the corresponding two U coordinates plus the sum of
the corresponding W coordinates, irrespective of the original
matching within a level. Substitution at one gives k=h−1.

If h=0 then (1) gives R_b=(R_s+R_r)R_c. For c=0 this is
impossible by the leading coefficient. Otherwise b=r+c
and canceling this top term gives

    R_(s+c)+R_(s−c)+R_(r−c)=0.

This requires all three absolute indices equal, impossible
since s,c>0. Here and below R_0 is a nonzero constant and
distinct nonnegative indices give independent polynomials.

If h≠0 then s+b=r+c by the leading terms. At c=0 we must have
h=1, and (1) becomes R_(b−s)+R_s=1 after canceling the leading
pair, impossible by the coefficient at s. At c>0 we have h=−1,
and the equation reduces to

    R_b(R_s−1)=R_c(R_r−1).

After canceling the top pair this requires the multisets
{|b−s|,c} and {|r−c|,b} to agree, since each count is at most two.
As c<b, we get s=2b and r=2c, impossible since r>s.

This completes the period exclusion. Besides the two real-list
notes it uses Cross1059.md, which refers to GridCut.md and the
earlier local geometry and progression arguments. No new
enumeration enters this proof.
