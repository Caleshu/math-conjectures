# An exact obstruction to sparse convex-layer reservoirs

**Scope.** This is an exact example and design constraint for ordinary mobile mutual visibility, not a disproof of [Ndjatchi et al., Question 7.7](https://arxiv.org/html/2612.29284v1#S7.SS4). It is useful because the two nested convex-layer boundaries themselves cannot serve as a ten-segment reservoir with only a few replacements.

Let the ten points be \(v_i=(i,i^2)\), \(0\le i\le6\), together with \(A=(5/2,69/10)\), \(B=(9/2,209/10)\), and \(C=(2,15/2)\). The outer hull is the heptagon with vertices \(v_i\); the three other points lie strictly within it. Write \(ij\) for the segment between \(v_i,v_j\), and interpret outer indices modulo 7. All point triples are noncollinear, as checked using the integer coordinates obtained by scaling by ten. Let \(L\) consist of the seven outer sides and the three inner triangle sides.

For a legal ordinary mobility walk with exactly nine holes, write \(E\) for the union of all holes appearing during the walk, and \(p\) for the maximum number of simultaneous holes outside \(L\). If \(|E|\le r\), the smallest possible \(p\) is

| Reservoir bound \(r\) | Minimum peak \(p\) |
|---:|---:|
| 10 | 6 |
| 11 | 4 |
| at least 12 | 3 |

No walk has support smaller than ten. At peak three and support at most twelve, the nonboundary portion of the support is uniquely \(U=\{2A,3A,4B,5B,25\}\), but the boundary portion is **not** unique: there are exactly four possibilities.

## Lower bounds

For each pair of distinct intersecting segments \(s,t\), set \(W(s,t)\) equal to the pair together with every segment disjoint from both. By Lemma 2.2 of the source, a nine-hole set is admissible exactly when it meets every \(W(s,t)\). A mobile walk must have at least two members of each \(W(s,t)\) in its support \(E\); otherwise the only witness remains vacant throughout. A walk is successful if its hole sets have empty intersection (Lemma 6.1). These facts use ordinary, not completely labeled, mobility.

Put \(d_i=i(i+3)\) and consider the seven crossing pairs \(D_j=(d_j,d_{j+2})\). For any segment \(g\), let \(M(g)=\{j:g\in W(D_j)\}\). The complete list of nonempty sets is:

| Segment | Indices |
|---|---|
| 2A | 1,3,5 |
| 3A | 2,4,6 |
| 4B | 0,3,5 |
| 5B | 1,4,6 |
| 0C | 1,3,6 |
| 6C | 0,5 |
| 1C | 2,4 |
| d_i | i−2,i (mod 7) |

The table follows by testing endpoint incidences and strict half-plane crossings with integer orientation determinants; its exhaustive exact replay is included below. No layer side occurs in the table. Since a hole witnesses at most three of the seven pairs, every admissible state uses at least three nonboundary holes. Double coverage of all seven pairs needs at least five distinct nonboundary holes. For exactly five, at least four of their sets must have size three. Among those sets, index 0 occurs only for 4B and index 2 only for 3A, so the fifth segment must cover both, forcing 25. Four other necessary sets are then forced: 3A and 4B, followed by 5B and 2A to cover indices 4 and 5 twice. Thus these five are precisely U.

Four additional pairs have the following intersections of their witness sets with L∪U (verified by the same exact orientation test):

| Pair | Witnesses in L∪U |
|---|---|
| (40,5A) | 12,23 |
| (03,2B) | 45,56 |
| (36,24) | 01,5B |
| (14,35) | 06,2A |

Double coverage therefore forces six boundary segments if exactly five nonboundary segments occur. Thus support size at most ten requires at least six nonboundary segments and at most four boundary segments. Any boundary segment in E must be occupied at some time, so at one state the number of boundary holes is at most three, yielding p≥6. If no boundary segment ever occurs, p=9. Likewise support at most eleven forces at most six boundary segments and p≥4. For every reservoir size the first table gives p≥3. Finally, nine fixed holes can never be mobile, yielding the lower bound of ten on support.

## Attainment and exact restricted classification

For r=10 take the support {01,0C,1C,23,2A,3A,45,4B,56,6C}. Each of its ten nine-element subsets is admissible, and they lie in a connected class, so visiting all of them visits every initial hole. The peak is six.

For r=11 take U together with {01,06,12,23,45,56}. The exact checker finds a connected class of 22 admissible nine-hole states with peak at most four and empty intersection. A traversal of a spanning tree of this class supplies a legal walk; the lower bound forces peak four.

For peak three each state has exactly six boundary and three nonboundary holes. Mobility and the lower bounds force at least seven distinct boundary and five distinct nonboundary segments. If the reservoir has size at most twelve, both are equalities. By the table, every state's nonboundary triple must be one of

2A,3A,25; 2A,5B,25; 4B,5B,25; 2A,3A,4B; 3A,4B,5B.

There are 120 possible seven-element boundary supports T contained in L, seven possible omitted boundary sides within each T, and five nonboundary triple types. Test these 4,200 states against every witness pair. Of the five types in the displayed order, 8, 20, 8, 180, and 180 are admissible (counting a state separately for each containing T), or 396 altogether. The only boundary supports for which the legal-state graph has a connected class with empty intersection are the seven outer sides, and {01,06,12,23,45,56} with any one of AB, BC, AC.

For the all-outer support, an explicit eleven-slide certificate is given by writing H(Q,i) for Q plus six outer sides with h_i=i(i+1) omitted. Put a=2A, b=3A, c=4B, d=5B, e=25, and use the successive states

abe[3], abc[3,1,4,6,3], bcd[3,0,2,5,3], cde[3],

where Q[i_1,...,i_k] abbreviates successive H(Q,i_j). Every state is admissible, each consecutive exchange is disjoint, all outer sides are omitted at least once, and no nonboundary segment remains a hole throughout. The number of robots is 45−9=36.

## Reproducible certificate

Run `node check-layer-reservoir.js` ([source](check-layer-reservoir.js)). It verifies all 120 point triples, all 535 intersecting segment pairs, the lower-bound tables and unique five-member double cover, legal transitions and success for the three supports, and the complete restricted 4,200-state classification by integer orientation and BigInt bit masks. The code evaluates every intersecting pair, including shared endpoints.

This is a computer-assisted exact calculation for one fixed configuration. The source-aware Lab run proposed a restricted characterization, but independent exact replay corrected its counts (396, not 348) and its incorrect uniqueness claim for the boundary portion. The lower bounds and the explicit eleven-slide witness survived. This is neither a universal nine-hole construction nor a counterexample to Question 7.7; no claim of peer review or Lean formalization.
