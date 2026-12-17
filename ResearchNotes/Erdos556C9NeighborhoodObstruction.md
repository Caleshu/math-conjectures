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

### Sharper reduction: a short odd cycle and a long cycle in one large block

In a hypothetical counterexample, every color with at least 176 edges has exactly one block of order at least 26. This block is nonbipartite and contains a cycle of length 3, 5 or 7 as well as a cycle of length at least 14 (at least 15 if the block has fewer than 33 vertices). Smaller nonbipartite blocks are not excluded.

**Order.** By [Brandt's short-cycle theorem](https://doi.org/10.1016/S0166-218X(97)00032-2), a nonbipartite $C_9$-free block of order $b\ge9$ and more than $(b-1)^2/4+1$ edges must have circumference at most eight. In that case Kopylov's theorem (stated as Theorem 1.3 in [Füredi–Kostochka–Verstraëte](https://kostochk.web.illinois.edu/docs/2017/jctb16fv.pdf#page=3) with $k=9$) bounds its edge count by $\max(2b+7,4b-10)$. Thus for $9\le b\le25$ take the maximum of these and $\lfloor(b-1)^2/4\rfloor+1$ as the nonbipartite budget. Also allow $\lfloor b^2/4\rfloor$ for $b\le24$, the cutoff for bipartite blocks proved above; for $b\le8$ allow the complete graph. Substituting these budgets into the same recurrence gives 175 again:

~~~python
def budget(b):
    if b <= 8:
        return b*(b-1)//2
    return max(2*b+7, 4*b-10, (b-1)**2//4+1,
               b*b//4 if b <= 24 else 0)

d = [0]
for s in range(1, 33):
    d.append(max(budget(b)+d[s-b+1] for b in range(2, min(25,s+1)+1)))
assert d[32] == 175
~~~

Consequently there is a block of order $b\ge26$; two cannot fit into the 32-unit budget. All other blocks together have at most $\binom{34-b}{2}$ edges, since their total budget is at most $33-b$ and $\binom{r+1}{2}$ is superadditive in the budget $r$. For $b=26$ through 33 the resulting lower bounds on edges in the large block are 148, 155, 161, 166, 170, 173, 175, 176.

**Short odd cycle.** Suppose the block's shortest odd cycle has length $\ell\ge11$. It has no chord. An outside vertex cannot have three neighbors on it: the gaps between successive neighbors are at least two (otherwise a triangle), and an odd gap plus the two edges to the outside vertex would make a shorter odd cycle. The outside graph is triangle-free, giving the edge bound $\ell+2(b-\ell)+\lfloor(b-\ell)^2/4\rfloor$. It decreases with $\ell$. At $\ell=11$, adding the other blocks' allowance gives, for $b=26$ through 33, respectively 125, 128, 132, 138, 145, 154, 164, 176.

Only equality at $b=33,\ell=11$ remains. Equality means two cycle contacts per outside vertex and, by the equality case of Mantel's theorem, a copy of $K_{11,11}$ on the outside. A contact pair for one vertex has cyclic distance two: the odd arc between its contacts must have length at least nine. Across opposite outside shores any two contacts must be at cyclic distance one or three. Coincidence would give a triangle using the cross-edge, and an even arc of length at most six would close the three-edge path through the two outside vertices to a shorter odd cycle. Label one contact pair $\{0,2\}$ modulo 11; the only compatible pairs across from it are $\{1,3\}$ and $\{10,1\}$. If both occur, the only pair compatible with both is $\{0,2\}$. Hence one shore uses a uniform pair and the other uses at most three cycle vertices overall (if that other shore is uniform, interchange roles and repeat the same pair check).

Take the uniform shore with five independent cycle vertices avoiding its contacts. Once those contacts are removed there is an isolated vertex and a path of order eight, so this independent 16-set exists. At least six cycle vertices have no outside neighbors in the block color. One lies outside the 16-set and has only two neighbors total, contradicting the seven-neighbor restriction for independent 16-sets. This rules out shortest odd cycle length at least 11; length nine was forbidden already.

**Long cycle.** Apply [Füredi–Kostochka–Verstraëte, Theorem 1.4](https://kostochk.web.illinois.edu/docs/2017/jctb16fv.pdf#page=3). For $26\le b\le32$, use $k=15,t=7$ (so $b\ge3t$). If the circumference is below 15, either the edge count is at most $h(b,15,6)=6b-18$, strictly below every corresponding lower bound above, or the block is a subgraph of $H_{b,15,7}$. The latter has an independent set of size $b-8\ge18$, contradicting the two-color forcing on 17 vertices.

For $b=33$, use $k=14,t=6$. The numerical bound $h(33,14,5)=156$ is below 176. The exceptional structure leaves an induced star forest on $m\ge27$ vertices upon deleting at most six. If its independence number $a$ is at least 17, this is impossible. Otherwise $14\le a\le16$. The forest has $m-a$ nontrivial stars, and at least $2(m-a)-a\ge6$ of them consist of a single edge: every other nontrivial star contributes at least two independent vertices. Add the missing endpoints of $17-a\le3$ isolated edges to a maximum independent set. The resulting 17-set induces only a matching of at most three edges in the block color, ruled out by the sparse-deletion lemma above. The spanning block therefore has circumference at least 14 (and at least 15 at 181 or more edges, using $k=15$).

These are necessary conditions for a counterexample, not a proof that the short and long cycles force a nine-cycle.

### The seven-cycle branch has a bipartite remainder

Suppose the large block in a color of at least 176 edges has no triangle or five-cycle. By the preceding reduction, its shortest odd cycle has length seven. Let $C$ be any of its seven-cycles, write $b$ for the order of the block, and write $F$ for the graph left after deleting $C$, with $m=b-7$. Then $b\in\{32,33\}$ and $F$ is bipartite. At most $b-31$ vertices of $F$ have two neighbors on $C$.

The cycle is chordless, as a chord would yield a shorter odd cycle. An outside vertex has at most two cycle contacts by the same odd-gap argument as above. Two contacts must have cyclic distance two: distance one or three gives a triangle or a five-cycle. Across an edge of $F$, any contacts of its two ends must be at cyclic distance three; distances zero, one, and two close a cycle of length three, nine, and five, respectively. For an outside path of length two, its endpoint contacts must have distance zero or three, since distance one gives a five-cycle and distance two gives a nine-cycle. Modulo seven no cycle vertex is at distance three from both 0 and 2, nor at distance in $\{0,3\}$ from both. Thus a two-contact vertex only sees zero-contact vertices in $F$ and does not share a neighbor of $F$ with any other contact-bearing vertex.

If $t,o,z$ are the numbers of vertices having two, one, and zero contacts, there are at most $z$ edges of $F$ incident with the first group. Mantel's theorem on the other $m-t$ vertices gives the block edge bound
$$7+2t+o+z+\lfloor(m-t)^2/4\rfloor=7+m+t+\lfloor(m-t)^2/4\rfloor.$$
Comparing with the earlier lower bound $L(b)=176-\binom{34-b}{2}$ leaves the following possibilities:
 
~~~python
for b, expected in [(26, []), (27, []), (28, []), (29, []), (30, []),
                    (31, [0]), (32, [0,1]), (33, [0,1,2])]:
    m = b - 7
    L = 176 - (34-b)*(33-b)//2
    assert [t for t in range(m+1) if 7+m+t+(m-t)**2//4 >= L] == expected
~~~

At $b=31,32,33$, subtracting at most $7+m+t$ from $L(b)$ gives $e(F)\ge142,142,141$, respectively. If $F$ were nonbipartite, its shortest odd cycle would have length $\ell\ge7$. That cycle is chordless, each outside vertex has at most two contacts by the odd-gap argument, and the outside graph is triangle-free. Thus $e(F)\le\ell+2(m-\ell)+\lfloor(m-\ell)^2/4\rfloor$, largest at $\ell=7$. This gives 113, 124, or 135, respectively, a contradiction.

Finally, an edge of $F$ between two one-contact vertices cannot lie in a four-cycle of $F$: the alternate three-edge path, two contact edges, and the length-four arc between the contacts on $C$ would give a nine-cycle. At $b=31$, $F$ is bipartite on 24 vertices with at least 142 edges, so each shore has size between 11 and 13 and at most two cross-edges are missing. Every edge lies in a four-cycle: each endpoint has at least eight other neighbors, so a cross-edge joins two of those alternative neighbors. Hence every cross pair of one-contact vertices is missing. If both shores have one-contact vertices, the product of their counts is at most two and their total at most three; if only one shore has them, there are at most 13. With $t=0$, this gives at most $7+144+13=164$ block edges, contradicting $L(31)=173$.

The seven-cycle branch now has bipartite remainders on 25 or 26 vertices. Neither these two orders nor the triangle and pentagon branches are settled by this argument.

### Neither remaining seven-cycle shape is possible

**Conclusion.** In a hypothetical counterexample, the large block of every color with at least 176 edges contains a triangle or a five-cycle. This closes the shortest-odd-cycle-seven branch, not the nine-cycle Ramsey problem.

Suppose the block color is red and its shortest odd cycle $C$ has length seven. Use the notation of the preceding section. Delete the $t$ two-contact vertices from $F$ to give $H$, with inherited bipartition of sizes $a\ge p$. Each vertex of $H$ has at most one contact on $C$. The earlier bound of $z$ on the number of edges of $F$ incident with two-contact vertices gives $e(B)\le b+t+e(H)$. Therefore the triples $(b,t,h)$, with $h$ a lower bound on $e(H)$, are
$(32,0,143),(32,1,142),(33,0,143),(33,1,142),(33,2,141)$.

Let $D=ap-e(H)$. Using $a+p=b-7-t$ and $D\le ap-h$, the possible shore sizes satisfy
$$ D<3(p-2),\qquad D<p+2a-7. $$
The only possibilities with $a<13$ are $a=p=12$ and $t\ge1$, with $D\le3$. For completeness, the small integer check is:

~~~python
balanced = []
for b, t, h in [(32,0,143), (32,1,142), (33,0,143), (33,1,142), (33,2,141)]:
    n = b-7-t
    for p in range(1,n//2+1):
        a = n-p
        M = a*p-h
        if M < 0:
            continue
        assert M < min(3*(p-2), p+2*a-7)
        if a < 13:
            balanced.append((b,t,a,p,M))
assert balanced == [(32,1,12,12,2), (33,2,12,12,3)]
~~~

Call a vertex on the $a$-shore high if its degree in $H$ is at least three. Two high vertices $u,v$ with different contacts on $C$ cannot share a neighbor in $H$. Otherwise the length-two path forces their contacts to be at cyclic distance three. Any length-four path in $H$ between $u$ and $v$ then closes a red nine-cycle via the contacts and the length-three arc on $C$. If no such path exists, each other vertex $w$ on the shore must miss at least $\min(d_2,d_1-1)$ columns of $H$, where $d_1=d_H(u)\ge d_2=d_H(v)\ge3$. Indeed, $w$ either misses the entire neighborhood of $v$, or has a neighbor $y$ there and must miss every neighbor $x\ne y$ of $u$ (else $u,x,w,y,v$ is the required path). Counting misses in the rows of $u,v$ as well gives
$$
D\ge(p-d_1)+(p-d_2)+(a-2)(d_2-1)
\ge p+2a-7.
$$
The second inequality uses $d_1\le p$, $d_2\ge3$, and $a\ge3$. This contradicts the bound on $D$.

A row of degree at most two misses at least $p-2$ columns, so at most two rows on the large shore have low degree. If four distinct contacts occur there, choose one witness per contact. If $k\le2$ witnesses have low degree, the other $4-k$ have pairwise disjoint neighborhoods and therefore total degree at most $p$. The four chosen rows alone miss at least $4p-(p+2k)\ge3p-4>D$, a contradiction. Thus that shore contacts at most three cycle vertices.

If $a\ge13$, choose 13 vertices of this independent shore and four vertices of $C$ not contacted by it. The only red edges on this 17-set lie inside the four-set, contradicting the two-color ingredient at the start of the note. If $a=p=12$, then $D\le3$, so all vertices are high and every same-shore pair has a common neighbor. The no-shared-neighbor argument works on either shore, so each uses at most one contact. Since $t\ge1$, choose a shore containing a removed two-contact vertex and add it back to its 12 vertices in $H$. The resulting 13 vertices are still independent in $F$ and use at most three contacts, yielding the same contradiction.

The remaining branches start with a triangle or a five-cycle in the large block; a proof for unrestricted colorings is still missing.

### A triangle-free large block has at least 29 vertices

Suppose the large block $B$ is triangle-free. It contains a shortest odd cycle $C$ of length five by the previous sections. Put $F=B-V(C)$, $m=b-5$, and let $T,O,Z$ denote the vertices with two, one or zero neighbors on $C$, with respective sizes $t,o,z$. No vertex has three neighbors on $C$ because $B$ is triangle-free. For orders $b=26,27,28$ the earlier edge floors $L$ are $148,155,161$ respectively.

**Contraction rule.** An edge $xy$ of $F$ with $x\in T$ and $y\in T\cup O$ lies on no four-cycle of $F$. Indeed the two contact sets are disjoint, and each vertex of $C$ outside the contact pair of $x$ is adjacent on $C$ to one of that pair. A complementary three-edge path from $x$ to $y$ on a four-cycle would join the two adjacent contacts via two more edges. Together with the other four-edge arc on $C$ this makes a nine-cycle.

**Case 1: no edge of the indicated type.** Then $T$ is independent and sends edges in $F$ only to $Z$. Write $d$ for its maximum degree in $F$ (zero for $T=\varnothing$), and $q=m-t$. The graph $F-T$ has an independent $d$-set, the neighborhood of a vertex attaining $d$ (the empty set when $d=0$). If $2d\ge q$, put $r=q-d$ and let $k$ be the independence number of the remaining $r$ vertices. Each vertex of the independent $d$-set sends at most $k$ edges to the remainder by triangle-freeness. The remainder has a vertex cover of size $r-k$, so its edge count is at most $(r-k)r$. Thus $e(F-T)\le dk+(r-k)r\le dr$. For $2d<q$ use Mantel's bound instead. This bounds $e(B)$ by $5+2t+o+\min(\lfloor m^2/4\rfloor,td+e_{\max}(F-T))$.

The scan below shows that the only possibilities reaching $L$ are at $b=28$, with $(t,z,d)=(12,11,11)$ or $(13,10,10)$. In either case $o=0$, and hitting the edge floor forces every edge between $T$ and $Z$ to be present. Two distinct vertices in $T$ have simple paths of lengths four and six within that complete bipartite graph. Choose distinct cycle contacts for the endpoints. If they are at distance two on $C$, use the length-four path and length-three arc; if adjacent, use the length-six path and length-one arc. The two contact edges close a nine-cycle in either case.

**Case 2: an indicated edge $xy$ exists.** Contract it in $F$ to obtain $J$ of order $n=m-1$ and size $e-1$ where $e=e(F)$. The endpoints have no common neighbor, so only the contracted edge is lost. By the contraction rule a triangle cannot be created.

If $J$ is nonbipartite, let $\ell\ge5$ be the length of a shortest odd cycle. It is chordless. An outside vertex with three or more contacts would have cyclic gaps of length at least two, at least one odd, and that odd gap would have length at most $\ell-4$. Thus the gap and the two contact edges would form a shorter odd cycle. Mantel's bound on the outside then gives
$$e-1\le \ell+2(n-\ell)+\left\lfloor(n-\ell)^2/4\right\rfloor\le \left\lfloor(n-1)^2/4\right\rfloor+1,$$
where the middle expression is maximized at $\ell=5$. Compare this with $e\ge L-5-2m$: orders 26 and 27 are impossible, and order 28 requires $110\le e\le112$. At that order the contact deficit $2m-(2t+o)=o+2z$ is at most two, so $z\le1$ and there are at most two vertices outside $T$. No four-cycle in $F$ can contain a vertex of $T$: its two neighbors on the four-cycle would have to lie in $Z$ by the contraction rule. Nor can one avoid $T$. But four-cycle-freeness gives $\sum_v \binom{\deg_F(v)}{2}\le\binom m2$, since each pair has at most one common neighbor. For $m=23$ and $e\ge110$ Cauchy–Schwarz gives a lower bound $\tfrac12((2e)^2/23-2e)$ already greater than $\binom{23}2$. This excludes the nonbipartite contraction.

If $J$ is bipartite with shore sizes $a,p$ and merged vertex on the $a$-shore, then $U=F-\{x,y\}$ has shore sizes $A=a-1,P=p$ and at most $D=ap-(e-1)$ missing cross-edges. In all rows the scan gives $D<A+P-3$ and $D<2\min(A,P)-3$. For an edge of $U$ joining two vertices of degree at least two in $U$, let $r,s\ge1$ be the sizes of their alternate neighbor sets. If that edge lies in no four-cycle, there are at least $(A-1-r)+(P-1-s)+rs\ge A+P-3$ missing edges. So every edge between vertices of degree at least two lies in a four-cycle. Also at most one vertex of $U$ has degree at most one, since two such vertices would miss at least $2\min(A,P)-3$ edges even after allowing for overlap.

Delete the low-degree vertex if present; it uses at least opposite-shore size minus one missing edges and contributes at most two contacts. Among the remaining vertices, every cross-pair joining a double-contact vertex to any positive-contact vertex must be missing by the contraction rule. If the two shores have double/single counts $(t,o),(u,v)$, this costs $tu+tv+ou$ missing edges for $2(t+u)+o+v$ contacts. Allowing four contacts from $x,y$ then gives the following complete integer check.

~~~python
def M(h):
    return h*h//4

def contacts(A, P, D):
    return max(2*(t+u)+o+v
               for t in range(A+1) for o in range(A-t+1)
               for u in range(P+1) for v in range(P-u+1)
               if t*u+t*v+o*u <= D)

no_edge, equality, contracted, counts = [], [], [], []
for b, L in [(26,148), (27,155), (28,161)]:
    m, n = b-5, b-6
    bounds = []
    for t in range(m+1):
        q = m-t
        for z in range(q+1):
            o = q-z
            for d in range((z if t else 0)+1):
                f = d*(q-d) if 2*d >= q else M(q)
                bound = 5+2*t+o+min(M(m), t*d+f)
                bounds.append(bound)
                if bound >= L:
                    equality.append((b,t,z,d,bound))
    no_edge.append(max(bounds))

    bounds = []
    for e in range(max(L-5-2*m, M(m-2)+3), M(n)+2):
        for a in range(1,n):
            A, P = a-1, n-a
            D = a*P-e+1
            if D < 0:
                continue
            assert D < min(A+P-3, 2*min(A,P)-3)
            c = contacts(A,P,D)
            if D >= P-1:
                c = max(c, 2+contacts(A-1,P,D-P+1))
            if D >= A-1:
                c = max(c, 2+contacts(A,P-1,D-A+1))
            bounds.append(9+e+c)
    contracted.append(max(bounds))
    counts.append(len(bounds))
assert no_edge == [137,149,161]
assert equality == [(28,12,11,11,161), (28,13,10,10,161)]
assert counts == [1,20,42]
assert contracted == [130,142,154]
~~~

Thus orders 26–28 are impossible when the large block is triangle-free. A hypothetical counterexample must still have a large block containing a triangle or a triangle-free large block of order 29–33 containing a pentagon. This does not settle the nine-cycle case.

### The triangle-free block cannot have order 29 either

Keep the pentagon notation above, now with $b=29$, $m=24$, and $e(B)\ge166$. Call a cross-contact edge special if it joins a vertex of $T$ to one of $T\cup O$ in $F$. Such an edge is on no four-cycle in $F$.

**Path restriction.** No simple four-edge path in $F$ joins two vertices of $T$. Label the contacts of the first endpoint $0,2$ modulo five. If a contact of the second endpoint is at distance two on $C$ from either, the three-edge arc of $C$, the two contact edges, and the path give a nine-cycle. Avoiding both distance-two possibilities leaves only label $1$, not enough for the second endpoint. In particular two vertices of $Z$ have at most two common neighbors in $T$, since three such common neighbors would make a four-edge path between two of them through the third. If there are $j=kt+r$ edges between $T$ and $Z$, where $0\le r<t$, counting pairs of $Z$-neighbors at each vertex of $T$ and balancing degrees gives $t\binom{k}{2}+rk\le z(z-1)$. Also $j\le t+z(z-1)$ by $\binom{d}{2}\ge d-1$; for $t=0$ take $j=0$.

**No special edge.** In the preceding no-edge count replace $td$ by the largest $j\le td$ satisfying the balancing bound. The scan leaves only $(t,z,d)=(0,z,0)$ for $0\le z\le7$, hence $e(F)\ge137+z$. The shortest-odd-cycle bound above makes $F$ bipartite, since a nonbipartite triangle-free graph of order 24 has at most 133 edges. The unordered shore sizes are among $(10,14),(11,13),(12,12)$, with deficit $D\le ap-137$ for shore sizes $a,p$. In each case $\min(a,p)-D\ge5$. Thus every vertex has degree at least five and any same-shore pair at least five common neighbors, since the missing edges incident to that pair are distinct. Both shores have a contact-bearing vertex: there are at least 17 and the larger shore has at most 14.

Any opposite-shore pair $x,y$ has simple paths of lengths three, five, and seven. For a path of length $2h+1$, choose $h$ distinct intermediate vertices in the shore of $x$, different from $x$, with the last a neighbor of $y$. Join successive vertices on that shore by distinct common neighbors avoiding $y$. The degree and common-neighbor bounds suffice for $h\le3$. Choose $x,y$ with contacts on $C$. If the contacts coincide, the length-seven path closes a nine-cycle with the two contact edges. If their distances on $C$ are one or two, use the length-three or length-five path, with the four-edge or two-edge arc, respectively.

**Special edge and $e(F)\le123$.** The edge floor gives $e(F)\ge113$ and $o+2z\le10$. Remove $Z$ and discard edges internal to $O$. The graph left on $q=24-z$ vertices is triangle-free and four-cycle-free because every surviving edge is special. For each vertex, its neighbors and its distinct distance-two vertices account for at most $q-1$ vertices, so the sum of its neighbors' degrees is at most $q-1$. Summing and applying Cauchy–Schwarz gives at most $q\sqrt{q-1}/2$ edges, hence at most 57. Restoring the discarded edges adds at most $o^2/4+oz+z^2/4+t+z(z-1)$. Since $o^2/4+oz\le25-z^2$, $t\le24-z$, and $z\le5$, the total is at most $106+z^2/4-2z\le106$, a contradiction.

**Special edge and $e(F)\ge124$.** Contract a special edge to form a 23-vertex triangle-free graph $J$ with $e(F)-1\ge123$ edges. The nonbipartite bound is 122, so $J$ is bipartite; Mantel gives $e(F)\le133$. Run the preceding bipartite-contraction count with these values. Only two rows admit $e(B)\ge166$, both with $D=0$. In either, the uncontracted vertices $U$ form a complete bipartite graph with at least nine vertices on each shore. Each shore contains at most one vertex of $T$ by the path restriction, and the two shores cannot both contain one: the edge between them would be special and on a four-cycle. Thus $U$ has at most $|U|+1=23$ contacts, short of the 26 and 24 contacts required in the two rows.

Here are the two integer checks, reusing the functions above.

~~~python
surviving = []
for t in range(25):
    q = 24-t
    for z in range(q+1):
        for d in range((z if t else 0)+1):
            j = t*d
            while j:
                k, r = divmod(j,t)
                if t*k*(k-1)//2+r*k <= z*(z-1):
                    break
                j -= 1
            f = d*(q-d) if 2*d >= q else M(q)
            if 5+2*t+q-z+min(144,j+f) >= 166:
                surviving.append((t,z,d))
assert surviving == [(0,z,0) for z in range(8)]

rows, surviving = 0, []
for e in range(124,134):
    for a in range(1,23):
        A, P = a-1, 23-a
        D = a*P-e+1
        if D < 0:
            continue
        rows += 1
        assert D < min(A+P-3, 2*min(A,P)-3)
        c = contacts(A,P,D)
        if D >= P-1:
            c = max(c, 2+contacts(A-1,P,D-P+1))
        if D >= A-1:
            c = max(c, 2+contacts(A,P-1,D-A+1))
        if 9+e+c >= 166:
            surviving.append((e,a,P,D,c))
assert rows == 44
assert surviving == [(131,10,13,0,26),(133,11,12,0,24)]
~~~

Consequently the triangle-free dense block, if it exists, has order 30–33. The triangle branch is unchanged; the nine-cycle Ramsey claim remains open.

### An edge ceiling outside the pentagon

The following restriction holds uniformly for the remaining block orders. Let $m=b-5\ge25$ and keep the triangle-free pentagon setup. Then
$$e(F)\le\left\lfloor (m-1)^2/4\right\rfloor+2.$$
In particular the induced graph outside the pentagon in an order-30 block has at most 146 edges, so the pentagon must send at least 19 edges into $F$.

To prove this, suppose $e(F)\ge\lfloor (m-1)^2/4\rfloor+3$. The nonbipartite triangle-free bound established above forces $F$ to be bipartite. Write its shore sizes as $a\ge p$ and let $D=ap-e(F)$. Since $p(a-1)\le\lfloor(m-1)^2/4\rfloor$, we have $p-D\ge3$. Any two vertices of the $a$-shore have at least $p-D$ common neighbors: their missing edges into the other shore are distinct. Also $a\ge13$.

Any distinct $u,v$ on the $a$-shore can be joined by simple paths of lengths four and six in $F$. Choose one or two intermediate vertices on that shore, respectively, and join successive vertices of the chosen sequence by distinct common neighbors. At most three such neighbors are needed and every pair has at least three choices. If $u$ and $v$ have distinct contacts on $C$, those contacts are at cyclic distance one or two. The length-six path with the shorter arc of length one, or the length-four path with the longer arc of length three, respectively, gives a nine-cycle upon adding the two contact edges.

Thus either the $a$-shore uses at most one distinct contact on $C$, or exactly one vertex on it has contacts and that vertex has two. In the former case 13 vertices from the shore and four untouched pentagon vertices contradict the four-hole two-color Ramsey rule. In the latter case remove the one contact-bearing vertex and take 12 remaining shore vertices together with all five pentagon vertices. The only edges of the block color are on the pentagon, and at least one edge within the five-set is present in another color (in fact all chords are). After forgetting all but one of the edges within the five-set, the five-hole two-color rule gives the contradiction.

For $b=30,31,32,33$ the resulting bounds on $e(F)$ are $146,158,171,184$ respectively. Combining with $e(B)\ge170,173,175,176$ yields nontrivial required contact counts at orders 30 and 31 (19 and 10). The remaining lower-density cases and the triangle branch are not excluded.
