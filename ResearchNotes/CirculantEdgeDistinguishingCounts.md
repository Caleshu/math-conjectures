# Counting distinguishing edge colorings of two-generator circulants

**Result.** Both quantities requested by Souad Slimani in [§12, direction 4](https://arxiv.org/html/2612.30180v1#S12) are determined for every connected two-generator circulant and each of the subdivisions defined in the paper. The [threshold proof](CirculantEdgeDistinguishingThreshold.md) gives the exact threshold. This companion gives finite explicit formulas for the number \(N_X(k)\) of inequivalent distinguishing edge colorings with colors in a fixed labeled palette \([k]\) (unused colors allowed). For exactly \(k\) colors, use \(\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}N_X(j)\). All formulas below are exact, not asymptotic. The twin-family formula is a finite partition/transfer computation, not a claim of a short closed form or a polynomial-time algorithm in the order.

[Combined LaTeX paper](CirculantEdgeDistinguishing.tex). AI-assisted derivation, independently checked. Not Lean-formalized or human-refereed; no priority claim.

## 1. Automorphism types

Use the notation and automorphism classification in Slimani, *Distinguishing threshold and distinguishing colorings of circulant graphs via complements of the translation group*, arXiv:2612.30180v1 (2026), CL1–6, Theorems 14–15 and 28–30, based on Cockburn–Loeb, *Symmetry parameters of two-generator circulant graphs*, Ann. Comb. 28 (2024), 1093–1117. For \(0<a<b\le n/2\) with \(\gcd(n,a,b)=1\), let \(S=\{\pm a,\pm b\}\subset\mathbb Z_n\), repetitions removed. Direction \(g\) has path length \(L_g=L_{-g}\), equal to one except at the subdivided direction. The source uses two paths per antipodal edge when \(b=n/2\) is subdivided.

Except for the unsubdivided \(K_4,K_5,K_{3,3},K_{4,4},K_{5,5}\) minus a matching and \(W_m=C_m[\overline{K_2}]\) with \(m\ge3,m\ne4\), the induced group on original vertices is \(A=\mathbb Z_n\rtimes H\); \(H\) consists of units preserving \(S\) and length data and has at most four elements. The action is by \(x\mapsto ux+t\). The kernel on the original vertices is trivial except for doubled antipodal paths; there the kernel \(B\cong C_2^{n/2}\) independently exchanges the paths of each pair. For \(W_m\), the two-vertex fibers of the blow-up are intrinsic (identical open neighborhoods), and the automorphism group is \(C_2^m\rtimes D_m\); \(W_4=K_{4,4}\) is an exception.

## 2. Affine cases: an explicit complement formula even with nonfree translations

A general elementary lemma: for an action of \(A=T\rtimes H\) on a finite set \(Y\), where \(T=\mathbb Z_n\), let \(T_e\) denote the subgroup of order \(e\mid n\), and \(\mu_H(1,L)\) the subgroup-lattice Möbius function for \(L\le H\). For a map \(s:L\to\mathbb Z_n\) with \(s(uv)=s(u)+u s(v)\) (a cocycle), define
\[
P(e,L,s)=\{(s(u)+j n/e,u):u\in L,\ 0\le j<e\}.
\]
Then the number of free \(A\)-orbits of \(Y\) is
\[
\boxed{\quad \frac1{n|H|}\sum_{L\le H}\mu_H(1,L)
\sum_{s:L\to \mathbb Z_n\,\mathrm{cocycle}}\sum_{e\mid n}\mu(e)\,|\operatorname{Fix}_Y(P(e,L,s))|.\quad} \tag{1}
\]
This variant makes no assumption that \(T\) acts freely on individual edge positions. The sums are explicit: at most three nonidentity values of \(s\) need be assigned and tested by the displayed congruences; \(\mu_H\) follows from \(\mu_H(1,1)=1,\ \mu_H(1,L)=-\sum_{J<L}\mu_H(1,J)\).

**Proof.** The divisor sum for a point \(y\) fixed by the cocycle graph \(\{(s(u),u)\}\) is 1 exactly when \(T\cap A_y=1\), and 0 otherwise. Indeed the admissible \(e\) divide the order of the cyclic translation stabilizer. If that stabilizer is trivial, projection \(A_y\to H\) is injective. Every subgroup \(L\) of its image has exactly one lift to a subgroup of \(A_y\), the graph of a cocycle. The sum of \(\mu_H(1,L)\) over these subgroups is 1 if \(A_y=1\), and 0 otherwise. Summing over points and dividing by the free-orbit size proves (1).

For single paths take \(Y=[k]^{E(X)}\). For every \(P=P(e,L,s)\) the fixed count is \(k^{c(P)}\). Compute \(c(P)\) without any full coloring enumeration: label each unoriented original edge \(\{x,y\}\) by a chosen orientation \(x\to y\), and each position along its path by \(h=0,\dots,L_g-1\). For each \((t,u)\in P\), map the endpoints by \(x\mapsto ux+t\), then map \(h\) to \(h\) if the image orientation agrees or \(L_g-1-h\) otherwise. The number of equivalence classes of the resulting position identifications is \(c(P)\); equivalently \(c(P)=|P|^{-1}\sum_{\pi\in P}\#\{\text{fixed positions of }\pi\}\). This specifies the exponent entirely from modular arithmetic, not a search over possible colorings.

## 3. Doubled antipodal subdivisions

Let \(L_b=\ell+1\) be the length in edges of each double path. A coloring with trivial \(B\)-stabilizer yields an unordered pair of **distinct** \(k\)-letter words of length \(L_b\) at each antipodal pair, written from one chosen endpoint. The two words are exchanged by swapping the paths. Reading from the opposite endpoint reverses both. Each such labeling describes exactly one \(B\)-orbit, and the affine quotient acts on the label positions with possible word reversal. Unsubdivided edges in the other direction retain their ordinary colors.

For \(P(e,L,s)\), enumerate its orbits on the original unordered edges by the same endpoint congruences as in §2. Call a representative *reversed* if some element of \(P\) exchanges its endpoints (and fixes the unordered edge). A fixed labeling is determined by one label at each orbit representative; if the representative is reversed, that label must be fixed by reversal. Thus its fixed count is the product of \(k\) over ordinary edge orbits and, over antipodal pair orbits, the factors
\[
Q_0=\binom{k^{L_b}}2,\qquad
Q_1=\binom{k^{\lceil L_b/2\rceil}}2+
       \frac{k^{L_b}-k^{\lceil L_b/2\rceil}}2,
\]
using \(Q_1\) for a reversed orbit and \(Q_0\) otherwise. The second expression counts unordered pairs of two palindromes or a nonpalindrome and its reverse. Transport around the orbit is consistent exactly when the representative label respects its stabilizer, so no further conditions are needed. Substitute this product into (1). A \(B\)-free coloring has a nontrivial full stabilizer iff its \(B\)-orbit has one in \(A\): any affine map fixing the orbit has a lift fixing the coloring, and if the induced affine map is identity then \(B\)-freeness excludes all nonidentity lifts. Thus the free quotient orbits counted by (1) are precisely the desired coloring classes.

## 4. The twin family \(W_m\)

Index the \(m\) fibers cyclically by \(i\in\mathbb Z_m\) and the two vertices in each by bits. A coloring is a cyclic sequence of \(m\) two-by-two matrices \(C_i\), where entry \((x,y)\) colors the edge from bit \(x\) in fiber \(i\) to bit \(y\) in fiber \(i+1\). Let \(B=C_2^m\) flip the bits in any collection of fibers.

For a local equality partition \(E_i\) of the four entries, define the subgroup \(U(E_i)\subseteq\mathbb F_2^2\) of row/column flips preserving every block of the partition setwise. Put the \(2\times2\) zero-one matrix \(M(E_i)_{x,y}=[(x,y)\in U(E_i)]\). A global flip vector fixes the coloring exactly if every consecutive pair belongs to these local subgroups. Hence the number of stabilizing flips is
\[
\operatorname{tr}\!\big(M(E_0)M(E_1)\cdots M(E_{m-1})\big).
\tag{2}
\]
In particular B-freeness is the explicit test that this trace equals 1, not merely that every local matrix is nonsymmetric.

Here is a local partition computation \(F(g_1,\ldots,g_j;k)\) counting the \(B\)-free colorings fixed by specified lifts \(g_1,\ldots,g_j\), with \(j=1,2\).
1. On block indices take the orbits of the permutations induced by the specified lifts. In each orbit \(O\) choose a representative \(i_0\) and, along any spanning tree of the orbit graph, transport the four positions of \(i_0\) to each block using the lifts (the inverse of a transport is its inverse bijection). All transports are known permutations of four positions: a rotation permutes blocks without swapping the endpoint roles, a reflection reverses their roles (transposes the matrix), and each lift additionally applies its chosen bit flips at target fibers.
2. Test each of the 15 set partitions \(E\) of four entries. Transport it to all blocks in \(O\). Reject it if any lift edge in the orbit graph fails to carry each transported equality-class label to itself (not merely to another block of the partition). Precisely, label the classes of \(E\) by their smallest indices; each transported entry carries its original class label. For every lift and transported entry, its image must have the same label. This enforces every loop constraint on colors.
3. For each surviving \(E\) of \(b(E)\) classes, assign weight \((k)_{b(E)}=k(k-1)\cdots(k-b(E)+1)\). These are exactly the assignments of distinct actual colors to its classes. Choose one such partition in each orbit, multiply the weights, and retain the product exactly when the trace (2), evaluated on the transported local partitions at the \(m\) blocks, equals 1. Sum the retained products to obtain \(F\).

The computation uses a constant alphabet of fifteen partitions per orbit, with at most a two-by-two matrix product for the kernel test. It gives a polynomial in \(k\) for every set of lifts. There is no enumeration of \(k^{4m}\) colorings. To justify its completeness, a coloring fixed by the lifts determines the representative partitions and uniquely transports their actual color values. The class-label test is necessary and sufficient for consistent transport; color assignments on different block orbits are independent. The trace test removes exactly the unwanted kernel stabilizers, so the weighted sum counts each \(B\)-free fixed coloring once.

Let \(Y\) be the set of \(B\)-orbits of free-for-\(B\) colorings. For \(d\mid m\), write \(r\) for the one-step rotation and \(s_t:i\mapsto t-i\). Set
\[
A_d=2^{-m}\sum_{u\in\mathbb F_2^m}F((u,r^d);k),\quad
R_{d,t}=2^{-m}\sum_{u,v\in\mathbb F_2^m}F((u,r^d),(v,s_t);k).
\tag{3}
\]
Each fixed \(B\)-orbit contains \(2^m\) colorings, and for any coloring in such an orbit there is exactly one lift fixing that coloring of each quotient element in its stabilizer (uniqueness uses \(B\)-freeness). Thus \(A_d=|\operatorname{Fix}_Y(r^d)|\), \(R_{d,t}=|\operatorname{Fix}_Y(r^d)\cap\operatorname{Fix}_Y(s_t)|\). Terms may be skipped if the chosen lifts fail the relations \((u,r^d)^{m/d}=1,\ (v,s_t)^2=1,\ ((v,s_t)(u,r^d))^2=1\); on free colorings any violation would be a nonidentity stabilizing flip.

The final answer is
\[
\boxed{\quad N_{W_m}(k)=\frac1{2m}\sum_{d\mid m}\mu(m/d)
\left(A_d-\frac md\sum_{t=0}^{d-1}R_{d,t}\right).\quad} \tag{4}
\]
To see this, Möbius inversion selects the \(B\)-orbits whose least positive rotational period is \(m\); on each fixed-reflection set the same inversion selects those of full period. No such orbit is fixed by two distinct reflections, since their product is a nontrivial rotation. Subtraction therefore removes all and only reflection stabilizers among the full-period orbits. On \(\operatorname{Fix}_Y(r^d)\) reflections differing by a multiple of \(d\) have the same fixed set, which gives the factor \(m/d\). Divide by \(2m\) to count free dihedral orbits. The formula covers \(m=3\) and all \(m\ge5\), with \(m=4\) handled separately below.

## 5. Five exceptional graphs: explicit polynomials

For compactness the following table gives \(P_X(k)=|\operatorname{Aut}(X)|N_X(k)\) in sparse coefficient notation: an entry \((j,c)\) means \(c k^j\). Omitted coefficients vanish.

| Graph | Group order | Nonzero coefficients of \(P_X\) |
|---|---:|---|
| \(K_4\) | 24 | \((1,-8),(2,8),(3,8),(4,-9),(6,1)\) |
| \(K_5\) | 120 | \((2,-16),(3,-20),(4,30),(5,30),(6,-15),(7,-10),(10,1)\) |
| \(K_{3,3}\) | 72 | \((2,-24),(3,8),(4,36),(5,-9),(6,-12),(9,1)\) |
| \(K_{4,4}\) | 1152 | \((1,288),(2,-24),(3,-96),(4,-366),(5,24),(6,-92),(7,288),(8,-23),(9,72),(10,-60),(12,-12),(16,1)\) |
| Crown \(K_{5,5}\) minus matching | 240 | \((2,16),(3,60),(4,-156),(5,-120),(6,90),(7,80),(8,80),(10,-16),(11,-10),(12,-15),(13,-10),(20,1)\) |

Here is a reproducible exact computation of every coefficient, independent of \(k\). Generate the groups by all vertex permutations for cliques, by independent permutations of the equal parts and by part exchange for complete bipartite graphs, and by simultaneous index permutations and optional part exchange for the crown. Take the **distinct cycle partitions of the edge set induced by prime-order nonidentity elements**. Their counts in table order are 13, 41, 25, 163, 67.

Begin with a dictionary assigning weight one to the discrete partition of the edges. For each distinct prime-element partition \(Q\), replace the dictionary weights simultaneously by adding, for every entry \((P,c)\), a contribution \(-c\) at \(P\vee Q\), the equivalence relation generated by both partitions, retaining the old entries. Merge equal keys and erase zero weights. At termination the polynomial is the sum of the remaining weights times \(k^{\#\mathrm{blocks}}\). The dictionary step is inclusion-exclusion over invariance under prime-order elements. Every nontrivial stabilizer contains such an element, and a coloring fixed by all elements in a chosen subset is constant on precisely the join constraints. This proves correctness of the recurrence; the exact integer computation is short (at most 1058 nonzero dictionary entries at any stage in these five cases). Divide by the group order to obtain \(N_X(k)\).

## 6. Checks and scope

The supplied [count checker](check-circulant-edge-counts.js) reproduces the five polynomials and verifies each independently on all binary colorings by marking those fixed by a prime-order symmetry. It compares (1) with this independent binary count on ten more examples (including nontrivial multiplier groups, marked subdivisions and double antipodal paths), and (4) with direct ground-truth counts at \(W_3,W_5,W_6\) with two colors and \(W_3\) with three. Example values: \(N_{W_3}(2)=50\), \(N_{W_3}(3)=10182\), \(N_{W_5}(2)=2166\), \(N_{W_6}(2)=13918\), \(N_{K_{4,4}}(2)=10\), and the crown has \(3746\) binary classes. The threshold companion was separately checked on 574 decorated graph/subdivision parameter combinations.

Together with the threshold formula this answers both parts of direction 4 with exact all-order formulas. The counting approach uses only small subgroups and cocycles in the affine cases, two-word labels for the doubled case, and constant-size local partitions plus dihedral inversion in the twin case. The latter is an explicit finite summation, not asserted to be the fastest possible algorithm.
