# Propp’s 110001 pattern modulo four fails at order nine

Let T(n) count tilings of the order-n Aztec diamond by dominoes, straight tetrominoes, and T-tetrominoes, in all orientations. Propp reports T(n)≡2 mod 4 for 1≤n≤8 in §5. The first eight values agree with that observation, and [the preprint](https://arxiv.org/pdf/2204.00158v1#page=10) suggests an orbit argument for the extrapolation. At order nine, T(9)≡0 mod 4, so the observed pattern does not extend to all orders.

## Two fixed-point counts compute the residue

Let D₄ be the group of eight symmetries of the diamond. No tiling in this palette is fixed by reflection across either diagonal. The diagonal contains cell centers. A tile covering any such cell would have to be fixed by that reflection, because its reflected copy covers the same cell. But diagonal reflection swaps the dimensions of an axis-aligned bounding box. All allowed tiles have unequal bounding-box dimensions, namely 1 and 2, 1 and 4, or 2 and 3.

There are no full-group fixed tilings. Orbits of size 4 or 8 make zero contribution modulo 4. Each orbit of size 2 has an order-four stabilizer. The order-four subgroups are the quarter-turn cyclic group C, the axial reflection group A containing both horizontal and vertical reflections and the half-turn, and a subgroup containing the diagonal reflections. The last is impossible. A tiling fixed by C or A has stabilizer exactly that group. Therefore

    T(n) ≡ |Fix(A)| + |Fix(C)| mod 4.

At order nine, Fix(C) is empty. A tile fixed by the half-turn would have to be centered on the lattice vertex at the center of the diamond, which requires both dimensions of its grid-cell bounding box to be even. Every tile in this palette has at least one odd dimension. Thus every C-orbit of tiles in a C-fixed tiling would have size four. Each such orbit covers a multiple of eight cells. The order-nine diamond has 2·9·10=180 cells, so this is impossible.

## Axial count at order nine

Restrict a tiling fixed by A to a quadrant. Use integer labels x,y≥1 with x+y≤n+1. A piece is either a whole allowed tile or the positive-quadrant part of a tile crossing an axis. Any crossing tile is fixed by the reflection across that axis because a crossing edge shares cells with its reflected copy. No allowed tile crosses both axes: it would have to be fixed by the half-turn. A T-tetromino has a single reflection axis through a line of cell centers and cannot be fixed by reflection in an axis between cells. A crossing domino therefore gives one boundary cell, and a crossing straight tetromino gives a length-two fragment extending perpendicularly from the boundary. At the corner there are two distinct one-cell options, one for each axis. A fragment can be geometrically identical to a whole tile and still represents a different orbit. Reflecting each piece and joining a cut tile to its image gives the inverse construction.

The exact cover recurrence picks the first uncovered cell and sums over every compatible piece covering it, with the empty region counted once. For n=9 it gives 11,515,492,872 A-fixed tilings. The checker independently builds tile orbits under each subgroup on the full board and gives the same count. Thus the residue is 0 mod 4.

| n | Axially fixed | Quarter-turn fixed | Total mod 4 |
|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 |
| 2 | 6 | 0 | 2 |
| 3 | 28 | 6 | 2 |
| 4 | 230 | 24 | 2 |
| 5 | 2946 | 0 | 2 |
| 6 | 63982 | 0 | 2 |
| 7 | 2228856 | 44194 | 2 |
| 8 | 125843506 | 1368940 | 2 |
| 9 | 11515492872 | 0 | 0 |

Run `node ResearchNotes/check-propp-110001-mod-four.cjs` from the repository root. Unrestricted full-board enumeration agrees with the orbit reduction at orders 1 through 5. The statement concerns the stronger modulus 4 pattern. The square-free parity theorem still gives evenness for this palette at every positive order. Priority is unverified.

- Propp's original observation, §5, p. 9: https://math.colgate.edu/~integers/x30/x30.pdf#page=9
- Published square-free parity proof: https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecSquareFreeParity.md
