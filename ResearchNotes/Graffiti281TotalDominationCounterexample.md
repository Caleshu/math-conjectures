# Graffiti.pc #281 is false

**Result (December 15, 2026).** The [Written on the Wall II conjecture #281](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) predicts that the total domination number γ_t(G) is at most μ(G)+f(G), where μ is the matching number and f is the frequency of the minimum local independence number in the complement. An explicit 15-vertex graph has γ_t=9, μ=7, and f=1, so the bound fails. An infinite family below has an arbitrarily large gap. The catalogue lists the statement as open and has no earlier submission in its comments; no priority or smallest-counterexample claim is made.

For v, local independence in the complement is the clique number of G on the vertices that are neither v nor adjacent to v in G. Call this clique number λ̄(v). Total domination requires every vertex, including a selected vertex, to have a selected neighbor.

## The 15-vertex example

Start with the triangles on {1,2,3} and {4,5,6}. Add a vertex 0 and the edges 01,04, and no other edges in the base. Attach a private two-edge pendant path to each of 2,3,5,6, using respectively 2–7–8, 3–9–10, 5–11–12 and 6–13–14. There are no other edges.

- **Frequency f=1.** The nonneighbors of 0 contain edges but no triangle: the only triangles are the two displayed ones, and 0 meets one vertex of each. Thus λ̄(0)=2. Every other vertex misses every vertex of at least one of the two triangles, so its local value is 3.
- **Matching μ=7.** At most four matching edges can use a pendant-path vertex, one per path; all other matching edges lie in the seven-vertex base and number at most three. Equality is given by the four support–leaf edges and base edges 01, 23, 56.
- **Total domination γ_t=9.** All four supports must be selected to dominate their leaves. Each support needs one additional selected neighbor from its private pair consisting of its leaf and its base vertex. This forces eight distinct selected vertices, none of which can be 1 or 4; to dominate 0 at least one of 1 and 4 must also be selected. Equality is attained by taking the four supports, their base vertices 2,3,5,6, and vertex 1.

An independent exact subset replay of this adjacency list confirms all three invariants.

## An unbounded gap

For k≥2 take k disjoint triangles and a root 0 adjacent to one vertex of each triangle. This base has m=3k+1 vertices. Attach one private two-edge pendant path to **every** vertex of the base. As above, the root is the only vertex whose nonneighbors contain no triangle, and they contain an edge. Every other vertex misses a whole triangle, so f=1. All m supports and one neighbor per support are forced, and the supports together with their leaves totally dominate, so γ_t=2m. A maximum matching consists of the m support–leaf edges and k+1 base edges: at most k triangle edges and at most one root edge. One can attain that count by taking the root edge into one triangle and matching that triangle’s other two vertices. Thus μ=m+k+1 and the excess γ_t−(μ+f)=2k−1 grows without bound.
