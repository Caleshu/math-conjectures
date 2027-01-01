# A 45-vertex Gamma–Theta example

[Adamczewski and Klostermeyer, §3](https://arxiv.org/pdf/2609.11500v1#page=3) give a 243-vertex counterexample and ask for smaller examples. The construction below answers the smaller-example question: $\gamma(G)=\gamma^\infty(G)=3$ and $\theta(G)=5$ on 45 vertices. It is not a new refutation of the already-false conjecture and does not claim minimum order.

## Construction and local identities

Take the halved Foster graph $X$ on $\mathbf Z/45\mathbf Z$. Its neighbors at vertex $i$ are $i+D_{i\bmod3}$, with $D_0=\{\pm1,\pm9,-4,8\}$, $D_1=\{\pm1,\pm18,-5,19\}$ and $D_2=\{\pm1,-19,-8,4,5\}$; its antipodes are $i\pm15$. Let $G$ join pairs at distance two or three in $X$, and $H=\overline G$. Let $A=A_1$ and $P=A_4$ be the distance-one and distance-four matrices. The halved Foster intersection array gives $A^2=6I+A+A_2$, $AP=PA=A_3$, and antipodal triples give $P^2=2I+P$. These identities can also be verified directly from the offsets. In particular $A^2+AP=5I+J-P$ and $(A+P)^2=7I+J+A_3$.

Every distinct pair has a common $H$-neighbor, and each $H$-edge belongs to exactly one triangle. A set dominates $G$ precisely when it has no common $H$-neighbor. Thus no pair dominates and any $H$-triangle does.

## Eternal defense

For an unoccupied attack vertex $x$, partition $N_H(x)$ into the six $X$-neighbors and the two antipodes. Any two within one part have $X$-distance at most two or exactly four, respectively. Thus their only common $H$-neighbor is $x$.

Start with a dominating triple. If two guards lie in $N_H(x)$, move the third to $x$. A shared $H$-neighbor of the new triple would produce two triangles through an $H$-edge incident to $x$. If one guard $a$ lies in $N_H(x)$, both possible moves cannot fail, since failure would make the unique common $H$-neighbor of $a,x$ adjacent in $H$ to all three original guards. If none lies there and all three moves fail, each retained pair has a witness in $N_H(x)$. The witnesses are distinct because a repeated witness would see the original triple in $H$. Two witnesses lie in the same part and share both $x$ and the guard common to their pairs, a contradiction. Each attack can therefore be defended while retaining a dominating triple.

## Clique cover

Suppose a clique $S$ of size 12 exists. Put $v=1_S$, $t=Av$, $e=Pv$. Both vectors vanish on $S$; $e$ has 24 ones and nine zeros outside $S$ since $S$ intersects each antipodal triple at most once. Also $\sum t_y=72$ and $t^T(t+e)=v^T(5I+J-P)v=204$. For integral entries, $(t_y-2)(t_y-3+e_y)\ge0$. Summing outside $S$ would give $132=204-72\ge4\cdot72-6\cdot33+2\cdot24=138$, impossible. Four cliques therefore cover at most 44 vertices. The offsets show $C=\{7j:0\le j<9\}$ is a clique, and its five translates $C+9k$ partition the vertices: translation by nine preserves the offsets and $C$ meets each residue modulo nine once. Hence $\theta(G)=5$.

The construction adapts the defense argument of the source paper. Graph data: [halved Foster graph](https://www.math.mun.ca/distanceregular/graphs/halvedfoster.html), [Foster graph labeling](https://mathworld.wolfram.com/FosterGraph.html). AI-assisted research; no priority or peer-review claim.

[Standalone Python checker](check-gamma-theta-45.py) verifies the identities, the five-clique partition and all 490,140 attacks on dominating triples.
