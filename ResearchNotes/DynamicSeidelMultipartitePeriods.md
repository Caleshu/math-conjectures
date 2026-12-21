# Every positive period occurs for a complete multipartite graph

**Theorem.** For every integer k≥2 there exists a complete multipartite graph having exactly floor(5k/2)−1 parts whose dynamic Seidel switching orbit under a residue-zero rule has period exactly k, both on labels and up to isomorphism, with no transient. Period one is of course possible. For any fixed modulus m and any ℓ-part complete multipartite starting graph, the period is at most 2^(min(m,ℓ)−1). Thus periods can be arbitrarily large when the number of parts and modulus vary, but not when the modulus is fixed.

This is a response to the multipartite direction in [Gervacio and Detablan, *Dynamic Seidel Switching*, §8](https://arxiv.org/html/2612.27647v1#S8), distinct from their open path-period formula. It does not claim an optimal minimum number of parts for a given period or a full classification for every part count.

## Part-size dynamics

Under T_(r,m), select vertices of current degree congruent to r modulo m and reverse adjacency across the selection cut. As in §4.2 of the source, from a complete multipartite starting graph each original part always moves as a whole. A cumulative switching set partitions the original parts into two groups, and the graph is a disjoint union of complete multipartite graphs on those groups. In a group of total size S, each vertex in an original part of size n_i has degree S−n_i.

Two parts having equal size residues modulo m therefore always have equal cumulative membership bits, by induction from the all-zero initial state. The grouping is specified by at most min(m,ℓ) bits, up to simultaneous complementation. Hence there are at most 2^(min(m,ℓ)−1) reachable labeled graphs, giving the upper bound.

## Construction with arbitrary period

Fix k≥2, and take positive modulus M=2^(k+3). Define integer multiplicities c_i, 1≤i≤k, by c_i=3 if i<k is odd, c_i=2 if i<k is even, and c_k=1. Set a_1=1 and a_(i+1)=(1−c_i)a_i. In particular a_(k+1)=0. The nonzero values are initial terms of

1, −2, 2, −4, 4, −8, 8, … .

Use c_i parts of common positive size equal to the least positive residue of a_i modulo M. All the residue classes are distinct, since the signed integers in the displayed sequence have distinct residues modulo the chosen M. The number of parts is Σc_i=floor(5k/2)−1. The total vertex count is congruent to 1 modulo M, by telescoping:

Σ c_i a_i = Σ(a_i−a_(i+1)) = a_1−a_(k+1)=1.

Apply T_(0,M). After j steps (0≤j<k), we claim that precisely the first j residue classes have cumulative bit one. Their total size residue is S_j=Σ_{i≤j}c_i a_i=1−a_(j+1). The yet unswitched group has total size residue a_(j+1). Hence in that group the zero-degree-residue test selects exactly the parts in class j+1.

In the switched group it would select a class of residue 1−a_(j+1). For j≥1 the integer a_(j+1) is nonzero and even, so 1−a_(j+1) is odd and is not 1. The only odd residue in the switched group is a_1=1; all comparisons may be made as integer comparisons because the chosen M exceeds the absolute differences. Thus no class in the switched group is selected. For j=0 that group is empty. This proves the induction.

At step k every class has cumulative bit one, yielding the original graph (a full-set switch leaves every edge unchanged). No two of the earlier cumulative prefixes agree or are complements; therefore the labeled period is exactly k.

For isomorphism, at steps 1 through k−2 both groups have at least two original parts, so their two connected components are complete multipartite graphs. Their part size multisets uniquely recover their constituent residue classes, up to exchanging the two components, and the distinct prefixes are not complements. The state at step k−1 has isolated vertices from the single final part, unlike all the earlier states. The original connected graph is distinct from each noninitial disconnected state. This proves equality of the two periods, including when k=2 (there are then no intermediate two-component states to consider).

As an explicit example, k=3 has c=(3,2,1), residues (1,62,2) modulo 64, and rule T_(0,64). The starting graph K_(1,1,1,62,62,2) has exact period three. This is already a period not possible in the source's three-part theorem.

The residue induction and part-count formula were also checked exactly for k=2 through 40, but the proof is symbolic for every k. No claim of Lean formalization or human peer review.
