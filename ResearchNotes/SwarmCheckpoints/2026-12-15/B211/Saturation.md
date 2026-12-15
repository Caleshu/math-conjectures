# Conditional densities relative to the known upper bound

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This applies to every proper 212-coloring of the exponent lattice, with no
period, phase or regularity assumption on that coloring. Write h for the
additive map to C213 in vector.py from the paper, restricted to T. It
uses every residue once except 101 and 202. The difference 101 is a unit.

Take any sequence of translated boxes whose shortest side tends to
infinity. Use a subsequence to take all joint frequencies of residues
g under h and colors c under the hypothetical coloring. Put u_c(g)
equal to 213 times the joint frequency, i.e. the conditional proportion
within residue g. Each residue has limiting proportion 1/213 since h(2)=1.
Write s_c=Σ_g u_c(g), so Σ_c s_c=213.

For each translate of T there is at most one point of color c. Average
over base points of fixed residue, using that translation by any fixed
vector has negligible boundary error. The result for every g is

    u_c(g)+u_c(g+101) ≥ s_c−1.                              (1)

Also 211s_c≤213 by summing over g. The positive excesses
e_c=max(0,s_c−1) add up to at least one, and each is at most 2/211.
Hence at least 106 of the 212 colors have positive excess. For each
of these colors the support of u_c meets every edge of the odd cycle
of step 101. It has size at least 107. Thus any coloring whose allowed
color lists depend just on these 213 residues must have at least
106 times 107 nonempty incidences, even just counting those colors.
If no other colors were used one could not have 211 distinct colors
in a translate. In particular lists of size at most 53 cannot suffice.

Delete any one residue g and pair the remaining 212 along the cycle.
By (1) we have u_c(g)≤s_c−106e_c. Consequently

    Σ_c max_g u_c(g) ≤ 213−106 = 107.

This bounds the upper fraction of agreement with the known construction
by 107/213, when the 212 colors are injected into its 213-color palette.

A stronger support bound uses a different fixed additive map to C213.
Swap the weight 30 at prime 109 with the omitted residue 202, leaving
everything else unchanged. This is legitimate because 109 occurs only
as a singleton. The new holes are 30 and 101, with difference 71.
Now (1) holds with 71 in place of 101, on 71 disjoint triangles.
Each positive-excess color occurs in at least two residues of each
triangle and hence at least 142 residues. At least 106 colors do so.
In particular no prescription of at most 70 allowable colors per residue
for this map can work. These two support conclusions hold simultaneously
for the same positive-excess colors, by taking a joint subsequence.

There is also a period consequence for this modified map. If the coloring
and the modified map both factor through a common finite quotient of order
213k then a color occurs at more than k points of the quotient. By the
support bound it occurs at ≥142 distinct points. But a color class has
size at most floor(213k/211) by the packing bound. Thus k≥141.
The common-factor hypothesis matters for this last assertion.

All checks on the additive weights can be obtained from python3 vector.py.
The estimates leave open a 212-coloring whose color distribution is
sufficiently spread across residues.
