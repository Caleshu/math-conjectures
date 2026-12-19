# Checks on Ulrigg's genus-two dot-product route

[Austin Ulrigg, arXiv:2612.12823v1, Section 5](https://arxiv.org/html/2612.12823v1#S5) isolates two possibilities for his dot-product construction in genus two: one toroidal attachment to a toroidal graph obtained by contracting one edge of a snark, or two toroidal attachments to a planar graph obtained by contracting two disjoint edges of a snark. Neither possibility is settled here. This note gives an exhaustive finite search for alternating toroidal cores and an exact coloring reformulation for the planar case.

## Alternating toroidal cores: no candidate at orders 20 or 22

Take each of the girth-at-least-five cyclically 4-edge-connected snarks in the [House of Graphs catalogue](https://houseofgraphs.org/meta-directory/snarks): [six graphs at order 20](https://houseofgraphs.org/data/snarks/Generated_graphs.20.05.sn.cyc4.g6) and [twenty at order 22](https://houseofgraphs.org/data/snarks/Generated_graphs.22.05.sn.cyc4.g6). For each edge contract it and distinguish the two ends that came from each original endpoint. Require that the four darts alternate between the two original endpoints.

At the contracted vertex there is exactly one such cyclic order up to reversal. It suffices to enumerate one orientation there because reversing every local cyclic order reverses the orientation of the embedded surface. At each remaining vertex there are two cyclic orders. Trace the cycles of the face permutation and retain only genus-one rotations (Euler characteristic zero) with simple facial boundaries and no pair of distinct faces sharing more than one edge. These are exactly the needed core properties in Lemma 2. There are **no alternating candidates** in 47,185,920 rotations at order 20 or 692,060,160 at order 22.

Run the [standalone C checker](check_ulrigg_alternating_torus.c) as follows after downloading the two graph6 inputs above:

    cc -O3 -Wall check_ulrigg_alternating_torus.c -o check_ulrigg
    ./check_ulrigg < Generated_graphs.20.05.sn.cyc4.g6
    ./check_ulrigg < Generated_graphs.22.05.sn.cyc4.g6

SHA-256 hashes of the inputs, in that order:
- b80c7200e7f42c7c48813db421b96f73770d5addd9e9618667297891e23d789b
- 9c2521f020e5965c071c5f1190169aaad4db2d413a2d71f23c7cf56f823abfe3

This search does not exclude nonalternating toroidal cores or larger snarks. It does not assume the toroidal attachment itself must be one of the small snarks.

## Two planar alternating contractions: an equivalent dual problem

Let $Y'$ be a proposed planar core in the two-contraction case, with both orders alternating. Its plane dual is simple: an edge has distinct faces on its two sides because the primal facial walks are cycles; parallel dual edges would mean two primal faces share more than one edge. Each contracted vertex corresponds to a facial four-cycle in the dual, with four different vertices since the primal faces are cycles.

Then the cubic expansion $Y$ is Tait colorable **if and only if** the dual has a proper four-coloring in which each of these two facial four-cycles sees exactly three colors. To see this, regard the colors as $\mathbb F_2^2$. A proper face coloring gives a nowhere-zero flow by taking differences across primal edges. Conversely on the sphere any such flow integrates to face colors: the sum around each dual face is zero by conservation, and dual facial boundaries generate all dual cycles. A Tait coloring of the cubic expansion contracts to such a nowhere-zero flow. At an alternating vertex the two opposite darts in the cyclic order will go to one new cubic vertex, so the color of the new edge must be their sum. It is nonzero exactly when the two dart colors differ; the sum on the other side then agrees by conservation. On a properly colored dual four-cycle, differences on opposite edges differ exactly when the four boundary colors sum to a nonzero element of $\mathbb F_2^2$, which is precisely the exactly-three-color condition. This argument applies at both vertices at once, also if they are adjacent in $Y'$.

This leaves a concrete simultaneous four-color extension problem. Merely choosing opposite corner pairs that can be identified without creating loops does **not** prove it: enforcing a distinct color on the other opposite pair needs an additional constraint, and inserting both diagonals in a four-face is not generally planar.
