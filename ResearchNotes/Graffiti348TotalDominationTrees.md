# Graffiti.pc #348: total domination and subdivided-edge endpoints in trees

**Result (December 15, 2026).** Let T be a tree on more than two vertices. Let D₂ be its set of degree-two vertices and B = N_T(D₂) ∖ D₂, the vertices of other degrees adjacent to a degree-two vertex. Let γ_t(T) be the least size of a total dominating set, meaning that every vertex, selected or not, has a selected neighbor. Then

**γ_t(T) ≥ ⌈2(|B| + 1)/3⌉.**

This proves the weaker inequality γ_t(T) ≥ 2|B|/3 in #348 of Ermelinda DeLaVina's [*Written on the Wall II* catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/), which lists it as open in the December 14 update. The proof below came from a bounded GPT-6.3 Astra run and was checked independently. No priority or Lean-formalization claim is made.

## Proof

Let S be any total dominating set, with s = |S|. First account for the vertices of B in S and the vertices of B outside S that have a selected degree-two neighbor. There are at most s of these in total: charge each selected member of B to itself, and charge each unselected member with a selected degree-two neighbor to one such neighbor. The second type never charges the same selected vertex twice: a selected degree-two vertex has a selected neighbor and so has at most one unselected neighbor. The two types charge disjoint sets.

For each remaining v in B, choose a selected neighbor a and a degree-two neighbor x. By the definition of this remaining class, neither v nor x belongs to S. The other neighbor b of x must belong to S, since x is dominated. Thus a–v–x–b is a path from S to S with both internal vertices outside S. Its endpoints cannot coincide in a tree. The interiors of the paths for different v are disjoint: their v vertices are distinct and have degree other than two, and x cannot be shared since its only unselected neighbor is v.

Let c be the number of components of T[S]. Contract each of these components in the original tree. The contracted graph is still a tree. The paths just constructed have disjoint interiors that avoid all the contracted vertices, and each joins two different contracted vertices. Replacing the paths by single edges produces a forest on the c contracted vertices (take their union before doing the replacements); a loop, parallel edges, or a cycle would contradict acyclicity. Consequently there are at most c−1 remaining vertices of B. Each component of T[S] contains at least two vertices by total domination, giving c ≤ s/2. Combining the two counts,

|B| ≤ s + c − 1 ≤ 3s/2 − 1.

Solving for s and minimizing over S proves the result. For the four-vertex path, |B| = 2 and γ_t(T) = 2, so equality in the strengthened inequality occurs. No claim is made about the optimal coefficient as |B| tends to infinity.
