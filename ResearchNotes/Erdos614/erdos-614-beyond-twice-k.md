# An exact range just beyond the ERSS band in Erdős #614

Fix any real \(c\) with \(2<c<1+\sqrt2\). For all sufficiently large integers \(k\) and every integer \(n\) with \(2k+1\le n\le ck\),
\[
 f(n,k)=\frac{(n-k-1)(n+k-2)}2-1.
\]
For a fully explicit instance, the proof covers \(k\ge65536\) and \(2k+1\le n\le\lfloor9k/4\rfloor\). In this range The repository's original clique-with-cycle construction, previously a counterexample to extending the ERSS formula, is optimal. The complete equality classification follows below. The full all-\(n\) problem remains open. [Problem](https://www.erdosproblems.com/614) · [The repository's original construction](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/Erdos614/PROOF.md) · [Exact preceding band](./erdos-614-final-band.md)

## Complement targets and induction

Put \(M=k+1,\ \ell_0=n-M\), and write \(H\) for an admissible complement, which forbids an induced minimum-degree-two subgraph on \(M+1\) vertices. The new target is \(T=\binom M2+\ell_0+1\). The existing construction attains \(T\) for every \(n\ge2k+1\), by attaching a \((k+1)\)-cycle to a clique \(K_M\) at one shared vertex, then adjoining leaves.

Induct on \(n\), using the solved ERSS endpoint \(n=2k\), where the complement target is \(\binom M2+k-1\). At \(n=2k+1\), deleting a vertex of degree at most one would give at most \(T-1\) edges in \(H\). At higher \(n\), such a deletion gives at most \(T\), with equality requiring degree one and equality for the smaller problem. Thus the analysis below can assume \(\delta(H)\ge2\) and \(e(H)\ge T\).

## A large core with all padding orders

Let \(d_0=\lceil3\log_2(2k)\rceil\). The \(d_0\)-core \(C\) has order at most \(M\), by the exact-size random sampling argument of the preceding proof. If its order \(m\ge k+2\), take a uniform sample of \(k+2\) vertices. For any selected vertex, conditional on its selection, the probability that all but one of \(d_0\) fixed neighbors are missed is at most \(d_0((m-k-2)/(m-1))^{d_0-1}\). The ratio is at most \(1-1/c<2^{-3/4}\) in the range in question. Multiplying the failure bound by \(k+2\) gives a number below one for sufficiently large \(k\) (and for all \(k\ge65536\) in the explicit range). A successful sample is forbidden.

Peeling to \(C\) loses at most \(ckd_0\) edges. Since \(e(H)\ge T\), it follows that \(|C|\ge M-5d_0\) and \(H[C]\) is missing at most \(ckd_0\) edges. For the order estimate use \(\binom M2-\binom{M-b}2\ge bk/2\) with \(b=M-|C|\) and \(2c<5\). Let \(B\) consist of the vertices of \(C\) with at most \(k/8\) nonneighbors within \(C\). The total missing incidences are at most \(2ckd_0\), so fewer than \(39d_0\) vertices are excluded (since \(16c<39\)). Thus \(|B|\ge M-44d_0\). Its minimum degree is at least \(|B|-1-k/8\ge3|B|/4\) for sufficiently large \(k\), including the explicit range.

Set \(d=50d_0\) in the asymptotic statement, and let \(A\) be the \(d\)-core. Then \(B\subseteq A\subseteq C\), and every vertex outside \(A\) has at most \(d-1\) neighbors in \(A\). Write \(a=M-|A|\), \(L=V(H)\setminus A\), and \(\ell=\ell_0+a\). We have \(a\le44d_0\) and \(d=O(\log k)\). In the explicit range use instead \(d=\lfloor k/10\rfloor\). There \(44d_0\le k/16\), as follows by bounding \(d_0\le3(j+2)\) on each dyadic interval \(2^j\le k<2^{j+1}\), \(j\ge16\). Thus \(a\le k/16\).

There is a supported subset (one inducing minimum degree two) of \(A\) of every order from 3 to \(|A|\). Inside \(B\), start with a triangle. A proper selected \(s\)-set with \(3\le s\le|B|/2\) has more than \(|B|-s\) edges to its complement in \(B\), by the minimum degree \(3|B|/4\). Indeed for \(s\ge4\) there are at least \(s(|B|/4+1)\) crossing edges, and for \(s=3\) use \(3(3|B|/4-2)\). For \(s>|B|/2\) any outside vertex of \(B\) has at least two selected neighbors. Thus one can add a vertex at each size. After taking all of \(B\), each member of \(A\setminus B\) has at least \(d-(|A|-|B|-1)\ge2\) neighbors in \(B\), so extend through all of \(A\).

It follows that \(L\) has no supported set of size between \(a+1\) and \(k-1\), since it could be padded with a supported subset of \(A\) of order between 3 and \(|A|\). At most \(a\) vertices of \(L\) have two or more neighbors in \(A\). The edge count across is thus at most \(\ell+a(d-2)\).

## Excluding every positive deficit \(a\)

For \(a\ge2\), an induced sample of \(u=\min(\ell,k-1)\) vertices in \(L\) has circumference at most \(a\). Averaging the Erdős–Gallai bound gives
\[
 e(H[L])\le \frac{a\ell(\ell-1)}{2u}.
\]
The slack in \(\binom M2+\ell_0\) after allowing a clique in \(A\) and all permitted cross edges is \(a(k+3/2-d-a/2)\). For \(a,d=O(\log k)\) this exceeds the last edge bound for all sufficiently large \(k\), because \(\ell\le(c-1)k+O(\log k)\) and \((c-1)^2/2<1\). In the explicit range \(\ell<21k/16\) and the edge bound per \(a\) is at most \(441k^2/(512(k-1))<87k/100\). For strict comparison use the sharper bound \(441k^2/(512(k-1))<  69k/80\) at \(k\ge65536\), while the slack per \(a\) exceeds \((1-1/10-1/32)k>69k/80\). If \(u=\ell\), the simpler bound \((\ell-1)/2\) per \(a\) suffices. [Erdős–Gallai, Theorem 2.7](https://combinatorica.hu/~p_erdos/1959-10.pdf)

For \(a=1\), \(L\) has girth at least \(k\), and \(\ell\le(c-1)k<3k/2-1\) for sufficiently large \(k\), including the explicit range. Such a graph has at most one cycle, as follows. A shortest cycle of length \(g\ge k\) has no chords. The vertices outside it induce a forest, since there are fewer than \(g\) of them. Any outside component with two edges to the cycle would give a path through that component with at most \(\ell-g+1< g/2\) edges between two cycle vertices. If the endpoints coincide, this is already a shorter cycle. Otherwise adding a shortest cycle arc gives a shorter cycle. Thus each outside component has at most one attachment. In particular \(e(H[L])\le\ell\). The same observation applies below when \(a=0\).

Call an outside vertex with exactly one neighbor in \(A\) a single, and one with none a zero. At \(a=1\) no single touches another single or the unique possible multiple-neighbor vertex, by adjoining the two ends of that edge to \(A\). Every single must therefore touch a zero. A zero touching two singles would let the triple join \(A\) minus one vertex, retaining the two anchors and minimum degree at least two in the retained \(A\). Consequently the number \(z\) of zeros is at least \((\ell-1)/2\), and the cross-edge bound improves to \(\ell+d-2-z\). Together with \(e(H[L])\le\ell\), the slack below the old target \(\binom M2+\ell_0\) is at least
\[
 k+1-d-\ell+z\ge k+1-d-(\ell+1)/2>0.
\]
This holds for sufficiently large \(k\), and in the explicit range by \(d\le k/10,\ \ell\le5k/4\).

## Zero deficit: the only two possible structures

Here \(A\) has \(M\) vertices and \(L\) has \(\ell=\ell_0\). Every outside vertex has at most one anchor in \(A\). An anchored outside vertex must have an \(L\)-neighbor since \(H\) has minimum degree two. Two adjacent anchored vertices would join \(A\) minus one vertex, and a length-two path between distinct anchored vertices would join \(A\) minus two vertices. Choose the omitted vertices to retain both anchors. The remaining \(A\) has minimum degree at least two since \(d\ge4\). These patterns are therefore forbidden, so every anchored outside vertex has a zero neighbor and no zero has two anchored neighbors. The cross-edge count is at most \(\lfloor\ell/2\rfloor\).

The girth argument above shows \(e(H[L])\le\ell\). Thus the number \(p\) of missing edges inside \(A\) satisfies \(p\le e(A,L)-1\le\lfloor\ell/2\rfloor-1\le M-3\), using \(e(H)\ge T\). This allows a stronger padding rule: any path in \(L\) between two anchored vertices, on \(s\) vertices with \(2\le s\le k-1\), can be padded to a forbidden set. Choose a size-three seed in \(A\). If the two anchors are distinct, take the anchors and one common neighbor, which exists because otherwise at least \(M-2\) edges would be missing. The two anchors use their edges to the path endpoints to reach degree two. If the anchors coincide, choose a triangle in \(A\) containing it. Such a triangle exists: if the \(d'\ge2\) neighbors of the anchor were independent, there would be at least \(M-1-d'+\binom{d'}2\ge M-2\) missing edges. Increase the seed to order \(k+2-s\) by adding vertices with two selected neighbors, which is possible at every intermediate size \(r\), since otherwise at least \((M-r)(r-1)\ge M-2\) cut edges would be missing. Add the outside path. Thus two anchors in a connected component of \(L\) have distance at least \(k-1\) edges.

A unicyclic component cannot have two anchors. For a cycle of length \(g\ge k\) its diameter is at most \(\ell-g+\lfloor g/2\rfloor\le\ell-k/2<k-1\). A tree component with two anchors needs at least \(k\) vertices, so it is unique and cannot coexist with a cyclic component. It cannot contain three anchors, since the sum of their three pairwise distances is twice the number of edges of their connecting subtree, which would force at least \(3(k-1)/2>\ell-1\) edges. Hence a tree has at most one anchor, with at most one exception having two, or there is exactly one unicyclic component with at most one anchor. In either case \(e(H[L])+e(A,L)\le\ell+1\). This proves the upper bound \(T\), and equality forces \(p=0\) and every available anchor counted in these bounds.

## All equality cases

After repeatedly removing vertices of degree one, every extremal complement in this range has a \(K_{k+1}\) and one of the following two additional structures. Conversely, attaching any rooted trees to the vertices of these structures preserves admissibility and contributes one edge per new vertex.

1. A cycle of length \(g\ge k\) with \(g\ne k+2\), disjoint from the clique, connected to it by a path of length at least one. The path meets the cycle and clique only at its endpoints. To see that these are the unicyclic cases, minimum degree two requires the unicyclic component's only possible noncycle leaf to be its unique anchor. Its off-cycle portion is therefore just a path to that anchor, if any. No other exterior component has minimum degree two with its single anchor. A supported set using the cycle either consists of the whole cycle or, if it also uses the bridge path to the clique, needs at least three vertices in the clique. Hence it cannot have order \(k+2\) except when \(g=k+2\), which is excluded.
2. A path on \(s\ge k\) new vertices, each of its ends joined to one vertex of the clique. The anchors may coincide if \(s\ne k+1\), or be distinct if \(s\ge k+1\). To see that these are the forest cases, all exterior leaves must be anchored, so the sole heavy tree is a path with the two anchors at its ends. A supported set meeting the path must use it in full. With coincident anchors it can use one clique vertex or at least three, and with distinct anchors it can use any number from two up. This gives exactly the stated exceptions.

In particular, at \(n=2k+1\) the two extremal complements are \(K_{k+1}\) joined by a bridge to a disjoint \(k\)-cycle and \(K_{k+1}\) sharing one vertex with a \((k+1)\)-cycle. At \(n=2k+2\), the list consists of these two with one new pendant edge, the disjoint \(K_{k+1}\) and \((k+1)\)-cycle joined by a bridge, the clique joined to a disjoint \(k\)-cycle by a length-two path, and the clique with a path of \(k+1\) new vertices whose ends attach to distinct clique vertices.

The method uses the previously established ERSS endpoint only for degree-one induction. It does not assert a threshold for the entire conjecture outside the proved linear range, Lean formalization, or publication priority.
