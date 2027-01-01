# Erdős #934 at 50 and 51 edges
## A reduction by hand at a cubic vertex

**Setting.** Let G be finite, simple and undirected, with maximum degree at
most four and m = 50 or 51 edges. Discard isolated vertices. Require that for
any two different edges one can find endpoints at distance at most two.
This is equivalent to diameter at most three in the line graph. It implies
connectivity. The question addressed here is the finite classification for
these two counts. The general estimation problem is separate.

**Proposition.** Every such graph falls into one of the following cases.

1. There is an edge of degree sum six. Its two ends have four distinct other
   neighbors in total, all of degree four, mutually nonadjacent, each with
   three private neighbors in the next layer. Among those twelve vertices
   the number of internal edges plus the total degree deficit from four is
   exactly 53 − m. All remaining vertices form an independent set.
2. Every degree is three or four and the cubic vertices form a nonempty
   independent set. There are 26, 27 or 28 vertices. No cubic vertex belongs
   to a triangle, and each belongs to at most one square.
3. The graph is quartic, m = 50 and it has 25 vertices.

The last assertion about squares requires some care at these two counts.

### The first distinction

A shortest path in the line graph beginning at an edge of degree sum s
has at most s − 2 choices on the first step, then at most three on each
later step, since it has to leave an edge at the opposite end. Consequently
m ≤ 1 + 13(s − 2), so s ≥ 6. At a sum-six edge let A be its other neighbors,
B the next layer and T the vertices left over. The endpoint condition makes
T independent. Put a = e(A), R = e(B), D = sum over B of 4 − deg(z). Then

    m = 5 + a + 4|B| − D − R,    |B| ≤ 4|A| − 4 − 2a ≤ 12 − 2a.

For m ≥ 50 this forces a = 0 and |B| = 12, with all equalities in the
capacity estimate. This gives case 1. With all degree sums ≥ 7 the only
degrees are three and four and no two cubics are adjacent. The regular
case follows by the degree sum identity.

### A bound from the layers

Suppose there is a cubic vertex o and all degree sums are at least seven.
Write A = N(o), B for the vertices at distance two and H for the induced
graph on the remaining vertices. Write q = e(A,B), a = e(A), R = e(B).
For z in B let k_z count neighbors in A and let δ_z = 4 − deg(z). Set

    K = Σ k_z(k_z − 1),    D = Σ δ_z,    J = Σ (k_z − 1)(δ_z + deg_B(z)).

For u in H put f = deg_H(u), b = |N(u) ∩ B| and p = Σ k_z over those b
neighbors. On each edge uv of H, its two sets of contacts in B must
together reach all three branches in A, by comparison to the three edges
at o. Thus p_u + p_v ≥ 3.

Use w(0), w(1), w(2), w(≥3) equal to 0, 1, 3, 4. Charge a vertex of H
the amount 7p − 4b − f w(p) and an edge uv of H the amount
w(p_u) + w(p_v) − 4. All charges are nonnegative. Indeed the vertex
charge is at least p − b, and at least five if p ≥ 3, by substitution
with f ≤ 4 − b. The edge bound follows by the preceding cover condition.
Let L be the total charge. Now Σ p = 3q − K − D − 2R − J, by summing
k_z(4 − k_z − δ_z − deg_B(z)) over B. Cancelling the weighted degrees,

    4m + L = 4(3 + a + q + R) + 7Σ p
           = 237 − 46a − 7(K + D + J) − 10R,

since q = 9 − 2a. Thus a = 0 and K is even and at most four. At most
D + K/2 ≤ 5 two-step paths lead to other cubics, since each extra path to
a repeated endpoint costs at least two units of K. If F = 4n − 2m is the
number of cubics and t_y counts cubic neighbors of a quartic y, then
Σ t_y = 3F and Σ t_y(t_y − 1) ≤ 5F. Cauchy–Schwarz gives 9F ≤ 8(n − F),
so n is 26, 27 or 28.

### Eliminating two squares at a cubic root

Assume K = 4. Exactly two parents in B are shared, each incident with
two branches. They have 4 − J contacts into H counted with multiplicity,
so L ≥ 4 − J by the vertex charge. The budget above forces D = J = R = 0.
There are seven parents in B, h = n − 11 vertices in H, 19 contacts from
B into H and t = m − 31 edges of H. The charge budget left is at most
nine. There is at most one vertex of H with p ≥ 3. No vertex can have
b = 0 since it would need at least three different such neighbors.

Call a vertex of H a single if it has just one contact and that contact
is private. There are at least h − (19 − h) − 4 = 2h − 23 singles. They
form an independent set. Their total internal degree is at least
3(2h − 23) − (F − 1). Subtract this bound from t to obtain

    103 − m − 2n ≥ 0.

Thus n = 26 and the slack is at most one. A further single would cost
three units. Equality in the lower bound on the **number** of singles
therefore holds. There are seven singles, four vertices with a sole
shared contact, and four vertices with two private contacts. Call the
last eight vertices doubles, counting the branches reached with
multiplicity. The number of edges between doubles plus the number of
cubic doubles is exactly the slack. In particular every double has a
single neighbor, since its internal degree is at least one and a
degree-one double is cubic and leaves no slack for a double edge.
So each double reaches two different branches.

Index singles by their branch and doubles by their missing branch.
Every edge between a single and a double has matching indices. There
is at most one other edge, between doubles.

If the two shared parents miss different branches, pick a child of
each outside the possible double edge. This is possible since each
parent has two different children, and a double edge between the two
index groups has only one end in either. If both ends lie in one group,
there is no connection at all between the groups in H, so any child
with a single neighbor will do. For each chosen child take an edge to
a single. Between these two edges there is no distance-at-most-two
route in H. Any such route would have to traverse the unique crossing
edge, with at least one further step on either side. Nor do the two
edges have a common parent in B. Their shared parents differ and the
singles use different private branches. This violates the endpoint test.

If both shared parents miss the same branch, consider the two other
branches i. Each has just one private parent and therefore three private
contacts. Let q_i count the two-private-contact doubles missing i.
The four such doubles use 4 − q_i contacts there. Hence the number
of singles of index i is q_i − 1. If q_i = 1 the one double would have
no single neighbor, so q_i ≥ 2 on both branches. As there are just four
two-private-contact doubles, both q_i equal two. Each of the four then
has at most one single neighbor and needs either a cubic mark or an
incident double edge. One unit of slack can cover at most two such
vertices. This finishes the contradiction and proves the proposition.

### Background and scope

The question goes back to P. Erdős, *Problems and results in combinatorial
analysis and graph theory*, Discrete Mathematics 72 (1988), 81–92,
[section 1, p. 81](https://users.renyi.hu/~p_erdos/1988-27.pdf#page=1).
For the line-graph convention and the weighted-layer method, see
[Cambie, Cames van Batenburg, de Joannis de Verclos and Kang](https://arxiv.org/pdf/2103.11898),
pp. 1 and 7. The weights and the general structure of the searches build
on the earlier 52–53 analysis and the
[earlier research notes](https://github.com/Caleshu/math-conjectures/tree/24871da453b402f57bfcee363a518a2442222a6c/ResearchNotes/Erdos934).
No claim of priority, formal verification or peer review is made.
