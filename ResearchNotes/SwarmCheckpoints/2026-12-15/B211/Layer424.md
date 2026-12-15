# A single layer on 46 axes

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Fix the exponent of any one of the 20 primes q above 105 through
211 and leave all other exponents free. In every proper 212-coloring
of the whole lattice the following hold on every such layer.

* Any prediction using an arbitrary function on a quotient of the
  free lattice of order at most 424 has upper agreement at most
  1−1/216 on boxes with minimum side tending to infinity.
* The layer cannot have a common period subgroup of index below 630.

This allows both the quotient and the prediction to depend on the
layer. The other layers are unrestricted. The input about additive
maps is the nonexistence of the 211- and 212-valued injections,
and of two-point packings at orders 423 and 424, from Period.md.
These are statements about a single independent set in a finite
quotient, as is clear from the two-point and progression arguments
there. At order 422 a two-point packing with 211 labels would tile,
giving the forbidden 211-coloring by translation.

Let S consist of the 210 remaining labels after dropping the prime q.
Write M for the free lattice. It contains all of S. Denote the chosen
layer by layer 0, the next by layer 1. The translates x+S are
rainbow on each, as are x−S. The vertex at x in layer 1 is adjacent
to all of x+S on layer 0.

## Two predicted residues of one color

Let the quotient be H of order m≤424. Suppose S projects injectively
to A⊂H. Use a subsequence of boxes giving simultaneous limiting
conditional frequencies on each residue in both layers. Since all
fixed boundary shifts are negligible and the residues have equal
asymptotic frequencies, the clique inequalities hold for these
conditional frequencies. In particular the frequency v_c(x) of
color c at residue x on layer 1 sums to at most one on every
translate of −A. Write f_c for the unconditional layer-1 frequency,
so Σ_x v_c(x)=m f_c≤m/210.

Suppose two distinct residues z,z+d on layer 0 are predicted to
have the same color c, and d is outside A−A. Let γ_0,γ_1 be their
conditional prediction errors. The sets Z=z−A and Z+d are disjoint
and each has size 210, so 420≤m≤424. On them v_c is bounded above
by γ_0 and γ_1 respectively by the cross-layer edges. Put

    V=H ∖ (Z ∪ (Z+d)),        b=|V|=m−420.

There are no v,v+d in V. Otherwise adjoining one new label to A
at the appropriate position would yield two disjoint translates
of the enlarged set by 0,d. More explicitly, take the q weight
to be z−v, so that the corresponding additions to Z,Z+d are v,v+d.
The q axis was unused by S. This contradicts the two-point packing
exclusions above or the order bound if m<422.

It follows that V⊂Z+2d and V⊂Z−d. For instance v−d, v+d are
outside V, and v−d∈Z or v+d∈Z+d would each contradict v∈V.
Now Z+2d is disjoint from Z+d and contains 210−b points of Z,
while Z−d is disjoint from Z and contains 210−b points of Z+d.
Use Σ v_c≤1 on each of those two translates, and the separate
error bounds on the rest. Averaging gives

    m f_c ≤ 1 + (m−210)(γ_0+γ_1)/2.                          (1)

When m=420 we may instead use m f_c≤210(γ_0+γ_1) directly.

In particular if the predicted pair is entirely correct its color
has frequency at most 1/m on the next layer, regardless of any
periodicity there.

## Prediction error

Suppose the total error on the chosen layer along this subsequence
is ε<1/216. The sum of the conditional errors over all residues is
mε<2. If S were not injective in H, the nonzero difference of two
labels with equal image would always give the same prediction at
its two ends. The proper coloring would give ε≥1/2. Thus S is
injective and we may apply the preceding argument.

Call a predicted color bad if two different residues assigned to it
have difference in A−A. Their conditional errors sum to at least
one, so there is at most one bad color. Any predicted color occurs
on fewer than four residues, since on the chosen layer its true
frequency is at most 1/210 and m/210+mε<4. A good color occurs
on at most floor(m/210) residues by packing. Here and below the
number of predicted colors may be less than 212.

For m≤215 there is no bad color since mε<1. The prediction would
need m different colors, giving m≤212. At m=211,212 the free
projection can be extended to the q axis using an unused value,
a forbidden additive injection. At m=210 each predicted residue
color has v_c bounded throughout H by that residue's conditional
error, since Z=H. The at most two unused colors together have
frequency at most 2/210 in layer 1. This requires
210ε≥1−2/210, contradicting ε<1/216. Orders below 210 are too
small for injectivity. For 216≤m≤419 one bad color of size at
most three and 211 other colors of size at most one cannot suffice.

For 420≤m≤424 write l for the number of good colors predicted
on pairs. We have l≥m−214 even if there is a bad color. If there
is none then l≥m−212. Let E be the sum of conditional errors
on the l pairs. Since the other 212−l colors each have layer-1
frequency at most 1/210, summing (1) gives

    m(l−2)/210 ≤ l + (m−210)E/2,
    E ≥ (l−2m/(m−210))/105 ≥ (l−4)/105.

This exceeds one, leaving no room for a bad color. For m≥421,
E≥(m−216)/105>m/216, impossible. For m=420 the direct version
of (1) gives E≥420(l−2)/210²≥420·206/210²>420/216.
This proves the error bound by choosing a subsequence attaining
the upper agreement.

Finally an exact common period of index 425 through 629 is also
impossible. Each color would occupy at most two residues by
disjointness of its 210-point translates, giving at most 424 in
all. This proves the second assertion.
