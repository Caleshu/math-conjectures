# Three 2-domination bounds around pendant vertices

This note gives proofs of Conjectures 393a, 393b and 393c in [DeLaViña’s *Written on the Wall II*](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html). These are AI-assisted written proofs, not Lean formalizations or claims of priority.

Let $G$ be a connected simple graph with more than two vertices. For a vertex set $U$, let $N(U)$ be the union of the open neighborhoods of its members; in particular, $N(U)$ can intersect $U$. Let $P$ consist of the leaves, $S=N(P)$, and $W=N(S)$. Write $\mu$ for matching number and $\gamma_2$ for the minimum size of a set such that every vertex outside it has two distinct neighbors inside it.

## 393a: the matching bound

We prove $\gamma_2(G)\le |V(G)\setminus W|+\mu(G[W])+|P|$.

Put $S_1=S\cap W$, and let $H=G[W\setminus(P\cup S_1)]$. Take a maximum matching $M$ of $H$. For each edge of $M$, select an endpoint that has an unmatched neighbor if such an endpoint exists, and otherwise select either endpoint. If both endpoints of a matched edge have unmatched neighbors, the two sets of unmatched neighbors must both consist of the same single vertex; otherwise the matched edge sits in an augmenting path of length three. Since unmatched vertices form an independent set, every unmatched nonisolated vertex consequently has a selected neighbor. The unselected matched endpoints also have selected neighbors, along their matched edges. Write $T$ for the selected vertices.

Now $D=(V(G)\setminus W)\cup P\cup S_1\cup T$ contains $S$. Every vertex outside $D$ is in $H$, hence sees a support vertex in $S$. If it is nonisolated in $H$, it also sees a vertex of $T$, distinct from the support. Otherwise all its neighbors belong to $D$, and it has at least two as it is not a leaf. Thus $D$ is 2-dominating.

Every leaf belongs to $W$. Each member of $S_1$ can be matched to one of its leaf neighbors there, and any two distinct support vertices have distinct leaf neighbors. That matching is disjoint from $M$ and lies with it in $G[W]$, so $|S_1|+|T|\le\mu(G[W])$. The claimed bound follows.

## 393b: the support-edge bound

Let $X=\{v:|N(v)\cap S|=1\}$. Use $D=(V(G)\setminus W)\cup S\cup X$. Every vertex outside $D$ sees a member of $S$ because it is in $W$, and sees at least two because it is outside $X$. The members of $S$ not already covered by $(V(G)\setminus W)\cup X$ lie in $S\cap W\setminus X$; each has degree at least two in $G[S]$. The degree sum in $G[S]$ bounds their number by $|E(G[S])|$, proving $\gamma_2(G)\le |V(G)\setminus W|+|E(G[S])|+|X|$.

## 393c: the closed-neighborhood bound

Here let $X'=\{v:|N(v)\cap N[P]|=1\}$, with $N[P]=P\cup S$. Use $D=(V(G)\setminus W)\cup S\cup X'$. A vertex outside $D$ sees at least one support since it lies in $W$, and sees no leaves since it is outside $S$. Its neighbors in $N[P]$ therefore all lie in $S$; since it is not in $X'$, there are at least two of them. Thus $\gamma_2(G)\le |V(G)\setminus W|+|S|+|X'|$.
