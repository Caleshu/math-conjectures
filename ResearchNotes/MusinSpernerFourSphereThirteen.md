# At least thirteen faces for the nonzero four-sphere map

**Theorem.** Let $K$ be a smooth triangulation of $S^4$, and let $f:K\to\partial\Delta^3$ be a simplicial map whose realization is nonzero in $\pi_4(S^2)$. For each target triangle, at least thirteen source triangles map bijectively onto it.

This strengthens the [twelve-face lower bound](MusinSpernerNineFaceSharpness.md) for the $S^4\to S^2$ sphere case of [Musin’s question](https://arxiv.org/html/2007.08715v8#S6.SS2). No example with thirteen faces is asserted. The proof below is mathematical rather than an exhaustive search. It was developed with the assistance of an OpenAI Astra research run and independently checked and edited; it has not been peer reviewed.

## 1. Fiber notation

Write the three coordinates of a fiber vertex as
$$
(a,b,c)\in A\times B\times C,
$$
where the coordinate values are actual vertices of the source triangulation, not just their colors.

The fiber is a closed oriented cellulated surface. Its vertices correspond bijectively to the source triangles mapping bijectively onto the chosen target triangle. Edges change one coordinate. Faces are coordinate triangles and rectangles, coming from the two possible color multiplicity patterns in a source 4-simplex: $(3,1,1)$ or $(2,2,1)$. Each face is uniquely determined by its vertices, which specify the source simplex.

The following classification and source obstruction are sufficient:

> **Twelve-vertex assertion.** A connected nonspherical fiber component with twelve vertices, varying in all three coordinates, forces the source triangulation to contain
> $$
> \partial\Delta^2 * \partial\Delta^3
> $$
> as a subcomplex, all of whose vertices map into the chosen target triangle.

Since this join is itself a triangulated $S^4$, it must be the whole source. This will give the obstruction.

The first ingredient is a small two-coordinate surface lemma.

## 2. A two-coordinate surface lemma

**Lemma.** Let $H$ be a connected orientable surface with one boundary component, made from fiber cells with one coordinate fixed. Write $v$ for its number of vertices and $b$ for its boundary length. If
$$
3\le b\le 6,\qquad v+b\le12,
$$
then $H$ is a disk.

Here $H$ is an actual subcomplex of the fiber. If its tuples lie on a single coordinate line, its varying vertices, edges and triangles project injectively to simplices of the link of the edge joining the two fixed source vertices. That link in $K$ is a triangulated $S^2$.

**Proof.** Write $e,t,q$ for its numbers of edges, triangles and rectangles. Suppose $H$ has positive genus. Then $\chi(H)\le-1$, and
$$
3t+4q=2e-b.
$$
Two equivalent Euler characteristic identities give
$$
\begin{aligned}
3\chi(H)&=3v-e-b-q,\\
4\chi(H)&=4v-2e-b+t.
\end{aligned}
$$
Consequently,
$$
e+q\ge3v+3-b,\qquad
2e\ge4v+4-b. \tag{1}
$$

There must be a rectangle: otherwise edge-connectedness of the faces puts the entire surface on one coordinate line, where it is planar.

Regard its vertices as occupied positions in a row-column array. We use three elementary facts:

* Edges join positions in the same row or column.
* The two diagonals of each rectangle are nonedges, and a diagonal determines its rectangle uniquely. Hence
  $$
  e+2q\le {v\choose2}.
  $$
* If the largest row or column has size $d$, every vertex has degree at most $2(d-1)$.

For $v\le6$, the first inequality in (1) implies $e+q\ge2v+3$. This contradicts the diagonal bound and $q\ge1$.

It remains to consider $v=7,8,9$. The necessary bounds from (1) are:

| $v$ | Maximum $b$ | Required $e+q$ | Required $e$ |
|---:|---:|---:|---:|
| 7 | 5 | 19 | 14 |
| 8 | 4 | 23 | 16 |
| 9 | 3 | 27 | 19 |

If $d\le3$, then $e\le2v$. For $v=9$ this directly contradicts $e\ge19$. For $v=7,8$ equality would require every occupied position to belong to a row and a column of size three, which would imply $3\mid v$.

Suppose now that $d\ge4$, and choose a largest line as a row. Put $m=v-d$. A rectangle requires $m\ge2$. We have
$$
e\le {d\choose2}+{m\choose2}+m. \tag{2}
$$
Indeed, there are at most $m$ edges from the largest row to the other positions.

When $m\le4$, we also have
$$
q\le {m\choose2}. \tag{3}
$$
To check (3), if the $m$ outside positions are all in one row, every rectangle is determined by a pair in that row. Otherwise, each rectangle uses a row edge outside the largest row, and each such edge is in at most two rectangles. The partitions of $m\le4$ into at least two positive parts give
$$
2\sum_i {m_i\choose2}\le {m\choose2}.
$$

Combining (2) and (3) gives the following upper bounds, taking the maximum over the applicable $d\ge4$, $2\le m\le4$:

| $v$ | Upper bound on $e+q$ | Required |
|---:|---:|---:|
| 7 | 15 | 19 |
| 8 | 22 | 23 |
| 9 | 26 | 27 |

The only case left is $v=9,d=4,m=5$. If the row sizes in decreasing order are $\lambda_1,\ldots,\lambda_k$, then
$$
e\le \sum_i{\lambda_i\choose2}
       +\sum_i(i-1)\lambda_i. \tag{4}
$$
The second sum bounds column edges by counting the possible overlaps between pairs of rows.

The possible row partitions containing a rectangle are
$$
(4,4,1),\ (4,3,2),\ (4,3,1,1),\
(4,2,2,1),\ (4,2,1,1,1).
$$
Their bounds in (4) are respectively
$$
18,\ 17,\ 17,\ 17,\ 18.
$$
All contradict $e\ge19$.

This proves the lemma. $\square$

## 3. The case of a binary coordinate

Let $F$ be a connected twelve-vertex fiber component varying in all three coordinates. Suppose first that $A=\{a_0,a_1\}$.

An $A$-edge cannot belong to a coordinate triangle. Both incident faces are therefore rectangles. Cutting across the middle of the $A$-edges gives disjoint simple circles, with one crossing point per $A$-edge.

Equivalently, the positions $(b,c)$ supporting $A$-edges form a union of cycles with edges induced by the rectangles. Each position has degree two in this graph.

Let $s$ be the number of $A$-edges. Since their endpoints are distinct,
$$
3\le s\le6.
$$

The rectangles form annular bands between the two fixed-$A$ layers. Each layer is a surface with boundary, with boundary cycles corresponding to the crossing circles. At an endpoint of an $A$-edge, delete its vertex and the two incident arcs from the circular link. The remainder is a path since the mixed rectangles give distinct neighbors of that link vertex; otherwise the two rectangles would have the same four tuples. At other vertices the fixed-layer link is the entire circle. This also identifies precisely the boundary edges of the two layers.

### One crossing circle

If there is one circle, each layer is connected with one boundary component of length $s$. Any other component of a layer would have no boundary and be disconnected from the rest of $F$.

Write $v_0,v_1$ for their vertex counts. Then
$$
v_0+v_1=12,\qquad v_i\ge s,
$$
so
$$
v_i+s\le12.
$$
The lemma shows that both layers are disks.

Thus $F$ is a sphere.

### Two crossing circles

The only remaining possibility is $s=6$, with two circles of length three.

All twelve vertices are endpoints of $A$-edges. Each layer has exactly six vertices, all of them boundary vertices. Its two boundary cycles are coordinate triangles in the $B\times C$ array.

There are three possibilities for the two triangles.

* **On the same coordinate line:** one of the three coordinates is globally fixed, contrary to our hypothesis.
* **On perpendicular lines:** the six positions lie in the union of one row and one column. There is no rectangle on such a set. Coordinate triangles on distinct perpendicular lines cannot share an edge, so they cannot make a connected layer surface across the lines. Consequently the only possible filling is by two disks.
* **On distinct parallel lines:** say the triangles have positions
  $$
  \{(b,c_0):b\in U\},\qquad
  \{(b,c_1):b\in V\},\qquad |U|=|V|=3.
  $$

In the last case, a coordinate triangle filling either boundary is necessarily a disk component of the layer. If the layer instead connects the two boundaries, all three boundary edges of each triangle must be sides of rectangles.

This forces $U=V$ and forces precisely the three rectangles of the triangular prism band. The layer is an annulus.

For the whole fiber to be connected and nonspherical, both layers must be annuli: one annulus and two disks would give a sphere, and four disks would give disconnected components.

We have therefore proved:

> In the binary-coordinate case, the only connected nonspherical possibility varying in all coordinates is the full $C_3\times C_4$ rectangular torus, with coordinate cardinalities $3,2,2$.

In particular, its product attachments are forced as actual coordinate attachments, not just as abstract surface combinatorics.

## 4. The case in which all three coordinates have at least three values

This case can be excluded combinatorially.

### 4.1. Choosing a sparse direction

Let $P_{AB},P_{AC},P_{BC}$ be the sets of occupied positions in the three two-coordinate projections.

I claim that at least one projection has size at least seven.

Suppose instead all three have size at most six. For each $a\in A$, let

* $n_a$ be the number of tuples in that layer;
* $u_a$ be its number of distinct $B$-values;
* $w_a$ be its number of distinct $C$-values.

Then
$$
\sum_a n_a=12,\qquad
\sum_a(u_a+w_a)\le12,\qquad
n_a\le6.
$$

For $1\le n_a\le5$, the elementary bound $n_a\le u_aw_a$ gives
$$
u_a+w_a\ge n_a,
$$
with strict inequality for $n_a\le3$.

If $n_a=6$, that layer occupies the entire $BC$-projection. Since both $B$ and $C$ have at least three values, we again have $u_a+w_a\ge6$.

Thus equality must hold throughout the two sums. Every layer has at least four vertices. There are at least three layers, so there must be exactly three, each with four vertices and $u_a=w_a=2$.

Each layer is therefore a full $2\times2$ array.

But three such arrays whose union has at most six positions must all use the same pair of rows or all use the same pair of columns. Indeed, two arrays differing in both row set and column set have union of size at least seven. Pairwise agreement in one of the two sets then forces a common set on one side.

This contradicts the assumption that both projected coordinates have at least three values.

After permuting coordinates, we may therefore assume
$$
|P_{BC}|\ge7.
$$
The total excess of the $A$-line sizes over one is at most five:
$$
\sum_{p\in P_{BC}}(k_p-1)
=12-|P_{BC}|\le5, \tag{5}
$$
where $k_p$ is the number of tuples over position $p=(b,c)$.

### 4.2. Active positions and a parity constraint

Call a position $p$ active if its $A$-line contains an actual fiber edge in the $A$-direction. Let $s$ be the number of active positions.

By (5),
$$
s\le5.
$$

There is at least one singleton $A$-line, because the projection has at least seven positions but only twelve tuples. All faces at its vertex are fixed-$A$ faces.

In a fixed-$A$ layer, the boundary of the collection of its two-dimensional fixed-$A$ faces consists of edges incident to $A$-varying rectangles. Its endpoints are active positions.

This boundary is nonempty whenever the collection is nonempty: without a boundary the collection is closed under face adjacency along edges, and face adjacency of the connected surface $F$ is connected. The collection cannot be all of $F$, since $A$ varies. Modulo two, it is a cycle in a simple graph, so has at least three vertices. Consequently,
$$
3\le s\le5. \tag{6}
$$

We use the following parity observation. Fix an unordered pair of $A$-values $\{\alpha,\beta\}$, and count the face incidences of all the $A$-edges with those endpoints.

Each rectangle contributes two incidences and each $A$-triangle containing the pair contributes one. Since every edge has exactly two incident faces,
$$
\#\{\text{$A$-triangles containing }\alpha,\beta\}
\equiv0\pmod2. \tag{7}
$$

In particular, if there are no $A$-triangles, every pair that occurs as an $A$-edge must occur at at least three active positions: the two incident rectangles at any one such edge require two distinct other positions.

### 4.3. Four or five active positions

If $s=5$, (5) forces all five active lines to have size two.

If $s=4$, at most one active line can have size three, and none can be larger. A single size-three line cannot support an $A$-triangle, by (7).

Thus in either case there are no $A$-triangles.

Every occurring $A$-edge pair therefore needs at least three active positions. Distinct pairs would need at least six positions when $s=5$, or would have to overlap at least twice when $s=4$. Neither is possible: in the latter case only one line can accommodate two distinct pairs.

It follows that all $A$-edges use just one pair of $A$-values. Since $F$ is connected, its $A$-projection is connected, and consequently only two $A$-values occur.

This contradicts the hypothesis of this section.

### 4.4. Three active positions

Suppose $s=3$. The boundary-cycle argument above shows that the three positions must form a coordinate triangle in $B\times C$. In particular they are collinear in the coordinate sense.

By (5), their sizes are bounded by one of
$$
(2,2,2),\quad (3,2,2),\quad
(4,2,2),\quad (3,3,2).
$$

In the first two cases parity excludes all $A$-triangles.

In the $(4,2,2)$ case, any $A$-triangles must all be on the size-four line. By (7), a nonempty set of such triangles would be a mod-two two-cycle on four vertices. The only such nonempty set consists of all four triangles of a tetrahedral boundary. This would already be a whole spherical component, which is impossible here.

Without $A$-triangles, every occurring pair must occur at all three positions, and the size-two line forces a common pair. This again contradicts the existence of three $A$-values.

It remains to examine $(3,3,2)$.

Let the pair at the size-two position be $\{\alpha,\beta\}$. Its two incident rectangles force the same pair to occur at both size-three positions.

If there are no $A$-triangles, we have the previous contradiction. Otherwise parity forces the two size-three lines to support identical triangles, with vertex labels
$$
\{\alpha,\beta,\gamma\}.
$$

All the remaining $A$-varying faces are now forced:

* two $A$-triangles, one at each size-three position;
* two rectangles on the pair $\alpha\beta$, joining the size-two position to the other two positions;
* one rectangle on each of the pairs $\alpha\gamma$ and $\beta\gamma$, joining the two size-three positions.

There is no room for any other $A$-varying face, since every $A$-edge has its two incidences.

Call this subcomplex $R$. It has
$$
V(R)=8,\qquad E(R)=14,\qquad f_2(R)=6,
$$
and hence $\chi(R)=0$.

More explicitly, at the two $\gamma$-vertices the incident faces in the list give circular links. At each of the other vertices they give a path, and the six boundary edges form the two three-edge cycles in the $\alpha$ and $\beta$ layers. Thus the displayed faces give a connected surface with precisely these two boundary components. Thus $R$ is an annulus.

The remaining faces form two connected fixed-coordinate surfaces, one attached along each boundary cycle. There cannot be any additional surface in the $\gamma$ layer: the two $\gamma$-vertices of $R$ are interior to it, and any remaining component not meeting the two boundary circles would be disconnected from $R$ in $F$.

The two remaining surfaces each have boundary length three, and each has at most seven vertices, since two vertices occur in the $\gamma$ layer and at least three in the opposite boundary layer.

The lemma makes both surfaces disks. Therefore $F$ is a sphere.

This completes the exclusion of the case in which every coordinate has at least three values.

## 5. Why the product torus is impossible for a nonzero map

We are left with exactly the product torus from Section 3.

Relabel the coordinate sets as
$$
A=\{a_0,a_1,a_2\},\qquad
B=\{b_0,b_1\},\qquad
C=\{c_0,c_1\}.
$$

Its twelve vertices are all the tuples in $A\times B\times C$.

The three edges of the first factor use the three unordered pairs of distinct elements of $A$. The four edges of the second factor alternate between changing $B$ and changing $C$.

Now use the fact that a rectangle of the fiber determines its supporting source $4$-simplex.

For every $i<j$, the four rectangles around the second factor require the following four source simplices:
$$
\begin{aligned}
&[a_i,a_j,b_0,b_1,c_0],\\
&[a_i,a_j,b_0,b_1,c_1],\\
&[a_i,a_j,b_0,c_0,c_1],\\
&[a_i,a_j,b_1,c_0,c_1].
\end{aligned} \tag{8}
$$

The important point is that these are not merely twelve independently prescribed local simplices. Together with their faces they are **exactly the facets of the join**
$$
J=
\partial\Delta(\{a_0,a_1,a_2\})
*
\partial\Delta(\{b_0,b_1,c_0,c_1\}).
$$

Indeed, a facet of this join consists of an edge from the first boundary and a triangle from the second boundary. Those are precisely the $3\cdot4=12$ simplices in (8).

Consequently,
$$
J\cong S^1*S^2\cong S^4.
$$

Let $K$ denote the given source triangulation of $S^4$. We have proved $J\subseteq K$.

Every tetrahedron of $J$ is incident with exactly two $4$-simplices of $J$. Since $K$ is a closed triangulated $4$-manifold, it is incident with exactly two $4$-simplices of $K$ as well. Thus no facet of $J$ has a facet-neighbor outside $J$.

Facet adjacency in the connected triangulated manifold $K$ is connected. It follows that
$$
K=J.
$$

But every one of the seven vertices of $J$ maps to one of the three vertices of the chosen target triangle. The whole simplicial map consequently factors through that triangle:
$$
|K|\longrightarrow |\Delta^2|\hookrightarrow S^2.
$$
It is nullhomotopic.

This is a structural obstruction to the product torus being an odd-spin witness. In fact, it shows more than evenness of its framing: the entire simplicial map containing it is forced to be nullhomotopic.

## 6. Conclusion for the sharpness question

Assume a map representing the nonzero element of $\pi_4(S^2)$ has exactly twelve source triangles over the specified target facet.

By [Musin, §5.3](https://arxiv.org/html/2007.08715v8#S5.SS3), the product-framed fiber represents the nonzero stable class. At least one component has odd spin Arf invariant. Such a component is not a sphere and cannot have a fixed coordinate, by the vertex-link reduction in [the preceding note](MusinSpernerNineFaceSharpness.md#from-the-fiber-to-the-lower-bound). The same note rules out an odd component on eleven or fewer vertices, so one such component must use all twelve.

The argument above then shows:

1. If all three coordinate sets have at least three values, the component is spherical.
2. If a coordinate set has two values, the only nonspherical possibility varying in all coordinates is the product torus.
3. That product torus forces the whole source to be the join $ \partial\Delta^2*\partial\Delta^3$, with map image contained in the specified target triangle.

Every possibility contradicts nontriviality.

Therefore the twelve-face sharpness question for this sphere map has a negative answer:
$$
\boxed{\text{Exactly twelve is impossible.}}
$$

Together with the preceding note, this improves the lower bound for the smoothly triangulated four-sphere to
$$
\boxed{\#\{\text{source triangles mapped bijectively onto the fixed facet}\}\ge13.}
$$

This establishes nonattainment at twelve, not attainment at thirteen or the ultimate sharp minimum. It does not improve the established twelve-face lower bound in higher sphere dimensions or for straight triangulations of convex 5-polytopes. In particular, the pyramid reduction for that geometric question increases the source and target dimensions by one.
