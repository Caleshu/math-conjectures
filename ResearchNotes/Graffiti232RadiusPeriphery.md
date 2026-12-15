# Proof of Graffiti.pc #232: radius and distance from the periphery

Let $G$ be a connected simple graph of order at least two. Write $B$ for the vertices of maximum eccentricity, and $\operatorname{ecc}_G(B)=\max_x d_G(x,B)$, where distance to a set is the minimum distance to a member. This gives value zero if $B=V(G)$. The [original conjecture](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks whether $\operatorname{rad}(G)+\operatorname{ecc}_G(B)\le 2\gamma_t(G)$. Here $\gamma_t$ counts vertices in a smallest total dominating set, and $\gamma_c$ is the analogous number for a connected dominating set (not necessarily total).

**Theorem.** For every diametral pair $a,b$,
$$
\operatorname{rad}(G)+\max_x\min\{d_G(x,a),d_G(x,b)\}\le \gamma_c(G)+2\le 2\gamma_t(G).
$$
In particular #232 holds, since $B$ contains $a$ and $b$.

**Tree lemma.** In a tree $T$ with $m$ edges, for any three vertices, not necessarily distinct, their smallest pairwise distance is at most $m-\operatorname{rad}(T)$. Project the three vertices onto a diametral path of length $L$. Two projections are at most $\lfloor L/2\rfloor$ apart, and the path between the corresponding vertices uses at most $m-L$ edges outside the diameter. The claim follows since $\operatorname{rad}(T)=\lceil L/2\rceil$.

**First inequality.** Put $E=\max_x\min\{d_G(x,a),d_G(x,b)\}$ and choose a maximizer $x$. All three distances between $a,b,x$ are at least $E$. Take a minimum connected dominating set $C$ and a spanning tree $T$ of $G[C]$. Move each of $a,b,x$ to a vertex of $C$ at distance at most one. The new pairwise distances in $T$ are at least $E-2$, by the triangle inequality and since distances in $T$ are at least distances in $G$. The lemma gives $E-2\le |C|-1-\operatorname{rad}(T)$. The center of $T$ is within distance $\operatorname{rad}(T)+1$ of every vertex of $G$. Adding these two bounds proves the first inequality.

**Second inequality.** Let $S$ be a minimum total dominating set and let $k$ be the number of components of $G[S]$. Each component contains at least two vertices. Assign each vertex of $G$ to a component of $S$ at distance at most one, assigning a vertex in $S$ to its own component. If two adjacent vertices of $G$ are assigned to different components, those components have distance at most three in $G$. Connectivity of $G$ implies that the auxiliary graph on components, joining pairs at distance at most three, is connected. Along a spanning tree of the auxiliary graph, add at most two internal vertices per edge to connect $S$. Thus $\gamma_c(G)\le |S|+2(k-1)\le 2|S|-2$.

The argument was found by GPT-6.3 Astra in Andrew Caleshu's research project, December 15, 2026. The hypotheses and inequalities were independently reviewed against the original catalogue. No claim of priority is made.
