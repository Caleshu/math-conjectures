# Splitting a connected system of half-density profiles

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This gives an exact reduction for a case of TwoPrimePeriod.md. It
does not assume an action of translations on the colors. The
additional hypotheses on profiles and on connectivity are important.

Let S,E be two sets of labels in a free abelian group R of finite
rank, with |S|=2p, |E|=2p−1 for an odd prime p. Suppose f is a
binary function with

    Σ_(s in S) f(x+s)=1,        Σ_(e in E) f(x+e)≤1.

Write W=pR, V=R/W and use bars for reduction into V. A profile is
the function w↦f(l_y+w) on W, using one lift l_y of each y in V.
Let Y be the set of nonzero profiles. Suppose that every profile
over Y has mean 1/2 along a common sequence of growing boxes of W.
This includes the ordinary profiles of TwoPrimePeriod.md and any
other profiles having that same mean. Define a graph on Y by joining
the active endpoints in each full-row equation, meaning the residues
of the two active terms there. We allow the two endpoints to agree.
The second hypothesis is that this graph is connected.

**Conclusion.** There is a character χ on R of order a power of two
such that whenever two labels s,t in the same row are simultaneously
active at a base point, χ(s)=−χ(t). In particular, for each pair
of opposite values of χ, choose either one to be positive. Split S
and E according to these signs. Then S gives two p-label rows and
E a p-label and a (p−1)-label row. On V each of the three full
rows tiles with Y in the sense that its translates all contain
one hit of Y. Every translate of the short row has at most one hit.

The conclusion permits χ of order higher than two. The choice of
one from each antipodal pair need not define an additive bit.

## Obtaining the character

Averaging the original equations over W gives |Y|=|V|/p and

    Σ_(s in S) 1_Y(z+s̄)=2,     Σ_(e in E) 1_Y(z+ē)≤2.          (1)

At a pair of active S terms the two translated binary profiles
are exact complements. At two active E terms this holds after
taking a pointwise translation limit along W, which we now do.
Their sum is at most one with mean one. For any finite set of
translations we may choose a common translate where all these
equalities hold, since each failure has density zero. Use growing
finite sets and take a pointwise subsequential limit. Zero profiles
remain zero. Nonzero ones are still nonconstant since by (1) each
occurs on an S edge. In detail, if there is a constant after the
limit then connectivity and the complementary equations make all
active profiles constant. Every S edge would join opposite constants.
The graph has degree 2p counting one incidence for each active
label at a vertex, over all base residues, and counting loops twice.
A bipartition by opposite constants would have equal sizes on
the two sides, impossible since |Y| is odd. We keep the same lifts
and Y throughout.

Use signs for the active bits, replacing the bit f by (−1)^f.
Following a spanning tree of the S graph expresses each as a signed
translate of a single sign function b on W, say ε_y b(w+v_y) with
ε_y=±1 and v_y in W. Let M be the subgroup of w0 in W such that
translation by w0 acts on b by a constant sign. This defines a
character M→{±1}. Extend it to a character χ of R of 2-power order.
Indeed in a Smith basis for M inside R, for each generator n_j e_j
assigned sign −1 choose χ(e_j) of order 2 raised to the power
1+ν_2(n_j). For sign +1 and unused generators take the value one.

Set u_y=ε_y χ(v_y−l_y) for y in Y and zero otherwise. If a pair
s,t of labels in one row is active at z, with y=z+s̄ and y'=z+t̄,
the complementary profiles imply

    χ(s) u_y + χ(t) u_(y') = 0.                               (2)

Indeed the difference of the two arguments of b is
s+v_y−l_y−t−v_(y')+l_(y'), and has sign −ε_y ε_(y').
It follows that Σ_s χ(s) u_(z+s̄)=0 at every z.

## The parity argument

Take a primitive p-th root ζ in the complex numbers. Reduce the
cyclotomic integers containing ζ and the 2-power roots modulo a
prime ideal above two. Denote the reduced root by ξ. It has order
p since Φ_p(1)=p is odd. Every 2-power root reduces to one. Thus
u reduces to 1_Y over the residue field.

Let λ:V→F_p be any nonzero linear form for which the Fourier
coefficient of 1_Y at ξ^λ over this field is nonzero. The complex
coefficients of both 1_Y and u at ζ^λ must be nonzero by reduction.
Using the Fourier transforms of (1) and the equation after (2)
at this λ yields

    Σ_s ζ^(λ(s̄))=0,          Σ_s χ(s) ζ^(λ(s̄))=0.

The first equation implies exactly two S labels in each bucket
of λ. In the second equation the sums of the χ values within
these buckets are equal, since Φ_p is irreducible over the field
of the 2-power roots by coprimality of the conductors. This common
value is zero. Indeed Σ_y u_y reduces to |Y| mod 2, which is one.
The equation after (2) at the constant frequency therefore gives
Σ_s χ(s)=0. Thus both labels of every bucket have opposite χ.

If χ(s)≠−χ(t) for two distinct labels of S, put d=s̄−t̄. No
nonconstant frequency of the reduced indicator can be trivial
on d. There are nonconstant frequencies since 1_Y is nonconstant
and Fourier inversion in characteristic two applies on the odd
group V. Thus d≠0. Summing 1_Y on each affine line in this
direction gives one modulo two. Indeed only the constant frequency
survives, with value p|Y|/|V|=1. All line counts are nonnegative
odd integers and their mean is one. Every such count is exactly
one, so s,t cannot be simultaneously active.

We have proved χ(s)=−χ(t) for every active pair in S, not just
for pairs in one linear projection. By (2) and connectivity all
nonzero u_y are the same. Apply (2) to E to obtain the same
opposition for its active pairs. Now either half of S gives one
active label per base point, and either half of E gives at most
one. Counting by |Y| gives the asserted lengths and tile properties,
including injectivity on V separately in each half.

## Consequences at 211

For the additive index-two hypothesis, take R equal to its kernel,
translating the two label rows separately into R. In this case p=53.
The assumptions of the result above have not been proved for every
index-two coloring. In particular connectivity along the S incidence
edges cannot simply be assumed.

* If χ has order two, its kernel inside R has index four in the
  whole lattice. The split gives a proper coloring with this
  additive index. Use the tiling by a full half of S, taking the
  53 translates of Y by negatives of its projected labels as
  the residual color classes on V. Pull this residual coloring
  back to R and copy it on cosets. Differences internal to any
  one of the four rows are separated by this construction.
* If Y is an affine hyperplane then the original forbidden
  differences are separated by the pair of χ signs and the
  linear coordinate of the hyperplane. More explicitly use an
  additive map λ:R→F53 with Y a level in V. In each original row,
  if λ(s)=λ(t) then the χ values are opposite, since those labels
  can be simultaneously active. On R color by λ together with
  the sign chosen for χ(x), and use disjoint palettes on the
  two cosets of R. Extend λ to the whole lattice since its target
  has odd order and R has index two, adjusting the λ coordinate
  by a constant on the other coset. This is a coloring with
  additive index 53, excluded by SpectralComplete.md.
* Suppose S−S generates R and χ has order higher than two.
  There are then at least two different antipodal pairs of
  values of χ on S. All differences between S labels from
  different pairs are transversal directions of Y by the parity
  argument. These directions span V since the complete multipartite
  graph joining such labels is connected. In each antipodal pair
  of S the two label lists have equal length, since the sum of
  all χ(s) vanishes and the only minimal relation of 2-power roots
  over the rationals is cancellation in opposite pairs.
  Changing which list is positive gives another full tile row.
  If that common length is at most eight, ShortChange.md shows
  that the two lists coincide after quotienting V by the subgroup
  of periods of Y. If this occurred at every pair, all S edges
  of the connected graph on Y would be differences in that
  subgroup. Indeed for each label its matched label modulo
  periods is active whenever it is active, and (1) gives a unique
  partner. Thus Y would be a single coset of its period subgroup,
  the excluded hyperplane case. Consequently some one value
  of χ must occur on at least nine S labels.

These statements do not require computer search beyond the previously
cited exclusion of additive index 53.
