# Exact full-placement counts on four small prime tori

A full placement on the side-p torus in dimension d has p^(d−1) nonattacking queens. Attacks are along nonzero directions in {-1,0,1}^d, with a nonzero common step modulo p. All counts below treat the board coordinates as labeled.

| Side p | Dimension 2 | Dimension 3 | Dimension 4 | Dimensions 5 and above |
| --- | ---: | ---: | ---: | ---: |
| 11 | 88 | 264 | 0 | 0 |
| 13 | 4,524 | 624 | 0 | 0 |
| 17 | 140,692 | 2,040 | 816 | 0 |
| 19 | 820,496 | 3,192 | 3,648 | 0 |

Every full placement in dimensions three and four in this table is affine. The two-dimensional column agrees with the known toroidal queen counts. The zero ranges follow from the existence theorem of Halberstam, Lee and Schildkraut. Their Section 4 asks for unrestricted counts on toroidal boards and discusses ordinary boards separately. These are exact cases for the toroidal board. [Paper and question](https://arxiv.org/html/2611.14754v1#S4) · [Known two-dimensional counts](https://oeis.org/A051906)

## Exhaustive reduction to rows

An axis-parallel line can contain at most one queen. A full placement is therefore a height graph over the other d−1 coordinates. At dimension three, write it as z=h(x,y). The rows r_x(y)=h(x,y) are two-dimensional toroidal placements. Enumerate every normalized row r with r(0)=0 by extending partial permutations, enforcing distinct residues of r(y), r(y)−y and r(y)+y. The three forbidden residues at the current coordinate are tracked by one used-height mask and two rotating diagonal masks. Each of the p height offsets restores exactly one distinct row. This gives the two-dimensional column.

To exclude nonlinear rows from full three-dimensional boards, it is enough to put one such row at x=0 by translating x. Normalize that row in y and z. The action r(y) ↦ e·t^(−1)·(r(s+t y)−r(s)) for e=±1, t nonzero and s arbitrary lifts to a translation, uniform dilation of all three coordinates and possible reflection of the height. These transformations preserve the attack relation, so one representative of each nonlinear orbit suffices. The checker verifies that these orbits exhaust the row catalogue and stay within it.

At separation d between x-coordinates, two rows r and q are compatible precisely when q(y+a)−r(y) avoids {-d,0,d} for each y and every a in {-d,0,d}. Those are exactly the attacks whose x-component is nonzero. A bitset for each possible (column,height) gives the rows forbidden by these comparisons. Fix the representative at x=0, intersect the domains at all remaining row positions against it, and recurse through every surviving row at a chosen position. When a domain becomes empty the branch is impossible. Each exclusion uses only the exact pair rule. If the full board is nonaffine, at least one row in either of the two axis directions is nonaffine, since a graph affine in each variable has the form Axy+Bx+Cy+D and A≠0 makes some fixed-x row constant. Swapping x and y is a board symmetry, so the nonlinear orbit searches cover that case too.

| Side | Normalized rows | Nonlinear orbits | Search nodes excluding those orbits |
| --- | ---: | ---: | ---: |
| 11 | 8 | 0 | 0 |
| 13 | 348 | 5 | 5 |
| 17 | 8,276 | 27 | 232 |
| 19 | 43,184 | 84 | 2,880 |

## Dimension four and the counts

At dimension four, fixing one input coordinate in the height graph gives a full three-dimensional board. Every such slice is affine by the classification just proved. Each pair of input coordinates occurs in a common slice. Consequently every mixed difference vanishes, each coordinate increment is independent of the other inputs and is linear in its step within any fixed slice, and the graph is globally affine.

For an affine height function, the vector of coefficients of the graph equation can be normalized to have height coefficient 1, absorbing signs by changing the slope convention. A possible attack would be a nonzero signed sum of the coefficients equal to 0 modulo p. Excluding all such sums is equivalent to requiring distinct subset sums of the coefficients. Both tests give the same numbers of slopes in the checker. In dimension three the slope totals are 24, 48, 120 and 168, respectively. In dimension four these totals are 0, 0, 48 and 192. Multiply each by p for the independent constant height offset.

The side-17 proof and the side-289 count for the specific class with nonattacking low-digit reduction are recorded separately. The side-19 result answers the corresponding exact unrestricted count at that prime. The literature check corroborated the planar row counts and the high-dimension zero range. No priority claim is made for the three- and four-dimensional counts. [Side-17 proof and digit lift](./ToroidalQueens17Rigidity.md)

## Reproducing the counts

Run the standalone checker with Node.js. Without an argument it checks all four sides. One numeric side restricts the replay to that side. I ran the combined checker successfully. At side 13 each orbit closes after fixing just the first row. At sides 17 and 19 every branch closes after fixing at most two rows. At each side the checker compares the bitset compatibility rule with direct pair comparisons at every nonzero separation up to sign, and cross-checks the affine counts by direct signed forms. [Standalone checker](./check-toroidal-queens-small-primes.cjs). Run `node ResearchNotes/check-toroidal-queens-small-primes.cjs` from the repository root, optionally followed by a prime in the table.

See [translation-invariant constructions](./ToroidalQueensTranslation.md) for larger primes.
