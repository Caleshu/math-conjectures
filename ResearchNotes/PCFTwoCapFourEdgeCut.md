# Four-edge cuts with two crossing edges at each of two vertices

This is a reduction for the proper conflict-free five-color conjecture at maximum degree four. It adapts the terminal-edge and palette-permutation argument from [aadrianvv's November two-vertex separator proof](https://github.com/aadrianvv/solved-conjectures/blob/e273a13686582651524a9e19ad5a0ecebce8cd8e/research/2026-11-25-target-shortlist/03-conflict-free-colouring.md#L57-L63) to an edge cut. Unlike the [aligned terminal-cycle reduction](./PCFAlignedFourEdgeCut.md), the four crossing edges need not form a matching.

**Proposition.** Let $G$ be a minimum-order counterexample. Suppose a cut has four crossing edges and a shore $L$ on which those edges have exactly two endpoints, each incident to two crossing edges. Then $L$ consists of two adjacent cubic vertices. In particular the crossing edges cannot form a $K_{2,2}$.

**Proof.** Write $x,w$ for the two endpoints in $L$ and $R$ for the other shore. Each of $x,w$ has two distinct neighbors in $R$, so $|R|\ge2$. Suppose $|L|\ge3$. Moving $x$ to $R$ gives a cut of size $2+\deg_{G[L]}(x)$ with at least two vertices on each side. Such a cut has size at least four by the known [reductions for cuts of size at most three](./PCFThreeEdgeCut.md), so $\deg_{G[L]}(x)=2$, and the same argument applies to $w$.

Make a graph $R'$ from $G[R]$ by adjoining two cap vertices $p,q$. Join $p$ to the two neighbors of $x$ in $R$, and $q$ to the two neighbors of $w$. A vertex of $R$ adjacent to both caps regains both lost edges, so the degrees of vertices in $R$ are unchanged. We now have two smaller graphs $G[L]$ and $R'$, with degree-two terminals $(x,w)$ and $(p,q)$ respectively. By minimality both admit proper conflict-free five-colorings. In either graph adding an edge between its terminals, if absent, also leaves a smaller graph of maximum degree at most four.

If either unaugmented graph admits a coloring with distinct terminal colors, keep it and use a terminal edge on the other graph to obtain distinct colors there. Delete any temporary edge and relabel the second palette so the colors on $(p,q)$ match $(x,w)$ in order. If neither unaugmented graph permits distinct terminal colors, instead choose unaugmented colorings and align their common terminal color.

Replace the caps by the actual crossing edges. Each vertex of $R$ has exactly the same neighborhood color multiset as before, since the caps are replaced by vertices of the same colors. Properness is preserved there and on the cut. In $L$, only $x,w$ need their conflict-free property rechecked. At each, one of the two contributed pairs of colors is necessarily distinct: its pair in whichever terminal graph was colored without adding an edge. If the other pair is monochromatic, at least one singleton survives. If both pairs are distinct, the only failure is equality of the two unordered pairs.

In the distinct terminal color case there are six palette permutations left. A pair at a terminal avoids that terminal's color by properness, so it uses at most one of the two fixed colors. Equality of the two pairs can rule out at most two permutations: with one fixed color equality determines at least one free image, and with no fixed colors there are at most two ways to match the two free images. In the equal terminal color case there are 24 permutations; any equality of unordered pairs rules out at most four. The two terminal constraints together cannot exhaust the permutations in either case. This contradicts minimality.

If $|L|=2$, minimum degree three forces $xw$ to be an edge and both endpoints are cubic. For a crossing $K_{2,2}$, the argument can use either shore, so both shores would have size two. But a graph on four vertices is properly conflict-free colored by distinct vertex colors. This proves the proposition.

**Remaining scope.** If both shores have at least three vertices, a cut vertex with three or four crossing edges is also impossible: after moving it across, at most two edges cross, since its total degree is at most four. Thus the only possible endpoint multiplicity patterns on either shore of a four-edge cut with both shores of size at least three are $(2,1,1)$ and $(1,1,1,1)$. This does not settle those remaining cases or the full conjecture.


## A restriction on the next boundary type

Suppose one shore $L$ has terminal multiplicities $(2,1,1)$, and both shores have at least three vertices. Denote by $x$ the doubled terminal and by $y,z$ the single terminals. Moving $x$ across the cut gives another nontrivial cut of size $2+\deg_{G[L]}(x)$. Thus $\deg_{G[L]}(x)=2$, and the new cut also has size four.

The crossing edges from $y,z$ must go to distinct vertices of $R$. Otherwise, in the new partition the shore $R\cup\{x\}$ would have its four crossing edges incident two each to $x$ and the common neighbor in $R$, contrary to the proposition. Also, if $|L|\ge4$, the two old internal neighbors of $x$ cannot be $y,z$: in that case the shore $L\setminus\{x\}$ of the new cut has the forbidden $(2,2)$ pattern.

In particular, when both shores of the original cut have terminal multiplicities $(2,1,1)$, their doubled terminals must be adjacent across the cut. If they were not adjacent, the doubled terminal of $R$ would be the common endpoint of the two edges from $y,z$. With the doubled terminals adjacent, the crossing graph is a path of three edges together with a disjoint edge. This identifies the remaining crossing shape in that branch but does not yet prove it reducible.
