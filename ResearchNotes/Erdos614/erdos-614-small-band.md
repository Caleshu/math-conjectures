# Erdős #614 reduced to eleven small pairs in the ERSS band

The ERSS formula and clique-with-rooted-trees equality classification hold throughout \(k+2\le n\le2k\) for every \(k\ge14\). Below \(k=14\), the same proof verifies all pairs in the band with \(5\le k\le13\) except the twelve listed below. One of the twelve, \((n,k)=(10,5)\), already has its formula confirmed in the public exact small-order table, as do all cases with \(k\le4\). Thus the only pairs whose **edge count** is left by this work and the earlier table are
\[
 (11,6),(12,6),(13,7),(14,7),(16,8),(17,9),(18,9),(20,10),(22,11),(24,12),(26,13).
\]
This proof uses exact integer inequalities, without a search through graphs. It extends the prior analytic \(k\ge294\) proof by a smaller-core argument. [Exact checker](erdos-614-small-band-check.js) · [Prior analytic theorem](erdos-614-entire-band-k294.md) · [Public prior table](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/Erdos614/README.md)

## Setup and sampling

Put \(M=k+1,\ l_0=n-M\), so \(1\le l_0\le k-1\), and \(T=\binom M2+l_0\). Work with a complement \(H\) forbidding induced minimum-degree-two graphs of order \(k+2\). The clique with attached rooted trees attains \(T\). For the upper bound and all equality cases, induct on \(n\) for fixed \(k\). The base \(l_0=1\) follows by deleting a vertex of degree at most one from the full graph. At larger \(l_0\) any such vertex can again be peeled, and equality forces a degree-one deletion. We show \(e(H)<T\) when \(\delta(H)\ge2\) at the covered pairs. The exceptional pairs in each row form a terminal interval, so the induction for covered pairs never needs an unproved smaller pair.

Fix \(d\ge3\) for which the \(d\)-core \(A\) necessarily has order at most \(M\). The following exact sampling test certifies \(d\). If \(A\) had at least \(k+2\) vertices, sample that many vertices uniformly. Conditional on a vertex being sampled, fix \(d\) of its neighbors. The probability that at most one is sampled is largest when the core order is \(n\), as is seen by adding non-neighbors to the sampling population. Put \(P_j=(n-k-2)_j/(n-1)_j\), where \((x)_j\) is the falling factorial and \(P_j=0\) if there are too few exclusion slots. The probability that some \(d-1\) designated neighbors are all excluded is \(dP_{d-1}-(d-1)P_d\): a sample with exactly one included is counted once, and a sample with zero included is counted \(d\) times before subtraction. The sum of the probabilities of inclusion of the core vertices is \(k+2\). Thus if \((k+2)(dP_{d-1}-(d-1)P_d)<1\), the sample can have minimum degree two, a contradiction. The checker finds \(d\) by this test, raising it to 3 if needed.

Write \(a=M-|A|,\ m=|A|,\ L=V(H)\setminus A,\ l=l_0+a\). At most \(d-1\) neighbors in \(A\) are available to any outside vertex. The core is either empty or has order at least \(d+1\). The removal order of vertices in \(L\), keeping the core, counts at most \(d-1\) edges per deletion. Hence if \(e(H)\ge T\), the number of missing edges \(p\) in \(A\) obeys
\[
 p\le l_0(d-2)-S,\qquad S=a(k+3/2-d-a/2).
\]
This follows by expanding \(\binom M2-\binom{M-a}2\) and subtracting \((d-1)l\).

## A bound when the core is empty

Set \(q=d-1\). On an empty core, \(H\) is \(q\)-degenerate. In a peeling order, each vertex contributes at most \(q\) later edges, capped by the number of vertices remaining after it. The total capacity is \(qn-\binom{q+1}2\). Define \(\Delta=qn-\binom{q+1}2-T\). A negative \(\Delta\) rules out \(e(H)\ge T\).

If \(\Delta<\binom q2\), there is a chain of induced minimum-degree-two sets starting at some size at most \(q+1\), ending at size at least \(n-(q-2)\), with every intermediate size. Start with the 2-core of the final \(q+1\) vertices of the peeling order. Let \(r_0\) be their number of rejected vertices. Their missing edges number at least \(\binom{q+1}2-\binom{q+1-r_0}2-r_0=\sum_{i=1}^{r_0}(q-i)\), by the 2-core peeling bound. If \(r_0\ge q-1\), the block is a forest and is missing at least \(\binom q2\) edges, which is impossible. Scan the earlier vertices in reverse order, taking each vertex with at least two neighbors in the selected set. For the \(i\)-th overall rejection, after the terminal block, at most \(i-1\) later vertices were rejected and at most one later neighbor was taken. Its degree to later vertices is at most \(i\), leaving a deficit of at least \(q-i\) relative to capacity. Reaching \(q-1\) rejections would therefore lose \(\binom q2\) edges. This proves the chain, and the checker uses it only if the end is at least \(k+2\). The initial order is at most \(q+1=d\le k+2\) in all tested pairs.

## Contract a small supported set to bound exterior edges

Assume \(A\ne\varnothing\). Every \(A\)-subset of order at least \(m-d+2\) retains minimum degree two. Consequently \(L\) has no induced minimum-degree-two set of any order from \(a+1\) through \(R=a+d-1\). Later we prove that \(A\) has a minimum-degree-two subset of every size from 3 through \(m\), which lets us use \(R=k-1\) instead.

For either valid choice of \(R\), choose a largest subset \(W\subseteq L\) of order \(c\le a\) with minimum degree at least two. Allow the empty set, so \(c=0\) or \(3\le c\le a\). If \(c>0\), any other vertex has at most one \(W\)-neighbor: adding a vertex with two neighbors gives a larger such set or a forbidden order. Contract \(W\) to one vertex, discard its internal edges, and denote the resulting simple graph from \(H[L]\) by \(K\). If \(c=0\), let \(K=H[L]\).

A cycle in \(K\) of length at most \(R-c\) can be combined with all of \(W\) to get a larger minimum-degree-two set. For a cycle avoiding the contracted vertex, add all its vertices, and for one through it, add the remaining path. Its two endpoints retain their anchor edges to \(W\). The new set's order is at most \(R\), so it contradicts maximality of \(W\) or the forbidden interval. Thus \(K\) has girth at least \(R+1-c\).

The edge savings use the peeling budget and the support \(A\cup W\) **jointly**. The number of edges in \(W\) or joining \(W\) to \(A\) is at most \((d-1)c\) by the deletion order for the \(d\)-core. There are at most \(a-c\) vertices outside \(A\cup W\) with two or more neighbors in this union. Otherwise \(a-c+1\) of them, together with \(A\cup W\), form the forbidden set. All other outside vertices have at most one neighbor in \(A\). Therefore
\[
 e(H[L])+e(A,L)\le (d-1)c+(l-c)+(a-c)(d-2)+e(K)
 = l+a(d-2)+e(K).
\]
In particular \(e(H)\ge T\) requires \(p\le e(K)-S\). The checker bounds \(e(K)\) for every possible \(c\) and uses the maximum. If the computed bound is below \(S\), the case is strict.

The upper bound on \(e(K)\) is the irregular Moore bound of Alon, Hoory and Linial. If the number \(v\) of vertices is below the girth lower bound \(g=R+1-c\), use \(v-1\). If \(g\le3\), use the trivial complete-graph bound. Otherwise let \(x=2e/v-1\) when \(e\ge v\). For odd \(g=2r+1\), the bound requires \(1+(x+1)\sum_{i=0}^{r-1}x^i\le v\). For even \(g=2r\), it requires \(2\sum_{i=0}^{r-1}x^i\le v\). The checker uses these increasing expressions and tests them by exact integer multiplication. [Alon, Hoory and Linial, Theorem 1](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf)

## Grow the core to all padding sizes

The bounds just proved give a numerical upper bound \(p^\star\) on \(p\). Write \(e_\star=\binom m2-p^\star\). Some adjacent pair in \(A\) has at least \(\lceil4e_\star/m-m\rceil\) common neighbors whenever this bound is positive. Indeed the number of common neighbors of adjacent \(u,v\) is at least \(\deg(u)+\deg(v)-m\). Averaging over edges and using \(\sum\deg(v)^2\ge 4e(A)^2/m\) proves the claim. Such a pair and its common neighbors supply a nested sequence of minimum-degree-two sets of every size from 3 through the seed size \(s_0=2+\lceil4e_\star/m-m\rceil\).

Grow any selected set \(U\) by adding a vertex with at least two neighbors in \(U\). For \(|U|>m-d\), every remaining vertex has at least two neighbors in \(U\) by its minimum degree in \(A\). For sizes \(s\in[s_0,m-d]\), being unable to add a vertex would imply \(p\ge(m-s)(s-1)\), by counting missing cut edges. The minimum of this concave expression over the interval is attained at the ends. Thus if \(s_0\ge3\) and either \(s_0>m-d\) or \(p^\star<\min((m-s_0)(s_0-1),d(m-d-1))\), the padding exists in every size. After this test, use \(R=k-1\) in the contracted bound. For \(a\ge2\) one may also use the simpler \(e(H[L])\le a l(l-1)/(2\min(l,k-1))\) from the Erdős–Gallai bound on a uniform induced \(\min(l,k-1)\)-subset of \(L\). The bound \(e(A,L)\le l+a(d-2)\) makes this alternative directly comparable to \(S\).

For \(a=1\) and \(a=0\) after full padding, the corresponding conclusions of the [prior analytic proof](erdos-614-entire-band-k294.md) apply verbatim. At \(a=1\), the outside graph is a forest or a chordless spanning cycle, and the singles inject into zeros. The resulting slack \(k+1-d-l+\lceil(l-1)/2\rceil\) is checked directly to be positive. The argument needs \(d\ge3\), since it deletes one vertex of the core. At \(a=0\) it is a forest, and there can be at most one anchor per component, since a path between two anchors can be padded using a nearly complete \(A\). Equality would leave a degree-one vertex outside \(A\), contradicting the minimum-degree assumption.

## The interval \(37\le k\le293\)

For these \(k\) the simpler bounds suffice. Pick the same sampling degree \(d\) for all \(n\le2k\) by using the endpoint \(n=2k\). Use \(l_0=k-1\) for upper bounds on the peeling loss and outside edges. The checker excludes the empty core directly by the budget. For each remaining \(a\) with \(p^\star=(k-1)(d-2)-S\ge0\), it verifies \(r-\lfloor2p^\star/r\rfloor\ge d\), where \(r=m-1-\lfloor2p^\star/m\rfloor>0\). To justify the test, choose a vertex of \(A\) of degree \(r'\ge r\). If its neighborhood's largest connected component has order \(c'\), the edges missing between distinct components number at least \(r'(r'-c')/2\). Thus \(c'\ge r'-\lfloor2p^\star/r'\rfloor\ge d\). Its center vertex and a growing connected tree in that component give the seed order \(d+1\) and all smaller sizes down to a triangle. The remaining cutoff \(p^\star<d(m-d-1)\), checked by the code, makes the core expandable just as above. Then for \(a\ge2\) the checker uses the Erdős–Gallai upper bound at \(l=k-1+a\). These upper bounds also cover every smaller \(l_0\), by monotonicity.

The checker prints 580 individual pairs certified for \(5\le k\le36\) above the base, and 257 complete rows for \(37\le k\le293\). The previously established uniform argument covers \(k\ge294\). The only uncovered pairs from the checker, in \((n,k)\) order, are \((10,5)\) and the eleven listed above. No Lean verification or publication-priority claim is made.
