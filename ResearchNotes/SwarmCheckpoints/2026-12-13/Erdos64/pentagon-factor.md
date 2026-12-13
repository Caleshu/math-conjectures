# Power-of-two cycles in arbitrary pentagon truncations

Private draft, 13 December 2026. This is a special case of Erdős #64.

**Theorem.** If a finite simple cubic graph has a spanning family of vertex-disjoint 5-cycles, it has a simple cycle of length \(2^j\) for some \(j\ge 2\). In fact, it suffices to contain such a nonempty cubic subgraph. No connectivity, orientability, face, or symmetry assumption is needed.

**Setup.** Contract the specified 5-cycles, called pentagons, to obtain a multigraph \(B\). The edges outside the factor form a perfect matching. A loop of \(B\) is a chord of a pentagon in the original graph and gives a 4-cycle. At a pentagon traversed by a cycle of \(B\), the incoming and outgoing vertices are distinct. Call the turn *near* if they are adjacent on the pentagon and *far* otherwise. Including the next matching edge, the available lengths are \(\{2,5\}\) and \(\{3,4\}\), respectively. In particular a pair of parallel edges forces a 4- or 8-cycle, by taking the two short arcs for two near turns, \(5+3\) for mixed turns or \(4+4\) for two far turns.

A simple \(k\)-cycle of \(B\) with \(b\) far turns gives precisely the following lengths by choosing an arc at each turn

\[
  2k+b+3i+j,\qquad 0\le i\le k-b,\quad 0\le j\le b.
\]

All choices lift to simple cycles because the used pentagons are pairwise disjoint. If \(b\ge 2\), the intervals for successive \(i\) touch or overlap and every integer from \(2k+b\) through \(5k-b\) is attainable. In particular, a 4-cycle of \(B\) forces an 8- or 16-cycle, for every \(b\). When \(b=0\) use 8, when \(b=1\) use \(9+6+1=16\) and for \(b\ge2\) use the interval. Thus we may take \(B\) simple and 4-cycle-free.

**Walk.** Start with any directed edge of \(B\). At its head choose a near turn, then a near turn, then a far turn, and repeat these three instructions indefinitely. Each instruction offers exactly two outgoing edges, neither reversing the incoming edge. We will show that in the absence of a power-of-two cycle in the original graph at least one of those edges always goes to a new vertex. This contradicts finiteness.

Suppose so far the path is simple. An exit back to an earlier vertex closes a simple \(k\)-cycle of \(B\). Its \(k-1\) turns after that earlier vertex obey consecutive instructions, and the closing turn at the earlier vertex is unrestricted. Thus
\[
 \lfloor(k-1)/3\rfloor \le b \le \lceil(k-1)/3\rceil+1.
\]
For \(k=6\) one has \(1\le b\le3\). If \(b=1\), use \(13+3=16\), and otherwise the interval contains 16.

For \(k\ge7\) we have \(b\ge2\). Write \(L=2k+b\) and \(R=5k-b\). A gap requires a power \(P\) with \(P<L\le R<2P\), so \(R\le2L-3\). Since \(R-2L=k-3b\), the upper bound on \(b\) leaves only the following cases.

* If \(k=3q\), only \(b=q+1\) remains. Then \([L,R]=[7q+1,14q-1]\), forcing \(P=7q\).
* If \(k=3q+1\), we have \(b\le q+1\), so \(R\ge2L-2\).
* If \(k=3q+2\), only \(b=q+2\) remains. Then \([L,R]=[7q+6,14q+8]\), forcing \(P=7q+5\).

Both forced values are impossible since powers of two are congruent to \(1,2,4\) modulo seven. This proves the asserted length coverage.

Only closures of lengths 3 and 5 could remain. The two candidate edges have different other ends since \(B\) is simple. If both closed the path, they would lead to predecessors two and four edges behind the current vertex. Those two edges together with the two path edges between their other ends form a 4-cycle of \(B\), already excluded. This proves the theorem.

**Consequence.** Every finite simple vertex-transitive cubic graph of girth five satisfies Erdős #64. One can deduce the existence of a pentagon factor directly. In the absence of an 8-cycle, two intersecting pentagons share exactly two consecutive edges. Indeed, the shorter arc between any two vertices of a pentagon is the unique shortest path between them by girth. Intersections are therefore connected paths of length at most two. A single common vertex is impossible by cubicity and a single common edge would give an 8-cycle.

Let \(r\) be the number of pentagons through a vertex. It is constant and positive by vertex transitivity. Fix an edge on two or more pentagons. Their two continuations at its ends form a subset of a \(2\times2\) grid. Opposite entries are impossible because the corresponding pentagons would share just that edge. Consequently one endpoint has a fixed continuation. Each other continuation at the other endpoint determines at most one pentagon, since two pentagons cannot share three edges. Thus each edge is used at most twice. At each vertex the sum of the three counts is \(2r\le6\), so \(r\le3\). If \(r=3\), every edge count is two and all three turns are used once at every vertex. This would make every edge mixed at both ends, excluded by the grid argument. If \(r=2\), the middle vertex of a shared two-edge path has incident counts \(2,2,0\). At either outer endpoint the counts are \(2,1,1\), contradicting vertex transitivity. Hence \(r=1\), which supplies the spanning pentagons.

**Context.** Section 9 of [Fang's December 10 preprint](https://hexagonmath.org/pdf/2612.01080v1) gives the reduction for vertex-transitive cubic graphs of girth five and treats pentagon truncations with a suitable pair of faces. Its two arc choices are the starting point here. The walk removes the extra condition on the rotation system. The unrestricted conjecture is not asserted.

## Heptagonal factors

**Theorem.** Suppose a finite simple cubic graph admits a spanning family of vertex-disjoint 7-cycles whose contraction to vertices gives a simple graph \(B\). It contains a power-of-two cycle. The conclusion also holds if the spanning cycles have length seven and the graph has girth at least seven. Indeed a chord contradicts that girth, and for two matching edges between the same two heptagons the possible pairs of turn distances are \(11,12,13,22,23,33\) in sorted order. For \(11,12,13,22\), the short lifts have lengths \(4,5,6,6\), respectively. For \(23\) the lengths \(3+5\) give 8, and for \(33\) use \(4+4\). Thus in the girth-seven case we can assume simplicity of \(B\) when seeking a contradiction.

At turn distance \(d\in\{1,2,3\}\), the length contributed is \(1+d\) or \(8-d\), including the next matching edge. Follow the repeating sequence of distances \(3,2,2,1\), again with two exits per instruction. A return of length \(k\) now has \(k-1\) prescribed turns, reading backwards from the current vertex as consecutive entries of the periodic word \(1,2,2,3\), and an arbitrary last turn.

For \(k\ge9\), at least two of the prescribed turns have distance three and at least four have distance two. Thus the differences between the long and short choices include two ones and at least four threes. Taking the two ones fills the interval from 0 to 2. Adding any number of threes now gives a full interval, wide enough that adding the remaining fives also leaves no gaps. The maximum and minimum totals therefore give all lengths between
\[
 L=3k+s,\qquad R=6k-s,\qquad
 s=\#\{d=3\}-\#\{d=1\}.
\]
We have \(s\le2\) by periodicity. If \(s\le0\) the interval contains a power of two by its endpoint ratio. When \(s=1\), a gap would require a power \(P=3k\) strictly below the interval, with \(2P\) above it. When \(s=2\), a gap would require \(P=3k\) or \(3k+1\). The first is impossible, and the second requires \(k\equiv1\pmod4\) since \(P\ge4\). But then \(k-1\) prescribed turns consist of complete periods, so \(s\le1\).

For \(3\le k\le8\) the following table lists all distances at the unrestricted turn that could avoid a power. Columns are identified by the four most recent prescribed turns, newest first. For \(k<5\) one uses only the needed prefix.

| \(k\) | 1223 | 2231 | 2312 | 3122 |
|---|---|---|---|---|
| 3 | 1, 3 | 2 | 1 | 2 |
| 4 | none | none | none | none |
| 5 | 1 | 1 | 1 | 1 |
| 6, 7, 8 | none | none | none | none |

Each entry is obtained by adding one member of \(\{2,7\},\{3,6\},\{4,5\}\) according to the turn. The function `local_checks` in `factor_cycles.py` independently verifies the needed short cases by Cartesian products.

If both exits closed without producing a power, their two cycles would have lengths three and five. Write \(A,B',C,D,E\) for the last five distinct vertices with \(E\) current, and \(e,d,c,b\) for the instructions at \(E,D,C,B'\) in that order. Let \(h\) be the closing distance at \(C\) for the 3-cycle. The closing distance at \(A\) for the 5-cycle must be one, by the table. The cycle \(A,B',C,E,A\) therefore has turns
\[
  1,\quad b,\quad y,\quad \min(2e,7-2e),
\]
where \(y\) is the cyclic distance on seven points between positions \(c\) and \(h\) or \(c\) and \(-h\), with zero excluded. This follows by measuring both old turns at \(C\) from the edge to \(D\). The turn at \(E\) uses the two opposite choices about its incoming edge. The only multisets of four turns that miss every power are \(1112,1133,2222\), by the same short sum test. Substituting the four columns and the permitted \(h\) gives none of them. At least one exit thus always extends the path in the absence of a power-of-two cycle, a contradiction.

**Related work.** [Gebendorfer](https://doi.org/10.5281/zenodo.21444606) also uses a prescribed sequence of turns and first returns for the bipartite 12-cycle-factor problem with additional girth and uniqueness assumptions. For the two odd-cycle factors here the use of *both* available exits eliminates the exceptional short returns. No novelty claim is made.
