# Exactly three extremal cubic graphs for Grundy total domination

Source: Brešar–Henning–Rall, [Total Dominating Sequences in Graphs](https://arxiv.org/abs/1601.07525), Discrete Mathematics 339 (2016), 1665–1676, §9 Problem 3, also problem 6 in the [2024 domination workshop booklet](https://www.renyi.hu/conferences/graphdom/dominationworkshopbooklet.pdf#page=5). The 2020 Brešar–Brezovnik classification of ordinary and Z-Grundy domination is a different question. AI-assisted written argument; independently audited, not human-refereed or Lean-formalized. No priority claim.

**Prior conference announcement.** Tim Kos, reporting joint work with Graciela Nasini and Pablo Torres, announced a characterization of the bipartite cubic and 4-regular equality cases in the [2017 Ljubljana–Leoben seminar abstract, p. 9](https://dlib.si/stream/URN%3ANBN%3ASI%3ADOC-RE5ZQC7V/be0249de-5298-48c9-84b4-720f9818c737/PDF#page=22). The abstract does not list the graphs or give proofs. The bipartite result below is therefore an independent derivation of a previously announced classification, rather than a priority claim; the double-cover argument handles the nonbipartite case. The broader question was restated in the 2024 workshop. We have not established whether the complete classification was published earlier.

**Theorem.** A connected simple cubic graph \(G\not\cong K_{3,3}\) of order \(n\) satisfies \(\gamma^t_{\rm gr}(G)=n/2\) iff it is one of:
* \(K_4\);
* the cube \(Q_3\) (the original paper already illustrates an eight-vertex equality example);
* the 12-vertex graph \(J\) obtained by taking disjoint copies of \(K_{3,3}\), deleting one edge \(a_i b_i\) in each copy, and adding \(a_1b_2,a_2b_1\).

Here a total dominating sequence selects distinct vertices, every selection covering at least one new vertex by its open neighborhood, and eventually covers every vertex.

## A rigidity lemma for incidences

Let \(H\) be a connected cubic bipartite graph with parts \(R,P\) of size \(m\). We regard vertices of \(R\) as indexed rows of three points in \(P\); repeated neighborhoods are allowed. Let \(k(H)\) be the maximum length of a legal row sequence (eventually covering \(P\)). A connected sequence means every row after the first meets the covered set as well as adding a new point.

A nonempty connected prefix can be extended to a complete connected sequence: whenever the covered set is proper, connectivity supplies a row meeting it and its complement. That row cannot have been used. Suppose \(k(H)=m/2\). Any complete connected sequence of length \(t\) has first footprint 3, later footprints 1 or 2. If \(s\) counts singleton footprints, \(m=2t+1-s\). Since \(m\) is even and \(t\le m/2\), parity and the inequality force \(s=1\) and \(t=m/2\). Thus a connected prefix cannot contain two singleton footprints.

**Lemma.** After any connected prefix having a singleton footprint, the remaining uncovered points partition into pairs of open twins, and each row meeting them consists of one such pair and an already covered point.

Complete the fixed prefix by connected steps. Let \(B_0\) be its covered set and \(B_1,\ldots,B_q\) the newly covered blocks in the remaining steps, necessarily of size 2. In a row not contained in \(B_0\), let \(a\le b\le c\) be its point-block indices. If \(b<c\), choosing that row just after covering \(B_b\) would give another singleton footprint. (If \(b=0\), choose it immediately after the prefix.) The row was not already used since its point of index \(c\) is uncovered. As positive-index blocks have size 2, the only possibility is \(a<b=c\). Represent this row by a directed arrow \(a\to b\), retaining multiplicities.

All arrows into a given block \(j\) have the same tail: if two have tails \(a<a'<j\), after covering \(B_a\) first choose the row of \(a\to j\), adding \(B_j\), then the row of \(a'\to j\), adding only its point in the still-uncovered block \(B_{a'}\). Both steps are connected, and the latter would be an impermissible second singleton.

For \(i>0\), let \(d_i,e_i\) count incoming and outgoing arrows. The row originally covering \(B_i\) shows \(d_i\ge1\); its two points have six total incidences, so \(2d_i+e_i=6\). If there is a positive-index block with an outgoing arrow choose the largest such \(i\). Then \(e_i\in\{2,4\}\). Every target \(j>i\) of its arrows has \(e_j=0\) and \(d_j=3\). All three arrows into each such target have tail \(i\), forcing \(3\mid e_i\), impossible. Hence every arrow comes from 0. Each uncovered pair is contained together in exactly three rows, all meeting \(B_0\), proving the lemma.

## Classification of the incidence graphs

Assume \(k(H)=m/2\). Necessarily \(m\) is even and at least 4. For \(m=4\), cubicity forces \(H=K_{4,4}\) minus a perfect matching, which is the cube.

Suppose \(m\ge6\). If \(P\) has no open twins, the lemma implies that the unique singleton footprint in every complete connected sequence must be its final step. Immediately before the last two steps the uncovered set \(U\) then has size three. No row meets \(U\) in exactly one point, or a singleton would leave uncovered points. The nine incidences with \(U\) have odd total, so some row contains all three points of \(U\). By connectivity there is a row meeting both \(U\) and its complement; it must meet \(U\) in two points. Starting a new sequence with these two rows in this order gives footprints 3,1, while \(m-4>0\) points remain. The lemma contradicts the absence of twins.

Choose twin points \(x,y\), with their three common indexed rows \(\{x,y,a\},\{x,y,b\},\{x,y,c\}\). Three equal third points would form an isolated \(K_{3,3}\), contradicting connectedness and \(m\ge6\). Three distinct third points give footprints 3,1,1, impossible. Hence the rows are \(\{x,y,a\},\{x,y,a\},\{x,y,b\}\) with \(a\ne b\).

Choose one of each distinct row type; the covered set is \(D=\{x,y,a,b\}\) and the second footprint is singleton. The three displayed rows use nine of the twelve incidences at \(D\), leaving three: one at \(a\), two at \(b\). By the lemma each remaining pair of twin points requires three distinct rows using one incidence at \(D\) each. Since \(m>4\), there is exactly one such pair \(\{u,v\}\), and the unused incidences force the indexed row list
\[
 \{x,y,a\},\ \{x,y,a\},\ \{x,y,b\},\
 \{u,v,a\},\ \{u,v,b\},\ \{u,v,b\}.
\]
This is exactly \(J\), with \(m=6\).

Conversely the cube has \(k=2\); its first row covers three of four points. For \(J\), every row is a union of two of the four classes \(\{x,y\},\{u,v\},\{a\},\{b\}\). The first row covers two classes and every later legal row covers at least one more. Thus \(k\le3\), attained by \(\{x,y,a\},\{x,y,b\},\{u,v,b\}\).

## Returning to cubic graphs

The parameter \(k(H)\) is unchanged by swapping its parts: for a legal sequence of rows \(r_i\), choose a newly covered point \(p_i\) at each step. If \(i<j\), \(r_i\) is not adjacent to \(p_j\), so the reversed point sequence \(p_k,\ldots,p_1\) is legal on the opposite side, with witnesses \(r_k,\ldots,r_1\). Any legal prefix extends to a full covering sequence, proving the inequality, and reversing the roles proves equality.

If \(G\) is bipartite, the two parts cover disjoint sets, so optimal row and column sequences concatenate and \(\gamma^t_{\rm gr}(G)=2k(G)\). With \(n=2m\), equality is exactly \(k(G)=m/2\), yielding \(Q_3,J\).

If \(G\) is nonbipartite, its adjacency bipartite double cover \(H\) is connected: an odd closed walk lets one change the parity of a walk between any two vertices. Its rows reproduce the open neighborhoods of \(G\), so \(m=n\) and \(k(H)=\gamma^t_{\rm gr}(G)\). The incidence classification forces \(n=4\) or 6. Order 4 gives \(K_4\), indeed with Grundy total domination number 2. At order 6, \(H=J\) has twin points, hence \(G\) has twin vertices with three common neighbors. Their degrees are exhausted. The sixth vertex must be adjacent to all three common neighbors, forcing \(K_{3,3}\), contradicting nonbipartiteness. This completes the proof.

## Independent finite checks

Using nauty's `geng -q -c -d3 -D3 n`, the [checker](check-cubic-grundy-total-domination.js) computes maximum legal sequence length independently by subset-mask dynamic programming for all connected cubic graph isomorphism classes at orders 4,6,8,10,12,14. The numbers tested are 1,2,5,19,85,509 (621 graphs); equality occurs precisely once at each of orders 4,8,12, and nowhere else. Graph6 equality codes: `C~`, `G?zTb_`, `K??FEb_F?wD_`. The all-order proof depends on no enumeration.
