# A triple becoming a progression modulo an involution

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue Triangle.md. Suppose u=2a−b has order two, write τ=u and
B={0,a,2a+τ}. This applies in either phase case when |T|≥106, with
T=⟨a,τ⟩. The argument uses the contacts (2) of Triangle.md.

Pass to the quotient by τ and consider the cycles in direction a
there, all of common length n=|T|/2≥53. Think of each projected
position as a column of two sites. Call it full, single or empty
according to its number of sites in A. All arguments about consecutive
columns use local coordinates, so a twisted lift after one full
cycle has no effect.

Neighboring columns cannot both be occupied, as a and a+τ are both
forbidden differences. At distance two, two occupied columns must
both be singles with the actual sites differing by 2a, since 2a+τ
is forbidden. Every cycle has an occupied column by maximality.
Let s be the number of single columns and F the number of full
columns. Then 2F+s=210. Start by charging a spacing of three to
each occupied column in its cycle. Each gap of two saves one
and it must be between singles. Even if the number of gaps of two
is s this gives

    m/2 ≥ 3F+2s = 315+s/2.

Thus s≤6, excluding a whole cycle of singles at gaps of two.
Group singles into maximal runs with successive gaps of two, and
write r for the number of these runs. A single not in such contact
could be made full, contrary to maximality. Thus each run has at
least two singles. There are s−r gaps of two. With E the total
excess over three of the longer gaps, we have

    m/2 = 315+s/2+r+E.

If s=0, holes occur in at most two consecutive empty columns
following the three columns covered by each full one. Three
consecutive completely vacant columns in the packing would
permit insertion of a translate of B. Thus V is covered by the
two translates A+3a and A+4a, impossible by (1) of Triangle.md.

Otherwise s is positive and even. The only possibilities are one
run of two with E≤1, or one run of four with E=0. Translate
coordinates for the run to put its A sites at 0,2a,...,2(s−1)a.
The holes in the 2s+1 columns from 0 to 2s are exactly

    τ,   a+τ,3a+τ,...,(2s−1)a+τ,   2s a.

In particular for the run of four there are no two holes at
difference 2a+τ. Indeed all the odd columns have their holes
on the same of the two lifts, and there is no even hole at
distance two from an endpoint. This contradicts (2) of Triangle.md.
The same argument excludes a run of two with E=0.

For a run of two with E=1 we have m=636. There is one other hole
column, entirely vacant in the packing, coming from a single gap
of four. To provide a pair at difference 2a+τ this column must be
in the same cycle as the run and at index −1 or 5. These are the
only indices outside 0,...,4 two steps away from one of 0,1,3,4.
The gap of four therefore immediately precedes or follows the run.
All other cycles have all spacings three. In the special cycle there
is one spacing two and one spacing four, so n is divisible by three.

Thus the projection G→C3 distinguishes B. In the notation of the
phase case in Triangle.md, |H|=212 and K is the projection of T to H,
of order 2n/3≥53 since it divides 212 and n≥53. In every other
T-coset all the elements of A have the same phase. In the special
coset all but one have the same phase, because the consecutive gaps
of two and four together change phase by zero and the singleton
between them has just one site. There are between |K|−2 and |K|
labels over each K coset by the phase count in Triangle.md. This
contradicts TriangleSingle.md, proving the exclusion.
