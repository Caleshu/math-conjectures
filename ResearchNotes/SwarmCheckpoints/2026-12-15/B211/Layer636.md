# Predicting one layer from fewer than 840 residues

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Fix the exponent of any one prime q with 105<q≤211, leaving all
46 other prime exponents free. Let C be any proper 212-coloring
on the full exponent lattice. The following applies to each such
layer individually, without any periodicity or rule on the others.

**Theorem.** Any prediction of C on this layer by a function on
a quotient of the free lattice of order m≤839 has upper agreement
at most 1−1/4000 along boxes with minimum side tending to infinity.
In particular, even one layer cannot have a common period subgroup
of index below 840.

The proof uses Layer424.md and the three-point bound in Triangle.md
with its four companion notes, including the finite inputs there.
It does not bound the period of arbitrary colorings from above.
One may exchange the free prime 211 with the fixed q, since each is
represented only by its basis vector among the 211 labels. Thus
the remaining labels S can be taken as 1,...,210.

Suppose to the contrary that the prediction has limiting error
ε<1/4000 on a subsequence. We may assume m≥425 by Layer424.md.
Use the same conditional frequencies as in that proof, after a
further subsequence. Denote the chosen layer by 0 and the next
one by 1. Write A for the image of −S in the quotient G.
If two labels had equal image we would have ε≥1/2 by shifting
by their difference in the chosen layer. Thus |A|=210.
The sum of the conditional errors over all residues is mε<1.
Two different residues with difference in A−A cannot have the
same prediction because their conditional errors would sum to at
least one.

For each color let B be the set of residues predicting this color.
Then A+B has unique representations. Hence |B|≤floor(m/210).
As there are at most 212 colors this leaves only 630≤m≤636 and
requires at least l≥m−424≥206 colors with |B|=3.

For such a color write c(x) for its conditional frequency on
layer 1 at x in G. We have

    Σ_(x in A+t) c(x) ≤ 1         for every t in G

by the reflected cliques on layer 1. On each translate A+z with z
in B, the value of c at every site is at most the conditional
prediction error at z by the edges between layers 0 and 1. Thus

    Σ_(x in G) c(x) ≤ 14/5 + 210 γ_B,

where γ_B denotes the sum of the conditional errors over B.
Indeed on the complement of A+B we may apply Triangle.md to the
restriction of c when m≥633. At m≤632 that complement has at most
two elements, giving the bound directly.

For each of the other 212−l colors the conditional frequencies
sum to at most m/210 by averaging the same clique inequality over t.
Adding over all colors therefore yields

    m ≤ (14/5)l + 210 mε + (212−l)m/210,
    210 mε ≥ m(l−2)/210 − (14/5)l ≥ l/5−6 ≥ 35.2.

But 210·636/4000=33.39. This contradiction proves the theorem.
