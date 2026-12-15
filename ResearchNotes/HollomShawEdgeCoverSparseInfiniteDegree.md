# Two positive cases of Hollom and Shaw's edge-cover question

[Question 4.2](https://arxiv.org/pdf/2511.13709) asks whether every hypergraph with uniformly bounded finite edge size and no isolated vertices has an edge cover from which no two edges can be replaced by a single new edge. This note proves two sufficient conditions, not the full assertion.

## Finitely many vertices of infinite degree

In fact, for this case no uniform bound is needed, only finite edges. Let $Y$ be the set of finite-degree vertices. A strongly minimal cover $C_0$ of $Y$ (using arbitrary hyperedges) exists by compactness in the product $\{0,1\}^E$. Each coverage constraint is clopen for a vertex in $Y$. A specified finite exchange replacing more edges than it adds is forbidden by a clopen condition on that space: the exchange can only uncover vertices of $Y$ in the finite union of the removed edges, and each of those vertices has finite degree. For finitely many such prohibitions, fix a cover outside the union of their changed edges and minimize the number of selected edges inside that finite union. This satisfies all those prohibitions, so compactness applies.

Add finitely many edges so as to cover the exceptional vertices. Among covers of all vertices differing from $C_0$ in finitely many edges, minimize $|C\setminus C_0|-|C_0\setminus C|$. The feasible set is nonempty and those costs are nonnegative by strong minimality on $Y$. Any finite improving exchange would lower this cost, a contradiction.

## Separated extensions of a partition into full-sized edges

Assume rank at most $r\ge3$. Write $X$ for the infinite-degree vertices and $Y$ for the others. Suppose $Y$ is partitioned by a family $M$ of hyperedges of cardinality $r$, that every edge meets at most one vertex of $X$, and that every edge meeting $X$ meets each block of $M$ in at most $b$ vertices, for some integer $b$ with $2b<r$. There is no restriction on the cardinality of $X$.

For each $x\in X$ retain a countably infinite collection of distinct edges containing $x$. Join $x$ to a block of $M$ if one of these retained edges for $x$ meets the block. Each vertex of this bipartite incidence graph has at most countable degree (indeed every block has finite degree), so each component is countable. In each component enumerate its members of $X$. Choose an edge $e_x$ for each in turn, avoiding the finitely many already touched blocks. A finite union of blocks has finite total degree and excludes only finitely many of the retained edges. Different components cannot share a touched block.

In $C=M\cup\{e_x:x\in X\}$ each block has at least $r-b$ private vertices and $x$ is private to $e_x$. Removing two blocks exposes at least $2(r-b)>r$ vertices; removing two added edges exposes two vertices of $X$; removing one of each exposes $x$ and at least $r-b>b$ points of one block. In each case the hypotheses preclude a single replacement edge.

The final restriction on edges through $X$ matters for this construction. For example, take blocks $A=\{a,b,c\}$ and $B=\{d,e,f\}$ and chosen extra edges $\{x,d,e\}$ and $\{y,a\}$. If $\{x,b,c\}$ is also an edge, it can replace $A$ and $\{x,d,e\}$. Add infinitely many disjoint new full-sized blocks, with separate single-point incidences to $x$ and to $y$, and this improving move persists while $x$ and $y$ have infinite degree. This refutes only the construction without that restriction, not the question.

The proofs use the ideas of a GPT-6.3 Astra attempt, independently checked and extended from countably many to arbitrarily many infinite-degree vertices in the second case. The overlap allowance also extends the $b=1$ version. No priority claim is made.
