# A four-vertex neighborhood obstruction for the nine-cycle case of Erdős #556

**Status: a structural restriction, not a solution of the Ramsey problem.** The target is to show that every three-edge-coloring of \(K_{33}\) contains a monochromatic \(C_9\), the first open odd case listed in [Radziszowski, *Small Ramsey Numbers*, §6.3.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS1/pdf#page=61). On 32 vertices the lower construction is four red \(K_8\)'s, with blue joining two pairs of cliques and green joining the cliques within each pair. Both blue and green are bipartite.

**Proposition.** In a three-coloring of \(K_{33}\) with no monochromatic \(C_9\), let \(B\) be any four vertices. If \(B\) has at least four common red neighbors, there are at most 15 vertices outside \(B\) with at least two red neighbors in \(B\). In particular, a red \(K_{16,4}\) with up to two missing cross-edges is impossible. Here “missing” means the edge is colored blue or green.

### Two-color ingredient

If the edges within a specified four-set \(H\) are deleted from \(K_{17}\), every two-coloring of the remaining edges has a monochromatic \(C_9\). Choose \(x_0\in H\) and keep it together with the 13 vertices outside \(H\). By [Nikiforov–Schelp, *Cycles and Stability*, Theorem 2](https://arxiv.org/pdf/math/0602627#page=2) with \(n=9\) and \(\beta=4/9\), the resulting \(K_{14}\), after deleting a vertex \(u\), splits into two red cliques of sizes between 5 and 8 and with all cross-edges blue, up to a color swap.

If \(x_0\) is in a clique, take it out. The remaining two core cliques have at least four vertices each, all outside \(H\). Every vertex outside the core has all its edges to the core present, and cannot have blue neighbors in both cliques: those neighbors are joined by an alternating blue path of length seven, which would complete a blue \(C_9\) through the outside vertex. Assign each outside vertex to a clique to which it is completely red. At least one enlarged clique has at least nine vertices. If its core has at least five, take nine vertices including at least five core vertices. The red core clique and red join give a red cycle through all nine by inserting the at most four outside vertices into distinct gaps of a cycle on the core vertices.

The only case left is that the enlarged clique has core size four, the other core has size eight, and all five outside vertices were assigned to the smaller one. In this case \(x_0\) was removed from the smaller original clique, and \(u\notin H\). If \(ux_0\) is red, use it and the complete red join between the four core vertices and the five outside vertices for a red \(C_9\). If it is blue and \(u\) has a blue neighbor in the large core, join that neighbor to \(x_0\) by a seven-edge blue path alternating between the two original cliques (avoiding \(u\)), and close through \(u\). Otherwise \(u\) and the large core give a red \(K_9\). This proves the ingredient; it also applies when the hole is smaller, by deleting more edges.

### Proof of the proposition

Otherwise take a set \(A\) of 16 vertices with at least two red neighbors each in \(B\), including four vertices red to all of \(B\). Call these four vertices universal into \(B\).

* Any two distinct vertices of \(A\) can be joined by alternating red paths of lengths six and eight: choose distinct first and last vertices of \(B\) adjacent to the respective endpoints, and use universal vertices internally. For length eight with both endpoints among the four designated universal vertices, only two designated universal vertices are left internally. In that case use any additional vertex of \(A\) between its two red neighbors in \(B\), put those two neighbors consecutively in the order of the four \(B\)-vertices, and fill the other two gaps with the available universal vertices. The endpoints have all their red edges to \(B\), so this order is unrestricted.
* Any \(a\in A\) and \(b\in B\) can be joined by an alternating red path of length seven: start with a red neighbor of \(a\) other than \(b\), traverse the two remaining \(B\)-vertices, end at \(b\), and fill the three internal \(A\)-positions with designated universal vertices other than \(a\).

The length-eight paths make \(A\) red-independent. Put \(X=V(K_{33})\setminus(A\cup B)\). Each \(x\in X\) has some red neighbor \(a\in A\), since otherwise \(A\cup\{x\}\) contradicts the two-color ingredient. It cannot have a red neighbor in \(B\), by the length-seven paths. If \(xy\) is a red edge within \(X\), a length-six path between distinct red contacts of \(x\) and \(y\) in \(A\) gives a red \(C_9\). The only alternative is that both red neighborhoods on \(A\) equal the same singleton \(\{a\}\). But then \((A\setminus\{a\})\cup\{x,y\}\) has only one red edge, again contradicting the two-color ingredient. Thus all red edges on the 17 vertices of \(B\cup X\) lie within \(B\), a final application of that ingredient.

The two-defect corollary holds because all 16 vertices on the larger shore retain at least two cross-neighbors, and at least 14 of them retain all four.

**Remaining gap.** The proposition neither forces such a four-set in a hypothetical counterexample nor handles colorings that avoid it. The unrestricted \(K_{33}\) claim remains open. The note uses a hand proof; the path cases were also independently checked with all \(11^2\) ordered pairs of endpoint masks of size at least two (including the full mask).

### Additional necessary conditions

**Sparse deletions (computer-assisted).** A two-coloring of $K_{17}-H$ contains a monochromatic $C_9$ whenever $\Delta(H)\le 2$ and $H$ has a vertex cover of size at most three. Hence no color can induce such a graph $H$ on 17 vertices of a counterexample.

Remove a vertex cover of size three (padding it if needed). On the clean $K_{14}$, apply Nikiforov–Schelp Theorem 2 with $n=9$, $\beta=4/9$. This leaves two red cliques of sizes $(5,8)$ or $(6,7)$ with a complete blue cut, and four exterior vertices. No exterior vertex can have a blue neighbor in both cliques, since a blue path of length seven between those neighbors closes through it. Assign it to a shore on which it has no blue neighbor, so it is red to all but its deleted edges there.

Some enlarged shore has at least nine vertices. Choose all $s$ vertices of its core and $9-s$ assigned vertices. The forbidden core-neighbor masks have sizes at most two, each core vertex occurs in at most two masks, and at most three masks are nonempty (the vertex discarded by Theorem 2 came from the clean $K_{14}$). The following exhaustive check finds a red nine-cycle using only the core clique and the allowed cross-edges. It sorts the masks up to relabeling exterior vertices and starts every candidate cycle at core vertex zero.

~~~python
from itertools import combinations_with_replacement

for s, expected in [(5, 651), (6, 1703), (7, 435), (8, 37)]:
    choices = [m for m in range(1 << s) if m.bit_count() <= 2]
    count = 0
    for masks in combinations_with_replacement(choices, 9 - s):
        if sum(bool(m) for m in masks) > 3:
            continue
        if any(sum((m >> j) & 1 for m in masks) > 2 for j in range(s)):
            continue

        def edge(i, j):
            if i < s and j < s:
                return i != j
            if i >= s and j >= s:
                return False
            if i >= s:
                i, j = j, i
            return not (masks[j - s] & (1 << i))

        def cycle(last, seen):
            if seen == (1 << 9) - 1:
                return edge(last, 0)
            return any(not (seen & (1 << j)) and edge(last, j)
                       and cycle(j, seen | (1 << j)) for j in range(1, 9))

        assert cycle(0, 1), (s, masks)
        count += 1
    assert count == expected, (s, count)
    print(s, count)
~~~

**An independent 16-set (hand proof).** Suppose a set of 16 vertices has no green edges. Theorem 2 with $n=9$, $\beta=2/9$ leaves red cliques of sizes seven and eight with a complete blue cut after deleting a vertex $u$. The vertex $u$ has at most one red neighbor in the size-eight clique: a red Hamilton path between two red neighbors would close a red nine-cycle. Thus $u$ has a blue neighbor there and, by the length-seven path argument, has no blue neighbors in the other clique. It joins the size-seven clique entirely in red. The resulting two red eights have a blue cut except possibly one red edge.

Now take any vertex outside the 16-set. If it has blue neighbors in both shores, they can still be joined by a seven-edge blue path: if there is a missing blue edge, avoid its endpoint on a shore where that endpoint is not prescribed. The outside vertex consequently has no blue edges into at least one shore. It has at most one red edge there by the Hamilton-path argument, so at least seven green edges go into that shore. The 17 exterior vertices contribute at least 119 green edges to the cut. This does not force an independent 16-set to exist.

Following the [Faudree–Schelten–Schiermeyer proof for the seven-cycle case](https://bibliotekanauki.pl/articles/743391.pdf), a potential next step is to analyze the densest color, which has at least 176 edges. These restrictions do not yet eliminate every possible such color graph and two-color complement.

### Reduction to a large nonbipartite block

**Proposition.** In a $C_9$-free three-coloring of $K_{33}$, every bipartite block of any color has at most 24 vertices. Any color with at least 176 edges therefore has a nonbipartite 2-connected block on at least nine vertices.

First strengthen the two-color ingredient in two directions. In both cases start with a clean two-color $K_{14}$ on 17 vertices, apply Nikiforov–Schelp Theorem 2, and denote its exceptional vertex by $u$. The two remaining red cliques have sizes between 5 and 8 and a complete blue join. Each exterior vertex can be assigned to a shore to which it sends no blue edges, since blue neighbors on opposite shores would be joined by a blue path of length seven. One enlarged shore has at least nine vertices; keep its $s$ core vertices and $t=9-s$ assigned exterior vertices.

1. **Clean $K_{14}$ plus three vertices each missing at most one edge to it.** Order the chosen exterior vertices, with $u$ first if chosen, and insert them in the first $t$ consecutive gaps of a cyclic core ordering. Each of the first $t+1$ core slots forbids at most two vertices, from the incident insertions. For $s\ge6$, every slot has at least $s-2\ge t+1$ choices, so choose their distinct indices greedily; complete the core ordering freely. For $s=5$, all four outsiders are chosen and $u$ forbids none. Every slot has at least three choices; slots 1, 2, and 5 have at least four, and slot 1 has five. Hall's condition follows for every subset of slots, giving a red $C_9$.
2. **All edges within a five-set deleted, except the edge $xy$.** Use $x,y$ and the 12 ordinary vertices as the clean $K_{14}$. If the enlarged shore has $s\ge6$, it contains at least four ordinary core vertices, enough for the $t+1$ consecutive insertion positions. At $s=5$, freely insert if all core vertices are ordinary. If just one core vertex is a hole vertex, use the three gaps along an ordering of the four ordinary vertices for the outsiders other than $u$, then insert $u$ between the last ordinary vertex and the core hole vertex. That edge exists whether $u$ is ordinary or the other endpoint of $xy$. All edges used are red. If both $x,y$ lie in the size-five core, write its other vertices as $a,b,c$. All four exterior vertices were assigned there: an ordinary $u$ and the remaining hole vertices $w_1,w_2,w_3$. Each of the four has a blue neighbor in the other shore (eight ordinary vertices), or it forms a red $K_9$ there. If $uw_i$ were blue and they had distinct blue contacts in the large shore, a six-edge blue path between those contacts would complete a blue $C_9$ via $u,w_i$. Otherwise their only blue contact is the same single vertex, and both have red edges to the other seven vertices of the large clique. Insert both in distinct gaps on a cycle of those seven vertices for a red $C_9$. Thus all $uw_i$ are red. The red cycle $a,x,y,u,w_1,b,w_2,c,w_3,a$ finishes the last case.

Now let $B$ be a bipartite block in green. Each connected component outside $B$ has green contacts with at most one vertex of $B$, by maximality of the block (a path between different contacts would extend it). A spanning bipartite green graph would have a green-independent 17-set, impossible. A shore of size at least 16 in a proper block is also impossible: use a green-independent 16-set in that shore and an exterior vertex, contradicting the independent 16-set restriction above since that vertex has at most one green contact in the entire block. Thus $B$ has at most 30 vertices. If a shore had at least 14, use 14 vertices of that shore and three exterior vertices, contradicting ingredient 1. Thus both shores have size at most 13.

* For order 26, the shores are 13+13. Of the seven outside vertices, at least four have no green contacts to the same shore (each misses at least one shore). That gives a 17-set with all green edges in a four-vertex hole, impossible.
* For order 25, the shores are 13+12. Let $X$ be the outsiders with green contact to the larger shore and $Y$ the rest. The four-hole ingredient gives $|Y|\le3$, and thus $|X|\ge5$. No $X$ vertex sends green edges to the smaller shore. Any five vertices in $X$ must form a green clique, since any absent green edge would give ingredient 2 on those five and the 12 smaller-shore vertices (retain only that non-green edge among the five). Thus $X$ is a green clique attached to one common vertex $p$ of the larger shore. If all $X$–$Y$ edges are green, take a green cycle on $X\cup\{p\}$ and insert the vertices of $Y$ into distinct $X$–$X$ gaps. This is a green $C_9$ since $|X|+|Y|=8$ and $|X|-1\ge|Y|$. Otherwise choose a non-green $X$–$Y$ edge and extend its endpoints to a five-set using three additional vertices of $X$. That five-set has no green contacts to the 12 larger-shore vertices other than $p$, and ingredient 2 applies again.

Finally assume all nonbipartite green blocks have size at most eight. A block of size $b$ contributes at most $f(b)=\lfloor b^2/4\rfloor$ edges for $9\le b\le24$, and at most $\binom b2$ for $2\le b\le8$. Across all blocks including bridges, $\sum(b-1)\le32$. With unused units allowed (or padded by bridge units), the maximum accounting bound is $D(32)=175$, from the recurrence $D(0)=0$, $D(s)=\max_{2\le b\le\min(24,s+1)}(f(b)+D(s-b+1))$. For reproduction:

~~~python
d = [0]
for s in range(1, 33):
    d.append(max((b*(b-1)//2 if b <= 8 else b*b//4) + d[s-b+1]
                 for b in range(2, min(24, s+1) + 1)))
assert d[32] == 175
~~~

The densest color has at least $528/3=176$ edges, proving the reduction. The remaining case is a densest color with a nonbipartite block of order at least nine; no claimed solution of that case follows.
