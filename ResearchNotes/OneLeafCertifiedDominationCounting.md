# Exact counting in one-leaf subdivided coronas

**Full answer to the fixed-multiplicity counting question on bipartite bases in §5 of [Gałązka–Wdowicka, arXiv:2612.01611v2](https://arxiv.org/html/2612.01611v2#S5).** Exact counting is #P-complete even when the base is connected, bipartite, and all its degrees are two or three. The reduction from exact bipartite independent-set counting is parsimonious, so it also preserves relative approximation. [Full self-contained LaTeX article](OneLeafCertifiedDominationCounting.tex).

Let $G(H)$ be the once-subdivided corona obtained by attaching one leaf per base vertex. The cited Theorem 2.1 bijects its minimum certified dominating sets with minimizers of $f_H(X)=2|X|+|E(H-X)|$; their size is $|V(H)|+\min f_H$. Theorem 3.1 computes the optimum for bipartite $H$ by min-cut. Guessing the membership bits of $X$ and checking this optimum proves #P membership.

## Count-preserving reduction

For a finite simple bipartite input $Q=(A\sqcup B,F)$, with $n>0$ and $m=|F|$, introduce a disjoint even cycle $C_v$ of length $2k_v$ for every vertex $v$, initially $k_v=d_Q(v)+3$. Increase one $k_v$ by $0,1,$ or $2$ so that $K-m$ is divisible by three, where $K=\sum_v k_v$ after adjustment. Two-colour the cycles black and white. Designate black as the port colour for $v\in A$ and white for $v\in B$. For each edge in $Q$, connect a different previously unused port of each endpoint cycle. These edges $F'$ form a matching.

There are $K-m$ unused vertices of each colour, at least three of each colour per cycle. Partition them into monochromatic triples. To guarantee connectivity, reserve three unused black vertices $a_i,b_i,c_i$ from each cycle, and use the disjoint triples $\{a_i,b_i,c_{i+1}\}$ with cyclic indices. Partition remaining unused black and white vertices by colour arbitrarily. For each triple add a centre of its colour, connecting it to the three members by internally disjoint length-two paths through three distinct new vertices of the opposite colour. Let $Z$ be all centres and $P$ the set of path edges. This is a connected simple bipartite graph $H$ with degrees two or three, of linear size in $n+m$.

Let $b_v(X)$ count edges of $C_v$ crossing $X$, and $e_J(X)$ count edges of $J$ internal to $X$. Inclusion-exclusion gives
$
f_H(X)=|E(H)|+\sum_{u\in X}(2-d_H(u))+|E(H[X])|.
$
Using $2|X\cap C_v|=2e_{E(C_v)}(X)+b_v(X)$, we obtain the exact nonnegative slack identity
$
f_H(X)=|E(H)|-|Z|-K+|Z\setminus X|+
\sum_v(k_v-b_v(X)/2)+e_{F'}(X)+e_P(X).
$
Select all centres, no path interiors, and exactly one colour class of each cycle. Choose the port class iff the corresponding vertex is in an independent set of $Q$. This vanishes in every slack term; the empty independent set witnesses feasibility. Conversely every optimum has zero slack: centres selected, path interiors not selected, alternating cycle choices, and no simultaneously selected ports on input edges. Thus the optima are exactly the independent sets of $Q$. The empty input is handled by $H=K_{2,3}$, whose unique minimizer is its two-vertex degree-three side.

The #P-completeness of exact #BIS is classical (Provan–Ball, [DOI 10.1137/0212053](https://doi.org/10.1137/0212053)). The article includes the direct polynomial-time metric reduction, using independent twins to encode the size-$q$ independent-set coefficient of a 3-CNF consistency graph and replicated edge-incidence vertices to recover its exact count modulo a power of two.

This resolves the bipartite fixed-leaf question, not membership in #P for unrestricted nonbipartite bases. The proof is AI-assisted, independently reviewed by mathematical reasoning, not Lean-formalized or human-refereed; no priority claim.
