# The four square-tetromino parity observations in Propp §5

Consider tilings of an Aztec diamond by any palette consisting of the square tetromino and any subset of the straight, skew, and L tetrominoes, with all orientations allowed. For order 1 the count equals one. At every order n≥2 the count is even. This proves all four of Propp's square-containing parity observations in §5, with codes 001010, 001110, 011010, and 011110, and covers four additional palettes. Priority is unverified.

## Reduce to an octant

The dihedral group of order eight preserves the region and each allowed shape palette. Every orbit of tilings has size a power of two. Hence only tilings fixed by the entire group contribute modulo two.

Use the center of the whole diamond as origin, so cell-center coordinates are half-integers. A tile covering a cell centered on a diagonal must be fixed by reflection across that diagonal, since its image covers the same cell. The straight, skew, and L tetrominoes have unequal bounding-box dimensions and cannot be fixed under such a reflection. A square fixed across a diagonal covers exactly two consecutive cells on it. Thus any fully invariant tiling must use the unique pairing of consecutive cells from one end of either diagonal to the other. The two diagonals can share the centered square when that square is forced.

In the positive quadrant label cell centers by (x−1/2,y−1/2) with x,y≥1 and x+y≤n+1. Write k=⌈n/2⌉ for the number of cells on x=y in this quadrant. The forced squares on the positive part of this diagonal pair the labels k−1,k, then k−3,k−2, and so on from the outer end. If k is odd, label 1 is paired with its counterpart across the origin in the centered square. Each pair inside the quadrant deletes one cell (y+1,y) from the octant x>y≥1. Exactly ⌊k/2⌋ cells are deleted. A forced square on the other diagonal can meet the positive quadrant only if it is the centered square. Its only positive-quadrant cell has x=y=1.

## Checkerboard obstruction

After the forced squares, every remaining tile lies in one of the four sectors between the two diagonal lines. Indeed, the tile is edge-connected, and the integer difference or sum of the cell-center coordinates changes by one across an edge, so crossing a diagonal requires a cell on it. Consider the east sector between the diagonals. Its positive-y octant is x>y≥1 in the quadrant notation above. A tile in the east sector that crosses the horizontal axis must be invariant under horizontal reflection. The two adjacent cells at any crossing edge already belong to both the tile and its reflection. The only allowed tiles fixed at such a crossing are the 2-by-2 square and the vertical straight tetromino. Their portions in the positive-y octant are a horizontal and a vertical domino, respectively. Neither a skew nor an L tetromino has horizontal-axis symmetry in any orientation.

Thus the octant that remains must be tiled by whole allowed tetrominoes and these boundary domino fragments. Every such piece has two cells of each checkerboard color if it is a tetromino, or one of each if it is a fragment. But its cell imbalance is nonzero. Give cell (x,y) weight (−1)^(x+y). Before deletion the octant x>y≥1 has ⌊(s−1)/2⌋ cells with x+y=s for each s from 3 through n+1. The contributions at s=2j+1 and s=2j+2 cancel when paired. The initial imbalance is zero for n odd and −n/2 for n even. Each of the ⌊k/2⌋ deleted cells has odd x+y and contributes −1. The final imbalance is therefore ⌊(n+1)/4⌋ for n odd and −⌈n/4⌉ for n even. It is nonzero for every n≥2. This contradicts the existence of a fully invariant tiling and proves the parity assertion.

## Verification

Run `node ResearchNotes/check-propp-square-containing-parity.cjs` from the repository root. The accompanying checker enumerates full-board tile orbits under all eight transformations, independently of the octant reduction. It compares the two counts through order 10 for the eight covered palettes and three controls, including palettes with dominoes and T-tetrominoes. It checks the parity against unrestricted full-board enumeration through order 5 and the checkerboard formula through order 200. These are cross-checks of the argument.

- Propp, §5, p. 9, list of four observations: https://math.colgate.edu/~integers/x30/x30.pdf#page=9
- Distinct earlier result for square-free palettes: https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecSquareFreeParity.md
