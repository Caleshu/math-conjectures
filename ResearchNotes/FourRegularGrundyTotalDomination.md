# Exactly two extremal 4-regular graphs for Grundy total domination

**Source:** Brešar, Henning and Rall, [Total Dominating Sequences in Graphs](https://arxiv.org/abs/1601.07525), Discrete Mathematics 339 (2016), 1665–1676, §9 Problem 4; restated in the [2024 domination workshop booklet](https://www.renyi.hu/conferences/graphdom/dominationworkshopbooklet.pdf#page=5), Problem 7. Tim Kos, reporting joint work with Graciela Nasini and Pablo Torres, [announced the bipartite cubic and 4-regular equality classifications in 2017](https://dlib.si/stream/URN%3ANBN%3ASI%3ADOC-RE5ZQC7V/be0249de-5298-48c9-84b4-720f9818c737/PDF#page=22). The abstract does not supply the graph list or proof. The 2016 paper also gave an equality example at order 12 in its Figure 1(a). The argument below is an independent derivation including nonbipartite graphs; no claim of priority is made. AI-assisted written proof, independently audited; not human-refereed or Lean-formalized.

**Theorem.** Let \(G\) be a connected simple 4-regular graph of order \(n\) other than \(K_{4,4}\). Then \(\gamma^t_{\rm gr}(G)=n/3\) holds exactly for \(K_{2,2,2}\) and \(C_6[\overline K_2]\), the graph made by replacing each vertex of the six-cycle by an independent pair and each cycle edge by a complete bipartite graph on the two pairs.

A legal open-neighborhood sequence is a sequence of vertices in which each vertex covers a new neighbor; a total dominating sequence also covers every vertex, and \(\gamma^t_{\rm gr}\) is its maximum length.

## Incidence classification

Let \(H\) be a connected 4-regular bipartite graph with \(m\) rows and \(m\) columns. Let \(s(H)\) be the largest length of a sequence of rows each covering at least one new column. We show that \(s(H)=m/3\) iff \(m=6\) and \(H\) is \(K_{6,6}\) with three disjoint \(K_{2,2}\) blocks deleted.

Suppose \(s(H)=m/3=q\). Thus \(m\ge6\) and \(3\mid m\). Call a legal row prefix connected if each row after the first meets the covered set. Every nonempty connected prefix extends to a connected covering sequence, because whenever the covered set is nonempty and proper, connectivity supplies a row meeting both it and its complement. That row is necessarily unused.

In every completed connected sequence of length \(\ell\), denote the number of new columns covered at step \(i\) by \(f_i\). We have \(f_1=4\), \(1\le f_i\le3\) for \(i>1\), and \(\ell\le q\). Hence
\[
0\le\sum_{i=2}^{\ell}(3-f_i)=3\ell+1-m=1-3(q-\ell)\le1.
\]
This forces \(\ell=q\), exactly one footprint of size two among later steps, and all others of size three. In particular distinct row neighborhoods never intersect in exactly three columns: starting with such two rows would give a forbidden singleton second footprint.

Let \(T\) be the set of columns newly covered at the final step of any completed connected sequence. Every row meeting \(T\) must contain all of \(T\). Indeed if some row \(x\) met a nonempty proper subset of \(T\), it could not have occurred earlier. Inserting it immediately before the last row is legal, and the last row still covers some column of \(T\setminus N(x)\). This gives a legal sequence of length \(q+1\), a contradiction. In particular all columns of \(T\) are open twins.

If \(|T|=3\), the four rows neighboring a column in \(T\) contain \(T\). They must all have identical neighborhoods because an intersection of exactly three distinct row neighbors is forbidden. These four rows and their four common columns are saturated, forming a \(K_{4,4}\) component. Connectivity would force \(m=4\), impossible. Thus the final footprint in every completed connected sequence is the unique footprint of size two.

Choose one such final pair \(T\). Its four common rows do not all have the same neighborhood, since otherwise we again get a \(K_{4,4}\) component. Choose two with different neighborhoods, necessarily intersecting in exactly \(T\) (intersection three forbidden). Start a new connected sequence with these two rows, so its second footprint has size two. Complete the sequence by connected steps. Its unique size-two footprint is also the final one, hence \(q=2\), \(m=6\).

Each row then misses two columns. Distinct missing pairs must be disjoint, since overlapping distinct pairs would give row-neighborhood intersection of size three. Every column is missed twice, so the missing pairs partition the six columns, and each pair is missed by exactly two rows. Thus the deleted edges form exactly three vertex-disjoint \(K_{2,2}\) blocks. Conversely this graph is connected; the first row covers four columns, and every legal second row covers the two remaining columns. Such a row exists, so \(s(H)=2=m/3\). This proves the incidence classification.

## Returning to 4-regular graphs

If \(H\) is bipartite, row-sequence and column-sequence maxima are equal: given legal rows \(r_1,\dots,r_k\), choose a new column \(c_i\) at every step. For \(i<j\) there is no edge \(r_ic_j\), so the reversed column sequence \(c_k,\dots,c_1\) is legal with witnesses \(r_k,\dots,r_1\). Reverse the roles to obtain equality. In a bipartite graph the two sides cover disjoint target sets, so optimal sequences on both sides concatenate, and \(\gamma^t_{\rm gr}(G)=2s(G)\). With \(n=2m\), equality is equivalent to \(s(G)=m/3\). The incidence classification gives \(m=6\), \(K_{6,6}\) minus the three disjoint \(K_{2,2}\) blocks, equivalently \(C_6[\overline K_2]\): contracting each pair yields \(K_{3,3}\) minus a matching, namely \(C_6\). Conversely this graph has value 4.

If \(G\) is nonbipartite, take its bipartite adjacency double cover, with rows and columns separate copies of \(V(G)\). It is connected, since a detour through an odd closed walk changes the parity of a walk between any two vertices. Its row sequences are exactly open-neighborhood sequences of \(G\), so \(s(H)=\gamma^t_{\rm gr}(G)\) and \(m=n\). The incidence classification forces \(n=6\); a simple 4-regular graph on six vertices has complement a perfect matching, hence is \(K_{2,2,2}\). In this graph each open neighborhood is the complement of one part, and every legal second selection completes the cover. Thus its value is 2. This finishes both directions.

## Independent finite checks

The [checker](check-four-regular-grundy-total-domination.js) exhausts all connected simple 4-regular graph isomorphism classes at orders 6,9,12 (other orders through 12 cannot have equality by divisibility). It uses nauty geng and exact subset-mask dynamic programming. Class counts 1,16,1544 (1561 graphs) yield exactly one equality at each of 6 and 12, and none at 9. Graph6 codes \(E]~o\) and \(K??FeZor@wF_\). The written proof does not depend on these computations.

The [cubic equality classification](CubicGrundyTotalDomination.md) and [upper-bound equality characterization](GrundyTotalDominationEquality.md) address separate problems in the same 2016 paper.
