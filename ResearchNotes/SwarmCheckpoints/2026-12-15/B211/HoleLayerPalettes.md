# Which colors can be missing on the paired layers

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use any height of HoleLayers.md, writing H_+,H_− for the missing
colors of a proper 212-coloring C. Let I_j,J_j be their respective
palettes on the layer at height j. The coloring can be arbitrary.

* I_j∪J_(j+1), I_j∪I_(j+1), J_j∪J_(j+1) are each the entire palette.
  More strongly, each of the three unions gives every color in a
  bounded neighborhood along these layers. The bound can be taken
  independent of the coloring, layer and base point.
* I_j and J_(j+1) either intersect or partition the palette into
  two sets of size 106. In the second case both missing functions
  alternate between exactly these sets on all layers, with I_i=J_i
  for every i.
* Of all heights in the list there can be at most three with the
  second behavior, and the corresponding parity functionals span
  a space over F2 of dimension at most two.
* No one layer has a constant missing color in either orientation.

## Proof

The union statements follow by applying HoleLayers.md to each
color. For the uniform local version translate the base point to
zero. If no finite neighborhood worked, take larger and larger
neighborhoods, fix the absent color by a subsequence and pass
to a pointwise limit of the colorings. Each of the two layers
would lack that missing color throughout for the designated
orientations, impossible. Equivalently each two-layer test has
a strictly positive uniform lower frequency on growing boxes
along the layers. No numerical value for this constant is claimed.

Suppose I_j and J_(j+1) are disjoint and write s=|I_j|.
For the indicator of the ordinary palette I_j use f,f' in the
notation of HoleLayers.md. We get

    A f+B f'=s−1,       B* f+A* f'=s.

Thus D f=(a−b)s−a, which must be divisible by 211 by the proof
of HoleLayers.md. As a+b=211 this gives 2s≡1 modulo 211. The
two nonempty palettes therefore have size 106 each.

Let h,h' be the indicators that H_+,H_− respectively lie in I_j,
indexed as functions h_i,h'_i on M by height. By commutation,

    A* h_i + B* h_(i−1) = A h'_i + B h'_(i+1).               (1)

If h_i is identically one and h'_(i+1) identically zero, (1) at
i has left side at least a and right side at most a. It follows
that h'_i is identically one and h_(i−1) identically zero. At i+1
the same argument with b gives h_(i+1) identically zero and h'_(i+2)
identically one. Use the complements for the reverse pair of
values. Starting at i=j we obtain the alternation everywhere.
The two palettes actually contain all the indicated colors by
the union statements.

For the count of such heights suppose three of their parity
functionals are independent. The missing color then determines
all three bits, and all eight bit patterns occur by surjectivity
of the joint homomorphism. For the set of s colors corresponding
to any one pattern, HolePalette.md gives 8s≡1 modulo 211. This
forces s=132 since 8·132=5·211+1 and 1≤s<212. This cannot hold
for eight disjoint palettes. Hence the rank is at most two, with
at most three distinct nonzero functionals. Different prime sets
on our list give different functionals.

Finally if H_+ is identically c on layer j, ordinary c is absent
from both layers j and j+1 because both label rows are nonempty.
Thus H_− is identically c on layer j+1 as well, contrary to the
first union statement. Reflect for the opposite assertion.

All assertions transfer to nonnegative exponents on neighborhoods
lying sufficiently far inside the lattice when formulated as finite
tests. For example for the local union statements compactness gives
a finite test including the necessary surrounding sites of the
ordinary coloring. A pair of layers at fixed heights in the
nonnegative orthant can be near its boundary, and no assertion of
uniformity at that boundary is needed.
