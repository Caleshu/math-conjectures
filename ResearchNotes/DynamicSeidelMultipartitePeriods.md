# Every positive period occurs for a complete multipartite graph

**Theorem.** For every integer k≥2 there exists a complete multipartite graph having exactly floor(5k/2)−1 parts on at most (45/2)k² vertices whose dynamic Seidel switching orbit under a residue-zero rule has period exactly k, both on labels and up to isomorphism, with no transient. Period one is of course possible. For any fixed modulus m and any ℓ-part complete multipartite starting graph, the period is at most 2^(min(m,ℓ)−1). Thus periods can be arbitrarily large when the number of parts and modulus vary, but not when the modulus is fixed.

This is a response to the multipartite direction in [Gervacio and Detablan, *Dynamic Seidel Switching*, §8](https://arxiv.org/html/2612.27647v1#S8), distinct from their open path-period formula. The general minimum-part function remains open. We also determine the entire eventual-period spectra for four and five parts: respectively {1,2} and {1,2,4}, for labeled graphs and up to isomorphism. In particular the minimum number of parts is five for period four, and six for period three.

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


## Quadratic vertex bound

The construction can be made much smaller without changing its part multiplicities. Put $q=\lfloor k/2\rfloor$, let $B=3^{h-1}$ be the smallest power of three at least $q$, and use $M=6B=2\cdot3^h$ instead of the earlier exponential modulus.

The noninitial nonzero class values are signed powers $\pm2^j$ with $1\le j\le q$. They are distinct modulo $M$: if two powers with different exponents agree up to sign modulo $3^h$, squaring and canceling yields $4^{|j-j'|}\equiv1\pmod{3^h}$. The multiplicative order of 4 modulo $3^h$ is exactly $3^{h-1}$. Indeed $v_3(4-1)=1$, and for $z\equiv1\pmod3$, $v_3(z^3-1)=v_3(z-1)+1$ by factoring $z^3-1$; raising to a positive exponent coprime to three preserves this valuation by the geometric sum. But $0<|j-j'|<B$. Opposite signs at equal exponents are distinct, because $3^h$ is odd. Each even power has nonzero residue; 1 is distinct from all of them by parity.

For the prefix induction, the switched sum $1-a_{j+1}$ is odd modulo $M$ and differs from 1 because $a_{j+1}$ is nonzero modulo $M$. It therefore does not select any class already switched. The original proof, including the isomorphism distinction, applies verbatim with this modified modular comparison. Since $B<3q$ and $q\le k/2$, $M\le9k$. There are fewer than $5k/2$ parts of size at most $M-1$, so the vertex count is at most $(45/2)k^2$.

For example, period three is realized on only 13 vertices by $K_{1,1,1,4,4,2}$ under $T_{0,6}$.

## Sharp minimum part count for period four

**Theorem.** With arbitrary modulus and rule residue, every complete multipartite graph with at most four parts has eventual period at most two. Five parts suffice for exact period four on labels and up to isomorphism.

Let the total residue of the parts in one side of the cumulative grouping be $S$. Exactly the residue class $S-r$, if present on that side, changes membership at the next step. Write classes by their common part-size residue; all arithmetic below is modulo $m$. With at most two distinct classes the grouping has at most two states. With three or four classes and at most four original parts, classes are singletons except possibly one class of multiplicity two.

From the initial connected state, if no class or all classes are selected, the graph is fixed. Otherwise precisely one class moves to the other side, since the selection test depends on the class residue alone.

**First moved class is a single part of residue $a$.** Its side has total residue $a$, and the complementary side has total residue $r$ because $a$ was selected. At the next step the singleton moves again iff $r=0$; from the complementary side only a zero-residue class $Z$ can move, if present.
- If $r=0$ and $Z$ is absent, the initial state returns. If $Z$ is present, $a$ and $Z$ trade sides, leaving $Z$ alone. In this new state the total residue of the side containing $a$ is $a$, so $a$ moves back and $Z$ moves as well. These states form a two-cycle.
- If $r\ne0$ and $Z$ is absent, the current state is fixed. If $Z$ moves, the side containing $a$ and $Z$ has residue $a$, and the other side still has residue $r$ but no zero class. The singleton cannot move since $r\ne0$; $Z$ moves iff $a=r$. This is a fixed point or a return to the previous state.

**First moved class has multiplicity two.** Denote its residue by $a$. The other two parts are distinct singleton classes $b,c$, with $b+c=r$. If neither is zero, the doubled class moves back iff $a=r$ and otherwise the state is fixed. If one is zero, name it $b=0$; then $c=r\ne0$ and $a\ne r$. Only $b$ moves, leaving the groups $(a,a,0)$ and $(r)$. In this state the singleton $r$ cannot move, the doubled class could move only if $a=r$, and the zero class moves iff $2a=r$. Thus we again reach a fixed point or a two-cycle. This covers all cases. Passage to isomorphism cannot lengthen the labeled period.

**Witness.** For $K_{4,1,1,3,3}$, use $T_{1,4}$. The successive groups of original parts are

| Step | First group | Second group | Edges |
|---:|---|---|---:|
| 0 | 4,1,1,3,3 | empty | 54 |
| 1 | 4,1,1 | 3,3 | 18 |
| 2 | 4 | 1,1,3,3 | 22 |
| 3 | 4,3,3 | 1,1 | 34 |
| 4 | 4,1,1,3,3 | empty | 54 |

Each transition follows by testing $S-n_i\equiv1\pmod4$ within each group. The exact repeated state is the initial graph. Distinct edge counts at the first four states exclude any shorter isomorphism period. This proves sharpness with five parts. The next section completes the five-part spectrum by a separate finite symbolic certificate, and in particular excludes period three.

Independent direct adjacency replay gave the stated edge counts. A separate exact check over 61,798 configurations with one to four parts and moduli 2 through 12 found only periods one or two; the proof above covers all moduli. The improved construction was checked by its residue induction for all $2\le k\le500$. These checks are supplemental to the proofs.


## Complete four- and five-part spectra: a modulus-independent certificate

**Theorem.** For precisely four original parts the set of possible eventual periods, over all choices of positive part sizes and all modular switching rules, is $\{1,2\}$. For precisely five parts it is $\{1,2,4\}$. Both assertions apply to labeled periods and periods up to isomorphism. In particular the minimum number of parts for exact period three is six.

The proof of the five-part upper bound uses a small, reproducible exhaustive calculation on *symbolic congruences*, not a search over a bounded set of moduli or numerical part sizes. The self-contained certificate is [check-dynamic-seidel-small-parts.js](check-dynamic-seidel-small-parts.js). Here are the full construction and the correctness argument.

Fix the multiplicities $c_1,\dots,c_h$ of distinct residue classes, an integer partition of the number of parts. Let the unknown class residues be $a_1,\dots,a_h$ modulo the arbitrary modulus $m\ge2$, and let the unknown rule residue be $r$. For each subset $S$ of classes and each $i\in S$, the integer row vector

$$u(S,i)=(c_1[1\in S]-[1=i],\ldots,c_h[h\in S]-[h=i],-1)$$

encodes selection of block $i$ by the homogeneous congruence $u(S,i)\cdot(a_1,\ldots,a_h,r)=0$ modulo $m$. Distinct residues imply at most one selected block in each side. Normalize a grouping by complementing its bits whenever the first class is on side 1. There are at most $2^{h-1}\le16$ normalized states.

Start at the one-group state with the inequalities $a_i-a_j\ne0$ for all $i<j$. At every state enumerate all choices of one selected class or none on each side. For each choice append the corresponding zero congruence for each selected class and nonzero congruences for every other class on the same side. The next state is obtained by flipping the selected bits and renormalizing. Continue until a state repeats within the current branch; the difference in its two visit indices is the eventual period.

The only pruning test is the following elementary implication: if a required nonzero row belongs to the **integer** row span of the required zero rows, that branch is impossible over *every* modulus. Membership in this integer span is determined by exact Euclidean integer row operations; only unimodular row swaps, sign changes and additions of integer multiples of another row are used. In the resulting echelon basis the first nonzero columns increase strictly. Membership is checked from left to right by subtracting the unique required integer multiple of each pivot row, rejecting if the current coefficient is not divisible by the pivot; the residual row must vanish. This process never divides a congruence by a potentially noninvertible integer. It may retain some impossible branches, but cannot prune any actual trajectory. Thus if all retained branches have periods in the claimed set, the universal upper bound holds. Finiteness follows from the stopping rule upon repetition of a normalized state, regardless of the pruning test.

The following are the complete certificate counts. A node is a retained recursive visit (including a terminal repeated state). A pruned branch is a proposed transition whose congruence restrictions imply a required inequality is zero. Counts of repeated-state leaves by period need not be counts of realizable residue parameters.

| Multiplicities | Nodes | Pruned transitions | Period 1 leaves | Period 2 leaves | Period 4 leaves |
|---|---:|---:|---:|---:|---:|
| 4 | 3 | 0 | 2 | 0 | 0 |
| 3,1 | 11 | 1 | 5 | 3 | 0 |
| 2,2 | 10 | 2 | 3 | 4 | 0 |
| 2,1,1 | 33 | 38 | 10 | 11 | 0 |
| 1,1,1,1 | 74 | 168 | 17 | 28 | 0 |
| 5 | 3 | 0 | 2 | 0 | 0 |
| 4,1 | 11 | 1 | 5 | 3 | 0 |
| 3,2 | 12 | 0 | 5 | 4 | 0 |
| 3,1,1 | 37 | 46 | 12 | 11 | 0 |
| 2,2,1 | 53 | 66 | 14 | 15 | 4 |
| 2,1,1,1 | 116 | 300 | 26 | 37 | 3 |
| 1,1,1,1,1 | 117 | 380 | 26 | 45 | 0 |

Every possible multiplicity partition is represented up to renaming the classes, and no other period occurs among the retained leaves. The arbitrary-modulus conclusion is therefore exact. The proof uses only a few hundred small integer row-reduction calculations, with arbitrary-precision arithmetic, independent of $m$. It does not require solving symbolic inequalities completely.

For attainability, period one is realized by equal-sized parts (the graph is regular). For $\ell=4,5$, period two is witnessed by $\ell-1$ singleton parts and one part of size $\ell-1$, under $T_{0,\ell-1}$: the large part is isolated and then rejoined; the connected and disconnected states are not isomorphic. The twelve-vertex witness above gives exact period four with five parts. Every isomorphism period divides the labeled period, so these witnesses and upper bounds prove both spectra. The earlier arbitrary-period construction with $k=3$ gives period three using exactly six parts, while the five-part and at-most-four-part upper bounds exclude it below six. Thus six is sharp.

The Astra grant run suggested these spectra but stopped at its output limit before proving all cases. This separate symbolic certificate closes the missing cases. It does not claim a computer-free proof of the five-part upper bound. The general spectrum and minimum part count for larger periods remain open.
