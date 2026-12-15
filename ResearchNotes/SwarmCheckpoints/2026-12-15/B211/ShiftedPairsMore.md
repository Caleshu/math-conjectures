# Further restrictions on a shifted pair index

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the hypotheses, normalization and profiles of ShiftedPairs.md.
Here d has order 106 so take it equal to one. We exclude any profile
with all counts at most two, and profile I whenever the parity
A=a mod 2 lifts to an integer homomorphism W taking only 0,1 on T.

## All counts at most two

There are 105 pairs of labels with the same a-index and one singleton.
For each edge between successive double positions, saturation holds
by averaging, for any mean of f. Therefore the sums of the two
translates of g=(−1)^f at each pair agree as functions at every
translate, because the doubles form one path. Use the invariant
measure of ShiftedPairs.md. At every character χ in the support of
the spectral measure of g the sums χ(t_i)+χ(t_j) on these pairs
have some common value s. This follows by applying the spectral
identity for the mean square of the difference of the two sums.

If s=0, the semicircle bit of χ flips on every pair difference,
giving the coloring prohibited by Pairs.md. If s≠0 the unordered
pair of phases with this sum is unique. Suppose the phases differ.
There are seven or eight of the powers 2^j, 0≤j≤7, among the
paired labels. Some three consecutive powers occur, forcing
χ(t_2)=1 since there are only two phases and they are not opposite.
Thus the phase pair is {1,v} with v≠±1. Each prime occurring as
a factor of any paired label has one of these phases. If the prime
itself is exceptional, use twice the prime, which is also a label
since the prime occurs as a factor of a larger paired label.

No paired label contains two factors of phase v, with multiplicity.
Their product would have phase v², so it must be the unique singleton.
But then twice the product would also be a label and have phase v²,
impossible. The parity of the number of such factors is consequently
an additive bit splitting all 105 pairs, again impossible by Pairs.md.

Thus the two phases coincide in every pair at every spectral character.
The mean squares give equality of the g-translates in each pair
almost surely, simultaneously at all translates. The actual bit b
must then flip on every pair difference, contradicting Pairs.md.

## An integer lift in profile I

Suppose the path of singleton and triple columns has at least one
triple, since otherwise the preceding case applies. Its two neighbors
are singletons. Thus p=1/2 and every edge with count sum four is
saturated. Here p is the mean of f. For the four centered indicators
U_s of ShiftedPairs.md use P_z for the sum of translations of
uncorrected column z. On every saturated edge

    P_(z+1) U_0 + P_z U_1=0.

A triple z between singletons with label vectors v_−,v_+ gives
zero means as before and

    DU_0=U_1,     EU_1=U_0,
    D=−τ_(−v_−) P_z,     E=−τ_(−v_+) P_z.

Both operators have the same multiplier modulus and their product is
one on the spectral support. Thus they are isometries and inverses on
the generated translation subspace. As in ShiftedPairs.md, iterating
D in both directions gives genuine residual colors R(x,k) for all
integer k. On every saturated edge the displayed equation holds at
every level with U_s at level k on z+1 and at level k+1 on z,
for s either zero or one. On each of the two unsaturated edges the
combined size is three. The initial expression P_(z+1)U_0+P_z U_1
is −3 or 1 by lack of repeated corrected colors. Hence D^k of it has
mean zero and second moment three, so is still −3 or 1 by the
congruence argument. Again this works for both s.

If W lifts A with values 0,1, then Y=(a−W)/2 modulo 53 is additive
and joins each even column to the next odd one. Color by

    (Y(x), R(x,−W(x))).

The odd label now uses the lower level in each edge equation.
Thus every Y-column has distinct residuals, a contradiction by
SpectralComplete.md. In particular any least prime q of odd a-value
must be at most 13 by the marked-factor count used before.

## A sign shift on all of L

In either step order 106 or 53, the case f(x) itself additive modulo
two, up to a constant, also fails. Express g=(a,f) as a homomorphism
to C106 × C2 after removing a constant. Put e=(d,1). On g⁻¹({0,e})
the corrected index takes just one value after a suitable translation
of the two selected fibers. More explicitly, use the fibers (0,1)
and (d,0) so both correct to d, and translate. If g is onto this
contradicts TwoFibers.md since b would give a bipartition.

If its image has size at most 106, each occupied fiber holds at most
two labels. If e is in the image then each pair of image positions
separated by e has total occupancy at most two, by translating either
orientation of the two selected fibers appropriately. More generally
choose a base with f-value one minus the starting fiber's bit, possible
as e is in the image. Summing over positions gives at most 106 labels,
impossible. Otherwise the image must have size 106 and its projection
index gives the forbidden pair coloring using b. A constant bit on
all of L is covered directly by Pairs.md.

The open shifted cases include profile I with a small odd-valued prime,
and the order-53 step with arbitrary binary shifts. This restricted
analysis does not reduce an arbitrary coloring to a shifted pair index.
