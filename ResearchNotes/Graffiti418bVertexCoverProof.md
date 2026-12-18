# Graffiti.pc 418b: a vertex-cover proof

[DeLaViña's Conjecture 418b](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) already has public proofs by [Ryan Bethencourt](https://github.com/rbethencourt/wowii-418b-proof/blob/dfb137bf1997e9b6ba1ee612df46cea4e6fb566d/paper/conjecture418b.tex) and [Luke Ivers](https://aixiv.online/abs/2612.04377). Ivers also gives the additive bound below. This note gives a short alternative argument using a vertex cover. It is not a new conjecture resolution or a Lean formalization.

**Proposition.** Let \(G\) be a nonempty finite simple graph, and let \(A\subseteq V(G)\) contain no isolated vertices of \(G\). Put \(B=N_G(A)\) (open neighborhood), \(H=G[B]\), \(e=|E(H)|\), and \(\tau=\tau(H)\) (minimum vertex-cover size). Write \(p=p(G)\) for the minimum number of vertex-disjoint paths partitioning \(V(G)\), allowing singleton paths. Then the independent domination number satisfies
\[
i(G)\le \alpha(G-A)+
\begin{cases}
0 & e=0,\\
\min\{\tau+p,\ e+p-1\} & e>0.
\end{cases}
\]
If \(H\) has two distinct minimum vertex covers, the bound \(\tau+p\) can be reduced to \(\tau+p-1\).

**Proof.** For any inclusion-minimal vertex cover \(X\) of \(H\), the set \(S=B\setminus X\) is independent and each vertex of \(X\) has a neighbor in \(S\): otherwise removing that vertex would still leave a cover. Extend \(S\) to a maximal independent set \(D\) of \(G\), which is then dominating. Since \(D\) avoids \(X\) and contains \(S\), each vertex \(a\in D\cap A\) lies outside \(X\) and has \(N_G(a)\subseteq X\). Define
\[
T(X)=\{a\in A\setminus X:N_G(a)\subseteq X\}.
\]
It follows that \(i(G)\le |D|\le \alpha(G-A)+|T(X)|\). For \(e=0\), take \(X=\varnothing\); nonisolation of the vertices in \(A\) gives \(T(X)=\varnothing\).

Fix a minimum path cover and orient each path once and for all. On a path with \(k\) vertices of \(X\), those vertices split the path into \(k+1\) slots of vertices outside \(X\), possibly empty. A slot can contribute to \(T(X)\) only if it has length one: a member of a longer slot has a path neighbor outside \(X\). Thus \(|T(X)|\le |X|+p\). Equality forces every slot on every path to have length one; in particular \(X\) must be exactly the union of the even positions in the fixed paths, counted from position one. There is at most one such \(X\).

Take a minimum vertex cover (automatically inclusion-minimal) to obtain \(\tau+p\). If two distinct minimum covers exist, at least one avoids equality and gives \(\tau+p-1\). For the bound \(e+p-1\), if two edges of \(H\) share a vertex, choose their common endpoint and one endpoint of each remaining edge to obtain \(\tau\le e-1\). Otherwise, the \(e>0\) edges form a matching and there are at least two distinct minimum covers of size \(e\), obtained by switching the chosen endpoint of one matching edge. In either case the stated additive bound follows.

For Conjecture 418b take \(A\) to be the minimum-degree vertices of the connected graph. If \(e\ge1\), then \(ep-(e+p-1)=(e-1)(p-1)\ge0\); the case \(e=0\) is covered directly. No enumeration is required.
