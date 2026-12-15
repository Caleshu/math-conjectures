# Graffiti.pc 208: a Hamiltonian-path condition

**Proved.** Let $G$ be a connected simple graph on $n>1$ vertices. Let $m$ be its number of missing edges and $\mu(G)$ its maximum matching size. If
$$\frac12+\frac m3\le \mu(G),$$
then $G$ has a Hamiltonian path. This is [Conjecture 208 of Written on the Wall II](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=123).

## Closure and a count of missing edges

Adding a nonedge $ab$ with $d(a)+d(b)\ge n-1$ preserves traceability in both directions. To see this, first add a universal vertex; traceability is then equivalent to Hamiltonicity. In the enlarged graph on $N=n+1$ vertices, the same endpoints of the nonedge have degree sum at least $N$. If a Hamiltonian cycle uses the new edge, deleting it leaves a spanning path $a=x_1,\ldots,x_N=b$. Among $i=1,\ldots,N-1$, the indices with $a$ adjacent to $x_{i+1}$ and those with $b$ adjacent to $x_i$ occur at least $N$ times in total, so some index has both adjacencies. Then $x_1,\ldots,x_i,x_N,x_{N-1},\ldots,x_{i+1},x_1$ is a spanning cycle without the added edge.

Apply the operation until no further edge is eligible. Missing edges cannot increase and the matching number cannot decrease, so the resulting connected graph still satisfies the hypothesis. Work in that graph, again called $G$. If it is complete, we are done. Otherwise select a nonedge $ab$ maximizing $d(a)+d(b)$, with $k=d(a)\le d(b)$. Connectedness and closure give $1\le k\le\lfloor(n-2)/2\rfloor$. At least $k+1$ vertices other than $b$ are nonadjacent to $b$, as $d(b)\le n-2-k$. Each has degree at most $k$, by the maximum choice of $ab$. For a set $U$ of $k+1$ such vertices, counting the missing edges incident to them gives
$$B(n,k):=(k+1)(n-1-k)-\binom{k+1}{2}\le m\le 3\lfloor n/2\rfloor-2.$$
The second inequality follows from $m\le3\mu(G)-3/2$ and integrality.

For $n=2h\ge10$, the concave quadratic $B$ takes its minimum in $1\le k\le h-1$ at an endpoint, whose two values are $4h-5$ and $h(h+1)/2$. Both exceed $3h-2$. For $n=2h+1\ge5$, the endpoint values are $4h-3$ and $h(h+3)/2$, and again both exceed $3h-2$. For $n=2,3$ the noncomplete closed case has no allowed $k$. Substituting for the remaining even orders leaves only $(n,k)=(4,1),(6,1),(6,2),(8,3)$.

For the remaining cases put $V=V(G)\setminus U$, and let $e_U$ be the number of edges inside $U$, $m_V$ the missing edges inside $V$, and $s=\sum_{u\in U}(k-d(u))$. The exact version of the preceding count is
$$m=B(n,k)+e_U+m_V+s.$$

## The small cases

**$(4,1)$ and $(6,1)$.** There are two leaves in $U$. They are not adjacent to each other by connectedness. If they share a neighbor, every matching has size at most $n/2-1$. This contradicts $m\ge B(n,1)=2n-5$ together with $m\le3\mu(G)-3/2$ for both $n=4$ and $n=6$. Thus they have distinct neighbors. At $n=4$ those neighbors are joined by connectedness, giving a spanning path. At $n=6$ the exact count forces $m_V=0$, so the clique on $V$ gives a path between the two distinct neighbors through all its vertices; attach the leaves.

**$(6,2)$.** Here $6\le m\le7$, so $\mu(G)=3$ and $e_U+m_V+s\le1$. There are three vertices in each of $U,V$.
- If $e_U=1$, the endpoints $u_1,u_2$ of that edge each have exactly one neighbor in $V$, and the remaining $u_3$ has two neighbors in the clique $V$. Start at $u_1,u_2,v$, where $v$ is the neighbor of $u_2$ in $V$. If $v\sim u_3$, use $u_3$ next, followed by its other neighbor and the last vertex of $V$. Otherwise take the other two vertices of $V$ before ending at $u_3$.
- If $e_U=0$, every perfect matching pairs each $u_i$ with $v_i$ in $V$. Form a digraph on $1,2,3$ by putting $i\to j$ whenever $i\ne j$ and $u_i\sim v_j$. A directed spanning path gives an alternating spanning path, starting at the matched high vertex of its first index. If $s=0$, all indices have one outgoing arc; there is either a directed triangle or a directed two-cycle with an incoming arc from the third index. Either supplies a directed spanning path. If $s=1$, just two indices have outgoing arcs. Unless they form a two-cycle these arcs form a directed spanning path. In the two-cycle case, relabel its indices $1,2$; $V$ is a clique, and $u_1,v_1,u_2,v_2,v_3,u_3$ is a spanning path.

**$(8,3)$.** Here $m=10$ and $\mu(G)=4$. The exact count gives $e_U=m_V=s=0$. The four vertices of $U$ each have degree 3, all into $V$. With a perfect matching as above, the digraph on four indices has outdegree two at every vertex. It has a directed path on at least three vertices (extend an arc using the second vertex's two outneighbors). For a longest path $a,b,c$ on only three vertices, let $d$ be the unused vertex. Maximality rules out $c\to d$ and $d\to a$; then $c$ must point to $a,b$, and $d$ to $b,c$. But $d,b,c,a$ is a directed spanning path. The resulting alternating path spans $G$.

This completes the proof, and closure transfers traceability back to the original graph.

## The matching number cannot simply be replaced by the order bound

The join of a triangle and five independent vertices has eight vertices and ten missing edges, meeting the relaxation $m\le3\lfloor n/2\rfloor-2$. It has no Hamiltonian path: five independent vertices need at least four other vertices to separate them along a path, but only three are available. Its matching number is three, so it fails the original hypothesis. An independent Astra derivation also confirmed the closure argument and the small-order exclusions.

## Prior work

[Google DeepMind’s Formal Conjectures entry](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/WrittenOnTheWallII/GraphConjecture208/) records an earlier matching Lean proof by Ehud Tamir, registered in [Palomar on November 28, 2026](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000056), and reports a November 20 proof submission to the original catalogue. The argument here is independent; it is not the first resolution.
