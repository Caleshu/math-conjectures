# Interleaved distance classes and adjacent pins

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research note for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. This is a uniform necessary condition with no angular, arithmetic or near-circular assumption. It is insufficient for the full problem. Section 4 gives sharp local examples and an exact obstruction to a two-row-only approach.

## 1. One side of a chord

Suppose \(p,q,x_1,\ldots,x_t\) occur in this cyclic order in a strictly convex polygon. They need not be consecutive. Put
\[
 a_i=|p-x_i|,\quad b_i=|q-x_i|,\quad s_i=b_i-a_i .
\]
For \(i<j\), the strict diagonal inequality on \(p,q,x_i,x_j\) gives \(s_i<s_j\).

A partition is noncrossing if there are no \(i<j<k<l\) with \(i,k\) in one block and \(j,l\) in a second block. For a row let \(d\) denote its number of distinct values, \(N\) the smallest number of blocks in any noncrossing refinement of its equal-value classes, and \(u=N-d\). Form a bipartite graph \(H\) with the \(a\)-classes on one side, the \(b\)-classes on the other, and an edge labelled \(i\) joining the two classes of target \(x_i\). Let \(c\) be its number of connected components on these nonempty classes.

**Lemma.** For any noncrossing refinements of both rows, the graph obtained by splitting the corresponding vertices of \(H\) is a forest. Thus
\[
 N_a+N_b\ge t+c,\qquad
 u_a+u_b\ge t-d_a-d_b+c.                                     \tag{1}
\]

Indeed, in a simple cycle the edges form an even number of targets. Give the edges signs \(\pm1\) alternating around the cycle. At each of the two rows, the cycle targets are perfectly matched by their shared blocks, each edge with its neighbour of that row on the cycle. These are noncrossing matchings in the induced target order. In each matched pair all targets strictly between its ends are paired among themselves, so the matched ends have opposite index parities **within the cycle's ordered targets**. By connectedness the assigned signs must therefore alternate in that target order too. The signed sum of \(s_i\) on the cycle is zero because the terms \(a_i\) and \(b_i\) each cancel in pairs. This is impossible for an alternating sum of an even number of strictly increasing values. Parallel edges are excluded by the same argument. Splitting vertices cannot decrease the number of components, proving (1).

The same proof applies whenever the two rows have strictly monotone differences. In particular two noncrossing rows on one side cannot exhibit any alternating cycle of equalities.

## 2. Consequences on the whole polygon

Let \(D_p,N_p,u_p\) refer to the entire row of other vertices at pin \(p\), ordered from just after it. For adjacent \(p,q\), write \(c_{pq}\) for the component count on the other \(n-2\) targets. Put \(e_{pq}=1\) if some optimal noncrossing refinement at \(p\) has \(q\) alone, and 0 otherwise. In particular \(e_{pq}=1\) if the shared edge has a unique length at \(p\). Deleting the shared edge's target and restricting an optimum gives
\[
 N_p+N_q\ge n-2+c_{pq}+e_{pq}+e_{qp}.                         \tag{2}
\]
Thus **two adjacent pins without interleaved equal-value classes suffice** for the Erdős threshold, since \(D_p+D_q\ge n-1\) in this case. The number of targets to delete to split a row into monotone lists need not enter this assertion. It is enough that the equality pattern be noncrossing.

More generally a failure, with \(n=2m+\epsilon,\ \epsilon\in\{0,1\}\), needs on every boundary edge
\[
 u_p+u_q \ge \epsilon+c_{pq}+e_{pq}+e_{qp}
      +(m-1-D_p)+(m-1-D_q).                                  \tag{3}
\]
Each last term is nonnegative. In particular an interleaving \(r,s,r,s\) with \(r\ne s\) must occur in at least \(\lceil n/2\rceil\) rows. If the boundary edge is unique at both pins then they need at least \(3+\epsilon\) splits altogether. Summing (2) around the boundary,
\[
 \sum_p u_p \ge \binom n2-\sum_p D_p
           +\tfrac12\sum_{pq\in\partial P}(c_{pq}-1+e_{pq}+e_{qp}).
                                                                    \tag{4}
\]
A general sufficient criterion follows by replacing the left side by any upper bound at most the final sum over edges. It gives the stronger average bound.

For any two pins in an even-order failure, whether adjacent or not, the graph on the other targets has at least \(n-2\) edges and at most \(n-2\) vertices and contains a cycle. With targets on both sides, a two-edge cycle corresponds to two vertices reflected across the line of the pins. For adjacent pins the forest lemma applies without a reflection exception.

## 3. Computing the refinement loss

The loss \(u\) is bounded by the minimum number of targets whose deletion removes all crossings. Restore such targets as singletons. A more precise bound uses the chords connecting consecutive occurrences of each distance in the linear target order. Take any set of chords hitting every crossing pair among these chords, and cut the corresponding links. The remaining connected components form a noncrossing refinement. Indeed interleaved components would give two disjoint connecting paths in a disk with alternating boundary endpoints, impossible for the uncrossed straight drawing. Each cut costs one. Consequently (3) also gives a lower bound on the vertex-cover numbers in these chord-crossing graphs.

The optimum \(N\) can be found directly. For an interval, choose the block of its first target among occurrences of that same value. The intervals between consecutive chosen occurrences and after the last can then be solved independently, as no other block may straddle one of the chosen block's links. Minimize one plus the sum of the interval optima. The companion script uses this recurrence on small examples.

## 4. Exact local realizability

The following explains why handling adjacent pairs independently is limited. Take arbitrary real values \(A_i,B_j\) indexing the two sides of a bipartite graph without isolated vertices. Assume the values on each side are distinct and the differences \(B_j-A_i\) are all distinct on its edges. Order the edges by these differences. After scaling the data positively, all differences have absolute value below 1.

There is a strictly convex polygon with two adjacent pins whose other targets, in order, have exactly these two equality patterns. Indeed set \(p=(0,0),q=(\eta,0)\). For the edge \((i,j)\) take the upper intersection with radii
\[
 |p-x|=1+\eta A_i,\qquad |q-x|=1+\eta B_j.
\]
As \(\eta\) decreases to zero, the first coordinate tends to \(A_i-B_j\) by subtracting squared distances. The targets therefore tend to distinct points in order on the open upper unit semicircle. All triples involving at most one pin have positive limiting orientation in the order \(p,q,\ldots\), since an arc in an open semicircle has angular span less than \(\pi\). Triples involving both pins have positive determinant \(\eta x_2\). All vertices are thus strictly convex for sufficiently small positive \(\eta\). Both pin rows have the shared edge as an extra singleton. This realizes every ordered two-row incidence pattern permitted by strictly increasing differences, leaving the edge between pins free.

For example, take a complete bipartite graph with parts of size \(k,l\ge3\). Choose \(A_i\) within a tiny interval and space the \(B_j\)'s farther apart. The \(q\)-classes are consecutive blocks. The \(p\)-classes occur in the same order in each block. Refining all but one of the \(p\)-classes into singletons costs \((k-1)(l-1)\), exactly the lower bound (1) since \(c=1\). With \(k=l\ge3\) the pins each see \(k+1\) distances in a polygon of size \(k^2+2\). This proves sharpness of the loss calculation while leaving the other vertices unrestricted.

## 5. Independent checks

Run python3 -B check_crossing_ties.py. It verifies the parity property on 54,039 alternating components from independent pairs of noncrossing matchings up through twelve targets. It also constructs three strict convex 10-gons using the \(3\)-by-\(3\) construction with one cell omitted and \(\eta=10^{-4}\). The squared coordinates and prescribed squared radii are verified with fractions, and all oriented triples are certified using integer square-root enclosures. Both specified pins see four distances, while the two refinement losses are 3 and 0. These are **local examples only**, without a claim that all pins are deficient.
