# An obstruction to a pairwise vector bound

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

The strict vector chromatic number of B_211 is exactly 211. This is
compatible with either ordinary chromatic number in the question.
In particular, a lower bound obtained just by requiring unit vectors with
constant edge inner product −1/(q−1) cannot certify 213 on any subgraph.

Let R be the 191 inputs in [211] other than the 20 primes >105. The latter
appear as independent exponent variables and occur nowhere else in [211].
First choose, with probability 209/315, the discrete logarithm modulo 211
to base 2 on R, with target Z/210. Otherwise choose the logarithm of
length 213 from Wang–Wang Appendix A, with target Z/213.
Both maps are additive in prime exponents and injective on R.
In the chosen cyclic group take a uniformly random nontrivial character,
and denote its value on label n by z_n. For distinct n,m in R,

    E(z_n conjugate(z_m)) = −(209/315)/209 − (106/315)/212 = −1/210.

For either choice the sum S over R has |S|≤20 pointwise. For the 210
case it is the negative sum of 19 unused phases. For the 213 case it is
the negative sum of 22 unused phases. For each frequency k=1,...,212,
two disjoint pairs of these 22 phases have circular separation at least
120 degrees. Each such pair contributes at most one to the magnitude.
The simple integer check in vector.py verifies all these assertions.

Choose 20 unit phases summing to −S, for instance ten identical pairs
symmetric around the direction of −S. Assign them by a uniformly random
permutation to the 20 independent remaining primes. This extends the
sample to a character χ of the whole exponent lattice. Its sum on T
is zero. For any fixed n in R the correlation with each new label is

    −E(z_n conjugate(S))/20 = −(1−190/210)/20 = −1/210.

For each new label, the zero sum and permutation symmetry now force
the correlations with all other new labels to be −1/210 as well.

Assign to x the unit vector χ(x) in the realification of the probability
space's complex L². This space can be finite dimensional since all choices
have finite support. Inner products on edges are −1/210 by construction.
The 211-clique gives the reverse bound by squaring the norm of a sum of
unit vectors. No assertion about integral or fractional colorings follows
from this construction.

Run python3 vector.py. The logarithm of length 213 is also an explicit
ordinary upper bound, checked here by recomputing every residue.
