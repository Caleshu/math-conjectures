# No period quotient of order 1060

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let h be a quotient of the full exponent lattice L onto an
abelian group G of order 1060. Let T be the 211 exponent
labels of the positive integers up to 211. There is no
five-element set U in G such that all 1055 sums

    h(t)+u,     t in T, u in U,

are distinct. In particular there is no proper 212-coloring
through G, as each color class would have size at most
floor(1060/211)=5 and some class would have that size.

This is a finite-period statement. No general reduction to
these quotients is available.

## Proof and dependency guide

Suppose A=h(T) is injective and A+U is a packing as above.
Write G=H × C5 with H abelian of order 212, and call the
C5 coordinates phases. A−U is also a packing by the same
difference condition. Let V,V' be the respective five holes.
The two identities used throughout the proof, with bar for
reflection and multiplication for convolution, are

    V bar(V)=V' bar(V'),     V bar(U)=V' U.

They follow by writing V=J−AU and V'=J−A bar(U), where J is
the constant one. Translating U translates V and V' oppositely.
Translating A translates both V and V' by the same amount.
When an argument translates A, it retains the original map
for use of additive relations after removing the translation.

* Suppose U is a transversal of the phase map. FiveGraph.md
  gives reflection symmetry after projecting away the order-four
  component. Its supporting cubic and lifting arguments are
  FiveCubic.md and FiveLift.md. FiveSymmetry.md lifts the
  symmetry to all of G, using FiveEqual.md and FiveInterval.md.
  FiveSpan.md proves generation and bounds the label counts.
  FiveCross.md then excludes the packing, using FiveInvolution.md
  and FiveColumns.md, the local geometry of Period1056.md and
  the torus argument of GridCut.md.
* In the other case FiveOther.md excludes symmetry of U and
  gives generation and the nonvanishing Fourier sums. This
  uses the same geometry and a separate argument in
  FiveVertical.md for one relation where the vanishing
  of a projection does not imply vanishing of a step.
* FiveCounts.md now reduces the possibilities by the phase
  histograms. FiveZero.md excludes the cases in which the
  phases of U have sum zero modulo five. Otherwise normalize
  that sum to one and center as in FiveCounts.md. The class
  mask m and the reflected hole mask bar(v) both belong to

      D=(1,1,0,2,1),      E=(1,2,2,0,0).

  FiveDouble.md excludes E,E, including a homometry lemma
  for E. FiveMixed.md with FiveMixedField.md and
  FiveMixedLift.md excludes D,E and E,D. FiveLast.md
  with FiveDField.md excludes D,D. The last note on D,D
  uses the homometry calculation of FiveMixed.md as well.

These proofs use no new computational searches. Earlier
dependencies specified in those files include the arithmetic
exclusions in Period.md, FourAxes.md, SixAxes.md,
SpectralComplete.md, Matrix.md, OneClass.md and Cylinders.md.

## Consequences through order 1266

In an abelian quotient of order m an independent class of
density at least 1/212 would have size q with

    211q≤m≤212q.

Conversely such a class requires an injective A as above
and q disjoint translates. The earlier period arguments
exclude these packings for q≤4. For q=5 and m=1055 an
exact tiling would give a forbidden 211-coloring. The notes
Period1056.md through Period1059.md exclude the next four
orders and the present proof excludes 1060. For q=6, the
first possible order 1266 would again give an exact tiling.
Thus no independent class of upper box density at least 1/212
has a period subgroup of index at most 1266, and no entire
212-coloring can have that period index.

In particular the kernel of any phase map of order at most
five cannot act by color permutations in a 212-coloring.
Indeed a dense color has a stabilizer inside that kernel of
index at most 212, hence a period subgroup of index at most
1060 in L. Even separate periodic rules for all the individual
colors at indices at most 1266 are excluded by taking a
densest one. None of this proves the arbitrary coloring
lower bound of 213.
