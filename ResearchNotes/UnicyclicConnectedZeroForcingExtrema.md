# No common extreme connected zero forcing polynomial for triangles with leaves

For every integer $p\ge2$, among connected simple unicyclic graphs with $n=p+3$ vertices and $p$ leaves there is **neither** a coefficientwise least **nor** a coefficientwise greatest connected zero forcing polynomial.

This extends the $n=5,p=2$ obstruction documented in [True Turing issue #30379](https://github.com/the-omega-institute/trureturing/issues/30379#issuecomment-6877469887) for the extrema part of [Mukherjee–Ray Problem 6.2](https://arxiv.org/html/2611.10985v3#S6) (Problem 5.2 in v1; Problem 6.6 in [v4](https://arxiv.org/html/2611.10985v4#S6)). Their public thread gives both five-vertex polynomials and reports a Lean proof ruling out a greatest graph. Here the same obstruction is proved uniformly for every $p\ge2$. This note does not address the separate unimodality question.

## Proof

Write $z_U(k)$ for the number of connected zero forcing sets of size $k$. Such a set induces a connected subgraph; starting with those vertices blue, one may repeatedly color the unique white neighbor of a blue vertex.

There are only three non-leaves, so the unique cycle must be a triangle. All leaves attach directly to triangle vertices. Let $s$ be the number of triangle vertices with at least one leaf. A set of size $n-1$ is always zero forcing; to be connected it must omit a leaf or a triangle vertex with no leaves. Consequently $z_U(n-1)=p+3-s$.

Let $C$ have all $p$ leaves on the same triangle vertex. A common greatest polynomial must come from $C$, up to isomorphism, since only $s=1$ maximizes $z_U(n-1)$. However, $z_C(p)=0$: a connected zero forcing set must meet the triangle in at least two vertices, because with at most one blue triangle vertex the two or more white triangle vertices cannot start to be forced. Also, at most one leaf at the shared support can be initially white, since two white leaves there can never be forced. At least $2+(p-1)=p+1$ blue vertices are required.

A different graph has $p-1$ leaves at $a$ and one at $b$, with $c$ the bare triangle vertex. Start with $a,c$ and $p-2$ of the leaves at $a$, using exactly $p$ vertices. The vertex $c$ forces $b$, after which $a$ and $b$ force their remaining leaves. This shows that $C$ fails to maximize $z_U(p)$, and hence there is no common greatest polynomial.

A common least polynomial must minimize $z_U(n-1)$, so it must have $s=\min(3,p)$. For $p=2$ there is only one such type, the split attachment just discussed, for which $z_U(p)>0$. For $p\ge3$ all three supports are occupied. Initially color all three triangle vertices and all but one leaf at each support. This is a connected zero forcing set of size $3+(p-3)=p$, so again $z_U(p)>0$. Since $z_C(p)=0$, none of these graphs can give a common least polynomial.
