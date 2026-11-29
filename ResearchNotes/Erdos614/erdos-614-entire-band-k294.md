# The ERSS formula holds throughout the conjectured range for large k

Let \(f(n,k)\) be the parameter in [Erdős Problem 614](https://www.erdosproblems.com/614). For every integer \(k\ge294\) and every \(k+2\le n\le2k\),
\[
 f(n,k)=\frac{(n-k-1)(n+k-2)}2.
\]
Every extremal graph is the complement of a clique on \(k+1\) vertices with rooted trees attached. This covers the endpoint \(n=2k\) for every \(k\) above the threshold, and all values of $n$ in the ERSS band for the same \(k\). The threshold is explicit and no finite search is used. The broader question asking for \(f(n,k)\) outside the ERSS band remains open in this work. [Preceding result](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/Erdos614/README.md)

## Complement, induction, and a dense core

Put \(M=k+1,\ l_0=n-M\), so \(1\le l_0\le k-1\). Write \(H\) for an \(n\)-vertex complement with no \((M+1)\)-set inducing minimum degree at least two. Its target is \(T=\binom M2+l_0\). The clique with rooted trees is admissible and attains this count. For the upper bound and classification, induct on \(l_0\). At \(l_0=1\), the whole graph has a vertex of degree at most one, so the assertion follows by deletion. At larger \(l_0\), if such a vertex exists, delete it and use the induction hypothesis. Every deletion in an equality case must have degree one. It remains to show that a graph \(H\) of minimum degree at least two cannot have \(e(H)\ge T\).

Choose the integer \(d_0\) below, and let \(C\) be the \(d_0\)-core, the maximal induced subgraph of minimum degree at least \(d_0\). To see \(|C|\le M\), if its order \(m\ge k+2\), choose a uniform \((k+2)\)-subset. Conditional on a vertex's inclusion, choose \(d_0\) of its neighbors. Having fewer than two in the sample implies that some fixed \(d_0-1\) of them are excluded. For one fixed excluded set the probability is at most \(2^{1-d_0}\), since the factors of its hypergeometric probability are \((m-k-2-i)/(m-1-i)\le1/2\); if there are too few exclusion slots then the probability is zero. By a union bound over the \(d_0\) choices of excluded set and over all vertices (whose inclusion probabilities sum to \(k+2\)), the probability of failure is at most \((k+2)d_0 2^{1-d_0}\).

For \(294\le k\le319\) take \(d_0=13\). The last exclusion factor (\(i=11\)), maximized at \(m=2k\), is at most \(\frac12(1-14/(2k-12))\), so the failure bound is at most \(321\cdot13\cdot2^{-12}(1-14/626)<1\). For \(320\le k\le575\) take \(d_0=14\), and for \(576\le k\le1023\) take \(d_0=15\); both union bounds are less than one at the upper endpoint. For \(k\ge1024\) put \(L_*=\lceil\log_2(2k)\rceil\) and \(d_0=L_*+\lceil\log_2 L_*\rceil+1\). Here \(\lceil\log_2 L_*\rceil+1\le L_*/2\) for \(L_*\ge11\), so the failure bound is at most \((1/2+1/k)(3/2)<1\). Thus an oversized core would yield the forbidden set.

Write \(b=M-|C|\) and \(p=\binom{M-b}{2}-e(H[C])\). Peeling to \(C\) deletes \(l_0+b\) vertices of degree at most \(d_0-1\) at deletion. Because \(e(H)\ge\binom M2+l_0\),
\[
 p\le (k-1)(d_0-2)+b(d_0-1-k/2),
\]
where the clique deficit from losing \(b\) vertices is at least \(bk/2\). Define \(B\subseteq C\) by allowing at most \(2k/5\) missing neighbors within \(C\) (excluding the vertex itself). There are at most \(5p/k\) other vertices of \(C\), since missing neighbor incidences total \(2p\). As \(d_0-1\le k/4\), we have
\[
 M-|B|\le b+5p/k\le5(d_0-2)\le 3k/16.
\]
The last inequality and \(d_0-1\le k/4\) follow directly in the three constant-\(d_0\) ranges. For \(2^j\le k<2^{j+1}\) with \(j\ge10\), use \(d_0\le j+3+\lceil\log_2(j+2)\rceil\). The inequalities hold at \(j=10\); at each increment the bound on \(d_0\) grows by at most two, while the lower bounds linear in \(k\) double.

Put \(d=\lfloor193k/1000\rfloor\) and let \(A\) be the \(d\)-core of \(H\). We have \(B\subseteq A\subseteq C\): \(d\ge d_0\) by the same ranges and dyadic estimate, and \(H[B]\) has minimum degree at least \(|B|-1-2k/5>|B|/2\ge d\). The strict inequality uses \(|B|\ge 13k/16+1\), hence \(|B|/2-1-2k/5\ge k/160-1/2>0\). Every vertex outside \(A\) has at most \(d-1\) neighbors in \(A\), since otherwise it could be added to the \(d\)-core. Define \(a=M-|A|\) and \(L=V(H)\setminus A\), so \(0\le a\le3k/16\) and \(l=|L|=l_0+a\).

## Padding to the forbidden order

There is an induced subgraph of \(A\) of minimum degree at least two of every size from 3 to \(|A|\). First build nested such subsets of \(B\), using that \(\delta(H[B])>|B|/2\). This gives a triangle since any edge's endpoints have a common neighbor. Put \(b'=|B|\). For any chosen proper \(r\)-set \(U\subset B\) with \(3\le r\le b'/2\), the cut has strictly more than \(r(b'/2-r+1)\ge b'-r\) edges. The weak inequality follows by concavity of \(r(b'/2-r+2)\), which is at least \(b'\) at both endpoints \(r=3\) and \(r=b'/2\), since \(b'\ge6\). Thus some outside vertex has two neighbors in \(U\). For \(r>b'/2\) each outside vertex has strictly more than \(b'/2-(b'-r-1)>1\) neighbors in \(U\). Hence the sets reach \(B\). Then add the remaining members of \(A\) in any order. Each has at least \(d-(|A\setminus B|-1)\ge(193/1000-3/16)k>1\) neighbors in \(B\), hence at least two.

Consequently \(H[L]\) contains no induced minimum-degree-two subgraph of order between \(a+1\) and \(k-1\). Such a set could be padded with a minimum-degree-two subset of \(A\) to order \(k+2\), since the required order in \(A\) lies between 3 and \(M-a\). Also at most \(a\) vertices of \(L\) have two or more neighbors in \(A\). Otherwise \(a+1\) such vertices together with all of \(A\) give the forbidden set. Call the vertices of \(L\) with exactly one neighbor in \(A\) singles, and those with none zeros.

## Edge comparison when \(a\ge2\)

The preceding padding condition excludes every cycle of length between \(a+1\) and \(k-1\) in \(L\); chords do not hurt. In a uniform induced sample of size \(u=\min(l,k-1)\) from \(L\), the circumference is thus at most \(a\). Erdős–Gallai's long-cycle bound gives at most \(a(u-1)/2\) edges in every such sample. Averaging yields
\[
 e(H[L])\le\frac{a l(l-1)}{2u}\le \frac{71}{100}ak.
\]
For the last inequality, if \(u=l\) then \(l\le k-1\). Otherwise \(l<19k/16\) gives \(l(l-1)/(2(k-1))\le361k^2/(512(k-1))<71k/100\) for \(k\ge294\). [Erdős–Gallai, Theorem 2.7](https://www.renyi.hu/~p_erdos/1959-10.pdf)

The cross edges contribute at most \(l+a(d-2)\), from at most \(a\) multiple-neighbor vertices with at most \(d-1\) neighbors each. The slack after allowing a clique in \(A\) and this many cross edges is
\[
 T-\left(\binom{M-a}2+l+a(d-2)\right)
 =a(k+3/2-d-a/2).
\]
It exceeds \((71/100)ak\) since \(1-193/1000-3/32>71/100\). Thus \(e(H)<T\).

## Edge comparison when \(a=1\)

The outside set now has \(l\le k\). The padding condition forbids all its cycles of lengths 3 through \(k-1\). If \(l<k\) it is a forest. If \(l=k\), the only possible cycle is a spanning cycle and it has no chord, as a chord creates a shorter cycle. In either case \(e(H[L])\le l\).

There are at most one multiple-neighbor vertex and no edges between singles or from a single to a multiple-neighbor vertex, since either edge would allow adjoining its two endpoints to all of \(A\). Every single has a neighbor among the zeros by minimum degree two. A zero cannot have two single neighbors: that triple could be joined to \(A\) minus one vertex, retaining the at most two anchors of the singles, and all retained \(A\)-vertices still have degree at least \(d-1\ge2\). Hence if \(z\) is the number of zeros, \(z\ge(l-1)/2\). The cross-edge bound is now \(l+(d-2)-z\). The slack after all three edge bounds is at least
\[
 k+1-d-l+z\ \ge\ (k+1)/2-d>0.
\]

## Edge comparison when \(a=0\)

Now \(A\) has \(M\) vertices, \(l=l_0\le k-1\), and \(H[L]\) is a forest by the padding condition. Every vertex outside \(A\) has at most one anchor in \(A\). If \(e(H)\ge T\), the number of missing edges in \(A\) is at most \(l-1\le k-2=M-3\), because \(X\le l\) and \(e(H[L])\le l-1\).

Each component of \(H[L]\) has at most one single. Suppose two singles share a component and take the path between them, on \(r\ge2\) vertices. Its two endpoints have anchors \(u,v\) in \(A\). We need a subset of \(A\) of size \(M+1-r\), which is at least three and at most \(M-1\). If \(u\ne v\), they have a common neighbor in \(A\), since otherwise at least \(M-2\) edges incident to them are missing. Choose \(u,v\) and a common neighbor. The two anchors are allowed to use their edges to the path endpoints to reach degree two. If \(u=v\), choose a triangle of \(A\) containing the anchor, which exists: the anchor has at least two neighbors, and if its \(d'\ge2\) neighbors were independent, this would account for at least \(M-1-d'+\binom{d'}2\ge M-2\) missing edges. From either seed, one can extend to any required larger size by choosing another vertex with two neighbors already selected. Otherwise, for current size \(s\in[3,M-1]\), at least \((M-s)(s-1)\ge M-2\) edges would be missing across the cut. The path plus the selected vertices would give a forbidden set, so no such two singles exist.

Thus the edges outside or across \(A\) total at most \(l\): a tree with \(v\) vertices contributes \(v-1\) internal edges and at most one anchor edge. We conclude \(e(H)\le T\), with equality requiring a clique on \(A\) and one anchor edge per tree. But because \(l\ge1\), this equality construction has a nonclique vertex of degree one. This contradicts the standing minimum-degree-two assumption, and completes the induction.

## Scope

The proof establishes the full ERSS band for every \(k\ge294\), including \(n=2k\), together with all equality cases. The finite remaining values below this threshold, beyond previously established ranges, still require work. The result has not been ported to Lean, and this note does not claim publication priority.
