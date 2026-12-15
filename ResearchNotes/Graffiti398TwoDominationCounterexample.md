# An unbounded counterexample family to Graffiti.pc #398

Let $P$ denote the leaves and $S=N(P)$ their neighbors. Use the [catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) definition of $N(X)$, the union of the open neighborhoods of vertices in $X$. Conjecture #398 asserts that the 2-domination number, in which each vertex outside the chosen set must have at least two chosen neighbors, is at most
$$|E(G[V\setminus N(S)])|+|\{v:|N(v)\cap(V\setminus S)|=1\}|+|P|.$$

For an integer $k\ge1$, take $k$ disjoint triangles, join a new vertex $s$ to all triangle vertices, and attach a single leaf $p$ to $s$. Then $P=\{p\}$, $S=\{s\}$, and $V\setminus N(S)=\{s\}$. In order, the counts of neighbors outside $S$ are zero for $p$, $3k+1$ for $s$, and two for each triangle vertex. Thus the conjectured right side is 1.

Every 2-dominating set includes $p$. If the set also contains $s$, it needs at least one vertex from each triangle. Otherwise it needs at least two from each. Both cases require at least $k+2$ vertices. Taking $p,s$ and one vertex per triangle gives a 2-dominating set of size $k+2$. Hence the conjecture fails by $k+1$ for every $k\ge1$; already $K_4$ with one leaf gives $3>1$ on five vertices.

Found with GPT-6.3 Astra in Andrew Caleshu's research project on December 15, 2026; independently checked against the original definitions. No claim of priority is made.
