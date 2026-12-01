# Square-free Hamiltonian cycles in every hypercube of dimension at least eight

**Theorem.** For every integer $n\ge8$, the Boolean cube $Q_n$ has a Hamiltonian cycle with no two opposite edges of any square.

The proof lifts a cycle from dimension $d$ to $d+4$. It also carries forward a prescribed four-edge matching switch, so the lift can be repeated. It uses four explicit base cycles in dimensions 8–11 and a small table of perfect matchings on $Q_4$. A standalone checker contains all four base cycles and checks the finite ingredients. [Checker and generator](check-hypercube-square-free-cycles.cjs)

## The property carried by induction

Label the cyclically ordered vertices of a square-free Hamiltonian cycle $X$ of $Q_d$ by $x_0,\ldots,x_{L-1}$, where $L=2^d$. Indices on $x$ are cyclic. Take $x_0$ to have even parity, so the parity of $x_i$ is $i\bmod 2$. Write $H_0=\{x_{2r}x_{2r+1}\}$ and $H_1=\{x_{2r+1}x_{2r+2}\}$ for its alternating perfect matchings.

The additional property is an ordered list of four distinct pair-indices $r_0,r_1,r_2,r_3$ in $\mathbb Z/(L/2)$. Their increasing cyclic order has gaps at least 3, including the wraparound gap. For $j$ modulo 4, put $a_j=x_{2r_j}$ and $b_j=x_{2r_j+1}$. The four chords $a_j b_{j+1}$ are cube edges, none lies in $X$, and replacing the old edges $a_j b_j$ in $H_0$ by these chords gives a square-free perfect matching $H_0^*$. The order of the list specifies the switch. The spacing condition concerns the cyclic order along $X$, which may differ from this list order.

The checker verifies these four base records with zero-based indices:

| $d$ | $(r_0,r_1,r_2,r_3)$ | Gaps in increasing cyclic order |
| --- | --- | --- |
| 8 | (46, 97, 105, 101) | 51, 4, 4, 69 |
| 9 | (21, 125, 122, 63) | 42, 59, 3, 152 |
| 10 | (32, 253, 270, 503) | 221, 17, 233, 41 |
| 11 | (13, 921, 764, 910) | 751, 146, 11, 116 |

The dimension-8 through dimension-10 cycles are the repository's existing certificates. The dimension-11 cycle is the previously checked explicit construction reproduced in the checker. [Existing base cycles](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/HypercubeSquares/computations/counterexamples) ·

## Four matchings and their transfers

The four added coordinates form a block written as $Q_4$. Use the following square-free perfect matchings, with vertices written in decimal bit notation. Each of $A,B,C$ is edge-disjoint from $M$. These facts can be checked directly from the rows.

| Matching | Edges |
| --- | --- |
| $M$ | 0–8, 1–5, 2–3, 4–6, 7–15, 9–11, 10–14, 12–13 |
| $A$ | 0–1, 2–6, 3–11, 4–12, 5–7, 8–10, 9–13, 14–15 |
| $B$ | 0–2, 1–9, 3–7, 4–5, 6–14, 8–12, 10–11, 13–15 |
| $C$ | 0–4, 1–3, 2–10, 5–13, 6–7, 8–9, 11–15, 12–14 |

Identify the eight even-parity vertices $0,3,5,6,9,10,12,15$ with the symbols 0 through 7, in that order. A matching also denotes its vertex-to-partner involution. On these symbols the three transfers $g_D=M\circ D$, for $D=A,B,C$, are respectively $\texttt{24716035},\texttt{17352406},\texttt{32670154}$ in one-line notation. The eight row values below form the generated group. Left composition by each of the three transfers permutes the rows, a finite check also made by the checker. A word in the table is applied from left to right, so $ABC$ denotes $g_C\circ g_B\circ g_A$.

| Word | Transfer permutation |
| --- | --- |
| AAA | 53061742 |
| AAB | 60425371 |
| AAC | 45107623 |
| ABA | 17352406 |
| ABC | 76543210 |
| ACA | 32670154 |
| ACB | 01234567 |
| BAB | 24716035 |

The action is transitive since the images of 0 in the eight rows are distinct. Every group element is realizable by a word of every prescribed length at least 3. This holds for length 3 by the table. If it holds at one length, appending a fixed generator still yields every element. Finally $P=g_A$ has cycles $(0,2,7,5)$ and $(1,4,6,3)$.

## The four-dimension lift

Rotate $X$ by an even number of positions so that $r_0=0$. In $Q_d\times Q_4$, give each vertex one horizontal and one vertical edge. In an even-parity layer $y$, use $H_0$ for horizontal edges. In odd-parity layers use $H_1$. The vertical matching at the column $x_i$ is $M$ when $i$ is even. At odd $i$ it can be chosen independently from $A,B,C$. This creates a square-free spanning 2-factor. In any horizontal layer or vertical column the matching is square-free. Across adjacent $y$-layers horizontal matchings are edge-disjoint. Across adjacent $x$-columns the even column uses $M$, disjoint from every allowed odd-column choice. These checks cover all possible orientations of the square.

On vertices of even **total** parity, let $F$ take one horizontal edge and then one vertical edge. Its cycles are in bijection with the 2-factor components. At $(x_i,y)$ of even total parity, $i$ has the same parity as $y$, so the horizontal step always goes to $x_{i+1}$. The vertical step changes $y$ by the matching chosen at $x_{i+1}$. Restrict attention for the moment to the vertices at the even base indices $i=2r$. Applying $F$ twice advances $r$ by one and applies $g_D$ to the even $y$-symbol, with $D$ the matching at $x_{2r+1}$. Thus the vertical choices give an arbitrary word of transfers around the base pair-indices.

Write $T_r$ for the prefix transfer from pair-index 0 to pair-index $r$. Require that the full lap has transfer $T_{L/2}=P$. At the four marked indices, prescribe $T_{r_j}(z_j)=0$, where $(z_0,z_1,z_2,z_3)=(0,2,7,1)$. At $r_0=0$ this holds because $T_0$ is the identity. For each other marked index, transitivity gives the required prefix. For any consecutive prescribed indices, including the last index to the full-lap endpoint, the gap is at least 3. The desired quotient of successive prefix transfers can therefore be realized in exactly that gap length. This works regardless of the order of marked positions along the base cycle.

Before any switch, $F$ has two orbits because its lap transfer is $P$. A lap starting at the fiber symbol $z$ meets the $j$-th marked vertex $(a_j,0)$ exactly when $z=z_j$. The first three marked vertices occur in the order $0,1,2$ around one orbit, since $0,2,7$ occur in that order around the first cycle of $P$ and correspond to distinct laps. The fourth is alone on the other orbit. Therefore the first-return permutation on the marks is $\rho=(0\,1\,2)(3)$.

Now use $H_0^*$ in layer $y=0$. This preserves square-freeness. The layer matching is square-free by the property of the switch. Every adjacent layer uses $H_1$, which is disjoint from the retained edges and does not contain the added chords. Other layers and all vertical edges are unchanged. On even-total-parity states the new map is $F\circ\pi$ where $\pi=(0\,1\,2\,3)$ permutes the marked vertices and fixes everything else, because $a_j$ now goes to the old partner $b_{j+1}$. The first-return map on the marks becomes $\rho\circ\pi=(0\,2\,3\,1)$, a single cycle. Every orbit must meet a mark, since every old orbit did and only the outgoing edges at marks were changed. Thus the resulting spanning 2-factor is one Hamiltonian cycle.

## The switch survives the lift

In the new cycle, start with a horizontal edge from an even-total-parity vertex. Its even-indexed matching consists of all horizontal edges and its other matching consists of all vertical edges. Fix an even-parity layer $y_1\ne0$, for example $y_1=3$. The four old edges $(a_j,y_1)(b_j,y_1)$ remain in the even-indexed matching. The four translated chords can be used as the next switch. They were absent from $X$, so they are absent from the untouched layer and from each neighboring odd layer. This makes them unused in the new cycle, and their use creates no square with a neighboring layer. Within layer $y_1$ the switch gives the same square-free matching $H_0^*$. Vertical edges cannot be the opposite edges of a horizontal edge. Thus the four copied edges have the same matching-switch property.

For spacing, follow the new two-edge map forward from any copied mark in layer $y_1$. Its first step increases the projected base index by one. Thereafter the projected index continues to increase by one until it reaches a switched input in layer 0. Such an input, and every possible next copied mark, projects to one of the four original marked even indices. Distinct original marked even indices are separated by at least six increments of the base index. Returning to the same index without a switch requires a full lap, also at least six. Thus at least six iterations of the two-edge map elapse before a switch can occur or another copied mark can occur. Consecutive copied marks therefore have at least six pair-index steps between them, which implies the required spacing of three.

The four bases and the lift prove the theorem by induction in each residue class modulo four.


## How many cycles does the construction give?

For every $n\ge12$, it gives at least $16\cdot3^{2^{n-5}-12}$ different square-free Hamiltonian cycles as labeled edge sets. To see this, fix an inductive input in dimension $d=n-4$ and the four prescribed transfer products. Independently in each gap of length $g_i$, pick the first $g_i-3$ transfers arbitrarily. A direct count of the 27 length-three words gives multiplicities $2,2,2,3,3,5,5,5$ over the eight group elements. Thus every prefix has at least two distinct completions to the required gap product. Multiplying across the four gaps, whose lengths sum to $2^{d-1}$, gives the bound. Distinct words differ in a vertical matching at some labeled column. The switch affects only horizontal edges, so those words give distinct edge sets. Since the cube automorphism group has order $2^n n!$, dividing the labeled bound by this order also gives a lower bound up to cube symmetries.

For the fixed $Q_8$ base, the successive prefix permutations are 01234567, 53061742, 60425371, 76543210 and 24716035. Count words of length $t$ with product $h$ by $w_{t+1}(h)=\sum_{D\in\{A,B,C\}}w_t(g_D^{-1}h)$, where $w_0$ is one at the identity and zero elsewhere. For gaps $51,4,4,69$, the counts at the required products are respectively 269211745384868365093565, 10, 10 and 104298146041385058382891316253626. Their product is 2807828593620717073342279518360063588419618994676051669000, about $2.81\times10^{57}$ labeled edge sets in this fixed family, not a total count for $Q_{12}$.

## Reproduction

Run `node ResearchNotes/check-hypercube-square-free-cycles.cjs 19` from the repository root. It checks the starting cycle and the matching-switch property, builds each lift, and enumerates every square in each resulting cube. It also checks the inherited switch. A numerical run was performed in every dimension 8–20. This includes two consecutive lifts from each base. The general conclusion uses the induction, with only the bases and small transfer table needing finite checks.

This settles the all-dimension existence question posed on the [original project page](../Conjectures/HypercubeSquares/README.md). The original universal inscribed-square conjecture of [Sagols and Morales-Luna](https://arxiv.org/abs/1009.3304) was already refuted by the Lean-verified $Q_8$ counterexample. The inductive extension is not formalized in Lean.
