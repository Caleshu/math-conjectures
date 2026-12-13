# Degree four PCF problem

Status of this research note on 13 December 2026 — **open**. No complete result is claimed.

The target is a proper coloring of every finite simple graph of maximum degree at most four by colors from a common set of five, with a color of multiplicity one in every nonempty open neighborhood. This is the degree-four part of [Caro, Petruševski and Škrekovski, Conjecture 6.4](https://arxiv.org/pdf/2203.01088#page=18). The [published list result](https://doi.org/10.1016/j.disc.2026.115330) gives seven colors. [Davis's large degree and random graph results](https://itsdavis.com/solved-conjectures/results/proper-conflict-free-coloring/) distinguish the uniform problem explicitly. [Issue 887](https://github.com/1337isnot1337/solved-conjectures/issues/887) and its [November notes](https://github.com/aadrianvv/solved-conjectures/blob/e273a13686582651524a9e19ad5a0ecebce8cd8e/research/2026-11-25-target-shortlist/03-conflict-free-colouring.md) record further partial reductions and barriers. [Davis's December notes](https://github.com/1337isnot1337/solved-conjectures/blob/db41676839faf61415c63dda9b35484e34195600/research/c8-02-handoff/README.md) cover parity tests and reserved colors.

## Local reformulation

For each vertex v of positive degree pick a witness w(v) in N(v). Add the edges from w(v) to every other vertex of N(v). The original problem asks if at least one such supergraph is five-colorable. Every proper coloring of it works by the witness edges. Conversely select any singleton-colored neighbor under a valid coloring. The direct greedy method of making the supergraph 4-degenerate cannot work. In a quartic graph of girth at least five, every one of the four neighbors of x contributes at least one neighbor of x at distance two in the underlying graph. No such contributions overlap. Thus the augmented minimum degree is at least eight.

One can delete a vertex of degree at most two. For degree two first join its neighbors if necessary. Inductively color the smaller graph. Restoring the vertex requires avoiding at most two adjacent colors and one further forbidden color per neighbor. Indeed, for a fixed list of up to three old neighbor colors, at most one inserted color can erase all singletons, as seen directly from the multiplicities. When a surrogate edge was added, discard its contribution before applying that rule. The two neighbors of the new vertex have different colors by construction. For degree zero or one the corresponding argument only needs the adjacent colors and insertion bans.

## A weighted cut for a quartic graph

For $A\subseteq V(G)$, let $q(A)$ count the vertices $s$ with $N(s)\subseteq A$. Minimize

$$ f(A)=e(G[A])+q(A)-2|A|. $$

Equivalently maximize the number of edges in the cut minus twice $q(A)$. Put $B=V\setminus A$. Write $m_A(x)$ for the number of rows containing $x$ that are wholly inside $A$. The rows are all the edges and all the neighborhoods, with multiplicity. For $x\in B$ write $p_A(x)$ for the number of rows containing $x$ with all other entries in $A$.

* Every minimizer has $m_A(x)\le2$ for $x\in A$ and $p_A(x)\ge2$ for $x\in B$, by removing or adding a vertex.
* A minimum-cardinality minimizer satisfies $m_A(x)\le1$. Thus its induced edges and all neighborhoods contained in A are pairwise disjoint. Color each such pair differently and each such neighborhood with multiplicities 3 and 1, using the same two colors. This takes care of all rows contained wholly in A.
* Every minimizer has $\Delta(G[A])\le2$. It follows that any $y$ with three neighbors in A belongs to B and has degree one in $G[B]$. For $x\in B$,
  $$ p_A(x)=4-d_B(x)+\#\{y\in N_B(x):d_B(y)=1\}. $$
  Consequently deleting all degree-one vertices once from $G[B]$ leaves maximum degree two.
* There is a stronger tie rule. Among minimizers whose pure A rows have a valid two-color assignment take one of maximum cardinality. Such an A exists by the minimum-cardinality rule above. For any $x\in B$ with $p_A(x)=2$, both newly completed rows must impose contradictory demands on the bit at x, for every feasible assignment on A. Otherwise one could enlarge A without changing f. In particular any B vertex of degree two with both B neighbors of degree at least two has two A neighbors of opposite colors. Its neighborhood is already good.
* More precisely, when $p_A(x)=2$, the old vertices on exactly one newly completed row have old incidence count one. In $A\cup\{x\}$ every incidence count is at most two. For a two-color assignment each fully contained row must have odd sum of bits. An inconsistent component contains an odd number of rows summing to the zero vector over $\mathbb F_2$. Every variable of these rows occurs exactly twice among them, so they form a union of components. Since the old assignment was feasible both new rows must lie in an inconsistent component. A vertex of both new rows could have had old count zero. This exception requires the two new rows to overlap outside x. Thus the incidence-one assertion applies to all vertices lying on exactly one of the two new rows.

After coloring A, two remaining tasks are to color $G[B]$ properly with the other three colors and to satisfy every unresolved neighborhood. If a center sees two A vertices with the same color, its B neighbors must differ. Centers seeing only B vertices require a singleton there. The argument above does not meet all those conditions, and the cut calculation presumes regular degree four.

## Computational diagnostics

* The fragment program uses ports, each marked by the color inside the fragment and the prescribed adjacent color outside. It discards a fragment whenever a stricter relation with the same grouping of ports is already available. It joins disjoint fragments, adding at most one edge between any two vertices. Width four, initial degrees three and four, reached a fixed point without an empty relation. This method only examines a restricted class of compositions.
* The parity script checks the characteristic-two edge and neighborhood product in the quotient by fifth powers of the variables. A surviving term suffices by the Combinatorial Nullstellensatz. Vanishing need not imply uncolorability. The script includes selected symmetric examples. This method also occurs in the November notes above.
