# Maximum balanced separated sets in the hypercube

A subset of \(Q_n\) is balanced if it contains equally many even- and odd-weight vertices. Call it \(R\)-separated if every chosen even vertex is at Hamming distance greater than \(R\) from every chosen odd vertex, where \(R\) is positive and odd. For \(R=1\) this is a balanced independent set.

## The maximum size, its equality cases, and their number

Write \(n-1=2t+\epsilon\), where \(\epsilon\in\{0,1\}\), and \(R=2s+1\). Let \(r=t-s-1\). If \(r<0\), only the empty set is possible. Otherwise the maximum size and the number attaining that size on the labeled cube are

| Dimension | Maximum size | Number of maximizers |
| --- | --- | --- |
| Odd \(n\) | \(2\sum_{j=0}^{r}\binom{2t}{j}\) | \(2^{n-1}\) |
| Even \(n\) | \(4\sum_{j=0}^{r}\binom{2t}{j}\) | \(2^{n-2}\binom n2\) |

In every nonempty case the maximizers form one orbit under parity-preserving cube automorphisms. The following constructions specify each maximal-size set exactly once.

- When \(n\) is odd, choose a vertex \(c\) of parity \(r\bmod2\). Take the even vertices within distance \(r\) of \(c\).
- When \(n\) is even, choose an unordered pair of vertices \(c,d\) of parity \(r\bmod2\) at distance two. Take the even vertices within distance \(r\) of either \(c\) or \(d\).
- In both cases, add all odd vertices at distance greater than \(R\) from the selected even vertices.

At \(R=1\), the maximum-size formula is Ben Barber's published answer in both parities. It resolves the size question cataloged in MathResearchLab. The all-maximizer classification and count below follow from Eero Räty's equality results. The argument also covers larger odd \(R\). [Barber's Theorem 1](https://arxiv.org/pdf/1210.4029) · [Räty's Proposition 5 and Theorem 21](https://arxiv.org/pdf/1806.11061) · [Lab problem](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/EquiIndependenceNumberHypercube)

## Project the parity classes and apply isoperimetry

Delete the last coordinate separately from each parity class of \(Q_n\). Each projection is a bijection onto \(Q_m\) for \(m=n-1\). If the projected distance between an even and an odd vertex is \(a\), their original distance is \(a\) for odd \(a\) and \(a+1\) for even \(a\). Since \(R\) is odd, their original distance is at most \(R\) exactly when their projected distance is at most \(R\).

Write \(A,B\subseteq Q_m\) for the projected even and odd parts. Let \(N_h(A)=\{x:\operatorname{dist}(x,A)\le h\}\) be the closed radius-\(h\) neighborhood. A balanced \(R\)-separated set with \(|A|=|B|=k\) exists for a given \(A\) if and only if
\[
 k+|N_R(A)|\le2^m.
\]
For \(r<0\) we have \(R\ge m\), so all cross pairs are forbidden.

For \(r\ge0\), let \(C\) be the radius-\(r\) ball about zero if \(\epsilon=0\). If \(\epsilon=1\), let \(C=\{0,1\}\times B_{2t}(0,r)\), with the free coordinate first in lexicographic order. Both \(C\) and \(N_R(C)\) are initial segments of simplicial order. In the second case this follows because the product consists of all vertices of total weight at most \(r\), followed by the weight-\(r+1\) vertices with first coordinate 1. The same description holds after enlarging the radius to \(r+R\).

Since \(2r+R=2t-1\), complementation in the \(2t\) fixed coordinates gives
\[
 |C|+|N_R(C)|=2^m.
\]
Harper's vertex-isoperimetric theorem says that for a fixed cardinality a simplicial initial segment minimizes every closed neighborhood. Its minimum size is nondecreasing in the cardinality, since these initial segments are nested. Thus \(|C|\) is the largest possible \(k\). At this size \(B\) must be \(Q_m\setminus N_R(A)\), and \(A\) must minimize \(|N_R(A)|\).

## Every extremal projection minimizes its one-step neighborhood

For \(R=1\) this is immediate. Suppose \(R>1\). If \(|N_1(A)|>|N_1(C)|\), let \(J\) be the first \(|N_1(C)|+1\) vertices of simplicial order. Its extra vertex has weight \(r+2\) in the \(2t\) fixed coordinates. In the product case its free coordinate is 0, because every weight-\(r+2\) vertex with free coordinate 1 is already in \(N_1(C)\). Extend its support in the \(2t\) fixed coordinates to size \(r+R+1\), which is at most \(2t\). The resulting point lies in \(N_{R-1}(J)\) and outside \(N_R(C)\). Moreover \(N_{R-1}(J)\) contains \(N_R(C)\) because \(J\) contains \(N_1(C)\). By Harper and monotonicity,
\[
 |N_R(A)|=|N_{R-1}(N_1(A))|\ \ge\ |N_{R-1}(J)|\ >\ |N_R(C)|,
\]
a contradiction.

When \(m\) is even, the equality case at the size of an exact ball says \(A\) is an exact radius-\(r\) ball. When \(m\) is odd, \(|C|=|B_m(0,r)|+\binom{m-1}{r}\), the size to which Räty's Theorem 21 applies. It follows that \(A\) is a union of two radius-\(r\) balls whose centers are at distance one or two.

Each such ball or union also attains the required \(R\)-neighborhood size. A union with centers at distance one is a product of one free coordinate and a ball in the remaining coordinates. For centers at distance two, put the two differing coordinates first, with centers \(00\) and \(11\) and both remaining centers zero. The four slices have radii \(r,r-1,r-1,r\). The total size is \(2|B_{m-2}(0,r)|+2|B_{m-2}(0,r-1)|=2|B_{m-1}(0,r)|\). The same calculation with \(r+R\) holds after enlarging the two balls. We use the empty ball at radius \(-1\).

## Lift the centers and count

Lift each projected center to the unique full-cube vertex of parity \(r\bmod2\). A projected distance \(a\) from a center to an even vertex lifts to \(a\) if \(a\equiv r\pmod2\) and to \(a+1\) otherwise. Hence a projected point is within radius \(r\) exactly when its even lift is within radius \(r\) of the lifted center. A projected center pair of distance one or two lifts to distance two. Conversely a full-cube center pair of the same parity at distance two projects to distance one or two.

A radius-\(r\) ball uniquely determines its center in the dimensions used here. More generally, a ball of radius \(r\) contained in another ball of the same radius and dimension \(d>r\) must have the same center. If the first center has positive weight relative to the other, flipping up to \(r\) zero coordinates gives a point of weight above \(r\). For a union with centers at distance one, apply this observation to its product description to recover both projected centers. At distance two, consider the slice through a candidate center in the two differing coordinates. Its radius-\(r\) ball in the remaining \(m-2\) coordinates must fit in that slice. In the \(01\) or \(10\) slice this is impossible, as the slice has radius \(r-1\). In the \(00\) or \(11\) slice the equal-radius observation identifies the center. This proves that the only full radius-\(r\) balls contained in either type of union are the two given ones, and ensures unique parametrization.

There are \(2^{n-1}\) full-cube vertices of the specified center parity. Each has \(\binom n2\) possible distance-two partners, all of the same parity. Divide by two to count unordered pairs. The resulting even part fixes the odd part, as shown above. Coordinate permutations and translations by even vertices act transitively on the centers or center pairs, proving the single-orbit statement.

## Checks and scope

I exhaustively tested every projected even-part subset for \(n\le5\) at every relevant odd \(R\). I also generated every predicted maximizer and checked cardinality, separation and distinctness through \(n=9\). At \(R=1\), the counts for \(n=1,\ldots,9\) are \(1,1,4,24,16,240,64,1792,256\). The original lab's size formula needs no further search. An earlier Q7 reduction already used the \(n=6\) orbit. The theorem above supplies all dimensions, exact labeled counts, and arbitrary odd \(R\). No publication priority is asserted for these consequences.


## Explicit odd halves and independent audit

For odd \(n\), the odd half is exactly the odd part of the radius-\(r\) ball about the antipodal center \(\bar c\). Under parity projection the complement of the radius-\(r+R\) ball is the radius-\(r\) ball at the projected antipode, since \(2r+R=n-2\). The full antipode has the required odd-half center parity \(r+1\).

For even \(n\), suppose the two even-half centers \(c,d\) differ in coordinates \(i,j\). Delete coordinate \(i\) for the parity projection so the projected halves are products with coordinate \(j\) free. The odd projection is the same product with the radius-\(r\) ball on the other \(n-2\) coordinates centered at the opposite point. The full odd-half centers are then \(\bar c\oplus e_i\) and \(\bar c\oplus e_j\); take the odd vertices within radius \(r\) of either. These two centers have parity \(r+1\). This makes both halves explicit and avoids taking a full neighborhood.

An independent depth-first search generated every feasible projected half in \(Q_6\) at the stated optimum and checked that one more vertex per half is infeasible. It found exactly 240 when \(R=1\) (half size 10) and exactly 240 when \(R=3\) (half size 2), and verified the \(Q_5\) counts 16 at both separations. The check used integer bit masks for projected neighborhoods and pruned only once the union exceeded \(2^{n-1}-k\), a necessary and sufficient condition at fixed half size \(k\).
