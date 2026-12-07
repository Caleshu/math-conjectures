# The multiplicity-free gonality of the six-dimensional cube is 32

A multiplicity-free divisor places at most one chip on each vertex. The following finite proof shows that no such divisor of degree at most 31 on Q6 has positive rank. The matching upper bound places one chip on each vertex of one parity. At any unoccupied vertex, firing its complement is legal and brings a chip to it. This is an independent restricted result alongside the [written unrestricted proof](../Conjectures/GonalityQ6/SIGNED_CUBE_PROOF.md). The face criterion applies to squarefree divisors.

## A one-move criterion for every hypercube

Let q be an unoccupied vertex. Start Dhar's burn at q with zero-chip vertices burning after one burned neighbor and one-chip vertices burning after two. Every vertex added has a burned neighbor. The terminal burned set B is therefore connected, and every outside vertex has at most one neighbor in B.

A connected vertex set of a cube with this last property is a coordinate face. To see this, start from one vertex and grow through an ordering of B in which each new vertex is adjacent to the preceding set. Inductively the face spanned by the preceding set is contained in B. If the next vertex leaves that face in a new coordinate, its translate lies in a parallel copy. From the new vertex, spread across that parallel copy. Each next vertex has one neighbor in the old face and another in the growing parallel copy, so it also belongs to B. This doubles the old face along the new coordinate. At the end the face spanned by B lies in B and hence equals B.

If B is the entire cube, Dhar's reduced-divisor criterion shows that the debt at q cannot be paid. If B is a proper face, each external neighbor already has a chip and has exactly one neighbor in B. Thus firing the complement of B is legal and sends chips into q immediately. Conversely, any proper coordinate face containing q with all its external neighbors occupied is a one-move certificate by the same firing argument. A squarefree divisor has positive rank exactly when every empty vertex is contained in some proper face with fully occupied external vertex boundary.

## Exhaustive reduction

A j-dimensional face in Q6 has (6−j)·2^j external neighbors, counted by the first flipped fixed coordinate. The budget permits only j=0,1,2,3. At least 33 vertices are empty. Some coordinate matching edge has two empty ends, so by symmetry pin the ends to 0 and 1. The final face burned from 0 contains both vertices. By permuting the other coordinates, its free axes can be taken as the low j bits, for j=1,2,3. Require its boundary to be occupied at the root of each search.

The search maintains forced occupied and empty masks and a budget. If a forced empty vertex has no compatible face within the budget, reject. If it has compatible faces but none has its boundary fully assigned occupied, branch by forcing all missing boundary vertices for each candidate. A completion must use at least one candidate. If all forced empties are already defended, branch on both assignments to an undecided vertex. When the budget reaches zero all undecided vertices must be empty, so check every empty vertex. Each child assigns at least one previously undecided vertex. Every feasible squarefree divisor of degree at most 31 is covered.

An additional all-dimensions restriction follows from the face criterion. If the divisor is squarefree and its support independent, below 2^(n−1) chips there is an adjacent empty pair. Its burned face has dimension at least one. If that face is proper, its external boundary contains two adjacent vertices obtained by translating the empty edge along a fixed coordinate. Both would need to be occupied, contradicting independence.

[Reduced divisors and multiplicity-free gonality](https://arxiv.org/html/2107.12955) · [Dhar exposition by Beougher and coauthors](https://arxiv.org/html/2407.05158) · [Published context for the ordinary Q6 question](https://adam-journal.eu/index.php/ADAM/article/download/1792/1681#page=29)

## Replay

The three anchored Q6 cases visited 416,691, 37,001 and 1,021 nodes for dimensions 1, 2 and 3. All were excluded. Direct Dhar on Q4 agreed with the criterion in all 524,288 empty-sink cases. A separate run with only the origin pinned as empty also excluded each of the same three anchored face dimensions.


[Reproducible checker](./check-hypercube-multiplicity-free-q6.cjs), run with Node.js.
