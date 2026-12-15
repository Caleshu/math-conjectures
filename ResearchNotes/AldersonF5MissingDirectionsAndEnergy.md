# Missing directions and additive configurations for 25 points over F5

**Status.** Necessary conditions for a counterexample to the $25$-point direction problem over $F_5$ associated with [Alderson's conjecture](https://arxiv.org/html/2607.22297v1#S8). They do not exclude all counterexamples.

Write $D$ for the determined directions of $S\subset F_5^4$, with $|S|=25$, and $B=\operatorname{PG}(3,5)\setminus D$. Assume $D$ contains no projective line. Then:

- $|B|\ge37$, and if $B$ contains no projective line, $|D|\le110$.
- $S$ has at least 13 four-point subsets with an equal-sum pairing, or at least 19 when $B$ contains no projective line. These subsets **can be collinear**. Some point lies in at least three of them (four in the no-missing-line case).
- Some affine hyperplane contains at least 8 points of $S$, while [none contains more than 11](AldersonAG3DirectionThresholdF5.md).

## Missing directions

A planar blocking set with at most eight points contains a line. Indeed, if it contains no line, any line meeting it in $r$ points has an exterior point. The other five lines through that point require five distinct selected points off the original line, so $r\le n-5$, where $n$ is the blocking set size. For $n=8$ this gives $r\le3$, and counting 31 lines, 48 incidences and 28 pairs gives intersection counts $a_3=11$, $a_2=-5$. For $n\le7$ all intersections have size at most two, and then $\binom n2=6n-31$ has no solution (for $n\le5$ blocking is impossible by incidence count alone).

Now $B$ blocks every projective line, and it contains no projective plane: otherwise each of the five cosets of the corresponding vector hyperplane contains at most one point of $S$. If $|B|\le36$, take an inclusion-minimal blocking subset $B_0\subseteq B$ and a tangent line $\ell$ at any $P\in B_0$. The six projective planes through $\ell$ partition $B_0\setminus\{P\}$ and each contributes at least five points; one with no full line contributes at least eight. Since there are at most 35 points outside $P$, at least five of the planes contain full lines through $P$ or elsewhere. In fact, those with exactly five points outside $P$ have a full line through $P$. More generally, a full line in a plane through $\ell$ must meet $\ell$ at $P$, since $\ell\cap B_0=\{P\}$; hence all five planes supply different full lines through $P$.

In the quotient plane at $P$, let $K$ be the directions of all $k$ full lines through $P$. Here $5\le k\le7$, $K$ contains no line, and the set $R$ of other points of $B_0$ has $|R|\le10$. At least two quotient lines miss $K$: zero is disallowed by the planar bound, and if just one misses $K$, adding one point on it makes a blocking set of size at most eight. The resulting line would give five selected points on one line of the original $K$, with at most two selected points off it. Then at least three of the other lines through the missing sixth point miss $K$, a contradiction.

The two planes corresponding to two quotient lines missing $K$ contain no full $B_0$-line through $P$. If each contains a full line off $P$, their union contributes at least 11 points of $R$. If just one does, there are at least five points of it outside the other plane and at least eight points of $R$ in the other plane. If neither does, each contributes at least eight points of $R$ with overlap at most four (five on their common line together with $P$ would be a full line). All cases contradict $|R|\le10$. Thus $|B|\ge37$ and $|D|\le119$.

If $B$ contains no line, each of the 156 projective planes contains at least nine points of $B$ by the planar bound, hence at most 22 of $D$. Each direction belongs to 31 planes, so $|D|\le\lfloor156\cdot22/31\rfloor=110$.

## Additive structure

Group unordered pairs of $S$ by their difference modulo sign, with counts $n_i$. These sum to 300 and there are at most $2|D|$ nonempty classes, so $\sum_i\binom{n_i}{2}\ge300-2|D|$. A collision counts either a three-point progression (one shared endpoint) or one of the two pairs of opposite edges associated with an equal-sum pairing (disjoint endpoints). In odd characteristic a four-set has at most one equal-sum pairing, and in characteristic 5 a three-set has at most one midpoint. Thus if $T$ counts progressions and $E$ counts equal-sum four-sets, the collision count is $T+2E$.

For $z\in F_5^4$ let $m_z$ count pairs of distinct points of $S$ with midpoint $z$. Then $E=\sum_z\binom{m_z}{2}$ and $T=\sum_{z\in S} m_z\le25+E$. Therefore $3E\ge275-2|D|$, giving the claimed bounds on $E$. Four incidences per four-set imply the vertex-incidence bounds.

An equal-sum four-set lies in an affine plane $A$, even when collinear. If $k=|A\cap S|\ge4$, the six hyperplanes through $A$ cover every point outside $A$ exactly once, so the sum of their occupancies is $25+5k\ge45$. One therefore contains at least eight points.

**Attribution and limitation.** Astra proposed the tangent argument and the energy count. The proof above preserves collinear configurations in the count, so it does not justify a subsequent reduction that assumes the forced four-point sets are nondegenerate parallelograms.
