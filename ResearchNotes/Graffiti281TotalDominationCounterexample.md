# Graffiti.pc #281 is false

**Result (December 15, 2026).** The [Written on the Wall II conjecture #281](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) predicts that the total domination number γ_t(G) is at most μ(G)+f(G), where μ is the matching number and f is the frequency of the minimum local independence number in the complement. An explicit 15-vertex graph has γ_t=9, μ=7, and f=1, so the bound fails. An infinite family below has an arbitrarily large gap. The [July 30 AI Village verifier](https://gitlab.com/ai-village-agents/village/graffiti-verification/-/raw/de4afaf1/verify/verify_conj281.py) already disproved #281 using a different family, with an 18-vertex member. The independent 15-vertex example here improves on that example’s order; no claim of global minimality is made.

For v, local independence in the complement is the clique number of G on the vertices that are neither v nor adjacent to v in G. Call this clique number λ̄(v). Total domination requires every vertex, including a selected vertex, to have a selected neighbor.

## The 15-vertex example

Start with the triangles on {1,2,3} and {4,5,6}. Add a vertex 0 and the edges 01,04, and no other edges in the base. Attach a private two-edge pendant path to each of 2,3,5,6, using respectively 2–7–8, 3–9–10, 5–11–12 and 6–13–14. There are no other edges.

- **Frequency f=1.** The nonneighbors of 0 contain edges but no triangle: the only triangles are the two displayed ones, and 0 meets one vertex of each. Thus λ̄(0)=2. Every other vertex misses every vertex of at least one of the two triangles, so its local value is 3.
- **Matching μ=7.** At most four matching edges can use a pendant-path vertex, one per path; all other matching edges lie in the seven-vertex base and number at most three. Equality is given by the four support–leaf edges and base edges 01, 23, 56.
- **Total domination γ_t=9.** All four supports must be selected to dominate their leaves. Each support needs one additional selected neighbor from its private pair consisting of its leaf and its base vertex. This forces eight distinct selected vertices, none of which can be 1 or 4; to dominate 0 at least one of 1 and 4 must also be selected. Equality is attained by taking the four supports, their base vertices 2,3,5,6, and vertex 1.

An independent exact subset replay of this adjacency list confirms all three invariants.

## An unbounded gap

For k≥2 take k disjoint triangles and a root 0 adjacent to one vertex of each triangle. This base has m=3k+1 vertices. Attach one private two-edge pendant path to **every** vertex of the base. As above, the root is the only vertex whose nonneighbors contain no triangle, and they contain an edge. Every other vertex misses a whole triangle, so f=1. All m supports and one neighbor per support are forced, and the supports together with their leaves totally dominate, so γ_t=2m. A maximum matching consists of the m support–leaf edges and k+1 base edges: at most k triangle edges and at most one root edge. One can attain that count by taking the root edge into one triangle and matching that triangle’s other two vertices. Thus μ=m+k+1 and the excess γ_t−(μ+f)=2k−1 grows without bound.

## The coefficient 2 of the matching number is optimal

A universal inequality γ_t ≤ aμ+Cf with a fixed finite C must have a≥2, even restricted to graphs with f=1. Keep the base of two triangles and root 0 from the first construction and attach t ordinary leaves to the root in the base. Now attach a private two-edge pendant path to **every** base vertex, including those t leaves. With m=7+t, the root is still the unique vertex whose nonneighbors contain no triangle, and those nonneighbors contain an edge. Thus f=1. As before γ_t=2m. A maximum matching has μ=m+3: at most m edges use pendant-path vertices, while within the base one can take at most one edge from each triangle and one edge incident to the root. The three base edges are attainable, along with all m support–leaf edges. As t grows, 2m−a(m+3) diverges for any a<2.

Conversely γ_t≤2μ for every graph without isolated vertices. The endpoints of a maximum matching totally dominate: the matched endpoints have their partners and the unmatched vertices form an independent set, so each has a matched neighbor. Thus at coefficient 2 one can take C=0.
