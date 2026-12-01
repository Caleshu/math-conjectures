# Full queen placements with translational symmetry at sides 23, 29 and 31

All counts treat the board coordinates as labeled. A period is a translation that preserves the set of queens, and the period space is a linear subspace over the prime field. These are exact counts within explicitly stated symmetry classes for the [published full-placement counting question](https://arxiv.org/html/2611.14754v1#S4).

| Side | Dimension 3, any nonzero period | Of these, nonaffine | Dimension 4, two independent periods |
| ---: | ---: | ---: | ---: |
| 23 | 6,624 | 0 | 22,080 |
| 29 | 196,968 | 181,656 | 116,928 |
| 31 | 19,344 | 0 | 178,560 |

All boards in the last column are affine. Aperiodic boards in dimension three and boards of period rank below two in dimension four are outside the classifications.

## Dimension three

A full placement on F_p³ is a height graph z=h(x,y), since every vertical line contains one queen. For a period line spanned by (1,b,a), invariance gives h(x,y)=a x+g(y−b x). Any period with all coordinates nonzero has a unique representative in this form. The previously analyzed directions with a zero coordinate give 60,552 nonaffine boards at p=29 and none at p=23 or 31. [Zero-coordinate classification](./ToroidalQueensTranslation.md)

The quotient sends (u,v,w) to (v−b u,w−a u). If a nonzero attack direction maps to zero, the period line itself causes an attack. Otherwise the quotient placement is the graph of g. Its vertical direction is already avoided by the graph property. Each remaining attack direction projects to a finite slope s=(w−a u)/(v−b u) that must be missing among the secant slopes of g. These conditions suffice because every nonzero quotient scalar is a legal common step, and every potential attack whose projection is a secant lifts to an attack by period invariance.

For each p, enumerate all (p−1)²−4 possible period directions with all coordinates nonzero. The four omissions have a and b both equal to ±1. Group the resulting forbidden sets up to s↦αs+β for α≠0. This maps admissible graph functions bijectively by g(y)↦αg(y)+βy and preserves g(0)=0. A canonical slope set is obtained by sending each ordered pair of distinct slopes to 0 and 1 and keeping the least resulting bitmask. This tests every affine equivalence because any such equivalence takes one ordered pair to another.

For each representative, the checker visits every normalized g. Once a height g(y) is chosen, it forbids g(y)+s(y'−y) at each other argument y' for every disallowed slope s. Restoring the p values of g(0) yields the unnormalized graphs. The affine incidence counts independently equal p−2 times the known affine board counts, because each affine period plane has p+1 lines, of which exactly three have a zero coordinate. The latter three are distinct because two coordinate zeros would give a forbidden axis period.

| Side | Candidate directions | Slope-set classes | Search nodes | Nonaffine with all coordinates of the period nonzero |
| ---: | ---: | ---: | ---: | ---: |
| 23 | 480 | 63 | 70,770 | 0 |
| 29 | 780 | 103 | 5,009,968 | 121,104 |
| 31 | 896 | 118 | 26,291,757 | 0 |

The last column counts each nonlinear board once. Two independent periods would make it an affine plane, since any one orbit under a two-dimensional period space already has p² points. At side 29, its unique period line either has a zero coordinate or has all coordinates nonzero, so the two nonlinear totals add to 181,656. Adding the 15,312 affine boards gives 196,968.

Every nonlinear solution here is a quadratic-character graph in the quotient, just as for directions with a zero coordinate. The checker compares the entire normalized solution set in each representative with the functions g(y)=r y+c(y−t)χ(y−t)+k that pass the quotient slope test and satisfy g(0)=0. The character family is preserved by the affine slope transformations above. An explicit side-29 example with period (1,1,2) is z=2x+15s+9sχ(s), where s=y−x and χ is the quadratic character. The checker verifies invariance and every possible attack step directly. [Checker for the directions with all coordinates nonzero](./check-toroidal-queens-all-periods.cjs) · [Checker for the directions with a zero coordinate](./check-toroidal-queens-translation.cjs)

## Dimension four

Let S have two independent periods. Choose a two-dimensional subspace P of its period space. Some projection of P on two distinct coordinate axes is invertible, by the rank-two condition. Permute axes to make those the first two coordinates. Write the ambient coordinates as (x₁,x₂,y,z). The quotient by P sends a vector to

    (y−b₁x₁−b₂x₂, z−a₁x₁−a₂x₂).

Its kernel is P. After setting x₁=x₂=0, the queens in that slice form a height graph g over y. The same projected attack-direction criterion as in dimension three applies. All p⁴ parameter choices are scanned. For an admissible kernel, no nonzero attack direction maps to zero. Its projected vertical direction is avoided automatically, and the remaining distinct projected slopes must be avoided by g.

By the Rédei–Megyesi direction theorem, a nonlinear graph of p points in the plane determines at least (p+3)/2 directions. Its vertical direction is missing, so at most (p−3)/2 finite slopes can also be missing. The scan gives the following counts.

| Side | Admissible kernel parameters | Minimum forbidden finite slopes | Cases at or below (p−3)/2 |
| ---: | ---: | ---: | ---: |
| 23 | 261,160 | 15 | 0 |
| 29 | 677,368 | 13 | 8 |
| 31 | 889,288 | 15 | 0 |

The eight remaining cases at p=29 are checked by the same exhaustive normalized-function enumeration as above. Each admits only affine functions. Thus g is affine in every case, so S is globally affine. Conversely, a full affine placement has a three-dimensional period space. The affine counts in the first table are computed by enumerating the coefficient tuples with distinct subset sums after normalizing the height coefficient to 1, then multiplying by p for the constant height offset. [Rédei–Megyesi theorem in Ball’s paper](https://web.mat.upc.edu/simeon.michael.ball/hassedirection.pdf) · [Period-plane checker](./check-toroidal-queens-period-planes.cjs)

The earlier exact unrestricted small-prime counts and the large-prime nonaffine construction remain separate. No claim is made about priority of these classifications.

## Relation to the existing Lab computation

The Lab already verified all 353,220 pairs in the earlier side-29 witness z=2x+11y^15 and checked projected period-line cases at sides 17, 19 and 23. Its saved JSON lists all 16 side-23 projected classes as complete with zero nonlinear leaves, independently corroborating that entry of the table. The older program tabulates possible directions at sides 29 and 31 without enumerating their projected graphs. The full side-29 and side-31 period counts and the four-dimensional period-plane classification are the extensions in this note. [Lab code](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/CountingFullPlacementsModular/computations/mrl_06132045.py) · [Lab result](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/CountingFullPlacementsModular/computations/mrl_06132045.result.json)

## Congruences for the unrestricted counts

The additive translation group acts on all full placements. In dimension three, an aperiodic placement has orbit size p³. In dimension four, a placement with period rank below two has orbit size p³ or p⁴. Therefore the unrestricted count in each entry of the first table is congruent to the corresponding classified count modulo p³. This gives independent numerical checks on any future complete enumeration.

| Side | Modulus p³ | Unrestricted dimension 3 residue | Unrestricted dimension 4 residue |
| ---: | ---: | ---: | ---: |
| 23 | 12,167 | 6,624 | 9,913 |
| 29 | 24,389 | 1,856 | 19,372 |
| 31 | 29,791 | 19,344 | 29,605 |

## Reproduction

From the repository root, run `node ResearchNotes/check-toroidal-queens-all-periods.cjs` and `node ResearchNotes/check-toroidal-queens-period-planes.cjs`. Each also accepts one of 23, 29, or 31 to check only that side. The first checker complements the zero-coordinate checker in the earlier note.

The [minimum-direction quotient theorem](./ToroidalQueensMinimumDirections.md) gives a sharp asymptotic for the specified subclass in every fixed dimension.
