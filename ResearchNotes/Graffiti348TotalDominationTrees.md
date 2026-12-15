# Graffiti.pc #348: total domination and subdivided-edge endpoints in trees

**Independent proof and sharpness example (December 15, 2026).** Let T be a tree on more than two vertices. Let D₂ be its set of degree-two vertices and B = N_T(D₂) ∖ D₂, the vertices of other degrees adjacent to a degree-two vertex. Let γ_t(T) be the least size of a total dominating set, meaning that every vertex, selected or not, has a selected neighbor. Then

**γ_t(T) ≥ ⌈2(|B| + 1)/3⌉.**

This proves the weaker inequality γ_t(T) ≥ 2|B|/3 in #348 of Ermelinda DeLaVina's [*Written on the Wall II* catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/), which lists an earlier, stronger proof as pending review, credited below. The proof below came from a bounded GPT-6.3 Astra run and was checked independently. No priority or Lean-formalization claim is made.

## Proof

Let S be any total dominating set, with s = |S|. First account for the vertices of B in S and the vertices of B outside S that have a selected degree-two neighbor. There are at most s of these in total: charge each selected member of B to itself, and charge each unselected member with a selected degree-two neighbor to one such neighbor. The second type never charges the same selected vertex twice: a selected degree-two vertex has a selected neighbor and so has at most one unselected neighbor. The two types charge disjoint sets.

For each remaining v in B, choose a selected neighbor a and a degree-two neighbor x. By the definition of this remaining class, neither v nor x belongs to S. The other neighbor b of x must belong to S, since x is dominated. Thus a–v–x–b is a path from S to S with both internal vertices outside S. Its endpoints cannot coincide in a tree. The interiors of the paths for different v are disjoint: their v vertices are distinct and have degree other than two, and x cannot be shared since its only unselected neighbor is v.

Let c be the number of components of T[S]. Contract each of these components in the original tree. The contracted graph is still a tree. The paths just constructed have disjoint interiors that avoid all the contracted vertices, and each joins two different contracted vertices. Replacing the paths by single edges produces a forest on the c contracted vertices (take their union before doing the replacements); a loop, parallel edges, or a cycle would contradict acyclicity. Consequently there are at most c−1 remaining vertices of B. Each component of T[S] contains at least two vertices by total domination, giving c ≤ s/2. Combining the two counts,

|B| ≤ s + c − 1 ≤ 3s/2 − 1.

Solving for s and minimizing over S proves the result. For the four-vertex path, |B| = 2 and γ_t(T) = 2, so equality in the strengthened inequality occurs. No claim is made about the optimal coefficient as |B| tends to infinity.

## Sharp coefficient on an infinite family

The [earlier manuscript of Koyar Afrasyab](https://github.com/KAVentures/Graffiti.pc.c179/blob/main/conjectures/c348/paper/paper.tex), listed in the catalogue as submitted November 25 and pending review, already proves #348 and gives the stronger bound γ_t(T) ≥ ⌈(3|B| + 2)/4⌉. The argument above was developed independently and gives a weaker bound. The following family attains the earlier bound exactly for arbitrarily large trees, so its coefficient 3/4 is best possible.

For any h ≥ 1 start with 3h+1 centers, named r and a_j,b_j,c_j for 1 ≤ j ≤ h. At each center w attach one pendant edge w–l_w and one pendant two-edge path w–d_w–e_w. For each j add a path b_j–x_j–p_j–q_j–y_j–c_j through four new vertices and add the edges r–p_j and a_j–q_j. Each addition joins three fresh centers to r and creates no cycle. Take S to consist of all centers and all d_w. The two selected vertices w,d_w dominate one another and their pendant neighbors. Each x_j and y_j is dominated by its adjacent center, p_j by r, and q_j by a_j. Thus S totally dominates and |S| = 6h+2.

The degree-two vertices are precisely the d_w and the x_j,y_j. All centers have degree at least three. Their other-degree neighbors consist exactly of all 3h+1 centers, all 3h+1 leaves e_w, and the 2h vertices p_j,q_j. Hence |B| = 8h+2, and the earlier lower bound gives γ_t(T) ≥ (3(8h+2)+2)/4 = 6h+2 = |S|. These trees give equality and show that the coefficient cannot increase even if an additive constant is allowed.

An independent tree dynamic program also checks the exact values for h = 1 through 20. The proof of the infinite family does not depend on those checks.

## Sharp extension to graphs with cycles

Let G be a connected simple graph on at least two vertices. Keep the same definition of B, put b = |B|, and let ρ = |E(G)| − |V(G)| + 1 be the cycle rank. Then

**γ_t(G) ≥ ⌈(3b + 2 − 2ρ)/4⌉.**

For every fixed nonnegative ρ, equality holds in arbitrarily large graphs. This extends Afrasyab’s tree estimate and the equality construction above.

**Proof.** For any total dominating set S, take a spanning tree in each of the c components of G[S], and add exactly one edge from each vertex outside S to a chosen neighbor in S. The edges taken form a forest with |V(G)| − c edges, so there are c − 1 + ρ unused edges. As in the tree proof, the selected vertices and selected degree-two neighbors account for at most |S| vertices of B. Let Z be the remaining vertices of B.

Each v in Z has degree at least three: it is not degree two, and if it were a leaf its sole neighbor, of degree two, would have to be selected. Exactly one forest edge is incident to v, so at least two unused-edge incidences are at v. Choose a degree-two neighbor x of v. It is unselected by the definition of Z. Therefore the edge vx is unused, since the forest never uses an edge with two unselected endpoints. Its incidence at x is an additional one. Such additional incidences are distinct for distinct v (even if the chosen x were the same), and do not coincide with those counted at Z because x has degree two. Counting both ends of each unused edge gives 3|Z| ≤ 2(c−1+ρ). Every component of G[S] has size at least two, so c ≤ |S|/2. Hence 3b ≤ 3|S|+2(c−1+ρ) ≤ 4|S|−2+2ρ, giving the bound.

**Equality.** In the h-gadget construction above, for any h ≥ max{1,ρ}, identify a_j with the common center r for exactly ρ different indices j *before* attaching each center’s pendant edge and pendant length-two path. In each of these gadgets the root now meets both p_j and q_j. The graph stays simple and connected; each identification decreases the vertex count by one without changing the gadget edge count, and attaches one less pendant tree, so the cycle rank is exactly ρ. There are c = 3h+1−ρ centers, all of degree at least three. The degree-two vertices are the c support vertices d_w and all x_j,y_j. Thus b = 2c+2h, and the centers together with all d_w are a total dominating set of size 2c, just as above. Substitution gives (3b+2−2ρ)/4 = 2c. Letting h grow with ρ fixed proves sharpness.
