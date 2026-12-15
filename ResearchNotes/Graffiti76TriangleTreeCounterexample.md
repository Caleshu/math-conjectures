# Graffiti.pc Conjecture 76 is false

An 18-vertex connected subcubic graph has one triangle through each vertex and average degree \(23/9\), but its largest induced tree has only eight vertices. Moreover, the same construction gives an unbounded family of counterexamples. This is an AI-assisted proof note; no chronological priority is claimed.

## The conjecture

[DeLaVina, *Written on the Wall II*, Conjecture 76](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=45) asks whether
\[
\operatorname{tree}(G)\ \ge\
\frac{\#\{v:T(v)=\max_w T(w)\}}{\lfloor 2|E(G)|/|V(G)|\rfloor}
\]
for every simple connected graph with at least two vertices. Here \(T(v)\) is the number of triangles containing \(v\), and \(\operatorname{tree}(G)\) is the largest order of an induced tree. The [current catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) credits Shreyansh Agarwal with an earlier disproof, submitted November 23, 2026, using a triangle-free blow-up of a 5-cycle with pendant leaves. The construction here is independent and gives a smaller explicit witness and a 3-connected cubic family. The survey [*Lower bounds on the largest induced tree*](https://github.com/takumayellow/math-autoresearch/tree/main/papers/p0011_wowii_tree_lower_bounds) reports finite checks and related partial results.

## Construction and exact bound

For a tree \(H\) of maximum degree at most three, replace every vertex of \(H\) by a triangle. Replace each edge of \(H\) by one bridge between its endpoint triangles. At each triangle, assign the incident bridges to different vertices; this is possible since the degree in \(H\) is at most three. Let \(G_H\) denote the new graph and let \(B=|V(H)|\). If \(B\ge2\), it has \(3B\) vertices and \(4B-1\) edges, so its floor average degree is two. Bridges are in no triangles, hence \(T(v)=1\) for every vertex.

The largest induced tree of \(G_H\) has exactly \(2(\operatorname{diam}(H)+1)\) vertices:

- An induced tree uses at most two vertices in each triangle. If it meets several triangles, the triangles it meets form a connected subtree of \(H\), and every edge of this subtree must be represented by its bridge. Since bridges use distinct vertices in each triangle, that subtree has maximum degree at most two and is a path. It therefore has at most \(\operatorname{diam}(H)+1\) vertices.
- On a longest path in \(H\), take both bridge endpoints in each interior triangle and take the bridge endpoint and one other vertex in each endpoint triangle. The induced subgraph alternates edges inside triangles with bridges and is itself a path of the stated order.

For an explicit example, let \(H\) be the six-vertex tree made by joining two degree-three vertices, each with two additional leaf neighbors. Its diameter is three. Thus \(G_H\) has 18 vertices, 23 edges and \(\operatorname{tree}(G_H)=8\), whereas the claimed lower bound is \(18/2=9\).

One adjacency certificate, with vertices numbered 0 through 17, is six triangles on consecutive triples and the additional edges
\[
(0,3),\ (1,6),\ (2,9),\ (4,12),\ (5,15).
\]
The vertices \(7,6,1,0,3,4,12,13\), in that order, give an induced path. A [standalone exact checker](Graffiti76TriangleTreeCounterexample.py) independently enumerated all \(\binom{18}{9}=48{,}620\) nine-vertex subsets and confirmed none induces a tree. The structural argument proves the upper bound without enumeration.

## Unbounded failure

Take \(H\) to be the complete rooted binary tree of height \(h\ge2\). Then \(B=2^{h+1}-1\) and \(\operatorname{diam}(H)=2h\), so the induced-tree number is \(4h+2\) while the proposed lower bound is \(3(2^{h+1}-1)/2\). The ratio tends to zero. In particular no fixed positive multiple of the proposed lower bound is valid even for connected subcubic graphs in which every vertex is in exactly one triangle.

## The failure persists in cubic graphs

The triangle replacement also works when the base \(H\) is a connected cubic graph. The resulting graph is cubic and its only triangles are the replacement triangles: the between-triangle edges form a matching. Every induced tree still meets at most two vertices in each triangle. Contract the nonempty intersections of an induced tree with the triangles; each intersection is connected, so the quotient is a tree of maximum degree two, and hence is a path in \(H\). In particular \(\operatorname{tree}(G_H)\le 2P(H)\), where \(P(H)\) is the maximum order of a simple path of \(H\), not necessarily induced.

Build \(H_h\) as follows. Start with a rooted tree of depth \(h\) in which the root has three children, every other nonleaf has two children, and all leaves are at depth \(h\). Replace each leaf with a copy of \(K_4\) with one edge subdivided once, attaching the former parent to the subdivision vertex. This gives a simple connected cubic graph. It has \(B=18\cdot 2^{h-1}-2\) vertices: there are \(3\cdot2^{h-1}\) five-vertex terminal gadgets and \(3\cdot2^{h-1}-2\) other vertices. Every gadget attaches by a bridge. Thus a simple path can visit at most two terminal gadgets (one at each end) and at most \(2h-1\) vertices outside them, giving \(P(H_h)\le 2h+9\).

The cubic triangle replacement \(G_{H_h}\) has degree three and one triangle at every vertex, so the conjecture predicts \(\operatorname{tree}(G_{H_h})\ge B\). Instead \(\operatorname{tree}(G_{H_h})\le4h+18\). Already at \(h=2\), the 102-vertex cubic graph gives at most 26 against the claimed lower bound of 34, and the ratio again tends to zero.

## Even 3-connected cubic graphs have an unbounded gap

For a simple connected cubic base graph \(H\), the preceding upper bound is in fact an identity: \(\operatorname{tree}(G_H)=2P(H)\). To see the reverse inequality, lift a longest path of \(H\). In each interior triangle select the two ports corresponding to the preceding and following path edges. In each end triangle select its path port and one of its two unused ports. All selected ports in interior triangles already belong to path edges. The only possible extra edge between selected vertices in different triangles would thus join the two unused ports selected at the ends. A simple base graph has at most one edge between those ends, and one can avoid selecting its port at one end. The selected vertices therefore induce a path of order \(2P(H)\).

If \(H\) is 3-connected, then \(G_H\) is 3-connected as well. Deleting at most two vertices leaves each replacement triangle nonempty and connected, and removes at most two intertriangle edges because each vertex has exactly one such edge. The quotient of the surviving triangles remains connected by the 3-edge-connectivity of \(H\).

Apply the triangle replacement to the [Bondy–Simonovits family of 3-connected cubic graphs](https://doi.org/10.4153/CJM-1980-076-2). [Király and Péterfalvi, §3](https://egres.elte.hu/tr/egres-11-07.pdf#page=7) give the longest-path bound \(P(H)=O(|V(H)|^{\log_9 8})\) for that family. For these \(G_H\), the right side of Conjecture 76 is \(|V(H)|\), while the left side is \(2P(H)=o(|V(H)|)\). Thus the ratio tends to zero even with 3-connectivity and cubic regularity, and with each vertex in exactly one triangle.
