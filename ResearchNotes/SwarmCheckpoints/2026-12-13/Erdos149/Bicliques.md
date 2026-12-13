# A palette extension across a copy of \(K_{2,3}\)

Working draft, 13 December 2026. This is a proposed local reduction for [Erdős #149](https://www.erdosproblems.com/149) in maximum degree four. It is independent of the computer calculations. No claim of priority.

**Claim.** If a simple graph \(G\) of maximum degree at most four has a \(K_{2,3}\) subgraph, then it contains a nonempty vertex set \(U\) of size five or six such that every strong 20-edge-coloring of \(G-U\) extends to \(G\). Consequently a vertex-minimal counterexample at degree four has no \(K_{2,3}\).

Use \(K_{2,4}\) if one occurs anywhere. Otherwise use \(K_{2,3}\). Write \(A=\{x,y\}\) and \(B\) for its two sides, with \(|B|=s\in\{3,4\}\), and \(U=A\cup B\). Call the \(2s\) cross edges the core. Edges inside one side are chords. A tail is an edge from a vertex of \(U\) to its outside endpoint, called its terminal. For \(i\in B\), its arm consists of its tails. The two tails of a full arm are siblings. Exterior edges have both endpoints outside \(U\).

Fix the given coloring of the exterior. A terminal's palette consists of the colors of incident exterior edges. Let \(E_i\) be the union of terminal palettes on arm \(i\), so \(|E_i|\le6\). Write \(P_j\) for the analogous set for \(j\in A\), of size at most three. Each core edge \(ji\) sees exactly the exterior colors in \(P_j\cup E_i\). It sees every other core edge, every tail and every chord. Here two edges see one another when they meet or some edge joins their endpoints. Each edge sees at most 24 others.

Any properly preassigned subset of tails can be completed greedily before the chords and core are colored. Each uncolored tail still sees the \(2s\) uncolored core edges, so there are at most \(24-2s<20\) colored conflicts. Chords then can be colored greedily for the same reason. We will make a few careful tail choices to give the core enough colors.

## Tail list estimates

For the tighter cases below there are no chords. Each \(B\)-tail has at least five available colors before assigning tails. At most six are forbidden by its own arm's terminal palettes, and the exterior neighbors of its terminal contribute at most three further colors each, from at most three such neighbors. An \(A\)-tail in the case \(s=3\) has at least eight available colors, by replacing six by three in that count.

Suppose all \(B\)-arms are full and \(R\subseteq\bigcap_i E_i\) has size \(m=5\) or 6. Let \(F\) denote the conflict graph just on the \(B\)-tails. Besides siblings the only possible conflicts are equal or adjacent terminals. Write \(d\) for a tail's degree in \(F\) and \(L\) for its list before assigning any tails. Every \(B\)-tail list avoids \(R\).

* If \(m=6\), the two palettes in each arm partition \(R\) into triples. No terminal is shared. Two adjacent terminals have at most one common palette color, the color of the joining edge, since all their incident exterior edges see each other. No terminal can therefore meet both terminals of a different arm by exterior edges. The conflicts between any two arms form a matching, and \(d\le s\). Each of the \(d-1\) terminal contacts from the tail saves all three potential extra forbidden colors from that neighbor. Hence \(|L|\ge 5+3(d-1)\).
* If \(m=5\), every terminal has at least two palette colors in \(R\). At most two \(B\)-tails share a terminal, and a shared terminal has just two exterior edges, both colored from \(R\). Each arm contains at most one terminal hosting two \(B\)-tails. If \(c\) is 1 for a terminal shared with another \(B\)-tail and 0 otherwise, and \(n_j\) counts its exterior neighbors hosting \(j\) of the \(B\)-tails, then
\[
 d-1\le c+n_1+2n_2,\qquad
 |L|\ge5+3c+2n_1+3n_2\ge5+\lceil3(d-1)/2\rceil.
\]
Indeed a shared terminal has one fewer possible exterior neighbor, and a neighbor hosting one or two tails adds at most one or zero colors outside \(R\), respectively. In the four-arm case \(d\le5\). Apart from the sibling, at most three other contacts are possible counting a shared terminal and adjacent terminals once each. At most one such contact can count twice among the other arms, since this would need two of the three other arms to use their unique shared terminal.

We also use the following fact for \(m=5\). Two full arms cannot have all four possible cross-conflicts. A terminal from the first arm with three colors in \(R\) is unshared. It cannot be adjacent to both terminals in the second arm, since the union of the latter palettes would meet its three colors in at most two places. Such a three-color terminal exists because two palettes cover \(R\).

Call a nonadjacent pair in \(F\) shareable if its lists intersect. We use independent sets in \(F\) to find shareable pairs by adding list sizes. All these choices are made before assigning any other tails, except where a reserved color is explicitly accounted for.

## Four arms

Here \(P_x=P_y=\varnothing\). If there are \(h\ge1\) chords, there are at most \(8-2h\) tails. Color those greedily. The \(8+h\) internal edges have lists of size at least \(20-(8-2h)-6=6+2h\), since a chord has at most two tails in total at its endpoints. For \(h\ge2\) this suffices for distinct colors. For \(h=1\), at least one core edge at a chord endpoint has a list of size at least 11, while all nine lists have size at least eight. Hall's condition follows.

Suppose now that there are no chords, and let \(T\) be the set of colors used on tails. The four core lists, each repeated twice, are the complements of \(T\cup E_i\) in the palette of 20 colors. Each has size at least six. Any seven or eight lists include all four arms, so it suffices to arrange
\[
 |T\cup I|\le12,\qquad I=\bigcap_i E_i.
\]
If an arm is short, then \(|I|\le3\). If \(|I|\le4\) the bound is automatic. Otherwise take \(R=I\) in the estimates above.

For \(m=5\) it suffices to find one shareable pair. Assume none exists. The lists lie in a palette of size 15. Every independent triple in \(F\) must consist of degree-one vertices, since \(5+5+7>15\). Thus for every vertex of degree at least two its nonneighbors form a clique. A degree-five vertex has list size at least 11, which overlaps every nonneighbor's list. A degree-four vertex has list size at least 10, so its at least three nonneighbors would have degree one and form a clique, impossible. Now the maximum degree is at most three. For degree three the four nonneighbors would form an isolated \(K_4\), with lists of size at least eight overlapping the original list of size at least eight. For degree two at least five nonneighbors would form a clique. Finally, if all degrees are one there is an independent set of four, also impossible by list sizes.

For \(m=6\) the list universe has size 14. We seek either a compatible triple with a common color or two disjoint shareable pairs with distinct chosen colors. In any six of the eight tails there is a shareable pair. A vertex of degree at least three has a nonneighbor among those six, and its list has size at least 11. Otherwise two nonadjacent degree-two vertices suffice. If the degree-two vertices in the six form a clique, there are at most two of them. Three vertices of degree two forming a triangle would each need a sibling in it and an involutive pairing of three vertices is impossible. With at most two such vertices the six induce a triangle-free graph of maximum degree two, with an independent triple by inspecting paths and cycles. Its lists have total size at least 15.

If there is a pair with at least two common colors, take it along with a shareable pair on the remaining six, choosing the first pair's color last. Otherwise the same list estimates imply all degrees are at most two and the degree-two vertices form a clique of size at most two. There are at least six degree-one tails. Choose the first shareable pair among them, of common color \(c_0\). If the remaining six contain no pair sharing any color other than \(c_0\), each of the other 13 colors occurs at most twice by triangle-freeness. The six lists have total size at most \(26+6=32\). Any degree-two vertex among the six would raise their total to at least 33. Thus all eight vertices have degree one, and \(c_0\) occurs on at least \(30-26=4\) of the remaining six. Together with the first pair this gives occurrences on at least three arms. Choose one from each of three arms to share \(c_0\). This saves the required two colors and finishes the four-arm case.

## Three arms

There is no \(K_{2,4}\) in the host. Let
\[
 P=P_x\cap P_y,\qquad R=(\bigcap_i E_i)\setminus P,\qquad
 p=|P|,\quad m=|R|,\quad I=P\cup R.
\]
Write \(T\) for the set of tail and chord colors. For \(S\) a nonempty set of core edges write \(I_S=\bigcap_{ji\in S}(P_j\cup E_i)\). Hall's condition for the core is
\[
 |T\cup I_S|\le20-|S| \quad\text{for all }S.
\]
We have \(|T|\le8\), \(|I_S|\le9\), so \(|S|\le3\) is automatic. A set of at least four contains a full column, and then \(|I_S|\le p+6\). All six have intersection \(I\). Five have intersection of size at most \(m+3\), since outside \(I\) only colors of the single incomplete column's row palette outside \(P\) can be added. If a tail slot is missing or there is a chord, then \(|T|\le7\) and either \(p=0\) or \(m\le3\). The bounds just given imply Hall immediately.

Henceforth all eight tails are present. When \(p+m\ge7\) we will save \(g=p+m-6\) colors in the sense that \(|T\setminus I|\le8-g\). This suffices for all six lists. It suffices also for any five, since
\[
 |T\cup I_S|\le8-g+\min(p+6,m+3)\le15.
\]
Here \(p\ge1\), and for \(p=1\) use the first bound inside the minimum. For any four the upper bound \(8-g+9\le16\) suffices. When \(p+m\le6\), the six and five conditions hold without savings, using \(\min(p+6,m+3)\le7\) for five. A failure on four can occur only if \(p=3\) and \(|I_S|=9\). Then \(P_x=P_y=P\) and the involved columns have identical six-element palettes disjoint from \(P\). If \(m\le3\), only one pair of such columns is possible. We handle that case below.

The savings for \(p+m\ge7\) will be distributed as follows.

| \(p\) | \(m\) | From \(A\)-tails | From \(B\)-tails |
| ---: | ---: | ---: | ---: |
| 1 | 6 | 0 | 1 |
| 2 | 5 | 1 | 0 |
| 2 | 6 | 1 | 1 |
| 3 | 4 | 1 | 0 |
| 3 | 5 | 1 | 1 |
| 3 | 6 | 1 | 2 |

A tail colored from \(I\) saves one, as does a pair using one common color outside \(I\). First secure the indicated \(B\)-savings. A color of \(P\) available to any \(B\)-tail immediately provides one saving.

**One \(B\)-saving, \(m=6\).** If no color in \(P\) is available, the lists lie in at most 13 colors. An independent triple suffices. If a degree-one vertex exists, it and a nonadjacent pair from the other two arms form such a triple, by the matching condition on cross-conflicts. If all degrees are at least two, two nonneighbors have lists of size at least eight and overlap.

**One \(B\)-saving, \(p=3,m=5\).** If no color in \(P\) is available, the lists lie in 12 colors. In the absence of a shareable pair, all degree-at-least-two vertices form a clique and every vertex of degree at least three is universal, by the list bounds. A universal vertex would give degree at least two to every vertex except possibly its sibling. This would give a clique of order five containing two full arms, already excluded. If all degrees are at most two there are at most two degree-two vertices, as in the four-arm case. The resulting triangle-free graph on six vertices of maximum degree two contains an independent triple.

**Two \(B\)-savings, \(p=3,m=6\).** If a \(P\)-color is available, assign it to one tail. Use a second available \(P\)-color on a remaining tail if possible, allowing the same color on a nonneighbor. Otherwise all remaining lists lie in 11 colors, and their sizes have dropped by at most one. A degree-three vertex among the five has a nonneighbor, and the sizes are at least 10 and 4. A degree-two vertex has at least two nonneighbors, one with at least five colors since only a degree-one sibling of the assigned tail could have fewer. Its own list has at least seven. If all remaining degrees are one, take an independent triple from the three arms, each list of size at least four.

If no \(P\)-color is available initially, all six lists lie in 11 colors. If some degree is at least two, start with that vertex and a nonneighbor. They have at least two common colors. On the remaining four vertices the arms have sizes \(2,1,1\). A degree-at-least-two vertex without a shareable partner would have to be universal in these four. This is impossible for either single-arm vertex by the cross-matching condition. If both single-arm vertices have degree one, no vertex of the double arm can be universal either. Thus absence of a shareable pair would give all degrees one and an independent triple, impossible. Choose the flexible first pair's color last. If all six degrees were one initially, pick a shareable pair using an independent triple. After deleting the chosen color from the remaining four lists an independent triple still has total list size at least 12 in a universe of at most ten colors, so a second pair is available.

**The \(A\)-saving.** When \(p\ge2\) the two \(A\)-tails have distinct terminals, since a common terminal would produce \(K_{2,4}\). Adjacent terminals would have at most one common exterior color. Thus the tails are compatible. Forbid the \(b\le2\) distinct chosen \(B\)-colors outside \(P\) on these tails. Each now has at least \(8-b\) choices and avoids \(P\). Use a color from \(R\) if possible. Otherwise their union has size at most \(20-p-m-b\), because the \(b\) reserved colors are outside \(I\). Since \(p+m\ge7>4+b\), the lists overlap and both tails can use a common color. In the exceptional four-list case with \(p=3,\ m\le3\), make this same argument with \(b=0\) and with \(R\) replaced by the common six-element palette of the offending columns. This saves one color for every potentially offending four-set.

All remaining tails can now be colored greedily, and Hall's theorem completes the core. This proves the claim.
