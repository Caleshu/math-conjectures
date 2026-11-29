# Aztec-diamond parity without square tetrominoes

**Theorem.** For every positive order $n$, the number of tilings of the order-$n$ Aztec diamond using any chosen subset of the domino, straight tetromino, skew tetromino, L-tetromino, and T-tetromino is even, provided the allowed tile set is closed under reflection across a diagonal of the diamond. In particular this holds for all rotations and reflections of any of the 31 nonempty palettes made from these five shapes.

This proves the all-orders version of each of the 21 square-free evenness observations in [Propp, *Some 2-Adic Conjectures Concerning Polyomino Tilings of Aztec Diamonds*, §5](https://math.colgate.edu/~integers/x30/x30.pdf#page=9), where the counts were tested at orders 1 through 8 and symmetry was suggested. We count tilings as placements, not up to a symmetry of the board.

## Proof

Place the diamond so that its cells have centers $(x,y)$ with half-integer coordinates and $|x|+|y|\le n$. Choose coordinates so that the relevant diagonal reflection is $R(x,y)=(y,x)$. This permutes the board and, by the assumption on the palette, acts as an involution on its tilings. The cell centered at $(1/2,1/2)$ is on the board for every $n\ge 1$ and is fixed by $R$. If a tiling were fixed, the unique tile containing this cell would be setwise fixed by $R$: otherwise its image would be a second tile of the same tiling containing the cell.

Any tile fixed by $R$ must have equal horizontal and vertical bounding-box dimensions, since $R$ swaps those dimensions. Up to interchange, the bounding boxes of the five allowed shapes have dimensions $1\times2$, $1\times4$, $2\times3$, $2\times3$, and $2\times3$, respectively. None is square. Hence there is no fixed tiling, and the involution pairs every tiling with a distinct one. This also covers palettes that have no tilings at some orders, since zero is even.

The pairing preserves each tile-shape count, so the stronger result holds separately for each prescribed vector of shape multiplicities. More generally, the same proof works for any finite grid region with a diagonal reflection fixing at least one cell, tiled by a reflection-closed set of shapes with nonsquare bounding boxes.

## What this does not settle

The four parity observations in §5 with square tetrominoes allowed do not follow from this proof. Neither do the stronger modulo-four or modulo-eight observations, the horizontal-only tetromino observation (A356523), or Propp's numbered 2-adic conjectures. The proof carries out the paper's suggested symmetry route; no priority claim is made.

The horizontal-only claim has a [separate all-orders proof](./ProppAztecHorizontalTetrominoParity.md).

For the four square-containing patterns listed separately in §5, see the
[square-containing parity proof](ProppAztecSquareContainingParity.md).

For palette 110001, evenness holds, but the stronger [2 modulo 4 pattern fails at order 9](ProppAztec110001ModuloFour.md).
