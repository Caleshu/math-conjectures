# Bounded pieces in any order, with at least three through paths

Private draft for Erdős #64, 13 December 2026. This strengthens [the periodic strip argument](periodic-strips.md). The proof below does not assume a bound on the period or even that the word of pieces is periodic.

**Theorem.** Fix \(k\ge3\) and a finite collection of finite connected simple tiles. A tile carries \(k\) left half-edges and \(k\) right half-edges. Every vertex has degree three including the half-edges. Suppose that

* the tile contains \(k\) vertex-disjoint paths joining the left ends to the right ends in some permutation, with paths of length zero allowed,
* each internal bridge has at least one half-edge on each side.

Join any sequence of tiles in a line by arbitrary bijections from each right interface to the next left interface. There is a constant \(M\) depending only on the collection such that every chain of at least \(M\) tiles has a power-of-two cycle. Only edges within the chain are needed. In particular every sufficiently long ring contains such a cycle, and fixing an upper bound on tile order and on interface size gives a uniform bound over all collections satisfying the hypotheses.

The vertex-disjointness implies that the \(k\) left ends are at distinct vertices, and likewise the right ends. In the two-sided infinite graph every interface edge has a bypass through the two incident connected tiles and a different interface edge. An internal bridge of a tile also has a bypass. Indeed, some side of the tile, left or right, has half-edges in both components of the bridge deletion. Otherwise all left ends and all right ends would be separated by the bridge, impossible for \(k\ge2\) disjoint crossings. Use the neighboring connected tile on the indicated side for the bypass. Thus the infinite graph is bridgeless. It is also free of cut vertices by cubicity, since two components after deleting a cut vertex would each require at least two incident edges.

## 1. Recurrence

Assume there are arbitrarily long chains without power-of-two cycles. Choose in each tile a collection of the prescribed paths with minimum total number of vertices. They concatenate into \(k\) disjoint paths called rails, labeled \(1,\dots,k\) from left to right through the chain. Encode tile types, path choices, rail labels and interface bijections in a finite alphabet. By centering longer and longer chains and passing to a subsequence constant on every fixed finite interval, obtain a two-sided infinite word with consistent rail labels and no power-of-two cycle. A finite cycle would occur in a finite interval. Each rail is a doubly infinite path through one segment of each tile.

We may require that every finite word that occurs does so with bounded gaps, the bound depending on the word. Here are the compactness details. Start with the closed shift-invariant set of all words satisfying the finite consistency and avoidance conditions. Enumerate all possible finite words and at each step forbid the next word everywhere if that leaves a nonempty closed shift-invariant set. The nested intersection is nonempty by the same diagonal subsequence argument. It has no smaller nonempty closed shift-invariant subset. Indeed, a proper such subset would omit some finite word occurring in the intersection, yet omitting it would have been feasible when it was considered. Any word in the intersection is uniformly recurrent. If a finite pattern had arbitrarily long gaps, shifting to their centers and passing to a limit would give a word omitting that pattern, a contradiction.

The arithmetic argument in Sections 2 and 3 works for any uniformly recurrent annotation of the rails by tile-local choices, even if the linkage is not of minimum size. We will need this flexibility for a change of paths in Section 4.

## 2. Two rails

For \(i\ne j\), a cap is a finite path joining \(R_i,R_j\) with interior off both. A detour on \(R_i\) is a finite path between two distinct vertices of \(R_i\) with interior avoiding both rails. Its signed increment is its length minus the rail distance replaced. Define \(g_{ij}=g_{ji}\) to be the gcd of all increments on either of these two rails, initially allowing zero if they are all zero. Choose integer coordinates \(x_i\) on each rail increasing by one along each edge from left to right.

First consider a path \(P\) of length \(c\) from \(R_i\) to a third rail \(R_l\) with interior off all rails. Take three far-apart occurrences of the same pattern from left to right. At occurrence \(s\), write \(x_i(s),x_l(s)\) for the respective coordinates of the ends of the copy of \(P\), and \(u_s=x_l(s)-x_i(s)\). For any \(s<t\) among these occurrences, go from \(R_i\) along the first copy, then along \(R_l\), and back by the second copy. This is a detour avoiding \(R_j\) of increment
\[
 \Delta_{st}=2c+u_t-u_s.
\]
Since \(\Delta_{12}+\Delta_{23}-\Delta_{13}=2c\), we have
\[
 g_{ij}\mid 2c. \tag{1}
\]
Such a path exists from at least one of \(R_i,R_j\) to a rail outside this pair, because the tile is connected and \(k\ge3\). Follow a path from the pair to an outside rail, taking just the part between the last contact with the pair and the first outside contact. Consequently \(g_{ij}>0\) for every pair.

We claim that for any cap of length \(c\) between \(R_i\) and \(R_j\),
\[
 \text{every sufficiently large }t\equiv2c\pmod{g_{ij}}
 \text{ is the length of a simple cycle}. \tag{2}
\]
Here and below a particular cap or detour is specified by a finite interval of annotated tiles and a choice of vertices and edges inside it. It can be copied wherever that interval recurs.

For the proof, put \(g=g_{ij}\). We can choose occurrences of the cap with bounded gaps for which the sum of the two endpoint coordinates has a fixed residue modulo \(g\). Indeed extend the finite alphabet by the two rail coordinates modulo \(g\) at the left end of each tile. They advance by the segment length plus one. In this finite extension take a minimal nonempty closed shift-invariant set by the procedure of Section 1, requiring that its projection belong to the minimal set there. The projection is closed by compactness and shift-invariant, hence equals the original minimal set. In particular all the original patterns, including all needed detours, still occur in the extension. Fix any occurrence of the cap there, with its coordinate labels, and use recurrence of this extended pattern. We may argue in this extension since it too has no power-of-two cycle. All gcds agree because the finite patterns agree.

Hold the left cap fixed. For far-right occurrences of the extended cap, joining the two caps along the rails gives baseline lengths
\[
 B=2c+\text{increase in the sum of the endpoint coordinates}.
\]
They tend to infinity, have bounded gaps, say at most \(K\), and all are \(2c\) modulo \(g\). The order and gap assertions follow from strict progress along each rail between copies of the same pattern, bounded tile size, and recurrence.

Choose finitely many signed increments generating the gcd \(g\). After multiplying all by a common sign \(\sigma\in\{1,-1\}\), some resulting generator \(h\) is positive. Nonnegative sums of the signed generators after this change of sign include every sufficiently large positive multiple of \(g\). Indeed, take a nonnegative combination for each residue in the subgroup they generate modulo \(h\), possible because it is a finite group, and then add copies of \(h\). Let \(F\) be a threshold for this assertion.

For a sufficiently large target \(t\equiv2c\pmod g\), choose a baseline \(B\) with
\[
 F\le\sigma(t-B)\le F+K.
\]
The bounded gaps allow this on either side of \(t\). Then \(t-B\) is a sum of a bounded number of the original increments, since there are only finitely many possible differences in this range. Place these detours at disjoint occurrences of the prescribed finite intervals strictly between the caps. This is possible by bounded gaps of their occurrences and the growing separation of the caps. Each detour avoids both rails except at the two ends on its own rail. Consequently the result is a simple cycle of length \(t\), proving (2).

It follows that
\[
 g_{ij}\ge3,\qquad c=2^h\text{ for a cap }\Longrightarrow 2^{h+2}\mid g_{ij}. \tag{3}
\]
Indeed, \(g=1,2\) would give arbitrarily large powers in (2). For the second assertion, if the power of two dividing \(g\) divided \(2c\), then arbitrarily large powers would be congruent to \(2c\) modulo \(g\), by periodicity of powers of two modulo the odd part. Equations (1) and (3) immediately exclude a direct edge between distinct rails by taking the third rail as the avoided one.

## 3. Cyclic regions off the rails

For paths with the same two ends and with interiors off all the rails, the following divisibilities follow from the detour definition.

* If both ends lie on \(R_i\), their length difference is divisible by \(g_{ij}\) for any \(j\ne i\).
* If the ends lie on \(R_i,R_l\) with \(i\ne l\), their length difference is divisible by \(g_{ij}\) and \(g_{lj}\) for any \(j\notin\{i,l\}\). Indeed use either path at the start of the construction giving \(\Delta_{st}\), with the same distant copy of the first path for the return. Subtract, and then exchange \(i,l\).

Every interface edge is used by a rail. Thus each component \(Z\) off the rails is finite and lies inside one tile. Its outside neighbors \(T\) lie on the rails and there are at least two of them since the infinite strip has no cut vertex. All these terminals have degree one in the graph on \(Z\cup T\) using only the edges incident to \(Z\).

If \(Z\) contains a cycle, apply the last section of the [marked path lemma](marked-paths.md) starting at any prescribed terminal on \(R_i\). This application uses only the finite graph on \(Z\cup T\) and absence of a cut vertex in the ambient graph. Since the terminals have degree one there, all four paths have interiors off all rails. Their two length differences are \(d,d+2\) for some integer \(d\), and their respective other ends lie on rails \(R_a,R_b\).

If \(i,a,b\) are distinct, both differences are divisible by \(g_{ab}\), since each of the two different ending rails can be used for its detour with the other one avoided. If just two labels \(i,l\) occur, choose \(j\notin\{i,l\}\) and both differences are divisible by \(g_{ij}\). If only \(i\) occurs, choose any \(j\ne i\). In each case a gcd of at least three divides two. Hence every remaining component is a tree.

## 4. Finishing in a tree component

There can be no chord between two vertices on a rail. It would be in one tile and could replace a longer part of the chosen linkage there, contrary to its minimality. No edge joins distinct rails by Section 2. Cubicity therefore gives a nonempty component \(Z\) off the rails.

At a vertex \(m\) of degree at most one in this finite tree choose two neighbors \(p,q\) on the rails. They cannot be on one rail. Otherwise their distance on it is at most two by the minimum linkage size, since the path through \(m\) has length two. Distance two gives a 4-cycle, and distance one gives a detour of increment one. Thus \(p\in R_i,q\in R_j\) for distinct \(i,j\).

Follow the third edge from \(m\) through the tree to any rail vertex \(w\), stopping on first contact. This is possible by finiteness and cubicity, and \(w\) differs from \(p,q\), each of which already has its single off-rail edge.

If \(w\in R_i\), replace the segment between \(p,w\) by the path through \(m\). This change lies in a single tile. Make it at every occurrence of the same annotated tile, keeping the same entry and exit labels. The resulting rail annotation is uniformly recurrent, because it is a letter-by-letter transformation of a uniformly recurrent word. For Sections 1 and 2 one may keep the old annotation as auxiliary data, so the underlying minimal set is unchanged up to this decoration. Now \(mq\) is an edge between distinct rails, which Section 2 excluded without using minimal linkage size. If \(w\in R_j\) interchange \(p,q\).

Finally suppose \(w\in R_l\) with \(l\notin\{i,j\}\). Write \(c\) for the length of the path from \(p\) through \(m\) to \(w\). The cap of length two from \(p\) to \(q\) gives \(8\mid g_{ij}\) by (3). By (1), \(g_{ij}\mid 2c\), so \(4\mid c\). The cap of length two used instead in (1) with \(R_l\) avoided gives \(g_{il}\mid4\). Now \(2c\equiv0\pmod{g_{il}}\), so all sufficiently large powers of two occur by (2) for \(R_i,R_l\). This is the last contradiction.

The proof is qualitative. It establishes a bound for fixed interface and tile size and does not compute that bound. It gives no reduction of an arbitrary graph to a chain of this kind.
