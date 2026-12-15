# Graffiti.pc #354 fails for trees with two centers

[Graffiti.pc #354](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks whether $\gamma_t(T)\ge |C|k/2$ for a tree of order greater than two, where $C$ is the set of centers and $k$ is the number of components of $T[N(D_2)]$. Here $D_2$ consists of the degree-two vertices and $N(D_2)$ is the union of their **open** neighborhoods, not their closed neighborhood.

**Construction.** For any $r\ge3$, join two hubs $a,b$ and add one leaf adjacent to $b$. Attach $r-1$ branch vertices to $a$ and one to $b$. To each branch vertex $t$, attach two disjoint copies of a length-four arm $t-s-y-z-u$, plus a leaf $\ell$ adjacent to each $y$. The tree has $11r+3$ vertices. All arms end at equal depth from their hubs, so the diameter is 11, realized by endpoints on opposite hubs, and the centers are $a,b$.

The degree-two vertices are exactly the $s,z$ positions. Their open neighborhood consists of the $r$ branch vertices and the $2r$ positions of each of $y,u$. They are pairwise nonadjacent, so $k=5r$.

The leaves $u$ and $\ell$ force the $4r$ vertices at positions $z,y$ into every total dominating set. The leaf at $b$ forces $b$, which is not adjacent to any already forced arm vertex and therefore requires one additional vertex. Taking both hubs and all the forced arm vertices does totally dominate the tree. Thus $\gamma_t(T)=4r+2<5r=|C|k/2$. The case $r=3$ has 36 vertices, with domination number 14 against a proposed lower bound of 15. The difference $r-2$ grows without bound.

Claude Opus found the 36-vertex construction in Andrew Caleshu's research project on December 15, 2026; the project independently reviewed the proof and extended it to the family above. No claim of priority is made.

## A sharp asymptotic replacement

Let $T$ be a tree on more than two vertices. Put $Q=D_2$, $X=N(Q)$, $B=X\setminus Q$, $k=c(T[X])$, and $e_B=|E(T[B])|$. Then
$$\gamma_t(T)\ \ge\ \left\lceil\frac{4k+2+2e_B}{5}\right\rceil.$$
In particular, the coefficient $4/5$ of $k$ is best possible asymptotically for trees with two centers.

Every component of $T[X]$ meets $B$: any degree-two vertex in $X$ belongs to a maximal chain of at least two degree-two vertices, and the whole chain and its two outside neighbors are in $X$. The outside neighbors belong to $B$. Consequently $k\le c(T[B])=|B|-e_B$.

Take a total dominating set $S$ of size $s$, with $c=c(T[S])$. Retain all edges of $T[S]$ and one edge from each unselected vertex to a selected neighbor. Exactly $c-1$ tree edges are not retained, because the retained subgraph has $(s-c)+(|V(T)|-s)$ edges. Define $Z$ to be the unselected vertices in $B$ with no selected neighbor of degree two. Charge each selected vertex of $B$ to itself, and each other vertex of $B\setminus Z$ to a selected degree-two neighbor. A selected degree-two vertex has a selected neighbor by total domination and so can receive at most one such charge; the two types of targets are disjoint. Thus $|B\setminus Z|\le s$.

A vertex $z\in Z$ cannot be a leaf, since its only neighbor would then be degree two and unselected; it is not of degree two by definition of $B$. Hence it has degree at least three. Only its own chosen edge to $S$ is retained at $z$, so at least two unused edges are incident with it. Summing over $Z$, an unused edge can be counted twice only if both endpoints are in $Z$, and there are at most $e_B$ such edges. Therefore $2|Z|\le c-1+e_B$. Every component of $T[S]$ contains at least two vertices, so $c\le s/2$. In all,
$$k\ \le\ |B|-e_B\ \le\ s+|Z|-e_B\ \le\ \frac{5s}{4}-\frac{1+e_B}{2}.$$
Taking a smallest $S$ proves the bound. The two-center examples above have $k=5r$, $e_B=0$ and $\gamma_t=4r+2$, so the ratio approaches $4/5$. This establishes the optimal coefficient, not the optimal additive term.

**Related earlier work.** [Jonas Gebendorfer’s manuscript, §6](https://www.researchgate.net/publication/410896645_Closed-Neighborhood_Components_Open_Packings_and_Total_Domination_in_Trees), discusses an open-neighborhood inequality without the factor $1/2$. Its five-vertex example does not refute the literal factor-$1/2$ statement tested here. The closed-neighborhood inequality in that paper is also a distinct statement.
