# Unbounded full-feedback directional localization, even at diameter two

[Question 6.4 of John Jones and William B. Kinnersley](https://arxiv.org/html/2609.01745v1#S6) asks for a graph requiring more than two probes when each response includes every shortest-path direction. We give a family with unbounded parameter.

**Theorem.** For every integer $k\ge1$, there is a diameter-two graph with full-feedback directional localization number exactly $k+1$. In particular $k=2$ gives a 360-vertex 3-probe example.

## Construction

Let $m=4k+1$ and $L=[m]$. The vertices are $(a,A)$, where $a\in L\cup\{*\}$ and $A\subset L$ is a two-element set; allow $a\in A$. Call $a$ the centre and $A$ the pair. Distinct vertices $(a,A),(b,B)$ are adjacent iff $a\in B\cup\{*\}$ and $b\in A\cup\{*\}$. Vertices with centre $*$ are hubs, forming a clique. Any two distinct nonadjacent vertices share a hub whose pair contains their ordinary centres. Hence the graph has diameter two and $(m+1)\binom m2$ vertices.

For an ordinary target $(a,A)$ distinct from and nonadjacent to a probe $(b,B)$, the full reply equals the common neighbourhood, namely the set of $(c,C)$ satisfying $c\in(A\cap B)\cup\{*\}$ and $C\supseteq\{a,b\} \setminus\{*\}$. These conditions follow directly from adjacency. In particular the reply depends only on the centre of the target and its pair's intersection with the probe pair.

## Lower bound: k probes cannot win

Maintain, just before each round, an endpoint $b\in L$ and at least $2k+1$ ordinary centres $a$ at which all vertices $(a,\{b,t\})$ for $t\ne b$ are possible robber locations. Initially this is automatic.

Let $U$ be the union of the $k$ probe pairs, so $|U|\le2k$. Choose an available centre $a\notin U$. Retain the targets $(a,\{b,t\})$ for $t\in L\setminus(U\cup\{b\})$. There are at least $2k\ge2$ such targets. None is probed or adjacent to a probe; the common-neighbour formula gives the same full reply to every probe for all retained targets.

The retained pairs together contain every label $z\in L\setminus U$. From a retained target whose pair contains $z$, a move (or stay, when the vertices coincide) can reach $(z,\{a,r\})$ for every $r\ne a$. Thus the invariant is restored at the next round with endpoint $a$ and at least $m-|U|\ge2k+1$ centres. By induction every retained vertex has some compatible legal history, precluding bounded-time guaranteed localization.

## Upper bound: k+1 probes suffice

Probe $k+1$ hubs with disjoint pairs covering $U$ of size $2k+2$. A hub target or an ordinary target with centre in $U$ yields an identifying singleton. Otherwise the returned hubs are exactly the hubs whose pair contains $a$, which identify the centre $a$. The ordinary centres appearing in the replies give $A\cap U$ by the formula. If still unresolved, $|A\cap U|\le1$. After the robber's move every possible ordinary centre lies in $(L\setminus U)\cup(A\cap U)$, of size at most $2k$. In round two, choose hubs with pairs covering these labels; every possible ordinary or hub target now yields an identifying singleton. This proves the claimed exact value.

## Scope

For $k=2$ we have $m=9$, 360 vertices and exactly three probes. No minimality claim is made for the number of vertices. This is an AI-assisted research note, independently checked mathematically; no external refereeing, formal proof-assistant verification, or claim of historical priority. See the source's Section 2.1 for the game rules and Theorem 5.9 for the previously known projective-plane result.
