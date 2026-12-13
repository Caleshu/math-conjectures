# Two path adjustments in a block

Private draft, 13 December 2026. This lemma is used in the expansion argument for Erdős #64. A difference of path lengths is signed. The two paths in a comparison have the same ends. The starting point is prescribed. The other end may change between comparisons.

**Lemma.** Let \(B\) be a finite simple 2-vertex-connected graph on at least three vertices. Mark a set \(P\) of at least two vertices, with every unmarked vertex having degree at least three. Fix any \(s\in P\). Then some integer \(d\) and four simple paths \(A_0,A_1,B_0,B_1\) in \(B\) have the following properties.

* Both \(A\) paths start at \(s\) and end at a common mark other than \(s\). Both \(B\) paths start at \(s\) and end at a common mark other than \(s\), possibly different from the first ending mark.
* Their length differences are \(|A_1|-|A_0|=d\) and \(|B_1|-|B_0|=d+2\), where lengths count edges.

The paths may run through other marked vertices. No disjointness between different paths is required. The construction uses the nonseparating induced cycle fact proved in Section 1 of [the modular note](modular-obstruction.md), a theorem of Tutte. See [Cheriyan and Maheshwari](https://www.sciencedirect.com/science/article/pii/0196677488900156) for an algorithmic treatment.

## An unmarked region separated by two vertices

Suppose some distinct \(a,b\) in \(B\) have a nonempty component \(X\) of \(B-\{a,b\}\) disjoint from \(P\). Choose such a triple with \(|X|\) least. This case always occurs when \(|P|=2\), by deleting the marked pair.

Let \(F\) be the graph induced by \(X\cup\{a,b\}\), with the edge \(ab\) added if needed. It has at least four vertices since each vertex of \(X\) has degree at least three, and each of \(a,b\) has a neighbor in \(X\) by 2-connectivity. The graph \(F\) is 2-connected. Paths in \(B\) between vertices of \(F\) avoiding one specified vertex of \(F\) can have any excursion outside \(F\) replaced by the edge \(ab\). Also \(F\) has no separating pair. If a pair separates it, the surviving members of \(\{a,b\}\) are together by the edge \(ab\). They cannot both be deleted in a separation since \(X\) is connected. A separated component away from them is a nonempty proper subset of \(X\), and would be such a component in \(B\) as well, contradicting minimality.

Choose an edge from \(a\) into \(X\). By 3-connectivity of \(F\), it lies on an induced cycle \(C\) avoiding \(b\) with \(F-V(C)\) connected. Choose consecutive vertices \(v,w\) of \(C-a\). They each have a neighbor off \(C\) by the degree condition and inducedness. Thus \(b\) can reach \(v\), and separately \(w\), by paths otherwise off \(C\). Combine each such path with either arc of \(C\) to \(a\). All these paths avoid the possibly added edge \(ab\), since they leave \(b\) outside \(C\) or go directly to their specified vertex on \(C-a\). In a fixed direction around \(C\) from \(a\) the distances to \(v,w\) are consecutive. Hence the two differences between arc lengths, taken in the same order, differ by exactly two.

To extend these comparisons to marked ends, there are two vertex-disjoint paths in \(B-X\) from \(\{a,b\}\) to \(s\) and one other fixed member of \(P\), allowing paths of length zero. Indeed, deleting any one vertex leaves at least one source and one of these two chosen marks. In the connected remainder of \(B\), follow a path between them starting at the last source it visits. This final part avoids \(X\) since a passage through \(X\) would have to end at a source. Now apply vertex Menger. Attaching these two fixed paths proves the lemma in this case.

## No such region

Here \(|P|\ge3\). Adjoin a new vertex \(r\) adjacent to all of \(P\) to make a graph \(J\). It is 3-connected. A separation deleting \(r\) and at most one other vertex is excluded by 2-connectivity of \(B\). A separation by at most two vertices of \(B\) would give an unmarked component in \(B\) after the deletion, contrary to the present case and 2-connectivity.

In \(J\) choose a nonseparating induced cycle \(C\) through an edge of \(B\) incident with \(s\), avoiding \(r\). Every vertex on \(C\) can be reached from \(r\) by a path meeting \(C\) only at that vertex, because \(J-V(C)\) is connected and every vertex of \(J\) has degree at least three.

Choose two consecutive vertices \(v,w\) on \(C-s\). For \(v\), take such a path from \(r\) to \(v\) and remove \(r\). Its new endpoint is a mark other than \(s\) since the path avoided \(s\). Attach either arc of \(C\) from \(s\) to \(v\). Repeat at \(w\). As before, in a fixed direction around \(C\) from \(s\) the distances to \(v,w\) are consecutive, giving the desired two comparisons. This proves the lemma.

## Passing from a cyclic region to its external neighbors

Suppose \(K\) is a finite simple 2-connected graph and \(Z\) a connected set containing a cycle, with \(T=N_K(Z)\setminus Z\) and \(|T|\ge2\). Assume that all vertices of \(Z\) have degree at least three in \(K\). Then the same conclusion holds for paths inside \(K[Z\cup T]\) with ends in \(T\), for any prescribed starting terminal \(s\in T\).

Take the graph \(H\) on \(Z\cup T\) consisting of all edges incident with \(Z\) in this induced graph. Let \(B\) be any 2-connected block of \(H\) containing a cycle. Each component off \(B\) in \(H\) attaches to exactly one vertex of \(B\), since attachment to two would enlarge the block. Project each terminal of \(T\) to itself if it belongs to \(B\), or to that attachment otherwise. Write \(P\) for the projected set. Each component off \(B\) contains a terminal, since otherwise its attachment would be a cut vertex of \(K\). There are at least two projections, as a sole projected vertex would separate the other vertices of \(B\) from the rest of \(K\). Each unmarked vertex of \(B\) therefore belongs to \(Z\) and has all its neighbors in \(B\), so has degree at least three there.

Apply the lemma in \(B\) with the projection of \(s\) as the starting mark. From each projected mark fix a path to one of the terminals projecting there, meeting the block only at that mark. Use the path to \(s\) itself at its projection. These paths are disjoint for different marks. Extending each comparison gives the result. Other terminals lying on the constructed paths pose no problem when only the two specified terminal connections are used.

**Scope.** Two separate copies admitting the same \(d\) allow a net increment of two by comparing \(A_1\) in the first copy and \(B_0\) in the second with \(A_0\) in the first and \(B_1\) in the second. In a given copy the two comparisons need not have the same endpoint pair. Thus routing to selected marked vertices is a substantive additional requirement.
