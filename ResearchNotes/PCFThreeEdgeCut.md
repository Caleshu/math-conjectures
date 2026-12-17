# A triangle reduction and the limits of three-edge-cut gluing

**Status: partial progress, not a solution.** This note concerns ordinary proper conflict-free five-coloring in the degree-four case of [Caro, Petruševski and Škrekovski, Conjecture 6.4](https://arxiv.org/html/2203.01088#S6.Thmconjecture4). It extends the [minimum-counterexample reductions](PCFMinimumCounterexample.md). AI-assisted derivation and checking; no priority claim.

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

**Reduction.** A minimum-order counterexample has no matching three-edge cut for which some pair of edge labels has nonadjacent endpoints on both shores.

Label that pair 0 and 1. On each shore add an edge joining terminals 0 and 1 (both have spare degree). The two smaller augmented graphs have proper conflict-free five-colorings by minimality. Delete the added edges, retaining the colors. The resulting patterns satisfy $A_0\ne A_1$, $B_0\ne B_1$, and, whenever defined,

$$
a_0\ne A_1,\quad a_1\ne A_0,\quad b_0\ne B_1,\quad b_1\ne B_0.
$$

Indeed, adding the lost neighbor's color at an endpoint reproduces the neighborhood color multiset in the successfully colored augmented shore. These conditions do not require the endpoint to have a singleton immediately after the added edge is deleted: the bad-addition rule still applies to an arbitrary multiset of at most three colors. All vertices off the cut retain their witnesses.

The patterns have diversity 2 or 3. Both diversity 2 glues by the equal-diversity test above. Both diversity 3 glues because either cyclic bad-color map would send one of 0 and 1 to the other's color, now forbidden. In the mixed case orient the shores so the left has diversity 2. After interchanging labels 0 and 1 if necessary, normalize $A=(0,1,0)$, $B=(0,1,2)$. Principal column 0 has at most four forbidden cells: the two properness entries and at most two bad-right-color entries; no bad-left-color entry can be in this column. Principal column 1 has at most three: its single properness entry, possibly $(B_2,a_2)$, and at most one bad-right-color entry. Thus neither column is full, and there is no four-row forbidden rectangle on both principal columns. The mixed-diversity test gives a compatible palette, contradicting minimality.

An exhaustive replay of the gadget constraints checked 57,600 normalized records with no failure. The remaining matching three-edge cuts are those in which **each of the three pairs of labels has adjacent endpoints on at least one shore**. This update does not exclude those cuts or settle the five-color conjecture.
