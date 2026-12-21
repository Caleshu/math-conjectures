# A smaller coloring bound for grids without bichromatic paths of length six or more

**Scope.** Partial answer to the final question in Alaittin Kırtışoğlu's [Acyclic and star colorings of hypercubes, grids and tori, §5](https://arxiv.org/html/2612.31272v1#S5), which asks to improve the \(d+3\) upper bound for proper grid colorings avoiding bichromatic \(P_k\), for \(d\ge3,\ k\ge5\). We prove \(d+2\) colors suffice in every dimension \(d\ge2\) for every \(k\ge6\); the case \(k=5\) is not resolved here. A separate obstruction explains why one natural parity-independent route cannot achieve \(d+2\) for \(k=5\) in odd dimensions. AI-assisted proof; not human-refereed. No priority claim.

## A strengthened product lemma

Let \(G,H\) be bipartite graphs each admitting a distance-two coloring into \([q]\), denoted \(g,h\). Use the source's Lemma 2.2 acyclic coloring of \(G\square H\): put \(D=\{(x,y):g(x)=h(y)\}\), color \(D\) with one exceptional color \(\infty\), and color all other vertices with \(g(x)\) or \(h(y)\) according as their total bipartition parity is zero or one. Lemmas 2.2–2.3 establish properness and show that two ordinary colors induce a forest of stars.

We show that the components induced by \(\infty\) and any fixed ordinary color \(i\) are forests of diameter at most four. Write \(D_a\) for the vertices where \(g=h=a\).

An ordinary color-\(i\) vertex \(v=(x,y)\) of parity zero has \(g(x)=i\ne h(y)=a\). Among its neighbors in \(D\), at most one is a \(G\)-neighbor, since a distance-two coloring is injective on the neighborhood of \(x\); such a neighbor belongs to \(D_a\). Similarly at most one is an \(H\)-neighbor, and it belongs to \(D_i\). For parity one exchange the factors. Thus each ordinary color-\(i\) vertex has at most one neighbor in \(D_i\) and at most one in \(D\setminus D_i\).

Conversely, any vertex of \(D_a\) with \(a\ne i\) has at most one neighbor of ordinary color \(i\). For example at parity one, all its \(H\)-neighbors have color \(a\), while its \(G\)-neighbors have pairwise distinct ordinary colors because \(g\) is distance-two; parity zero is symmetric. It follows that no connected component of the two-color graph contains more than one vertex of \(D_i\): all other \(D\)-vertices are leaves or isolated, and an ordinary vertex cannot join two of \(D_i\). Each component is thus a subdivided star with possibly unsubdivided spokes, a single edge, a path on three vertices, or an isolated vertex. In every case it is a tree of diameter at most four. Consequently this \(q+1\)-coloring contains no bichromatic path on six or more vertices.

Any locally injective homomorphism to such a two-colored forest preserves this property under pullback: a simple path projects to a nonbacktracking walk, and in a forest a nonbacktracking walk is simple.

## Application to all dimensions

For even \(d=2m\), split the grid into two \(m\)-dimensional grid factors. Color each factor \(x\in\mathbb Z^m\) by \(\sum_{\ell=1}^m\ell x_\ell\bmod (2m+1)\). Each vertex and its \(2m\) neighbors have every color once, so this is a distance-two coloring. With \(q=d+1=2m+1\), the product lemma gives \(d+2\) colors forbidding bichromatic \(P_6\).

For odd \(d=2m+1\), use the two factors \(\mathbb Z^m\square K_2\), each with a distance-two coloring
\[
g(x,b)=\sum_{\ell=1}^m\ell x_\ell+(m+1)b\bmod (2m+2),
\]
since the signed coordinate increments \(\pm1,\dots,\pm m\), together with the bit increment \(m+1\), are exactly the nonzero residues. Map the remaining coordinate successively onto the four vertices of \(K_2\square K_2\) around its cycle. This is the locally injective map in the source's Corollary 4.4. Pullback of the lemma's forest coloring therefore again uses \(q+1=d+2\) colors without bichromatic \(P_6\). Restriction proves the assertion for arbitrary finite grids and all \(k\ge6\).

The same reasoning applies to the source's torus divisibility hypotheses. [A checker](check-grid-P6-colors.js) independently examines every bicolored component of \(B_q\square B_q\) for \(3\le q\le30\), where \(B_q=K_{q,q}\) minus a matching, recording 4,956 color pairs and 37,800 connected components, all trees with diameter at most four (at most two for ordinary pairs). The factors above locally inject into \(B_q\) by (parity, color). These checks are supplementary to the proof.

## Obstruction for a parity-independent \(P_5\)-free construction in odd dimension

Let \(d=a+b\), and let \(r=2a+1,s=2b+1\). The linear maps \(\mathbb Z^a\to\mathbb Z_r\), \(\mathbb Z^b\to\mathbb Z_s\) just used cover \(K_r\) and \(K_s\) locally bijectively, so the product map is locally bijective onto the rook graph \(K_r\square K_s\). Any simple path in that graph lifts to a simple grid path. Conversely, a bichromatic \(P_5\) in the grid under a coloring pulled back from the rook graph projects to a nonbacktracking alternating walk of length four. If not simple, it must close to a four-cycle. Properness rules out a bichromatic four-cycle entirely in a row or column clique, so the projected four-cycle is a rectangle. Its unique lift closes because the two independent coordinate increments each reverse. This contradicts the original grid path's simplicity. Consequently this parity-independent construction is \(P_5\)-free exactly when the rook graph coloring is.

For odd \(d\ge3\), the balanced split has \(r=d,s=d+2\). Set \(p=d,q=d+2\). Assume a properly colored \(p\times q\) rook array with \(q\) colors is \(P_5\)-free. Every row is a permutation of the colors and every column has distinct entries. For distinct colors \(u,v\), draw a directed arc from row \(a\) to row \(b\) when one column has \(u\) in row \(a\) and \(v\) in row \(b\). Each vertex has indegree/outdegree at most one and there are no loops. A directed path on three distinct rows produces a bichromatic \(P_5\): take the cells of colors \(v,u\) in the first row, then \(v,u\) in the second, then \(v\) in the third. Thus every component is an isolated vertex, an isolated arc, or a directed 2-cycle.

Let \(M_u\) be the two columns missing color \(u\). If \(M_u=M_v\), their directed graph has \(p\) arcs and would be a union of 2-cycles on an odd number of rows, impossible. If they meet at one column, it has \(p-1\) arcs, necessarily no isolated arcs (at most one by vertex count, and an even number by parity). If disjoint, it has \(p-2\) arcs, necessarily exactly one isolated arc (at most two by vertex count, and an odd number by parity). Since each column misses two colors, and missing pairs of distinct colors are distinct, exactly \(q\) unordered color pairs have intersecting missing sets. Consequently all color-pair graphs together have \(\binom q2-q=q(q-3)/2\) isolated arcs.

On the other hand, comparing any two rows column by column yields a fixed-point-free permutation of the \(q\) colors. Each entry outside a 2-cycle of this permutation gives one isolated arc in the corresponding color-pair graph (an arc between those two rows has a reverse arc exactly when the colors exchange in another column). Every isolated arc is counted once, by its two rows and column. Since \(q\) is odd, at least three entries of each row-pair permutation lie outside 2-cycles. Thus the arc count is at least \(3\binom{q-2}2\), contradicting \(q(q-3)/2\ge3(q-2)(q-3)/2\) for \(q\ge5\).

The obstruction excludes this particular balanced, parity-independent linear-label construction for odd dimensions. It does not rule out arbitrary grid colorings, or the parity-dependent variants. The general \(P_5\) question remains open.
