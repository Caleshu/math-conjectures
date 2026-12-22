# Graffiti.pc Conjecture 138 is false, even for trees

[Written on the Wall II, Conjecture 138](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) proposes a lower bound on the order `path(G)` of the largest induced path in terms of the closest two vertices of maximum degree in the square `G²`. Let `u(G)` be 1 when the maximum independent set is unique and 0 otherwise. The stated factor multiplying the distance is `2 + u(G)`. This counterexample does not rely on whether distances between the selected vertices are measured in `G` or in `G²`; the smaller witness uses the catalogue's stated `G` distance.

## Construction and proof

Fix an even integer d ≥ 4. Start with the path v₀–v₁–⋯–v_d. At each endpoint, attach one new vertex and give that vertex two new pendant neighbors. The resulting tree has d+7 vertices. Explicitly, add a,b,c,x,y,z with edges v₀a, ab, ac, v_dx, xy, xz.

1. **The only maximum-degree vertices of the square are v₀ and v_d.** In a tree, the degree of a vertex in the square is the sum of the original degrees of its neighbors: the distance-two vertices reached through different neighbors are distinct, and none are distance one. For v₀ and v_d that sum is 2+3=5. Each internal path vertex and each new branching vertex has square degree 4; each new leaf has square degree 3.
2. **The maximum independent set is unique.** A maximum independent set cannot use a or x, since exchanging either for its two pendant neighbors increases the size. Thus it includes all four new leaves. On the original path the unique largest independent set uses v₀,v₂,…,v_d: to select d/2+1 nonconsecutive indices between 0 and d, each successive gap must be exactly two. Hence u(G)=1.
3. **The largest induced path has d+5 vertices.** Every path in a tree is induced. A path between pendant vertices at opposite ends has d+4 edges, and no path is longer because each added branch extends the original path by only two edges at its end.

The two square-degree maximizers are at distance d in G, so the conjecture asks for d+5 ≥ 3d. It already fails at d=4: **the 11-vertex tree has path number 9, not at least 12**. Even if distance is taken in G², it is d/2 (a square edge traverses at most two tree edges, and consecutive two-edge steps attain the bound). At d=12 the 19-vertex tree has path number **17**, below **18** by that interpretation and below **36** by the stated one. The gap is unbounded for either interpretation.

*Verification:* written proof; the 19-vertex witness was independently checked by exact distances and exhaustive enumeration of independent sets. AI-assisted; no priority or Lean-verification claim.

**Prior work and scope:** An earlier counterexample predates this work; this is a smaller witness than the one reported in the catalogue. [Written on the Wall II, current catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/). Exact citations to individual earlier submissions remain to be verified.
