# An order-n determinant for the three-tetromino Aztec counts

Let B(n) be the number of order-n Aztec-diamond tilings by square tetrominoes and horizontal straight and skew tetrominoes, listed as A356514. There is an exact determinant of order n for B(n), obtained by reflecting the signed matching graph and then eliminating the interior of one triangular half. This gives a faster way to study the powers of two beyond the known lower bound. [A356514](https://oeis.org/A356514) · [Published sharpness theorem](https://github.com/Caleshu/math-conjectures/blob/75e068ba562b00bedffc5dd1ff0e346841646236/ResearchNotes/ProppAztecThreeTetrominoSharpness.md)

## Reduce to one half

Use the same Pfaffian orientation as the published sharpness theorem. In row r, indexed from one downward from the top, let h_r=(−1)^(r−1). The straight edge to the right has sign h_r, and the downward-left and downward-right edges in an unequal-row strip have signs −1 and h_r, respectively. The middle edges are oriented down. The bounded triangles and middle rectangles are clockwise odd.

Let A be the skew adjacency matrix of the top half, and identify the bottom half with it by horizontal reflection. Write D for the diagonal projection onto the length-n row. Under this reflection the bottom horizontal edge signs are −h_r. Observed from its outer tip toward the middle, its unequal-strip signs are −h_r and +1. Conjugate the bottom matrix by a signed diagonal matrix constant on each row, with consecutive signs having product −h_r. This converts its unequal-strip signs to +1 and −h_r and leaves its horizontal signs alone. Thus the full signed matrix becomes

    [ A    δD ]
    [ −δD  −A ],

with δ∈{1,−1} determined by the last row sign. Add the first block of columns to the second block and the first block of rows to the second block. The result has top-right block A+δD, bottom-left block A−δD, and bottom-right block zero. Since A−δD=−(A+δD)ᵀ, its determinant is det(A+δD)^2. The two signs of D give determinants of the same absolute value. The original determinant is B(n)^2 by the Pfaffian property. Consequently B(n)=|det(A+D)|.

## Eliminate all nonboundary rows

Choose the first entry of each row freely, giving n input coordinates collectively. Let u_0 be zero and u_r=(u_(r,1),…,u_(r,r)), using zero outside the row. In the equations on row r<n of A+D, the coefficient of u_(r+1,i+1) is h_r, and all other variables in that equation are either already solved or freely prescribed. Equivalently,

    t_(r,i) = h_r(u_(r,i+1)−u_(r,i−1))
              +h_r u_(r−1,i−1)+u_(r−1,i),
    u_(r+1,i+1) = h_r[u_(r+1,i)−t_(r,i)].

The n outputs in the last row are t_(n,i)+u_(n,i). Let C_n be their matrix in the n free first-coordinate inputs. To see the determinant identity, order the other columns by the sequence in which the displayed recurrence solves them. The interior subsystem on those columns is triangular, with diagonal entries h_r∈{1,−1}. Integral elimination followed by expansion along those pivots leaves the n by n output matrix. Therefore

    B(n)=|det C_n|.

This argument also works using the last entry of each row as the free input. Solve the same equation in reverse j order with u_(r+1,i)=h_r u_(r+1,i+1)+t_(r,i). The matrix differs, but its absolute determinant is the same. The empty determinant is one.

## Exact replays and the exceptional orders

The determinant agrees with the published and independently obtained exact counts through order 14. Modular elimination uses unit pivots over powers of two. Whenever the active matrix has no unit, dividing all its rows by two increases the determinant valuation by the active dimension. Continuing until the active matrix vanishes by elimination gives the exact valuation at the tested orders. A separate, exploratory full-graph calculation also agreed on the exceptional orders through 116; the linked checker uses the compact determinant.

Finite observations with the small determinant include the following.

- For n≡7 or 8 modulo 12, the excess over floor(n/2) is one at every tested such order through 175.
- For n=12m+6 with m odd, the excess is two at every tested such order through 354. With m even, the tested excesses can be substantially larger.
- In the latter even-m subfamily a simple candidate, 3+v₂(m+4), matched before order 342. At n=342, m=28, it predicts excess eight. The actual excess is ten, giving exact valuation 181. Solving backwards with free last-row coordinates at each triangular step independently gives the same valuation.

These data and the explicit determinant sharpen the remaining question. The previously proved sharpness classes are all-order, while the finer assertions in this section are finite. A next uniform target is exact excess one in classes 7 and 8, by proving the next step of elimination uniformly. [Checker](check-propp-three-tetromino-boundary-determinant.cjs)

Run `node ResearchNotes/check-propp-three-tetromino-boundary-determinant.cjs` from the repository root.

**Follow-up:** The [second lift](ProppAztecThreeTetrominoSecondLift.md) proves the excess-one observation for classes 7 and 8 for every order.
