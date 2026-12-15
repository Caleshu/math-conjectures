# A necessary short singleton and the cost in the two half-rows

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. The local geometric classification below uses nearest-arcs-20261215.md, short-classification-20261215.md and short-levels-20261215.md. These are all finite elementary arguments for [Erdős problem 982](https://www.erdosproblems.com/982). There is no inference from a bounded census of orders.

## 1. Four steps suffice in the short-class hypothesis

**Theorem.** Let \(P\) be a strictly convex polygon with \(n\ge18\) vertices. A span means the smaller number of edges on the two boundary paths. Suppose no singleton nearest distance has span at most two, and no singleton second smallest distinct distance has span at most four. Then the sides are equal, the exterior turns have period dividing two, and some vertex sees at least \(\lfloor n/2\rfloor\) distinct positive distances.

Here a singleton means that the distance occurs just once among **all** other vertices at its pin. It is only the span of that unique occurrence that is restricted. A far-away singleton in either short class is allowed in the hypothesis.

### A nearest singleton cannot hide on a long chord

Suppose some vertex has a singleton nearest distance. For every such directed pair take the boundary paths between its endpoints on which the sum of turns at the internal vertices is less than \(\pi\). There is at least one eligible path per chord because the two endpoint turns are positive. Choose one with the fewest edges. It has at least three edges.

Write the endpoints \(u,v\), with \(v\) uniquely nearest at \(u\). Every internal vertex \(x\) has all its nearest neighbours in the closed path. For a vertex \(y\) on the other open path the strict diagonal inequality gives
\[
                     xy+uv>xv+uy\ge xv+uv .
\]
If a nearest distance were a singleton at an internal vertex, the corresponding subpath would be strictly shorter and still have less than \(\pi\) internal turn. This contradicts the choice. Thus the nearest distances repeat at every internal vertex.

Apply now the path argument of nearest-arcs-20261215.md. We record precisely its local uses of the two hypotheses.

* The nearest-class arguments there apply only to internal vertices, except for knowing that \(uv\) is nearest from one end. In particular the final contradiction uses just a closer neighbour at that end.
* The only uses of a second class are in §§3–4 of that proof. At \(W\) with two continuing arms, a unique second target would be \(A_2\) or \(B_2\), of span at most two. At \(B_1\) the forced singleton if \(b>r\) is \(B_2\), of span one. At \(A_1\) the two possible competitors if \(a>r\) are \(A_2,B_2\), of spans at most one and three. The exterior points are excluded by the displayed inequality and the comparisons there with the two arm endpoints. In the one-arm case the unique second target at \(W\) is \(A_2\), of span at most two.

All the needed second-class repetitions therefore hold in the cases in which they are used. The proof forces our path to have just two edges, a contradiction. Consequently every nearest distance repeats. With the very same local check, the nearest-arcs proposition applies to **all** nearest diagonals now.

### Checking the remaining spans

Repeat §§1–2 of short-classification-20261215.md, deleting at most two vertices \(W_i\) of turn at least \(2\pi/3\) that are skipped by nearest diagonals. The nearest-class condition holds everywhere as just proved. In §1 a second-class contradiction concerns an ordinary neighbour. In §2 it concerns the ordinary neighbour of \(y_i\), the second neighbours \(X_1,Y_1\) of \(W_i\), or the ordinary neighbour \(X_1\) of \(x_i\). All these targets have span at most two in the original polygon. This gives the equilateral remaining polygon \(Q\).

If any deletion occurred, consider the graph \(G\) of shortest diagonals in \(Q\) as in §§3–5 of that proof. All its edges have span two or three in \(Q\) and every turn internal to the short path is larger than \(\pi/3\). There are no four consecutive such turns. Both endpoints of each replacement edge in \(Q\) have turns greater than \(\pi/3\). A path of at most three steps in \(Q\) can contain at most one replacement edge, since they have disjoint endpoints and two would require four consecutive large turns. Thus all edges in \(G\) have span at most **four** in the original polygon. The only additional candidates for a singleton second distance used in the graph proof are the removed vertices at their own base endpoints, of span one. This justifies all the minimum-degree and endpoint conditions there. The same contradiction excludes any deletion.

We have an equilateral polygon with all nearest distances repeated and no nearest diagonal. After scaling the side to 1 every diagonal is strictly longer than 1. By the inward comparison of short-levels-20261215.md every globally shortest diagonal has span two or three. Thus the degree condition in its §3 follows from the local second-class rule. That lemma forces a full orbit of maximum turns along step two. If the order is odd this gives regularity. For even order the remaining argument of §4 shows that every chord of span at least three is longer than 2. The two neighbours at span two therefore have equal distances, again by the assumed local rule. This gives period two for the turns. The direct count in §5 finishes the proof.

## 2. The two half-rows

For any order \(n=2m\) or \(2m+1\), write \(D_p\) for the number of distinct positive distances at pin \(p\). Use the two lists of the first \(m\) targets in either direction from \(p\). At even order the two lists have the opposite-index target in common. At odd order they are disjoint. Let \(M_p\) count the distance classes which occur in only one list. In particular every singleton except one at a shared opposite-index target contributes to \(M_p\).

In each list join consecutive occurrences of the same value. Let \(N_j\) be the number of all such links in the polygon whose targets are \(j\) steps apart, \(1\le j\le m-1\). Each unordered pair of such targets can occur in at most one link globally. In fact the shorter open path between them avoids the pin, so the pin must be the unique possible intersection of their perpendicular bisector with the other open path. Even at the same pin a pair cannot be contained in both lists. Thus \(N_j\le n\).

The total number of links is exactly
\[
                   \sum_j N_j=\sum_p(2m-2D_p+M_p).
\]
Indeed the sum of the distinct counts of the two lists is \(2D_p-M_p\). Consequently in a failure at every pin, with \(n\ge18\),
\[
 \boxed{\quad
  \sum_{j\ge3}N_j=(n-N_1)+(n-N_2)+
           2\sum_p(m-1-D_p)+\sum_p M_p\quad\ge1 .\quad}             \tag{1}
\]
Every term on the right is nonnegative. The last sum is positive by §1, since a singleton of span at most four cannot be an opposite-index target. At odd orders one can also take a deletion to use the even conclusions when the new order is at least 18.

Thus a proof that excludes only ties within each half-row at separations of three or more already suffices. For example, at every \(n\ge18\) there is no counterexample if distances at any given pin strictly increase whenever the unsigned boundary step increases by at least three. The comparison need only hold separately within each of the two lists. More generally, the exact cost (1) applies even without any restriction on these long links.

## 3. Scope

There has been no proof here of a universal upper bound on \(\sum_{j\ge3}N_j\) in terms of the other quantities. A single long link can occur without any violation of the conjecture. The result concerns necessary conditions on a true failure. The geometric checks for the three input notes are described in PROGRESS13-20261215.md.
