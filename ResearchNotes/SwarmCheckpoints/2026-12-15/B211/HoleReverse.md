# Forward and reverse missing colors determine one another

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This argument works on the whole lattice with no periodicity
assumption, including for two different colorings. It gives a
shorter proof of one result in HolePalette.md.

For any integral Laurent polynomial P in translations on Z^d and any
bounded integer function f,

    P f=0  if and only if  P* f=0,

where the adjoint replaces each translation by its negative.

To prove the forward direction let b=P* f. Then P b=0 by commutation.
Use the weights w(x)=exp(−ε|x|₁) for ε>0, and write P=Σ_z p_z T^z.
Changing variables in the absolutely convergent sums gives

    Σ_x w(x) b(x)²
     = Σ_y f(y) Σ_z p_z [w(y+z)−w(y)] b(y+z)
     ≤ ‖f‖∞ Σ_z |p_z| (exp(ε|z|₁)−1) Σ_x w(x)|b(x)|.

The coefficient tends to zero, while b²≥|b| by integrality.
Taking ε small forces b=0. The converse is identical. The argument
also proves ker P^j=ker P on bounded integer functions for every
j≥1. Indeed if P² f=0 then g=P f lies in ker P*, and the same
weighted estimate with P and P* exchanged forces g=0. Iterate.

## Application

Let P sum translations by the 211 labels. For any two proper
212-colorings and any palette events of the same size, their
forward missing indicators agree if and only if the corresponding
reverse indicators agree. Indeed by (1) of HolePalette.md their
difference is −P times the difference of the ordinary indicators,
and the reverse formula uses P*. This also gives the equivalence
of all translation or color-permutation symmetries on H_+ and H_−.
Every integral convolution relation among indicators of H_+ persists
for H_−, by applying the same argument to the corresponding combination
of indicators of C, subtracting a rational constant if necessary
and clearing denominators.

There is even a finite local rule for computing the reverse missing
color from the forward one. Otherwise for each box radius there would
be two proper colorings with all forward values agreeing in the box
and different reverse values at the origin. By diagonal extraction
on the countable lattice two limiting colorings would contradict the
equivalence above. The argument proves existence of a rule without
an efficient bound on its radius.

## A quotient of order 212 for H

By HolePalette.md any entire missing-color period quotient of order at
most 422 has order 212. Suppose it exists and call the quotient map
h:L→G. Rename the colors so that H_+(x)=h(x), which is possible
because each color occurs once among the phases. The reverse missing
colors then have the form H_−(x)=h(x)+r for a fixed r in G. Indeed
each translation permutes H_+ by addition of the corresponding
phase, and hence does the same to H_−.

Write A for the multiplicity function of h on the 211 labels.
Since P* b_+=P b_− for each color's missing indicators, we have

    A(z)=A(−r−z)

by counting the possible label shifts at any center. The center
of this reflection exists in G, since an involution of the labels'
multiset with odd total multiplicity has a fixed phase. Translating
the labels by a common lattice vector and relabeling colors lets us
use a centered histogram. None of this forces the ordinary coloring
to be a function on G.
