# A uniform error bound for predictions on a single layer

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Free the exponents of the primes up to any prime P from 67 through
103 and fix the remaining exponents. On this layer of any proper
212-coloring, no function of a finite quotient of order at most 212
can predict the colors with upper box agreement exceeding

    1−103/30625 < 1−1/300.

The prediction need not be additive, injective or proper. The layer,
quotient and prediction may be chosen separately. This is a restriction
on every possible coloring. It does not require a related prescription
on any neighboring layer.

As in EveryLayer.md let k be the number of remaining size-two blocks,
r=20+2k, s=211−r, so 175≤s≤191. Let B be the s labels on the free
axes. Use the clique inequalities and direct additive check from
EveryLayer.md. All frequencies can be taken along a joint subsequence
of boxes realizing the proposed agreement, with boundary errors
vanishing on all needed fixed shifts. Write ε for the error fraction.

If the predictor uses only m≤210 colors, the same m colors have total
frequency at least 1−ε in this layer. At each neighboring layer any
one color has frequency at most 1/s by the s-point clique. Thus the
same palette has frequency at least 1−(212−m)/s on every neighbor.
Counting all occurrences in a translated 211-label clique gives

    s(1−ε)+r(1−(212−m)/s) ≤ m.

It follows that ε≥(s−2r)/s²≥103/30625, the minimum at s=175.
This part does not require a quotient.

Now let H be the image of the quotient homomorphism h, of order m
equal to 211 or 212. If two members of B coincide in H, the predictor
agrees at points related by their nonzero difference, so at most one
of each such pair is predicted correctly. Hence ε≥1/2. Otherwise
h(B)−h(B)=H by size. If the predictor gives the same color on two
distinct residues, choose a difference of B linking them. The
conditional errors within those two residues must sum to at least
one by the same pairing. This gives ε≥1/m>103/30625.

It remains to treat an injective predictor on H with h(B) distinct.
Write z_c for the predicted position of a predicted color c, and γ_c
for the conditional error within it. The sum of the γ_c is m ε.
For each outer pair prime q and each residue u, let p_(q,c)(u) be
the conditional frequency of color c on residue u in the neighboring
layer shifted by e_q. As in EveryLayer.md put this amount of weight
on the edge

    {z_c−u,z_c−u+h(t_2)}.

For every vertex of h(B) the incident weight, summed over q, is at
most γ_c. Indeed at the corresponding base residue, the member of B
giving the prediction c is correct with conditional probability
1−γ_c and no other point in that clique can have c when it is
correct. At any other vertex the incident weight is at most one.

On the vertices outside h(B) the induced edges are paths, and their
matching number is at most k−1, as in EveryLayer.md. If k=0 the
projection would already extend to an additive injection, impossible.
For k≥1 the total weight is at most k−1+s γ_c, counting edges on
these paths and charging every other edge to at least one endpoint
in h(B). On summing over the m predicted colors the total weight
is at least m k(1−(212−m)/s) since any omitted color on a neighbor
has frequency at most 1/s. Therefore

    ε ≥ (1−k(212−m)/s)/s ≥ (1−8/175)/191 > 103/30625.

This finishes the proof. The estimate can be taken uniformly over
the predictors on growing boxes: there are finitely many subgroups
of these bounded indices in a fixed finite rank, finitely many
assignments to their cosets, and the proof uses only fixed finite
shifts with uniform boundary errors. Hence layer locations and
predictors may vary with the boxes as well.
