# Strong edge coloring after switches in five-cycle blowups

Working draft, 13 December 2026. This is a partial result for [Erdős problem 149](https://www.erdosproblems.com/149). I make no claim of priority.

Write \(d=2r+\epsilon\), with \(\epsilon\in\{0,1\}\), and assume \(d\ge4\). Start with five independent parts in cyclic order, of sizes
\[
 (r+\epsilon,r+\epsilon,r,r,r).
\]
Include all edges between consecutive parts and no others. Write \(C\) for the result. Its number of edges is
\[
 k_0=d^2+r^2=5r^2+4\epsilon r+\epsilon.
\]
The vertices in part 3, numbering from 0, have degree \(d-\epsilon\). All other vertices have degree \(d\). All edges of \(C\) pairwise conflict. Two edges conflict when they meet or some edge joins their endpoints.

## Extension theorem

Let \(G\) be any simple graph of maximum degree at most \(d\). Suppose a vertex set \(B\) induces exactly \(C-M\), with \(M\) a set of removed edges satisfying
\[
 \Delta(M)\le\max(1,\lfloor r/11\rfloor).
\]
Put \(k=k_0\) except that we take \(k=31\) when \(d=5\). Every strong coloring of \(G-B\) from a palette of \(k\) colors extends to all of \(G\) without changing that coloring.

This gives the bound \(\lfloor5d^2/4\rfloor\) of #149 throughout. The common stronger target at odd degree is \(k_0\). At \(d=5\) it is 29, and the argument below only certifies 31. No claim of sharpness is made there.

In particular, arbitrarily many such disjoint blocks may be joined through any of their free degrees, with no restriction on the graph of connections among blocks. Remove the blocks and put them back one at a time. At each step use the theorem on the induced graph built so far. In degree four this excludes every network made by cutting a matching out of each \(C_5[2]\) and cross-connecting its exposed vertices. A switch adding a chord inside a block is outside this statement unless the resulting induced graph has another qualifying representation.

## Keeping track of conflicts

Work in the actual conflict graph \(L(G)^2\). Edges of the exterior keep exactly their former conflicts. Write \(B\) also for the induced graph. Define
\[
 p(x)=d-\deg_B(x),\qquad t=|M|,\qquad
 P=\sum_{x\in B}p(x)=2t+\epsilon r.
\]
At most \(p(x)\) cut edges leave \(x\).

Color the cut edges first. Each has at most \(2d(d-1)\) conflicts in \(G\). A cut edge leaving \(x\) sees all internal edges at the neighbors of \(x\) in \(B\). Since \(B\) is triangle-free, these constitute
\[
 h(x)=\sum_{v\in N_B(x)}\deg_B(v)
\]
distinct uncolored edges. For a deleted matching, \(h(x)\ge(d-1)(d-2)\). Indeed vertices of internal degree \(d-2\) occur only in part 3 and every neighbor of such a vertex has internal degree at least \(d-1\). Thus \(k+h(x)-2d(d-1)\ge r^2-d+2\ge1\). For a deletion with \(2\le a=\Delta(M)\le r/11\), the weaker bound \(h(x)\ge(d-a-1)^2\) suffices, as \(r^2-2da>0\). Greedy coloring works in any order.

For an internal edge \(e=xy\) let \(D_e=N_B(x)\cup N_B(y)\). Its remaining list has size at least
\[
 L_e=k-\sum_{z\in D_e}p(z)-(d-1)(p(x)+p(y)).                  \tag{1}
\]
The first subtraction pays for cut edges at vertices of \(D_e\), including \(x,y\). Every other colored edge conflicting with \(e\) is incident to an outside endpoint of a cut edge at \(x\) or \(y\). Each such cut edge accounts for at most \(d-1\) further edges. This includes extra cut edges with a shared outside endpoint. No assumption about independence between different cut edges is needed. Conflicts between two internal edges depend only on \(B\).

For a missing edge \(xy\) from part \(i\) to part \(i+1\), any surviving edge from part \(i-1\) into \(x\) can share a color with any surviving edge from \(y\) to part \(i+2\). All indices are modulo five. The only possible joining edge between the two pairs of endpoints would be \(xy\).

## Finite check for \(4\le d\le19\)

Here \(M\) is a matching. Its five counts \(m_i\) across consecutive parts determine it up to permutations within each part. The inequalities \(m_i+m_{i-1}\le |B_i|\) are necessary and sufficient. Permute the matched vertices on each side of each interface to align the deleted pairs. At even degree all dihedral symmetries can be used, and at odd degree reflection interchanging the two larger parts can be used.

The accompanying [check_blocks.py](check_blocks.py) uses only the Python standard library. Run `python3 -B check_blocks.py` for the full check or append selected degrees. Each pattern is verified by finding disjoint compatible pairs of internal edges. Every pair is checked directly against the internal graph. The heuristic that finds pairs need not be complete. Failure to find a certificate raises an error.

Two sufficient tests are used.

1. Order the selected pairs by increasing \(L_i+L_j-k\). If the \(b\)-th value is at least \(b\), that pair can take a common color distinct from all earlier pair colors. Greedily assign distinct colors to the remaining single edges in increasing list-size order, also avoiding all pair colors. The program checks the necessary inequalities for this order.
2. Otherwise take a selected pair having a common unused color, assign it that color, and repeat until impossible. Suppose \(u\) pairs have been assigned. The two surviving lists in every remaining designated pair are disjoint. If a set of \(s\) remaining edges violates Hall's condition, every member satisfies \(L_i<s+u\). A remaining designated pair can contribute both members only if \(L_i+L_j<s+2u\). Give each pair a score of 0, 1, or 2 according to this rule and the number of its members satisfying the first inequality. Every unpaired edge satisfying the first inequality contributes 1. Subtract the \(u\) smallest pair scores from the total. This maximizes the bound over all possible choices of the \(u\) consumed pairs. A result below \(s\) for all \(s,u\) proves the required system of distinct representatives.

The check produces the following counts. The split by test is included to make replay easy.

| \(d\) | Palette | Patterns | Greedy | Hall |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 20 | 12 | 8 | 4 |
| 5 | 31 | 52 | 28 | 24 |
| 6 | 45 | 30 | 29 | 1 |
| 7 | 58 | 154 | 134 | 20 |
| 8 | 80 | 75 | 74 | 1 |
| 9 | 97 | 388 | 387 | 1 |
| 10 | 125 | 153 | 153 | 0 |
| 11 | 146 | 834 | 834 | 0 |
| 12 | 180 | 302 | 302 | 0 |
| 13 | 205 | 1,638 | 1,638 | 0 |
| 14 | 245 | 534 | 534 | 0 |
| 15 | 274 | 2,950 | 2,950 | 0 |
| 16 | 320 | 915 | 915 | 0 |
| 17 | 353 | 5,020 | 5,020 | 0 |
| 18 | 405 | 1,465 | 1,465 | 0 |
| 19 | 442 | 8,090 | 8,090 | 0 |
| **Total** | | **22,612** | **22,561** | **51** |

For the perfect matching deletion in degree four, (1) gives at least eight colors on each of 15 edges. Here is a short direct check. Delete \( (2i+1,2i+2) \) with vertex labels reduced modulo 10. In each interface list the remaining edges in the order
\[
 (2i,2i+2),\quad(2i,2i+3),\quad(2i+1,2i+3).
\]
Index the resulting list from 0. The pairs of indices
\[
 (0,10),(5,6),(1,7),(2,3),(11,12),(14,4),(9,8)
\]
are compatible and disjoint. After \(u\) greedy pair assignments, at most \(15-2u\) edges remain, with lists of size at least \(8-u\). At termination a set meeting both members of a remaining pair sees at least \(16-2u\) colors. Any other set has size at most \(8-u\), so Hall applies.

## Analytic check for \(d\ge20\)

Here \(r\ge10\), \(k=k_0\). Use \(a=1\) if the removed edges form a matching, including the empty case, and \(a=\Delta(M)\) otherwise. Thus \(t\le(5r+2)a/2\).

For each missing edge prescribe five distinct choices on each of its two sides as described after (1), with no internal edge chosen twice anywhere. These choices exist by Hall. Each of the two requests has at least \(r\) options for a matching, since its endpoint has already lost the edge on the other side. For \(a\ge2\) there are at least \(r-a\ge10a\) options. An option lies in at most \(2a\) requests, at most \(a\) at each end. Any set of requests therefore has at least five times as many options as requests. Duplicate each request five times and apply Hall. Pair the choices on the two sides of each missing edge arbitrarily. This yields \(s=5t\) disjoint compatible pairs.

Write \(w_e=(d-1)(p(x)+p(y))\). By (1) each pair has at least \(k-2P-4(d-1)(a+\epsilon)\) common colors. This is at least \(s\), since after subtracting \(s\) it is bounded below by
\[
 5r^2-6r-9t-8ra.
\]
For \(a=1\) substitute \(t\le(5r+2)/2\) and \(r\ge10\). For \(a\ge2\) substitute \(t\le(5r+2)a/2,\ a\le r/11,\ r\ge22\). Thus give the pairs distinct common colors.

There are \(n'=k-11t\) remaining singles. Avoid all assigned pair colors. Each single has a residual list of size at least
\[
 k-\epsilon r-7t-w_e\ \ge\ M_*=5r^2-r-7t-4ra.              \tag{2}
\]
An edge with \(w_e\le4t-\epsilon r\) already has at least \(n'\) colors.

### A matching

Write \(b_e=p(x)+p(y)\). Only one endpoint can lie in part 3, so \(b_e\le3\). Color singles in decreasing order of \(b_e\), making the last tie-break specified below.

* At most \(2r^2\) edges have \(b_e=3\), since each touches part 3 in the odd case. They fit by (2), as \(M_*\ge5r^2-22.5r-7\ge2r^2\).
* All edges with \(b_e=2\) have \(n'\) colors if \(4t\ge5r\). Otherwise the total number with \(b_e\ge2\) is at most \(t^2+2r^2\). Every such edge touches the deficient part or joins two of the \(2t\) matched vertices. Mantel's bound on the triangle-free graph on those vertices gives \(t^2\). The residual list for \(b_e=2\) is at least \(5r^2-4r-7t\ge t^2+2r^2\) when \(t<5r/4,\ r\ge10\).
* The small-\(t\) argument below handles \(b_e=1,0\). If \(t\ge r\), both have at least \(n'\) colors already.

### Several losses per vertex

Here \(a\ge2\), so \(r\ge22\).

If \(t\le r\), first color all singles incident with the set of endpoints of \(M\). There are at most \(2dt\le4r^2+2r\) such edges. They fit by (2), since \(M_*\ge(5-4/11)r^2-8r\). Every other single has \(b_e\le1\). Use the small-\(t\) argument below.

If \(t\ge r\), call a single short when \(w_e>4t-\epsilon r\). Since \(\sum w_e\le d(d-1)P\) over all internal edges, the number of short singles is at most
\[
 (4r^2+2r)\frac{2t+r}{4t-r}.
\]
It is enough to color these first. The table bounds the ratio above and the available list size below. In each row the last column exceeds the second column times \(4r^2+2r\) for \(r\ge22\).

| Range | Ratio at most | Lower bound for \(M_*\) |
| --- | ---: | --- |
| \(r\le t\le5r/4\) | \(1\) | \((5-4/11)r^2-9.75r\) |
| \(5r/4\le t\le2r\) | \(7/8\) | \((5-4/11)r^2-15r\) |
| \(2r\le t\le(5r+2)a/2\) | \(5/7\) | \((5-21.5/11)r^2-(1+7/11)r\) |

### Finishing when \(t\le r\)

Keep until last the edges between parts 0 and 1 with neither endpoint on a removed edge. These edges are singles since each edge used in a designated pair touches a removed edge. In the odd case there are at least \((r+1-t)^2\) such edges, each having \(b_e=0\). In the even case there are at least \((r-t)^2\) such edges. Their neighbor unions exclude part 3, so (1) leaves them at least \(k-7t\ge n'\) colors.

All unprocessed singles with \(b_e\le1\) have lists short of \(n'\) by at most \(\max(0,(2+\epsilon)r-4t)\). The reserved edges cover that shortage. For odd degree use \((r+1-t)^2\ge3(r-t)\ge3r-4t\). For even degree use \((r-t)^2\ge2r-4t\) for \(r\ge10\). Color all other remaining singles before the reserved edges. This completes the extension proof.

## Scope

This result forbids a mechanism for forcing new colors. It places no upper bound on an arbitrary exterior lacking a known coloring. The argument does not require an approximation to the conflict graph or an assumption that a clique obstruction is the only possibility. It does not settle the unrestricted conjecture.
