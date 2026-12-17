# A triangle reduction and the limits of three-edge-cut gluing

**Status: partial progress, not a solution.** This note concerns ordinary proper conflict-free five-coloring in the degree-four case of [Caro, Petruševski and Škrekovski, Conjecture 6.4](https://arxiv.org/html/2203.01088#S6.Thmconjecture4). It extends the [minimum-counterexample reductions](PCFMinimumCounterexample.md). The three-edge-cut reduction here was derived independently; [aadrianvv's November write-up](https://github.com/aadrianvv/solved-conjectures/blob/e273a13686582651524a9e19ad5a0ecebce8cd8e/research/2026-11-25-target-shortlist/03-conflict-free-colouring.md) already reports the reduction and proves 3-connectivity. The two-vertex argument in the final section follows that earlier source. AI-assisted derivation and checking; no priority claim.

## A triangle with three degree-three vertices is reducible

Delete the triangle in a minimum-order counterexample and color the remaining graph by minimality. Each triangle vertex has exactly one external neighbor. If those neighbors are distinct, give each triangle vertex a list of colors excluding its external neighbor's color and that neighbor's at most one bad addition color. Each list has at least three colors, so the three triangle vertices can get distinct colors. Each then sees two distinct triangle-neighbor colors and a third color, which cannot eliminate both singletons.

If two external neighbors coincide at x, give their two triangle vertices distinct colors other than x's color. In the graph after deletion, x has at most two neighbors. The only possible way these two distinct new colors could leave no singleton is if the existing two neighbor colors are distinct and the new unordered pair equals them. Avoid that one pair. The third triangle vertex has a list of size at least three, since its external neighbor is different, and can avoid the first two colors. If all three share x, use any three distinct colors other than x's. At x there is at most one old neighbor, so at least two new colors remain singletons. This extends the coloring in every case.

## Exact gluing test for fixed shore colorings across three matching edges

Let A_i and B_i be the colors of the left and right endpoints of crossing edge i. Let a_i and b_i be the respective bad addition colors if defined. Right colors index rows and left colors index columns of a five-by-five matrix. Forbid (B_i,A_i), (B_i,a_i), and (b_i,A_i), omitting undefined entries. Keeping the left coloring fixed, a relabeling of the right coloring is valid exactly when the allowed cells have a perfect matching. By Hall, the obstruction is an entirely forbidden r-by-(6-r) rectangle for some r from 1 to 5.

Call the colors appearing at the endpoints principal on their respective shores. If both shores have the same number of principal colors:

- **One each:** all forbidden cells lie in the principal row or principal column. Neither line has more than four forbidden cells.
- **Two each:** no row or column is full; a principal row has at most two exclusions among the three outside columns, because its color occurs at most twice. A 2-by-4 forbidden rectangle would require two principal rows and at least four forbidden cells outside the principal columns, but there are at most three such cells. Transpose for 4-by-2. A 3-by-3 rectangle would contain an outside row and column whose intersection is allowed.
- **Three each:** no line is full, and two rows have at most four entries contributed by their principal-row exclusions and three by the bad-right-color terms, so no 2-by-4 rectangle exists. Transpose for 4-by-2. A 3-by-3 forbidden rectangle must use all nine contributions, including the three properness exclusions, and therefore is exactly the principal block. Normalize A_i=B_i=i (i=0,1,2). The off-diagonal cells are (i,a_i) and (b_i,i). Covering the six cells without overlap forces both i↦a_i and i↦b_i to be fixed-point-free permutations, and then these two 3-cycles must be the same (the opposite orientations overlap). Conversely each common orientation forbids the whole block.

For mixed counts, orient the cut so the left has fewer principal colors. If it has just one, the only possible obstruction is a full principal column. Indeed, every outside column has forbidden cells only at principal rows; a 4-by-2 or 5-by-1 rectangle can therefore use no outside column. A 2-by-4 or 3-by-3 rectangle would require at least six forbidden cells outside the principal column, where there are at most three total. No row can be full, since each right endpoint color occurs at most twice.

If the left has two principal colors and the right has three, the only possible obstructions are a full principal column or a 4-by-2 forbidden rectangle on the two principal columns. A row has at most two principal-row contributions and at most two further distinct cells (all further entries are in the two principal columns); two rows together have at most seven forbidden entries by counting contributions. A 3-by-3 must use exactly the three principal rows and the two principal columns plus an outside column, since it has to include all nine contributions. Filling the outside column uses all three bad-left-color entries; the column of the left color that occurs once then has at most two forbidden entries, a contradiction. Outside columns have at most three forbidden entries, proving the claimed list.

An independent exact replay enumerated five ordered endpoint equality patterns per shore and five choices (absent or a different color) for each of the six bad colors: 390,625 normalized records. It agreed with the Hall analysis above. These are tests of fixed palettes, not enumerations of actual graphs.

## The obstruction occurs in actual colored shores

On each shore take a triangle with a private leaf at each triangle vertex. Connect corresponding triangle vertices across the shores. On each side give the triangle the cyclic colors 0, 1, 2 and give each leaf its triangle vertex's preceding color in that cycle. Each of the original shore colorings is proper conflict-free. At a boundary vertex the preceding color is repeated and the next is its sole singleton, so the bad colors on both shores form the same directed 3-cycle. No global palette permutation glues these two fixed colorings.

This is **not** a counterexample to the five-color conjecture. It rules out keeping arbitrary shore colorings fixed during matching three-edge-cut gluing. A proof via this route needs compatible recolorings or a different way of choosing the initial shore colorings.

## A two-terminal edge gadget gives a genuine cut reduction

**First reduction.** A minimum-order counterexample has no matching three-edge cut for which some pair of edge labels has nonadjacent endpoints on both shores. The next section removes the restriction entirely.

Label that pair 0 and 1. On each shore add an edge joining terminals 0 and 1 (both have spare degree). The two smaller augmented graphs have proper conflict-free five-colorings by minimality. Delete the added edges, retaining the colors. The resulting patterns satisfy $A_0\ne A_1$, $B_0\ne B_1$, and, whenever defined,

$$
a_0\ne A_1,\quad a_1\ne A_0,\quad b_0\ne B_1,\quad b_1\ne B_0.
$$

Indeed, adding the lost neighbor's color at an endpoint reproduces the neighborhood color multiset in the successfully colored augmented shore. These conditions do not require the endpoint to have a singleton immediately after the added edge is deleted: the bad-addition rule still applies to an arbitrary multiset of at most three colors. All vertices off the cut retain their witnesses.

The patterns have diversity 2 or 3. Both diversity 2 glues by the equal-diversity test above. Both diversity 3 glues because either cyclic bad-color map would send one of 0 and 1 to the other's color, now forbidden. In the mixed case orient the shores so the left has diversity 2. After interchanging labels 0 and 1 if necessary, normalize $A=(0,1,0)$, $B=(0,1,2)$. Principal column 0 has at most four forbidden cells: the two properness entries and at most two bad-right-color entries; no bad-left-color entry can be in this column. Principal column 1 has at most three: its single properness entry, possibly $(B_2,a_2)$, and at most one bad-right-color entry. Thus neither column is full, and there is no four-row forbidden rectangle on both principal columns. The mixed-diversity test gives a compatible palette, contradicting minimality.

An exhaustive replay of the gadget constraints checked 57,600 normalized records with no failure. The remaining matching three-edge cuts are those in which **each of the three pairs of labels has adjacent endpoints on at least one shore**. This update does not exclude those cuts or settle the five-color conjecture.

## Full matching-cut reduction

**Theorem.** A minimum-order counterexample has no matching three-edge cut.

On a shore with nonadjacent terminals, choose any nonadjacent pair and use the added-edge gadget above. The two shores need not choose the same pair. On a shore whose terminals form a triangle, simply use a proper conflict-free five-coloring by minimality; its terminal colors are necessarily distinct. Thus both shores have diversity 2 or 3, and any diversity-two shore used the gadget.

* If both have diversity two, the equal-diversity test glues them.
* If one has diversity two, orient it as the left shore, and number its chosen pair 0 and 1. The mixed-case column bounds just proved require only the **left** added-edge constraints: the colors $B_i$ need to be distinct, but no condition on the right $b_i$ other than the usual $b_i\ne B_i$ is used. Hence this glues.
* If both have diversity three and either shore used the gadget, its pair forbids a directed 3-cycle in that shore's bad-color map, irrespective of what the other shore did. Again the equal-diversity test glues them.

It remains to take both shores with terminal triangles, and only the bad case of the equal-diversity test needs repair. On one shore label the vertices $0,1,2$ cyclically so their colors are $0,1,2$ and the bad addition at terminal $i$ has color $i+1$ modulo 3. Each terminal sees the other two triangle colors. Therefore its third internal neighbor $q_i$ must exist and have color $i-1$: otherwise the two triangle colors would both be singletons, or the bad addition would not be $i+1$.

Recolor any terminal $i$ with one of the two colors unused on the triangle. Both are proper at $i$, because its entire internal neighborhood uses the other two triangle colors. At $q_i$, after temporarily removing $i$ from the neighborhood, at most one of those two colors can fail to restore a singleton, so choose the other if necessary. The neighborhood of $i$ does not change. Terminal $i+1$ now sees three different colors: the new color at $i$, the color of terminal $i-1$, and its own third internal neighbor's old color $i$. Terminal $i-1$ sees the new color at $i$ exactly once. No other neighborhood on the shore changes. Thus the shore remains proper conflict-free and still has three distinct terminal colors, but now has **no** bad addition color at $i+1$. The sole gluing obstruction is gone.

This excludes every matching three-edge cut. Three-edge cuts with a repeated endpoint are dealt with in the final section. The full five-color conjecture is not settled.

### Independent checks

The focused Astra run independently obtained the full matching-cut reduction. Its variant starts with a cap vertex adjacent to the three terminals on each shore. The cap forbids a monochromatic terminal triple and has a color appearing in neither the terminal colors nor the bad additions. If one capped shore has three distinct terminal colors, keep it and use the virtual-edge gadget on the opposite shore when possible. The free row from the cap prevents a full forbidden column, while the virtual edge keeps the singleton principal column to at most three forbidden cells. If both boundaries are triangles, the same recoloring above works even with a cap present: give the cap the other off-triangle color so it remains proper and is a singleton at every terminal. The proof above does not require the cap.

An independent Claude Opus pass also checked that a matching three-edge cut with at most one degree-four terminal is reducible by palette permutation alone: in PCF colorings of the unaugmented shores, a degree-three terminal already sees two distinct colors and imposes no bad addition. With at most one bad addition there are at most four forbidden cells, too few for a Hall obstruction.

## Full reduction, including repeated endpoints

**Theorem.** In a minimum-order counterexample, every three-edge cut isolates a single degree-three vertex.

By the [earlier reduction](PCFMinimumCounterexample.md), every vertex has degree three or four and there is no cut of size one or two. Consider a three-edge cut with two nontrivial shores. Each shore has at least three vertices, since a shore of size two would have at least four crossing edges. If all three edges meet a vertex, moving it to the other shore leaves a cut of size at most one, impossible. If exactly two meet a vertex $x$, moving $x$ to the other shore leaves a cut of size $1+(d(x)-2)$, so $d(x)=4$. In particular, $x$ has two internal neighbors. A shore with such a vertex has at least four vertices: a three-vertex shore has degree sum at most $2\binom{3}{2}+3=9$, impossible if one degree is four and the other two are at least three.

The matching case was proved above. The remaining cases are as follows.

### One repeated endpoint

Write the cut edges as $xy,xz,wt$ with $x,w$ on the left and $y,z,t$ distinct on the right. Color the left shore by minimality. The two internal neighbor colors $A,B$ of $x$ are distinct by its conflict-free condition. On the right add a cap vertex adjacent to $y,z,t$ and color this smaller graph. Fix the image of the cap color as the left color of $x$. After removing the cap, restoring $xy,xz$ therefore gives $y,z$ exactly the same extra neighbor color that they had from the cap.

There are 24 relabelings of the other four right colors. For $wt$, forbid the image of the color of $t$ from equaling the color of $w$ or its bad addition color; also forbid the image of the bad addition color of $t$ from equaling the color of $w$, omitting missing bad colors. Each of these at most three individual assignments rules out at most six of the 24 relabelings. If $y,z$ have the same color, their common image preserves a singleton at $x$ because $A,B$ differ. If they have distinct colors, only their images being exactly the unordered pair $\{A,B\}$ can destroy both singletons at $x$. Both $y,z$ avoid the cap color, so this rules out at most four more relabelings. At most $18+4<24$ are ruled out, and an allowed one restores all three edges.

### Two repeated endpoints

Up to relabeling the edges are $xy,xz,wy$, with $x$ the repeated left endpoint and $y$ the repeated right endpoint. On the left add $xw$ if not already present and color the resulting graph. Write $X,W$ for the distinct colors of $x,w$, and delete the added edge if there was one. The two internal neighbors of $x$ need not have distinct colors after this deletion.

On the right attach a new vertex $p$ adjacent to $y,z$, and a new leaf $q$ adjacent to $y$. The resulting graph has maximum degree at most four and is smaller than the original graph because the left shore has at least four vertices. Color it by minimality. The condition at $p$ forces the colors of $y,z$ to differ. Recolor the leaf $q$, if necessary, to avoid the color of $p$: the color of $y$ and at most one bad addition color at $y$ are the only other excluded colors, and a leaf still sees a singleton. Thus the colors of $p,q$ are distinct.

Fix the images of the colors of $p,q$ as $X,W$ respectively. Deleting $p,q$ and restoring the three cut edges then gives $y,z$ exactly their old neighbor-color multisets and preserves properness there. The color of $y$ is distinct from both fixed colors, and the color of $z$ is distinct from the color of $p$. Among the six remaining relabelings, the left condition at $w$ excludes at most two: only one extra incoming color can be bad, and properness was already ensured at $y$. At $x$, the distinct images of $y,z$ ensure a singleton automatically if its two old internal colors are equal. If they are distinct, avoid just the case where the images of $y,z$ form precisely that unordered pair. This eliminates at most two relabelings, both if the color of $z$ is free (two orders for the pair) and if it equals the color of $q$ (one fixed image for the color of $y$). Since $2+2<6$, some relabeling works. Only terminals' neighborhoods changed, so the glued coloring is proper conflict-free.

Thus every nontrivial three-edge cut is reducible. The result strengthens the minimum-counterexample reduction to cuts of size at least four except for single degree-three vertices; it does **not** settle the full five-color conjecture.

### Consequence for two-vertex separators

If deleting vertices $u,v$ disconnects a smallest counterexample, the remaining graph has exactly two components. Indeed, no component can be a singleton (that vertex would have at most two neighbors), and each component has at least four edges to $\{u,v\}$ by the full cut reduction. At most eight edges are available. It follows that $u,v$ both have degree four, are nonadjacent, and each component sends exactly four edges to the pair. In fact each sends two edges to each separator vertex. If one sent at least three to $u$, then adding $u$ to that component would leave at most two crossing edges, a contradiction; the same argument holds for $v$.

Neither component can consist of just two vertices. If it did, its vertices $a,b$ would be adjacent and both adjacent to $u$ and $v$. Color the smaller graph with $a,b$ removed. The common available palette for $a,b$ excludes only the colors of $u,v$, so it has at least three colors. Choose two distinct colors there, avoiding at most two unordered pairs: the two old neighbor colors at $u$, if distinct, and likewise at $v$. There are at least three unordered choices. This preserves the conflict-free condition at $u,v$; at $a$ and $b$, the other new vertex supplies a singleton because its color differs from both $u$ and $v$. Hence every two-vertex separator, if one exists, has both components of order at least three and the exact two-plus-two attachment pattern on each shore.

### Two-vertex separator: only opposite forced color relations can obstruct gluing

In the exact attachment pattern above, let $H_1,H_2$ consist of the corresponding component together with $u,v$. Then each of $u,v$ has degree two in each smaller graph. If $H_1,H_2$ have proper conflict-free five-colorings in which the colors at $u,v$ have the same equality pattern (equal in both, or different in both), those colorings glue.

Indeed, fix the palette on $H_1$ and identify the colors at $u,v$ in $H_2$ with the corresponding colors in $H_1$. The two colors contributed to each of $u,v$ by each component are distinct. The combined four neighbors can fail to have a singleton only if the same unordered pair occurs on both sides. If the separator vertices have one common color, there are 24 palette identifications left and each pair equality forbids at most four. If the separator vertices have distinct colors, six identifications are left. At either separator vertex, its two-neighbor color set cannot contain its own fixed color, so contains at most one of the two fixed colors. An unordered pair equality therefore forbids at most two of the six: for one fixed color it prescribes the image of the one free color, and for no fixed colors it allows at most two orders of their free images. In either case the two pair equalities cannot exhaust the choices. Nonseparator vertices' neighborhoods are unchanged up to a palette permutation.

Consequently, if a two-vertex separator occurs in a smallest counterexample, **one augmented component must force the same color on $u,v$ in every proper conflict-free five-coloring, and the other must force different colors**. Neither side can allow both relations.

For example, a side where $u,v$ have the same pair of neighbors $a,b$ always permits the different-color relation. Recolor $u,v$ with two different colors outside the colors of $a,b$. There are at least three unordered pairs to choose from. At each of $a,b$, the only possible failure is duplicating the unordered pair of its other two neighbors when they have distinct colors. This excludes at most two pairs altogether. The neighborhood conditions at $u,v$ already hold, and no other condition changes. In particular, the shared-neighbor-pair configuration cannot occur on both sides of a minimum-counterexample separator.

### Completion: the earlier proof rules out the opposite forced relations

This final step comes from [aadrianvv's November proof](https://github.com/aadrianvv/solved-conjectures/blob/e273a13686582651524a9e19ad5a0ecebce8cd8e/research/2026-11-25-target-shortlist/03-conflict-free-colouring.md#L57-L63). If neither smaller graph permits different colors at $u,v$, use the equal-color gluing case above. Otherwise keep a coloring with different colors on a smaller graph that permits it. In the other graph add the edge $uv$ before coloring by minimality; both augmented degrees are three, so this is permitted. Align the two terminal colors and then delete the new edge.

On the unaugmented side each terminal sees two distinct colors, since it had degree two in a proper conflict-free coloring. A monochromatic pair contributed by the other side cannot destroy both singletons. If the other pair is distinct, its only failure is to coincide with the unaugmented pair. As above each terminal excludes at most two of the six relabelings fixing the terminal colors. At least two relabelings therefore work. The restored graph is proper conflict-free, a contradiction.

Thus a smallest counterexample must be **3-vertex-connected**, as in the earlier write-up. No claim about forcing equality in arbitrary isolated shores is needed. The full five-color conjecture remains open.
