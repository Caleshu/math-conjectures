# Extremal closed and L-Grundy domination

**Source.** Tanja Dravec, [Grundy Domination Invariants, CALDAM 2024 pre-conference school, Problem 3, pp. 4–5](https://events.iitbhilai.ac.in/caldam2024/pre-conf/pre-confAbstract.pdf#page=9). The ordinary closed and L-Grundy equality questions are answered here; the total variant was treated separately in [GrundyTotalDominationEquality.md](GrundyTotalDominationEquality.md). This is an AI-assisted independent proof, not a priority claim or refereed/Lean-verified result. The reverse-order observation is closely related to C.-H. Lin's already-known zero-forcing duality (Lemma 2.1, [arXiv:1706.00798](https://arxiv.org/abs/1706.00798)); Herrman and Smith [arXiv:2108.12264](https://arxiv.org/abs/2108.12264) proved the L upper bound and gave partial results at minimum degree one. The contribution here is an equality criterion with a polynomial recognition algorithm and a path-family structural description for closed equality.

## Theorem

Let G be a nonempty simple graph of order n and minimum degree δ. Write N(v) and N[v] for open and closed neighborhoods, D for the minimum-degree vertices, and d_F(v)=|N(v)∩F|. For q=1,2 define an obstruction to be a nonempty F such that every vertex inside F has at least q neighbors in F and every vertex outside F has either zero or at least two neighbors in F.

* Closed Grundy equality γ_gr=n−δ holds exactly when some y∈D has N[y] intersecting every q=1 obstruction.
* For δ≥1, L-Grundy equality γ_gr^L=n−δ+1 holds exactly when some y∈D has N[y] intersecting every q=2 obstruction.

Both criteria are testable in O(n(n+m)) time, m=|E(G)|, and if they hold, a witnessing sequence is returned. For δ=0, closed equality holds precisely for edgeless graphs; L equality at n+1 is impossible.

## Ordering lemma

For closed sequences, each distinct selected vertex v must have a witness in N[v] outside the union of the earlier closed neighborhoods. For L sequences the witnesses are still in N[v] but the earlier *open* neighborhoods are excluded.

A set S has a legal ordering in the respective variant if and only if it contains no q-obstruction. To see this, let T be the set currently under consideration. Call v∈T eligible for deletion if it could legally follow every other element of T, regardless of their order (this is a local test, not an assertion that the prefix itself can be ordered). If the witness is v itself, eligibility is equivalent to d_T(v)=0. If the witness is z≠v, then N(z)∩T={v}; for the closed variant z must also be outside T. In the L variant z may lie inside T.

Thus a nonempty set with no eligible deletion is exactly an obstruction: closed requires no internally isolated vertex and no outside unique neighbor; L additionally excludes internal degree one. Every subsequence of a legal sequence is legal, so no obstruction can occur as a subset. Conversely, if S contains no obstruction, delete an eligible vertex repeatedly until empty; reversing the deletion order gives a legal sequence. No deletion can remove a vertex in an obstruction F⊆T: its local witness would contradict one of the defining counts of F.

For an algorithm, maintain d_T(z) for every vertex z, together with membership in T. Queue vertices in T of internal degree zero, and the unique remaining neighbor of z when d_T(z)=1 (for closed, only when z∉T). Whenever a deletion turns a vertex into an outside witness, test it too. Ignore stale queue entries by verifying the witness or degree. Each count decreases monotonically; scan an adjacency list to find the unique neighbor only when count first reaches one, or when a closed witness first becomes external at count one. Each deletion updates its incident counts. Hence O(n+m) time per initial set; testing at most n choices of y proves the claimed complexity.

## Equality proof

For a closed sequence of length k, choose its last witness y. Its k−1 predecessors avoid N[y], so k−1≤n−d(y)−1≤n−δ−1. Equality forces d(y)=δ and the predecessor set S_y=V\N[y]. By the lemma S_y contains no obstruction. Conversely, order S_y using the lemma and append y, which is its own legal witness.

For an L sequence the last witness y gives k−1≤n−d(y)≤n−δ. Equality forces d(y)=δ and the predecessors to be V\N(y)=S_y∪{y}. Their subsequence on S_y is legal, so S_y contains no q=2 obstruction. Conversely, order S_y, append y, and append any neighbor of y. Both appended vertices can use y as a witness, since neither the vertices of S_y nor y have y in their open neighborhoods. This has length |S_y|+2=n−δ+1. Finally S_y contains no obstruction exactly when N[y] intersects every obstruction.

## Closed equality: a path characterization

For n−δ≥2, closed equality is equivalent to the existence of distinct nonadjacent minimum-degree vertices x,y satisfying the following. Put A=N(x)\N(y), B=N(y)\N(x), W=V\(N[x]∪N[y]), p=|A|=|B|. There is exactly one family of p pairwise vertex-disjoint paths from A to B using each endpoint once, with internal vertices in W and arbitrary pairing of endpoints; the unused vertices of W form an independent set. Length-one paths and the empty family (p=0) are permitted.

Indeed, in an extremal closed sequence the first vertex x covers at least δ+1 vertices, and each of the following n−δ−1 choices covers at least one. Therefore all these bounds are exact. Let y be the last newly covered vertex; it has minimum degree, is nonadjacent to x, and can replace the original last choice. The intermediate choices exhaust R=B∪W; their newly covered vertices exhaust C=A∪W. In a bipartite graph with distinct copies of R,C, join r to c if r=c or rc is an edge. Pair each intermediate choice with its newly covered vertex. The resulting perfect matching is unique: in chronological order each row is adjacent only to its own or earlier matched columns, forcing the matching one row at a time.

Conversely, in a bipartite graph with a unique perfect matching there is a degree-one row if it is nonempty. Otherwise each row could point to another row whose matched column it can take, giving a directed cycle and another matching. Repeatedly remove a degree-one row and its column. The resulting ordered pairs (r_i,c_i) have r_i nonadjacent to c_j whenever i<j. Thus (x,r_1,…,r_{n−δ−2},y) is a legal sequence: each c_i is untouched by x and earlier rows, and y is untouched before the last step.

Project a residual perfect matching by directing column labels to row labels, identifying the copies of every w∈W. The components are disjoint A-to-B paths and cycles in W, including loops. Uniqueness forces every cycle to be a loop, since any longer cycle can be replaced by diagonal loops. Two different path families give distinct matchings; an edge between unused vertices would allow a two-cycle replacing their loops. Conversely, a unique path family and independent unused W force every projected matching to consist of those paths and the remaining loops. This proves the characterization, including the empty residual graph. Complete graphs (n−δ=1) satisfy closed equality directly.

At δ=1, the path criterion gives precisely caterpillar trees (including stars and K2). If leaves x,y share a neighbor, the unused vertices are independent and, by minimum degree one, each must attach to that neighbor. If their neighbors differ, the unique path between them has no chord, and every unused vertex must attach to exactly one path vertex: independence and minimum degree force at least one attachment and two would create an alternative path. The converse follows by selecting leaves at opposite ends of the non-leaf path. For L equality at δ=1, every obstruction avoids every leaf and its neighbor, so equality holds exactly when the graph contains no q=2 obstruction at all. This takes one linear-time deletion test. These special cases are included for context, not claimed independently new.

## Checks

A separate subset-DP enumerates legal sequences for every labeled graph through six vertices. It compares closed equality against both the obstruction test and the unique residual matching test on 33,867 graphs, and L equality against its obstruction test on 28,263 isolate-free graphs. There were zero discrepancies; the respective equality counts were 6,764 and 22,223. The [runnable checker](check-closed-l-grundy-equality.js) corroborates the proof but is not a substitute for it.
