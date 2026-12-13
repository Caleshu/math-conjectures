# A finite verification covering independent blowups of arbitrary size

Working draft, 13 December 2026. This relates to [Erdős #149](https://www.erdosproblems.com/149). No claim of priority.

**Proposition.** Let \(T\) be any simple graph on at most ten vertices. Replace each vertex by an independent set of arbitrary positive integer size, and each edge by the complete bipartite graph between its sets. For the resulting graph \(G\) of maximum degree \(D\),
\[
 \chi(L(G)^2)\le \left\lfloor 5D^2/4\right\rfloor .
\]
The statement allows isolated vertices and disconnected templates. It concerns ordinary integral colorings. It does not address the sharper odd-degree conjecture in general.

In particular these templates cannot yield a weighted refutation. If \(a\ge0\) satisfies \(\sum_{j\sim i}a_j\le1\) at each vertex and \(\lambda\ge0\) has sum at most 1 on every induced matching of \(T\), then
\[
 \sum_{ij\in E(T)} a_i a_j\lambda_{ij}\le5/4.
\]
Indeed for rational \(a\), clear denominators with an integer \(B\), omit zero-size sets, and put \(b_i=B a_i\). The degree is at most \(B\). Every color projects to an induced matching, so summing its prices and dividing by \(B^2\) proves the assertion. Approximation from below gives real \(a\).

## Reductions

Write \(b_i\) for the size of part \(i\). A type is an edge \(ij\) of \(T\). Its \(b_i b_j\) edges must be colored differently. Distinct types can share a color exactly if they form an induced matching of size two. This follows by testing for joining edges between endpoints, including when the types share a part. Write \(J\) for the graph on types that joins these compatible pairs.

Components can reuse palettes and isolates can be omitted. Vertices with identical open neighborhoods are nonadjacent and can be combined by adding their sizes. If \(u\) has sole neighbor \(v\), color the smaller template without \(u\) and restore type \(uv\). Every edge in the closed conflict neighborhood of this type meets a part indexed by \(N_T(v)\). Their total number is at most \(D\sum_{w\in N_T(v)}b_w\le D^2\). Greedy insertion suffices. Removing \(u\) leaves exactly the old conflicts among the remaining types. Thus it suffices to check connected templates of minimum degree at least two, without identical open neighborhoods.

## Bilinear check

Let \(A\) be the adjacency matrix of \(T\) and put
\[
 P=\{x\ge0: Ax\le\mathbf1\},\qquad a=b/D,\qquad
 c_{ij}(x,y)=2(x_i y_j+x_j y_i).
\]
For \(x=y=a\), the demands \(c_{ij}\) are exactly \(4/D^2\) times the integer multiplicities. Hence the unscaled target is 5.

Since there are no isolates, \(P\) is compact. Every \(a\in P\) is dominated by a convex combination of coordinatewise maximal vertices of \(P\). To see this, maximize the sum of coordinates over the feasible points dominating \(a\). Each coordinate of a maximizer appears in a tight upper constraint. In any representation by extreme points of \(P\), these constraints remain tight at every contributing point, making each of those points maximal. The demands at \(a,a\) are therefore bounded coordinatewise by a convex combination of demands \(c(x,y)\) over pairs of maximal vertices. The symmetry of \(c\) permits unordered pairs.

If either point has sum at most \(5/2\), the total demand is at most 5 by \(2x^\top Ay\le2\sum x_i\) and symmetry. The same holds for all points when five open neighborhoods, with repetitions allowed, cover every vertex twice. Function `dominance` checks sufficient patterns for that event. Function `vertices` enumerates supports of the other maximal points. It omits supports covered by two open neighborhoods. On a positive support \(S\), a restricted neighborhood strictly contained in another cannot be tight. A vertex must have \(|S|\) independent tight upper rows on its support. The program tries every such choice from the distinct inclusion-maximal restricted rows, solves by fraction-free elimination, and checks positivity, feasibility, maximality and the sum condition. All entries are exact integers with a common denominator per point. Hadamard's bound on any relevant minor of an order-at-most-ten binary matrix is \(10^5\), including with a column of ones. The intermediate products and sums fit in signed 64-bit arithmetic. The divisions in elimination are checked.

Start with all types in \(S\). Remove every type \(e\) for which, for each tested pair,
\[
 \sum_{f\in S\setminus N_J(e)}c_f(x,y)\le5.
\]
Repeat until stable. Pairs with total demand at most 5 automatically satisfy this test. By the convex combination argument, any removed type at its removal step has at most \(\lfloor5D^2/4\rfloor\) actual edges in its closed conflict neighborhood within the current types. After coloring the surviving types we can restore all removed types in reverse order, breaking ties arbitrarily, by greedy insertion. This uses the original conflicts throughout, including all joining edges of deleted types.

## Fractional use of pairs

For each tested pair make left and right copies of \(J[S]\) with vertex capacities \(c_e(x,y)\). Join the left copy of each vertex to the right copies of its neighbors. If \(C=\sum_{e\in S}c_e(x,y)\), check for a flow of size at least \(2(C-5)\), with the obvious zero flow when \(C\le5\). Function `pack` clears denominators and tests this by augmenting paths. An arc amount \(t\) gives \(t/2\) units of common color on its compatible pair. At each type this uses at most its demand by the two capacity inequalities. Complete the remaining demand with singletons. Total cost is at most 5.

These covers combine linearly for convex combinations of demands. Reducing demands cannot increase cost, because a fraction of a pair can be replaced by the single remaining member. On multiplying by \(D^2/4\), the residual multiplicities thus have a fractional cover of cost at most \(5D^2/4\) by singletons and pairs. If desired, realize it on individual edges by splitting each type uniformly among its copies and each paired amount uniformly among all copy pairs. Write \(J'\) for this compatibility graph on individual edges. It replaces each type by independent twins.

## Integral rounding

There is an optimum fractional pair cover on \(J'\) comprising singles, integral pairs and disjoint odd cycles with weight \(1/2\) on each cycle edge. For completeness, maximize the total pair weight subject to unit capacities. Replace each pair amount by the same amount in both directions in the bipartite double cover. Conversely halve the arc amounts of any bipartite matching to obtain pair weights. An optimum bipartite matching can be taken integral by augmenting paths. Its directed arcs form vertex-disjoint paths and cycles, including possible directed 2-cycles. Round paths and even cycles to maximum matchings without loss. This proves the assertion and half-integrality of the optimum cost.

Among such optimum covers minimize the total number of vertices on odd cycles. Any chord would allow replacement by a shorter odd cycle and matched pairs. An edge between two cycles would let us match the two cycles together perfectly. Thus the remaining cycles are induced and pairwise anticomplete. A triangle may be given a single common color at a saving of half a unit. A longer odd cycle can be covered by pairs and a singleton at an additional half unit.

An induced cycle of length at least five in \(J'\) projects to an induced cycle of that same length in \(J[S]\). Two vertices of this cycle cannot have identical neighborhoods within the cycle. Distinct anticomplete cycles project to disjoint anticomplete cycles, since copies of a shared type have the same neighbors. Hence if \(J[S]\) contains no two anticomplete induced odd cycles of length at least five, the integral cost is at most the ceiling of the half-integral optimum. That ceiling is at most \(\lfloor5D^2/4\rfloor\), since \(5D^2/4\) has fractional part zero or one quarter.

Function `odd_failed` grows chordless paths starting at their least numbered vertex, keeping separate sets for possible continuations and closing vertices. It compares each resulting odd hole with the common nonneighbors of every other. When `cluster` finds that each component of \(J[S]\) is a clique, there are no such holes. The extra branch for a pair of anticomplete holes was never needed, as the `separate` counts were zero in every run. No bound in this proof relies on that extra branch.

## Reproduction

Use the accompanying [blowups.cpp](blowups.cpp) with C++17 and nauty's `geng`. The input is one headerless graph6 representative per isomorphism class.

```sh
c++ -O3 -std=c++17 -Wall -Wextra -o blowups blowups.cpp
set -o pipefail
for n in 3 4 5 6 7 8 9 10
do
  geng -cd2 "$n" | ./blowups || exit 1
done
```

The counts below are from a local run. Each line had `unresolved=0` and `separate=0`. The number of pairs includes all pairs of retained maximal vertices, including a vertex paired with itself. The residual count gives the templates needing the flow test after removal of easy types.

| Order | Inputs | Distinct neighborhoods | After dominance | Retained vertices | Pairs | Residual |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 1 | 0 | 0 | 0 | 0 |
| 4 | 3 | 1 | 0 | 0 | 0 | 0 |
| 5 | 11 | 6 | 0 | 0 | 0 | 0 |
| 6 | 61 | 34 | 1 | 1 | 1 | 0 |
| 7 | 507 | 311 | 17 | 42 | 105 | 1 |
| 8 | 7,442 | 5,128 | 393 | 1,244 | 5,065 | 4 |
| 9 | 197,772 | 152,921 | 14,314 | 60,873 | 406,801 | 52 |
| 10 | 9,808,209 | 8,302,696 | 846,091 | 5,188,536 | 60,179,387 | 1,609 |

This is an exhaustive computer-assisted verification within the stated class. It provides no reduction from general graphs to small templates.
