# The second gonality of the 24-cell is 24

**Theorem.** The minimum degree of a rank-at-least-two divisor on the discrete 24-cell graph is **24**. It is also **24 for every assignment of positive edge lengths** on the metric graph, with repeated point demands allowed.

The graph has roots ±eᵢ±eⱼ as vertices, with adjacency at dot product one. This proof was found with GPT-6.3 Astra Max and independently checked. The argument uses no divisor enumeration and makes no discovery-priority claim. For rank one see the [gonality-16 proof](24CellGonalityHandProof.md).

## 1. Two structural facts about the graph

### The vertex neighborhoods are cubes

By signed coordinate permutations, it suffices to examine $v=e_1+e_2$. Its neighbors are
$
e_i\pm e_j,\qquad i\in\{1,2\},\quad j\in\{3,4\}.
$
For each fixed $i$, these induce a four-cycle, and the two four-cycles are joined by a matching. Thus
$
G[N(v)]\cong Q_3=K_{4,4}\setminus M,
$
where $M$ is a perfect matching.

We will use three consequences:

* Every adjacent pair of vertices of $G$ has exactly three common neighbors.
* Every connected triple of vertices of $G$ has at most two common neighbors. Indeed, take the neighborhood of a vertex adjacent to the other two, and use the common-neighbor bound of two in the cube.
* **Any five vertices of a cube induce a connected component of size at least four.** To see this, consider their distribution between the two bipartition classes. In the $4+1$ case there is a three-leaf star. In the $3+2$ case, each of the two vertices has at least two neighbors among the three, and their neighbor sets intersect.

### The stronger cut threshold

We claim that
$
\boxed{5\le |S|\le 19\quad\Longrightarrow\quad |\delta(S)|\ge24.} \tag{1}
$

Write $s=|S|\le12$, taking the smaller side, and let $e(S)$ count the induced edges.

For $5\le s\le7$, choose a vertex of maximum induced degree $m$. Its $m$ neighbors in $S$ induce a bipartite graph, with at most $m^2/4$ edges. The other edges can be bounded by summing the degrees of the remaining $s-m$ vertices. Consequently,
$
e(S)\le m(s-m)+\frac{m^2}{4}\le\frac{s^2}{3}.
$
This gives $e(S)\le8,12,16$, respectively, and hence $8s-2e(S)\ge24$.

For $s=8$, suppose $e(S)\ge21$. Some vertex then has induced degree $m\ge6$.

* If $m=6$, its six neighbors induce at most seven cube edges (deleting two cube vertices removes at least five edges). Thus $e(S)\le7+2\cdot6=19$.
* If $m=7$, its neighbors induce nine cube edges, so $e(S)\le9+7=16$.

Both are contradictions.

Finally, for $9\le s\le12$, the [spectral gap 4 established in the rank-one proof](24CellGonalityHandProof.md#a-scramble-of-order-16) yields
$
|\delta(S)|\ge \frac{4s(24-s)}{24}\ge22.5.
$
The cut size is even, so it is at least $24$. This proves (1).

## 2. Discrete upper bound

Take the all-ones divisor
$
D_{\mathrm{all}}=\sum_{v\in V(G)}v.
$

Distinct vertex demands are already covered. For a double demand at $x$, fire every vertex other than $x$ once. Each neighbor of $x$ loses one chip, and $x$ gains eight, with no negative coefficient anywhere.

Thus
$
\operatorname{gon}_2(G)\le24.
$

## 3. Discrete lower bound

Suppose there is a rank-at-least-two divisor of degree $d<24$. Choose an effective representative $D_0$.

### 3.1. One-sided potentials supported on at most four vertices

Use the convention
$
\operatorname{div}(f)(v)=\sum_{u\sim v}(f(u)-f(v)),
\qquad D'=D-\operatorname{div}(f).
$

For any equivalent effective $D,D'$ of degree $d$, and any level $c$ not equal to a vertex value, put $S_c=\{v:f(v)>c\}$. Then
$
d\ge \sum_{v\in S_c}(D'(v)-D(v))
=\sum_{\substack{v\in S_c,\ u\notin S_c\\u\sim v}}(f(v)-f(u))
\ge|\delta(S_c)|.
$
By (1), every such cut has a side of size at most four.

In particular, the fifth and twentieth smallest vertex values of $f$ coincide. Normalize their common value to zero. Every normalized potential has at most four negative and at most four positive vertex values.

Consider the normalized feasible potentials
$
\mathcal F=\{f:D_0-\operatorname{div}(f)\ge0,\ f\text{ normalized}\}.
$
This family is closed under pointwise minimum. Feasibility follows because at a vertex where the minimum selects $f$, its outgoing differences are no larger than those of $f$. Normalization is preserved because two normalized potentials have at least eight common zero vertices, and an effective potential with eight zero vertices must have central level zero.

Choose $f_0\in\mathcal F$ minimizing $\sum_v f_0(v)$. Such a minimum exists: the level-cut estimate bounds each edge difference by $d$, and the normalized integer potentials therefore form a finite set.

Closure under minimum implies
$
f_0(v)\le g(v)\qquad(v\in V,\ g\in\mathcal F).
$
Set
$
D=D_0-\operatorname{div}(f_0).
$

For every effective $D'\sim D$, write $D'=D_0-\operatorname{div}(g)$ with $g\in\mathcal F$. Then $f=g-f_0$ is nonnegative at every vertex and vanishes at at least eight vertices. Applying the level-cut conclusion again, its positive support has size at most four.

Consequently, for every effective $D'\sim D$, there is a set $S\subseteq V$, $|S|\le4$, such that
$
\boxed{D'(u)\le D(u)-|N(u)\cap S|\qquad(u\notin S).} \tag{2}
$
Indeed, take $S=\{f>0\}$; every positive integer value of $f$ is at least one.

### 3.2. The rank-two obstruction

Partition the vertices according to this distinguished representative $D$:
$
Z=\{v:D(v)=0\},\qquad H=\{v:D(v)\ge2\}.
$
Write $t=|Z|$ and $h=|H|$. Since $d<24$,
$
d\ge24-t+h,\qquad\text{so}\qquad t>h. \tag{3}
$

We derive two restrictions from (2).

**Restriction A: zero components.** If a zero vertex is adjacent to $S$, it must itself belong to $S$, since otherwise (2) makes its new coefficient negative. Moreover, every demanded zero must belong to $S$.

It follows that every component of $G[Z]$ has size at most four, and any two different components have combined size at most four: demand one zero from each component.

In particular, if $t\ge5$, every zero component has size at most three.

**Restriction B: low neighbors of a zero.** Fix $z\in Z$, and put
$
A_z=N(z)\setminus H.
$
Every connected component of $G[A_z]$ has size at most three.

To prove this, choose $v\in A_z$ and make the double demand $2v$. Since $D(v)\le1$, (2) forces $v\in S$. The adjacent zero $z$ must also belong to $S$.

Now if $w\in A_z$ is adjacent to $v$, then $w$ has two neighbors in $S$, namely $z,v$. Since $D(w)\le1$, (2) forces $w\in S$. Iterating along paths in $G[A_z]$ forces the entire component of $v$, together with $z$, into $S$. Because $|S|\le4$, the assertion follows.

We can now count edges between $Z$ and $H$.

* By Restriction B and the five-vertex cube fact, $|A_z|\le4$. Thus **each zero has at least four heavy neighbors**.
* Each heavy vertex has at most four zero neighbors. This is immediate if $t\le4$. If $t\ge5$, Restriction A implies that $G[N(u)\cap Z]$ has no component of size four, so the same cube fact applies.

Therefore
$
4t\le e_G(Z,H)\le4h.
$
This contradicts (3).

Together with the upper bound, this proves the discrete result:
$
\boxed{\operatorname{gon}_2(G)=24.}
$

---

## 4. Metric extension: arbitrary positive edge lengths

Let $\Gamma$ be obtained from $G$ by assigning each edge an arbitrary length $\ell_e>0$. There is no commensurability or equal-length assumption.

The metric lower bound requires some additional accounting for chips in edge interiors.

### 4.1. The one-sided representative in the metric setting

Use continuous piecewise-linear potentials with integer slopes and the outgoing-slope convention for $\operatorname{div}(f)$.

The normalization argument still applies. For a generic level $c$, summing $D'-D$ over $\{f>c\}$ gives the sum of the absolute slopes at the level crossings. In particular,
$
|\delta_G(\{v\in V:f(v)>c\})|\le d,
$
because each original edge whose endpoints straddle the level contributes at least one crossing of absolute slope at least one.

Thus (1), the flat central level, and closure under minimum all hold as before.

For completeness, the minimum of the vertex-value sum exists in this setting as well. Every slope has absolute value at most $d$, by the level-crossing bound, and there are at most $2d$ interior breakpoints, since slope changes occur only in the support of $D_0$ or $D_0-\operatorname{div}(f)$. Normalized potentials are uniformly bounded. From a minimizing sequence one can therefore extract fixed slope data and convergent breakpoint positions and vertex values. The limit is feasible: slope jumps add when breakpoints coalesce, including when they merge into vertices.

We may additionally arrange that **each open edge contains at most one chip of $D$**, without changing the minimizing vertex values. Indeed, on an edge of length $\ell$ with interior chip coordinates $x_1,\ldots,x_m$, write
$
\sum_i x_i=k\ell+r,\qquad 0\le r<\ell.
$
Replace these chips by $k$ chips at the right endpoint, one chip at $r$ if $r>0$, and the remainder at the left endpoint. This change preserves total mass and first moment on the edge, so it is principal via a potential zero at both endpoints, extended by zero elsewhere. Explicitly, its slope is the cumulative mass of the old-minus-new divisor along the oriented edge.

Let $F$ be the set of edges with an interior chip in this representative, let $a=|F|$, and write
$
J=(V,E(G)\setminus F).
$
Call the edges of $J$ clean.

For every effective $D'\sim D$ we again have a potential $f$ nonnegative on the original vertices, with positive vertex support $S$ of size at most four.

At a vertex $u\notin S$, every outgoing slope is nonnegative. In fact, orient an edge away from $u$. Its slope can increase by at most one in total, since the edge has at most one interior chip of $D$. A negative initial integer slope would therefore force the other endpoint to have negative potential. On a clean edge whose other endpoint is in $S$, the initial slope must be at least one.

We obtain the metric version of (2):
$
\boxed{D'(u)\le D(u)-|N_J(u)\cap S|\qquad(u\notin S),\quad |S|\le4.} \tag{4}
$

### 4.2. Accounting for the occupied edges

Keep $Z,H,t,h$ defined using the coefficients at the original vertices. The degree assumption now gives
$
d\ge24-t+h+a,\qquad t\ge h+a+1. \tag{5}
$

Restrictions A and B proved above apply verbatim with $J$ instead of $G$. In particular:

* Every component of $J[Z]$ has size at most four, and any two have combined size at most four.
* For $z\in Z$, every component of $J[A_z]$, where $A_z=N_J(z)\setminus H$, has size at most three.

Let
$
X=e_G(Z,H).
$
For each $z\in Z$, define
$
p_z=|\{zu\in F:u\notin H\}|,\qquad
q_z=|F\cap E(G[A_z])|.
$
We have
$
|A_z|=8-|N_G(z)\cap H|-p_z.
$
Delete one endpoint of each of the $q_z$ occupied edges inside $A_z$. The remaining induced cube subgraph has components of size at most three, so it has at most four vertices. Consequently $|A_z|\le4+q_z$, giving
$
4t\le X+\sum_{z\in Z}(p_z+q_z). \tag{6}
$

If $t\le4$, then $X\le4h$. Each occupied edge not having both endpoints in $Z$ contributes at most one to $\sum p_z$ and at most three to $\sum q_z$, using the three-common-neighbor property. An occupied edge with both endpoints in $Z$ contributes two to the former sum and at most $t-2\le2$ to the latter. Thus (6) gives $4t\le4h+4a$, contradicting (5).

It remains to treat $t\ge5$. In this case the restrictions on $J[Z]$ imply that all its components have size at most three, and **at most one component has size three**.

Put
$
b=|F\cap E(G[Z])|.
$
The occupied edges not counted by $b$ contribute at most $4(a-b)$ to the sum in (6). The other $b$ edges contribute $2b$ to $\sum p_z$, and at most **one in total** to $\sum q_z$. Indeed, a contribution to $q_z$ from an occupied edge $xy$ with $x,y\in Z$ requires the clean path $x-z-y$ in $J[Z]$. This is possible only in the unique possible three-vertex component, and only for its missing edge. Hence
$
\sum_{z\in Z}(p_z+q_z)\le4a-2b+1. \tag{7}
$

For the upper bound on $X$, we use a slightly stronger cube observation:

> If deleting $r$ edges from the subgraph induced by $W\subseteq V(Q_3)$ leaves maximum degree at most one, then
> $
> |W|\le4+\frac23r.
> $

To verify it, suppose $|W|>4$. If one bipartition class is full, each vertex of the other class needs at least two incident edges deleted, so $r\ge2(|W|-4)$. Otherwise the class sizes are $3+2$ or $3+3$; at least two or three edges, respectively, must be deleted.

For $u\in H$, put $W_u=N_G(u)\cap Z$ and $r_u=|F\cap E(G[W_u])|$. The clean graph on $W_u$ has maximum degree at most one unless it contains the entire exceptional three-vertex component. Even in that case, deleting one vertex makes the observation applicable.

At most two heavy vertices can contain that entire component in their neighborhoods, by the connected-triple common-neighbor bound. Therefore
$
X=\sum_{u\in H}|W_u|
\le4h+\frac23\sum_{u\in H}r_u+2
\le4h+2b+2, \tag{8}
$
where the last inequality uses the fact that each occupied zero-zero edge has at most three common neighbors.

Combining (6), (7), and (8),
$
4t\le4h+2b+2+4a-2b+1
=4(h+a)+3.
$
By integrality, $t\le h+a$, contradicting (5).

This proves the metric lower bound $24$, even if only pairs of original vertices are tested.

### 4.3. Metric upper bound

Use the same all-ones divisor on the original vertices. Distinct vertex demands are covered immediately.

For a double demand at $x$, let
$
\varepsilon=\min_{e\ni x}\ell_e.
$
On each incident edge, using distance $s$ from its endpoint other than $x$, define the potential
$
f(s)=\min(s,\varepsilon),
$
and set it equal to zero on all nonincident edges. This is a continuous integer-slope potential. Each neighbor supplies one chip, and at least one chip reaches $x$, along a shortest incident edge. The others either reach $x$ or stop in edge interiors. The resulting divisor is effective and covers $2x$.

Finally, the original vertex set of a loopless model is rank-determining for its metric graph ([Luo’s rank-determining theorem](https://arxiv.org/abs/0906.2807)). Thus these vertex-pair tests suffice for rank at least two against arbitrary point demands.
