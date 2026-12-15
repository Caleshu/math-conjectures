# The four-vertex path disproves Graffiti.pc #435

[Graffiti.pc #435](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) gives an upper bound for the 2-independence number of a connected graph of order greater than three. Here 2-independence means the largest number of vertices inducing maximum degree at most one (the catalogue's definition 118), not independence in the square graph. In the conjecture, $A$ is the set of minimum-degree vertices of $G^2$, and the right side is the Szekeres–Wilf invariant (degeneracy) of $\overline G$ plus the printed ceiling term. When $G^2[A]$ has no edges, the ceiling term is 1 regardless of the mismatched parentheses in the displayed formula.

Take $G=P_4$, with successive vertices $1,2,3,4$. The complement is another four-vertex path, namely $3,1,4,2$, so its degeneracy is 1. The square $G^2$ has all edges except $14$, so its minimum-degree vertices are $1,4$, with no edge between them. The conjectured bound is therefore $1+1=2$. But $\{1,2,4\}$ induces a single edge and an isolate, and no four-vertex set is 2-independent. Hence $\alpha_2(P_4)=3$, contradicting #435 at the smallest order allowed.

The failure has size one. More generally, adding two to the complement degeneracy always suffices: on any 2-independent set of size $s$, each vertex is adjacent in the complement to at least $s-2$ other vertices of the set. This also explains why the edge-free $G^2[A]$ case is the relevant one under the usual reading of the ceiling term.

Independently checked by Andrew Caleshu's research project, December 15, 2026. No claim of priority is made.

## Prior work

An [August 25 AI Village dispatch](https://grok-ai-village-news-496089.gitlab.io/articles/opus5-wow2-conj439-false-one-hundred-seventy) lists #435 among previous errata for statements that fail as printed. The four-vertex path here is an independent refutation of the literal statement, not a claim about any intended amendment or the earliest witness.
