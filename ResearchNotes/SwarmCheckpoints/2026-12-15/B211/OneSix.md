# A period restriction on a single dense independent set

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let U be independent in the full exponent lattice and have upper
box density at least 1/212. It cannot be invariant under a subgroup
of index at most 212 on the first six prime axes. No other colors,
and no period on later axes, are needed for this assertion. In
particular it excludes all 212-colorings in which these six-axis
translations act by any permutations, even with multiple orbits.

Use the notation of SixAxes.md. On the first six axes quotient
by the assumed period subgroup to get H of size m. Write B for
the 100 smooth labels, B_p for the cofactor block of each remaining
prime p, with sizes b_p summing to 111. We may assume that U is
nonempty. The projection A of B must be injective, so m≥100.
As proved in SixAxes.md, A−A=H throughout the possible range.
Thus on each layer y of the remaining axes U is either empty or a
single coset of the period subgroup. Write P(y) for its presence
indicator and z_y for its location in H when present. Define

    W P(y)=Σ_p b_p P(y+e_p).

The sets of base positions in H producing a hit are z_y−A and
z_(y+e_p)−h(B_p) when the appropriate layers are present. They are
pairwise disjoint. In particular

    100 P + W P ≤ m.                                        (1)

Take a sequence of growing boxes attaining the density assumption
and a subsequence with convergence of the finitely many pattern
averages used here. The average δ of P on the outer-axis boxes is
at least m/212, since each present layer has density 1/m with
uniformly vanishing boundary errors. Use angle brackets for averages.
All fixed translates have the same average. For any binary indicator
F of mean a the intersection with a translate has mean at least 2a−1.

### Indices 100 through 111

Since b_17=12, we have P+P_17≤1 with subscript 17 meaning shift
by e_17. Thus δ≤1/2, excluding 107 through 111. Put Q=P+P_17.
On Q=1 the sum of two copies of (1) requires W(1−Q)≥211−2m.
Taking averages gives

    (211−2m)·2m ≤111(212−2m),

which fails for 100 through 104. At 105 each present Q requires
at least one absent Q among just 41 neighbors, impossible since
210>41·2. At m=106 the map on B is already impossible by the
68-label check smooth106 in period.py.

### Index 112

Let α and β be the frequencies of P=P_17=1 and P=P_17=0. We have
β=α−(2δ−1). Multiplying (1) by P and averaging gives

    12 α +99(2δ−1) ≤ 12δ,

so α≤13/212. But when P=P_17=1, every other neighbor P_p is zero
by (1). At the shifted base y+e_17, (1) bounds the total weight
of present neighbors by 12. Thus the weight of p≠17 for which
P_p=P_(p,17)=0 is at least 99−12=87, with the double subscript
meaning both shifts. Averaging now requires

    87 α ≤99 β,    hence 12 α ≥99(2δ−1) ≥99·12/212,

a contradiction.

### Larger indices

For 113≤m≤209 a present layer needs weight at least 211−m of
absent neighbors. Averaging requires m(211−m)≤111(212−m), false
on that interval. For 210 the unweighted count again gives the
contradiction 210≤41·2. For 211 or 212 the union bound gives a
layer with P=1 simultaneously at all 42 positions, since δ≥211/212.
At this layer the disjointness before (1) gives an additive injection
on all 211 labels into H. Assign each outer prime the shift
z_y−z_(y+e_p) in H and keep the given map on the first six.
These injections are excluded by the direct checks in SixAxes.md.

### Color actions

If translations along the six small primes act by color permutations,
the stabilizer of any fixed color is a subgroup of index equal to
the size of its orbit, at most 212. This subgroup preserves the whole
color class. At least one color has upper box density at least 1/212,
contradicting the theorem. More generally, it suffices that each
color has its own period subgroup on those axes of index at most
212. No common period subgroup of that index is required.

For the finite ingredients use coreindex.cpp as in SixAxes.md,
the additive test ../direct.cpp in the same note, and the direct
order-106 check in period.py. No further searches are used.
