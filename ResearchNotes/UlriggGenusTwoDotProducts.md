# Checks on Ulrigg's genus-two dot-product route

[Austin Ulrigg, arXiv:2612.12823v1, Section 5](https://arxiv.org/html/2612.12823v1#S5) isolates two possibilities for his dot-product construction in genus two: one toroidal attachment to a toroidal graph obtained by contracting one edge of a snark, or two toroidal attachments to a planar graph obtained by contracting two disjoint edges of a snark. The second, planar-core possibility is ruled out below for all such cores. The first, toroidal-core possibility remains open only for alternating attachments; this note also gives an exhaustive finite search for small alternating toroidal cores.

## Alternating toroidal cores: no candidate at orders 20 or 22

Take each of the girth-at-least-five cyclically 4-edge-connected snarks in the [House of Graphs catalogue](https://houseofgraphs.org/meta-directory/snarks): [six graphs at order 20](https://houseofgraphs.org/data/snarks/Generated_graphs.20.05.sn.cyc4.g6) and [twenty at order 22](https://houseofgraphs.org/data/snarks/Generated_graphs.22.05.sn.cyc4.g6). For each edge contract it and distinguish the two ends that came from each original endpoint. Require that the four darts alternate between the two original endpoints.

At the contracted vertex there is exactly one such cyclic order up to reversal. It suffices to enumerate one orientation there because reversing every local cyclic order reverses the orientation of the embedded surface. At each remaining vertex there are two cyclic orders. Trace the cycles of the face permutation and retain only genus-one rotations (Euler characteristic zero) with simple facial boundaries and no pair of distinct faces sharing more than one edge. These are necessary core properties in Lemma 2; the exact-cover checker below also checks all shared-vertex intersections. There are **no alternating candidates** in 47,185,920 rotations at order 20 or 692,060,160 at order 22.

Run the [standalone C checker](check_ulrigg_alternating_torus.c) as follows after downloading the two graph6 inputs above:

    cc -O3 -Wall check_ulrigg_alternating_torus.c -o check_ulrigg
    ./check_ulrigg < Generated_graphs.20.05.sn.cyc4.g6
    ./check_ulrigg < Generated_graphs.22.05.sn.cyc4.g6

SHA-256 hashes of the inputs, in that order:
- b80c7200e7f42c7c48813db421b96f73770d5addd9e9618667297891e23d789b
- 9c2521f020e5965c071c5f1190169aaad4db2d413a2d71f23c7cf56f823abfe3

This finite search alone does not exclude nonalternating toroidal cores or larger snarks; the nonalternating case is resolved separately below. It does not assume the toroidal attachment itself must be one of the small snarks.

## Two planar alternating contractions: an equivalent dual problem

Let $Y'$ be a proposed planar core in the two-contraction case, with both orders alternating. Its plane dual is simple: an edge has distinct faces on its two sides because the primal facial walks are cycles; parallel dual edges would mean two primal faces share more than one edge. Each contracted vertex corresponds to a facial four-cycle in the dual, with four different vertices since the primal faces are cycles.

Then the cubic expansion $Y$ is Tait colorable **if and only if** the dual has a proper four-coloring in which each of these two facial four-cycles sees exactly three colors. To see this, regard the colors as $\mathbb F_2^2$. A proper face coloring gives a nowhere-zero flow by taking differences across primal edges. Conversely on the sphere any such flow integrates to face colors: the sum around each dual face is zero by conservation, and dual facial boundaries generate all dual cycles. A Tait coloring of the cubic expansion contracts to such a nowhere-zero flow. At an alternating vertex the two opposite darts in the cyclic order will go to one new cubic vertex, so the color of the new edge must be their sum. It is nonzero exactly when the two dart colors differ; the sum on the other side then agrees by conservation. On a properly colored dual four-cycle, differences on opposite edges differ exactly when the four boundary colors sum to a nonzero element of $\mathbb F_2^2$, which is precisely the exactly-three-color condition. This argument applies at both vertices at once, also if they are adjacent in $Y'$.

This yields a concrete simultaneous four-color extension problem, solved by the counting argument below. Merely choosing opposite corner pairs that can be identified without creating loops does **not** prove it: enforcing a distinct color on the other opposite pair needs an additional constraint, and inserting both diagonals in a four-face is not generally planar.

## The two-attachment branch is impossible

**Theorem.** If contracting two disjoint edges of a bridgeless cubic graph produces a planar graph, the original graph is Tait colorable. In particular, the two-attachment branch of [Ulrigg §5](https://arxiv.org/html/2612.12823v1#S5) cannot occur for any choice of snarks. The one-attachment toroidal branch is not decided here.

**Proof.** Fix a plane embedding of the contracted core $G$. If at least one of its two degree-four vertices has a nonalternating cyclic order, restoring the original endpoint groups there is planar. Restoring at the other vertex makes at most one crossing, confined to a small disk. The result is bridgeless, so it is Tait colorable by the Four Color Theorem (zero crossings) or by Jaeger's theorem (one crossing; see [Edwards–Sanders–Seymour–Thomas, §2](https://web.math.princeton.edu/~pds/papers/cubxx/paper.pdf)).

It remains to handle two alternating orders. For a nowhere-zero flow with values in $K=\mathbb F_2^2$, at a degree-four vertex the multiplicity of each nonzero value is even. Classify its cyclic boundary patterns up to exchanging distinct values $A,B$ by
$2=AAAA$, $3\in\{AABB,ABBA\}$, $4=ABAB$.
Thus an alternating restoration has nonzero connector exactly in state 3. The labels also give the number of distinct colors on the corresponding dual four-face when it is a cycle. We show that a flow with states $(3,3)$ exists.

**One-vertex identity.** Let $J$ be any plane graph with only one degree-four vertex $v$ and all other vertices of degree two or three. If $N_i$ counts its nowhere-zero $K$-flows of state $i$ at $v$, then $2N_2-N_3+N_4=0$. To see this, fix distinct nonzero $A,B$ and cut out a small disk at $v$. For a prescribed pattern using only $A,B$, their subgraph pairs the four boundary points by paths: at every interior vertex it has degree zero or two. The paths lie in a disk, so point 1 pairs with 2 or 4, not 3. Switch $A,B$ on its path. This is an involution, preserving the subgraph, that exchanges the set of flows with pattern $AAAA$ or $ABAB$ with the set with pattern $BBAA$ or $BAAB$. With fixed $A,B$, the first two counts are $N_2/3$ and $N_4/6$. Each of the last two is the count for one of the two state-3 cyclic types divided by six, by global color symmetry; their sum is $N_3/6$. This proves the identity, also when a resolution has no flows.

**Two-vertex identity.** Write $p,q$ for the degree-four vertices of $G$, and $\Omega$ for all its nowhere-zero $K$-flows. It is nonempty: contraction preserves bridgelessness (an edge in a cycle either remains in a closed trail or becomes a loop), so a proper four-coloring of the loopless plane dual gives a flow. Denote the state at $v$ by $i_v$ and put $s=(2,-1,1)$, indexed by $2,3,4$. There are two adjacent pairings of the four darts at $q$. Replacing $q$ by two degree-two vertices for either pairing is planar and permits exactly those flows in which the two values in each pair agree. Counting over both smoothings gives multiplicity $m=(2,1,0)$. Alternatively, join the two replacement vertices by a connector. Both adjacent splits are planar, and each extends a flow uniquely when the two values in each pair differ (their sum is the connector). The split multiplicity is $n=(0,1,2)$. These local modifications do not change the cyclic data at $p$, even if $p,q$ are adjacent.

Apply the one-vertex identity at $p$ to all four plane graphs, assigning each smoothing weight $3/2$ and each split weight $1/2$. It gives $\sum_{\phi\in\Omega}s(i_p)w(i_q)=0$, where $w=(3m+n)/2=(3,2,1)$. Interchange $p,q$ and add. The resulting coefficients of the state-pair counts, in order $2,3,4$, are:

| | 2 | 3 | 4 |
|---|---:|---:|---:|
| 2 | 12 | 1 | 5 |
| 3 | 1 | -4 | 1 |
| 4 | 5 | 1 | 2 |

Their weighted sum is zero and the only negative coefficient is at $(3,3)$. Therefore at least $|\Omega|/5$ flows have that state pair. Each extends across both opposite-pair connectors with nonzero values, and at each restored cubic vertex the three values are distinct. This is a Tait coloring of the original graph. $\square$

For the two-quadrilateral formulation above, each dual flow corresponds to four labeled proper vertex colorings by translation. Consequently **at least one fifth** of those colorings use precisely three colors on both quadrilaterals, even when the quadrilaterals share vertices or an edge. As independent finite checks of the counting identity, a triangular prism with one side face triangulated gives 72 good labeled colorings out of 168 (adjacent quadrilaterals), and a cube with its four side faces triangulated gives 96 out of 168 (disjoint quadrilaterals). The proof does not depend on these checks.

This is an AI-assisted proof using a Kempe-switch counting argument and the established zero-/one-crossing theorems. It does not assume that a two-crossing drawing of an arbitrary cubic graph is colorable; the opposite-pair restorations are at two local vertices of a planar core. No priority claim is made.

## A toroidal core must have alternating attachments

**Proposition.** Let $Y$ be a bridgeless cubic graph. If $Y/uv$ has a polyhedral torus embedding and the two darts from each original endpoint are consecutive at the merged vertex, then $Y$ is Tait colorable.

**Proof.** Write $w$ for the contracted vertex and label its four darts $e_1,e_2,e_3,e_4$ cyclically, with original groups $\{e_1,e_2\}$ and $\{e_3,e_4\}$. Let $F_i$ be the face between $e_i$ and $e_{i+1\}$, with subscripts modulo four. All four faces are distinct because each facial boundary is a cycle. Opposite faces $F_1,F_3$ and $F_2,F_4$ share only $w$: they share no dart there, and sharing an edge away from $w$ as well as $w$ would violate polyhedrality.

Split $w$ in a disk, adding $uv$. The four affected faces remain disks with simple boundaries. Each neighboring face pair continues to meet in its original common edge, with the corresponding endpoint of that edge renamed. The formerly opposite pair $F_1,F_3$ is now disjoint; $F_2,F_4$ meet exactly in $uv$. Intersections with faces avoiding $w$ are unchanged. The restored embedding of $Y$ is therefore polyhedral.

For completeness, these intersection conditions imply representativity at least three. A simple closed curve meeting the graph only at one vertex lies otherwise in a single face and contracts there. If it meets the graph at two distinct vertices, its two open arcs lie either in the same face or in two faces containing both vertices. In the second case those faces intersect exactly in their common edge between the vertices, and their closed disks glued along that edge form a disk containing the curve. Curves disjoint from the graph also lie in a face. Thus none of these curves is essential. The toroidal representativity-three theorem of [Inoue et al.](https://arxiv.org/html/2505.07002#S1.SS1) gives a nowhere-zero four-flow; for a cubic graph this is a Tait coloring. This proves the proposition.

Consequently only the **alternating** one-attachment toroidal case in Ulrigg's route remains open. The argument is independent of girth and cyclic edge-connectivity restrictions. This is a scoped reduction, not a resolution of the genus-two question.

## Independent exact-cover search for the remaining toroidal case

The [exact-cover checker](check_ulrigg_core_cover.cjs) searches all three orders of the four contracted darts up to reversal, not just the alternating order. It completed the following **full catalogues in the indicated girth/connectivity class**, with no candidate in any order. At 24 vertices this supersedes an interrupted run of the earlier rotation scanner.

| Original order | House of Graphs graphs | Exact-cover nodes | Eligible induced-cycle records | Toroidal cores |
|---:|---:|---:|---:|---:|
| 20 | 6 | 9298 | 40592 | 0 |
| 22 | 20 | 40017 | 189720 | 0 |
| 24 | 38 | 113152 | 529910 | 0 |
| 26 | 280 | 1324573 | 6372264 | 0 |

Each input is the [catalogue's](https://houseofgraphs.org/meta-directory/snarks) `Generated_graphs.NN.05.sn.cyc4.g6`: cubic snarks of girth at least five and cyclic edge connectivity at least four. For 20 and 22 the input hashes are above. The SHA-256 for [order 24](https://houseofgraphs.org/data/snarks/Generated_graphs.24.05.sn.cyc4.g6) is `82f8250464445f40f8408b4ca6adc0efc96940261ed38efbff3c28f6078f38a0`. The SHA-256 for [order 26](https://houseofgraphs.org/data/snarks/Generated_graphs.26.05.sn.cyc4.g6) is `f7b1f3c023e21052e9a77820c68330f21d884dbe8d4af1f91d5986144ea9a0a6`. The same checker reports no core in the Petersen graph or either Blanuša snark (run with `--test`). To check a catalogue, run `node check_ulrigg_core_cover.cjs < Generated_graphs.NN.05.sn.cyc4.g6`; append the argument `0` to limit that invocation to alternating rotations.

**Why the finite search is complete.** A facial cycle of a polyhedral core is induced. If it has a chord, at least one endpoint is cubic because the core has only one degree-four vertex. At a cubic endpoint both faces incident to the chord use an edge of the cycle. At a possible degree-four endpoint, the two edges of the cycle are consecutive in its rotation, and at least one of the two faces incident to the chord uses a cycle edge there too. The same chord-side face then shares two different edges with the original face, a contradiction. For each contraction and fixed order, enumerate induced cycles whose local angles are valid. A valid embedding uses every incident angle once, so its faces are among the exact covers of those angles. Conversely, the cover prescribes a single circular link at every vertex and two faces per edge. Gluing the selected cycle disks gives a connected closed surface; the checker requires $F=E-V$, opposite traversals on each common edge after orienting faces, and that any two faces are disjoint or intersect in exactly one vertex or one edge. These tests give exactly a polyhedral torus embedding. The catalogue restriction is essential: this is not a proof for all orders or for all bridgeless non-Tait-colorable cubic graphs.
