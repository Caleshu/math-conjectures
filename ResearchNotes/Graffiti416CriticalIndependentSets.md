# Graffiti.pc #416, with a sharp bound

In a connected graph $G$ of order at least three and diameter at most two, let $P$ be the set of leaves. For a vertex set $X$, use $N(X)=\bigcup_{x\in X}N(x)$. Let $H$ denote the union of the largest critical independent sets, where critical means maximizing $|X|-|N(X)|$ among independent sets. [Graffiti.pc #416](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks whether $|H|$ is at least the number of isolated vertices in $G[N(N(P))]$ minus two. In fact, the subtraction is unnecessary.

If there are no leaves, the isolate count is zero. Otherwise, choose a leaf with neighbor $u$. Since all vertices are at distance at most two from that leaf, $u$ is universal. All leaves have $u$ as their sole neighbor. Thus $N(N(P))=V(G)-\{u\}$, and its induced isolates are exactly $P$.

Every largest critical independent set $X$ is nonempty: a singleton leaf has difference zero, so if the maximum difference is zero the empty set cannot be largest, and if positive the empty set is not critical. Also $u\notin X$, because the only independent set containing $u$ is its singleton, which has negative difference. Consequently $u\in N(X)$, and adding any missing leaf to $X$ preserves independence and cannot enlarge its neighborhood. That would strictly increase the difference, so all leaves are in $X$. Hence $|H|\ge |P|$.

Every star of order at least three attains equality: its leaf set is its unique largest critical independent set. This proves the full conjecture and sharpens it by two.

Found by Claude Opus in Andrew Caleshu's research project on December 15, 2026 and independently checked against the original statement. No claim of priority is made.
