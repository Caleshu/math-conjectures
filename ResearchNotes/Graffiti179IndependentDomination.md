# An independent-domination bound for Graffiti.pc #179

The [official Written on the Wall II catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) credits Riku Sakaguchi with a proof of #179 submitted November 20, 2026, and records its correction from minimum to maximum degree. The argument below uses independent domination to strengthen the catalogue inequality. This is not a new resolution of #179 and makes no priority claim for the strengthening. The argument was suggested by Gemini Neon and checked separately.

Let $G$ be a connected simple graph with at least two vertices. Write $L_s$ for the maximum number of leaves in a spanning tree, $b$ for the maximum order of an induced bipartite subgraph, $\Delta$ for the maximum degree, and $s=\max_v\alpha(G[N(v)])$ for the maximum local independence. Let $i$ and $\gamma$ be the minimum sizes of an independent dominating set and an arbitrary dominating set, respectively. Then

$$L_s+b\ge \Delta+s+i\ge \Delta+s+\gamma.$$

Start with the star of edges incident to a maximum-degree vertex. If $\Delta\ge2$, it has $\Delta$ leaves. Extend it to a spanning tree by adding one adjacent new vertex at each step. Each step adds a leaf and destroys at most one, so $L_s\ge\Delta$. For $\Delta=1$, the graph is a single edge and the bound holds.

Choose $v$ attaining $s$ and an independent set $S\subseteq N(v)$ of that size. Let $I$ be a maximal independent set in the induced subgraph on $V(G)\setminus N[v]$. The set $\{v\}\cup I$ is independent and dominates $G$: $v$ dominates its closed neighborhood and maximality of $I$ gives domination on the rest. Since $S$ and $\{v\}\cup I$ are disjoint independent sets, together they induce a bipartite graph, so $b\ge s+1+|I|\ge s+i$. Adding the two bounds proves the claim.

The four-vertex path attains equality: $L_s=\Delta=2$, $s=i=2$, and $b=4$. The right-hand side is strictly larger than the catalogue's on the tree obtained by joining two centers and attaching two leaves to each: the two centers give $\gamma=2$, but an independent dominating set cannot use both centers and must have at least three vertices.
