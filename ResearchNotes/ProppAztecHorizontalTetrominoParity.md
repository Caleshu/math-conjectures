# Propp’s horizontal-tetromino parity conjecture (A356523)

Let $a(n)$ count tilings of the order-$n$ Aztec diamond by dominoes in either orientation and straight tetrominoes in the horizontal orientation only. For every $n\ge1$,
$$
a(n)\equiv F_{n-1}\pmod 2,\qquad F_0=0,\quad F_1=1.
$$
The Fibonacci sequence modulo 2 has period $0,1,1$. Thus $a(n)$ is even exactly when $n\equiv1\pmod3$, proving the claim at the end of [Propp’s §5](https://math.colgate.edu/~integers/x30/x30.pdf#page=11), also recorded in [A356523](https://oeis.org/A356523). The empty diamond at $n=0$ has one tiling.

## 1. Pass to the quadrant

Horizontal and vertical reflection generate a group of order four acting on the tilings. Its orbits have sizes 1, 2, or 4, so only tilings invariant under both reflections contribute to $a(n)$ modulo 2.

In one quadrant give a cell indices $(x,y)$ if its distances from the vertical and horizontal axes are $x-\tfrac12$ and $y-\tfrac12$, respectively. The quadrant is
$$
Q_n=\{(x,y):x,y\ge1,\ x+y\le n+1\}.
$$
A double-reflection-invariant tiling restricts to a tiling of $Q_n$ by the following pieces, retaining the distinction between pieces arising from different tile orbits:

- Ordinary horizontal or vertical dominoes and horizontal bars of length four, from tiles wholly within the quadrant.
- A monomer in column $x=1$, from a horizontal domino centered on the vertical axis.
- A monomer in row $y=1$, from a vertical domino centered on the horizontal axis.
- A horizontal dimer on columns 1 and 2 in one row, from a horizontal length-four bar centered on the vertical axis.

To see this is exhaustive, any horizontal tile crossing the vertical axis contains the two closest cells on opposite sides of that axis in its row. The reflected tile would share those cells, so it must be the same tile and therefore centered. The same argument applies to a vertical domino crossing the horizontal axis. No allowed tile crosses both axes. Conversely, reflecting each quadrant piece, and joining its fragments only when it is designated as an axis-crossing tile, recovers exactly one invariant tiling. Distinct quadrant pieces lift to disjoint collections of tiles.

There are two versions of a dimer on columns 1 and 2, and two versions of a monomer on $(1,1)$. Cancel all tilings using either such ambiguous piece by toggling its type at the first ambiguous piece in a fixed order. Equivalently, disregard those dimer placements and the corner monomer altogether when counting modulo 2.

## 2. Peel the staircase

In the resulting quadrant model all cells with $x\ge2$ have a forced covering. At an intermediate step suppose the remaining cells in columns $x\ge2$ satisfy $x+y\le N+1$, with column 1 not yet touched. Begin with $N=n$. Process the cells $(x,N+1-x)$ in the order $x=2,3,\ldots,N$.

The neighbors above and to the right of the current cell are absent from the remaining region. At $x=2$ the dimer on columns 1 and 2 was canceled, and a length-four horizontal bar cannot end at column 2. At $x>2$ the left neighbor has just been covered by the vertical domino in column $x-1$ (its lower cell is in the current row), ruling out any horizontal tile. Thus if $y>1$ the only option is the vertical domino extending downward. Its lower cell is still free. If $y=1$, the only option is the bottom-row monomer. This removes the two outer diagonals in columns $x\ge2$ wherever they occur. Replace $N$ by $N-2$ and repeat until those columns are empty. Every forced piece stays outside column 1.

## 3. Count the remaining column

For $n=1$ the sole remaining cell is the forbidden corner monomer, so the count is zero modulo 2. For $n\ge2$ the first two cells of column 1 must form a vertical domino because $(1,1)$ cannot be a monomer. The remaining $n-2$ cells form an interval with ordinary monomers and dimers. There are $F_{n-1}$ such tilings by the elementary first-piece recurrence. This finishes the all-orders proof.

## Checks and scope

The [standalone verifier](./check-propp-horizontal-tetromino-parity.cjs) uses literal placement enumeration on the full diamond for small orders and an independent exact-cover calculation on the reflection orbits, with no forced-sweep assumption. Run it with Node.js from the repository root. This is the horizontal-only straight-tetromino claim, not the same as allowing both orientations or adding square tetrominoes. No priority claim is made.
