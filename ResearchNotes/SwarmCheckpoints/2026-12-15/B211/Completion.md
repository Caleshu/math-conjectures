# An obstruction to a fixed extra label

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G=C53 × D with 53 coprime to |D|, and let a homomorphism of the
exponent lattice into G be injective on T. Suppose its 211 images can
be enlarged by a single element to a set A of 212 points admitting a
translational tiling A+U=G with unique representations. Then the
projection of U onto C53 must be surjective. In particular a completion
of this kind is impossible when |U|<53.

Write q=|U|, so |D|=4q. For j in C53 denote the D slices of A and U
by A_j,U_j. The sums on nontrivial C53 characters of U are nonzero by
primality and 53 not dividing q. Thus all A_j have size four.

Suppose some U_j is empty. Fix a character χ of D. The coefficient
list u_j=Σ_{v in U_j}χ(v) consists of numbers in the cyclotomic field of
order |D|. If Σ_j u_j≠0, the list is nonconstant since it contains a
zero. For every nontrivial C53 character ψ this implies Σ ψ(j)u_j≠0,
since the minimal polynomial of a primitive 53rd root over that field
is still 1+X+...+X^52. Indeed the extension has degree 52 by the
cyclotomic degree formula and coprimality of the two orders.

For nontrivial χ with Σ_j u_j≠0, the Fourier transform of U at (ψ,χ)
is therefore nonzero for every ψ, including the trivial character.
Tiling implies Σ_{v in A_j}χ(v)=0 for every j by inversion in C53.
It follows for every j that the convolution of 1_(A_j) with the sum
of the U-slice indicators is constant on D. Its value is 4q/|D|=1.
Thus the projection of U to D has no repeats and gives a common tiling
complement for all 53 four-sets A_j.

Use any fixed A_j to partition D into four translates of this complement
and use their indices as residual colors. This separates the labels in
every other A_j and hence gives an additive index of size 53 with four
arbitrary residual colors. SpectralComplete.md rules this out.

In particular, for an independent U in a group G of order 212q with
q<53, the q points missed by h(T)+U cannot be a translate of U itself.
This conclusion controls a particular form of periodic packing.
General independent sets need not leave a translate of themselves.
