# Five colors can require sharing a palette across a bipartition

**Status:** exact strategy obstruction, not a counterexample to the degree-four case of [Caro, Petruševski and Škrekovski, Conjecture 6.4](https://arxiv.org/html/2203.01088#S6.Thmconjecture4). No priority claim.

Let $S(H)$ subdivide each edge of $H$ once. The bipartition is the set of original vertices and the set of subdivision vertices. A proper conflict-free (PCF) coloring is proper, and each nonisolated vertex has a neighbor whose color appears exactly once in its neighborhood.

The ordinary five-color bound for these subdivisions follows more generally from [Ahn, Im and Oum](https://arxiv.org/abs/2208.08330), who show that the subdivision of any graph of chromatic number at most five admits a PCF five-coloring. The calculations here concern the extra cost of requiring disjoint palettes, and give short explicit colorings for the examples.

## Exact example: the once-subdivided complete graph on five vertices

$S(K_5)$ needs exactly **five** colors ordinarily, but **seven** if the palettes used on its two bipartition classes must be disjoint.

* **Ordinary lower bound.** Each subdivision vertex has two neighbors, so their colors must differ. The five original vertices consequently need five distinct colors.
* **Ordinary upper bound.** Label the original vertices by the residues modulo five and color the subdivider of $uv$ by $(u+v)/2$ modulo five. This is different from both endpoints. For fixed $u$, the four midpoints are distinct, so each is a singleton at $u$.
* **Disjoint-palette lower bound.** With two colors on the subdivision vertices, each original vertex must see a 1–3 split. In particular each sees one chosen color an odd number of times. Summing over the five original vertices would give an odd total, though each subdivision vertex of the chosen color contributes twice. Thus the subdividers need at least three colors of their own in addition to the original five.
* **Disjoint-palette upper bound.** Number the original vertices 0 through 4. Color the subdividers of edges 01 and 23 red, the subdivider of 04 green, and all other subdividers blue. Each original vertex has exactly one red or exactly one green neighbor. Use five other colors on the original vertices.

## The obstruction persists in an infinite connected family

In any odd-order 4-regular graph $H$, a two-color subdivision palette is impossible by the same parity argument. Also $H$ cannot be bipartite: in a 4-regular bipartite graph the two parts have equal size. Thus the original vertices cannot be colored with two colors, either. A disjoint split with five colors necessarily leaves at least one side with at most two, so it fails on $S(H)$.

For explicit ordinary five-colorable examples, take $H=C_n^2$, the square of a cycle, with $n=5,15,25,\ldots$. Give vertex $i$ the color $i\bmod 5$. The four neighbors have pairwise distinct colors (offsets $-2,-1,1,2$), so the midpoint rule above again yields a proper conflict-free five-coloring of $S(H)$. This rules out a disjoint two-plus-three palette proof even on a connected infinite family of bipartite degree-four graphs. It leaves the unrestricted bipartite five-color statement open.

## Exact disjoint-palette formula for all connected 4-regular base graphs

Let $H$ be connected and 4-regular, and let $n=|V(H)|$. The minimum with disjoint palettes on $S(H)$ is

$$
\chi(H)+2+\mathbf 1_{\{n\text{ odd}\}}.
$$

The original shore needs exactly $\chi(H)$ colors independently of the other shore. One subdivision color never suffices. For two subdivision colors, the red degree at each original vertex must be odd, which is possible only when $n$ is even. If $n$ is even, choose a spanning tree, root it, and work from leaves up: include the edge to each vertex's parent in the red set if needed to make its red degree odd. The root is then odd automatically, since the total red degree is even. All degree-four vertices thus see a 1–3 split.

For odd $n$, use green on one edge $uv$. Deleting $uv$ preserves connectivity: every cut in a 4-regular graph has even size, so there is no bridge. In $H-uv$ use the same spanning-tree construction, specifying odd red degree at every vertex except $v$, whose target is even. The prescribed sum is even, so this is feasible. Color remaining edges blue. The vertices other than $u,v$ have a red-blue singleton; $u,v$ see exactly one green. This proves the formula without using a search.

### The largest possible penalty is three

An ordinary PCF coloring of $S(H)$ needs at least $\chi(H)$ colors, so the formula gives a penalty of at most three for disjoint palettes. Here is a connected example attaining three. Take a clique on $0,1,2,3$; on $4,5,6,7,8$ take a $K_5$ with edges $45,67$ removed; and add the matching $04,15,26,37$. The base graph is 4-regular of order nine and the original-vertex colors in order are $(0,1,2,3,2,2,0,0,1)$. They are proper, hence the base graph has chromatic number four. The following subdivision colors give a proper conflict-free four-coloring of $S(H)$:

```text
edge:  01 02 03 12 13 23 46 47 48 56 57 58 68 78 04 15 26 37
color:  2  3  2  0  0  0  1  1  3  3  1  0  2  2  1  0  1  1
```

Each listed edge color avoids the original endpoint colors, and each original vertex sees a singleton. Thus this example needs four ordinary colors and seven disjoint colors. The ordinary upper bound also follows from [Jiménez et al., Proposition 1.8(ii)](https://arxiv.org/html/2308.00170): a proper odd coloring is already proper conflict-free when degrees are at most four.

## Five colors when one bipartition class has degree at most two

This broader formulation allows leaves and multiple length-two paths with the same endpoints; the direct argument here was supplied by Claude Opus and independently checked.

Let $G$ be bipartite of maximum degree four, with each vertex of $U$ of degree at most two in bipartition $(U,V)$. On $V$ form the simple graph joining every pair that are the two neighbors of a vertex of $U$. Its maximum degree is at most four, so a greedy proper five-coloring gives each degree-two vertex of $U$ two differently colored neighbors.

Now color $U$ in arbitrary order. For any $u$ there are at least three colors different from the colors of its at most two neighbors. For each vertex $v\in N(u)$ whose neighborhood is being completed by coloring $u$, at most one color is bad: among the previous at most three colors, an added color destroys all singletons only by repeating the sole singleton, or by repeating the sole existing color when there is no singleton. If no neighbor was previously colored, all colors work. There are at most two vertices $v$ to check, so one of the three proper choices works. Every nonisolated vertex of $V$ is checked at its last neighbor, and each nonisolated vertex in $U$ already has a singleton. Therefore the graph has a proper conflict-free five-coloring.
