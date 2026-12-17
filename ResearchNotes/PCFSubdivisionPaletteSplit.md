# Five colors can require sharing a palette across a bipartition

**Status:** exact strategy obstruction, not a counterexample to the degree-four case of [Caro, Petruševski and Škrekovski, Conjecture 6.4](https://arxiv.org/html/2203.01088#S6.Thmconjecture4). No priority claim.

Let \(S(H)\) subdivide each edge of \(H\) once. The bipartition is the set of original vertices and the set of subdivision vertices. A proper conflict-free (PCF) coloring is proper, and each nonisolated vertex has a neighbor whose color appears exactly once in its neighborhood.

The ordinary five-color bound for these subdivisions follows more generally from [Ahn, Im and Oum](https://arxiv.org/abs/2208.08330), who show that the subdivision of any graph of chromatic number at most five admits a PCF five-coloring. The calculations here concern the extra cost of requiring disjoint palettes, and give short explicit colorings for the examples.

## Exact example: the once-subdivided complete graph on five vertices

\(S(K_5)\) needs exactly **five** colors ordinarily, but **seven** if the palettes used on its two bipartition classes must be disjoint.

* **Ordinary lower bound.** Each subdivision vertex has two neighbors, so their colors must differ. The five original vertices consequently need five distinct colors.
* **Ordinary upper bound.** Label the original vertices by the residues modulo five and color the subdivider of \(uv\) by \((u+v)/2\) modulo five. This is different from both endpoints. For fixed \(u\), the four midpoints are distinct, so each is a singleton at \(u\).
* **Disjoint-palette lower bound.** With two colors on the subdivision vertices, each original vertex must see a 1–3 split. In particular each sees one chosen color an odd number of times. Summing over the five original vertices would give an odd total, though each subdivision vertex of the chosen color contributes twice. Thus the subdividers need at least three colors of their own in addition to the original five.
* **Disjoint-palette upper bound.** Number the original vertices 0 through 4. Color the subdividers of edges 01 and 23 red, the subdivider of 04 green, and all other subdividers blue. Each original vertex has exactly one red or exactly one green neighbor. Use five other colors on the original vertices.

## The obstruction persists in an infinite connected family

In any odd-order 4-regular graph \(H\), a two-color subdivision palette is impossible by the same parity argument. Also \(H\) cannot be bipartite: in a 4-regular bipartite graph the two parts have equal size. Thus the original vertices cannot be colored with two colors, either. A disjoint split with five colors necessarily leaves at least one side with at most two, so it fails on \(S(H)\).

For explicit ordinary five-colorable examples, take \(H=C_n^2\), the square of a cycle, with \(n=5,15,25,\ldots\). Give vertex \(i\) the color \(i\bmod 5\). The four neighbors have pairwise distinct colors (offsets \(-2,-1,1,2\)), so the midpoint rule above again yields a proper conflict-free five-coloring of \(S(H)\). This rules out a disjoint two-plus-three palette proof even on a connected infinite family of bipartite degree-four graphs. It leaves the unrestricted bipartite five-color statement open.
