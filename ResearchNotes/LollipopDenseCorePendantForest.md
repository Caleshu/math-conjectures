# Exact lollipop maximality with a dense core and pendant forest

Let \(H_G(u,v)\) be the expected hitting time of \(v\) from \(u\) for simple random walk, and let \(HT(G)\) sum \(\max(H_G(u,v),H_G(v,u))\) over unordered distinct pairs.

**Theorem.** Let \(k\ge80\) and \(k/2\le \ell\le k\) be integers. Start with a \(k\)-vertex graph \(C\) in which every vertex is missing at most \(k/4\) neighbors, and attach rooted trees with \(\ell\) new vertices in total. Each component outside \(C\) has exactly one attachment edge to \(C\); different components can attach at the same or different core vertices. Then \(HT(G)\le HT(L(k+\ell,k))\), with equality only for the lollipop itself. Here the lollipop consists of a \(k\)-clique and one pendant path with \(\ell\) new vertices.

This is a restricted-class theorem for the exact extremal question of [Palacios, Tamura, Wiberg and Petojević, §3](https://arxiv.org/abs/2611.34295), not an assertion about all connected graphs. See [AFTD's same-root splicing theorem](https://rainwangphy.github.io/aftd-platform/blog/2026-12-04-op-2435-3/) and [its dense-core completion result for a pendant path](https://rainwangphy.github.io/aftd-platform/blog/2026-12-05-op-2435/). We use the former explicitly and give the different-root comparison and an explicit completion bound below. No Lean or priority claim is made.

## 1. Estimates on the core

Write \(q=|E(C)|\), \(m=q+\ell\), and \(d\) for the maximum missing degree. In any such attachment the core Laplacian is unchanged when the attached trees are eliminated from the first-step equations for a target in \(C\). At a root \(r\), a branch of \(s\) new vertices adds \(2s\) to the right-hand side at \(r\): the trip into the branch and back has expected duration \(2s\). In fact, the mean time to cross a bridge from its endpoint on a shore with \(e\) internal edges is \(2e+1\), as one sees by summing the first-step equations multiplied by degrees over that shore. Thus the additional right-hand side on the grounded core consists of nonnegative entries of total at most \(2\ell\).

On the zero-sum space the core Laplacian is \(kI-L_{\overline C}\), where \(L_{\overline C}\) has norm at most \(2d\). The latter follows by bounding \((z_i-z_j)^2\le2(z_i^2+z_j^2)\) on each missing edge. Hence effective resistances in \(C\) are at most \(2/(k-2d)\le4/k\). Each column of the inverse grounded Laplacian is nonnegative and at most its source diagonal entry, which is the resistance to ground; these facts follow from the voltage maximum principle. Therefore the attachment increases each core-to-core hitting time by an amount in \([0,8]\).

For a core target \(v\), compare the pure-core hitting times with the test function \(0\) at \(v\), \(k-1\) elsewhere. The residual degree minus Laplacian of the test function is nonpositive at neighbors of \(v\) and at most \(k\) at each of at most \(d\) nonneighbors. Multiplying by the nonnegative grounded inverse yields the upper bound \(k-1+4d\) in the pure core. With any attachment the upper bound is \(K=k-1+4d+8\le3k\). Between two attachments on the same core, the difference of hitting times between the same core vertices has absolute value at most \(8\).

When one vertex is in the core and the other in an attachment, the maximum always points outward, from the core to the attachment. Indeed, on every required tree edge with \(s\) descendant vertices, the outward and inward costs are respectively \(2m-(2s-1)\) and \(2s-1\). The difference is at least \(2m-4\ell+2>K\), by \(q\ge k(k-1-d)/2\) and \(k\ge80\). The core segment in the opposite direction costs at most \(K\).

## 2. Merge all paths, including at different roots

First, apply [the published same-root path splicing lemma](https://rainwangphy.github.io/aftd-platform/blog/2026-12-04-op-2435-3/) at a deepest branching vertex, or to two paths attached at the same core root. On removing the two arms of lengths \(a,b\), the graph remaining is connected and retains at least \(q\ge\ell+1\ge a+b+1\) edges, as required by that lemma. Joining the arms strictly increases \(HT\) and reduces the number of exterior leaves. Repeat until every nonempty attachment is a single path and no two such paths share a root.

Now pick paths \(A,B\) of lengths \(a,b\ge1\) at distinct core roots. Detach the first edge of \(A\) and attach that end to the far end of \(B\), preserving the order on \(A\). Let \(s=a+b\). Crossing the \(b\) extra edges toward \(A\) costs \(b(2m-2a-b)\); in reverse it costs \(b(2a+b)\), by summing bridge costs. Each of the first \(j\) edges toward a vertex at depth \(j\) of \(B\) loses \(2a\) in outward cost and gains \(2a\) inward. The two directions along \(A\) itself are unchanged.

The following are lower bounds on the change in the sum of pair scores.

- For each core vertex paired with every vertex of \(A\) or \(B\), the outward direction wins in both graphs by §1. The core segment costs at worst \(K\) extra loss for each \(A\)-pair when its target root changes, and at worst \(8\) for each \(B\)-pair with unchanged root. The sum of the outward changes, before these losses, is \(ab(2m-2s-1)\).
- For each exterior vertex outside \(A\cup B\), both directions of each \(A\)-pair gain at least \(b(2a+b)-K\): the smaller of the two added bridge costs is \(b(2a+b)\) since \(m\ge2a+b\), and the old and new core segments are both in \([0,K]\). For \(B\)-pairs the loss is at most \(2aj+8\) at depth \(j\). The net lower bound per such vertex is \(ab(2a-1)-aK-8b\).
- Each old \(A\)-\(B\) pair at depths \(i,j\) has score at most \(2m(i+j)+K\); its new score is nonnegative. The total loss is at most \(ab[m(s+2)+K]\).
- Pairs inside \(A\) are unchanged. Pairs inside \(B\) lose at most \(2a\) per edge between them, totaling at most \(ab(b^2-1)/3\) since the sum of distances on a \(b\)-vertex path is \((b^3-b)/6\).
- Pairs disjoint from \(A\cup B\) lose at most \(8\) each. Their tree segments are unchanged and any core segment joins the same two core vertices, so only the change in grounded forcing matters.

All decompositions use the strong Markov property at mandatory crossings and roots. Dividing the resulting sum by \(ab\), using \(s\le\ell\le k\), and discarding the nonnegative \(2a-1\) term gives
\[
\frac{\Delta HT}{ab}
\ge m(k-2)-k(2k+1)-k^2/3-2k(K+8)-K-16k^2.
\]
Indeed the combined cost from core-segment losses on arm pairs is at most \((k+\ell-s)(K/b+8/a)\) after division, and the pairs outside the arms cost at most \(8\binom{2k}{2}/(ab)\). Substituting \(K\le3k\) and \(m\ge3k^2/8-k/2\) gives the lower bound \((3k/8-307/12)k^2-19k>0\) for \(k\ge80\). Thus the merge is strictly favorable. Repeating gives one pendant path with the original core.

## 3. Complete the core

If there are \(f>0\) missing edges, add them all. For a core vertex \(u\) and a path vertex at depth \(i\), the outward time from \(u\) is the pure-core time to the root plus \(2qi+i^2\), using the bridge costs. The outward direction remains the larger one. Completing the core gains at least \(2fi-4d\) on each such pair, also valid if \(u\) is the root. For core pairs the old score is at most \(k-1+4d+8\); the new score is at least \(k-1\), so the loss is at most \(4d+8\) per pair. For pairs within the path the outward direction only increases and the inward direction is unchanged. Hence
\[
\Delta HT\ge fk\ell(\ell+1)-4dk\ell-(4d+8)\binom{k}{2}.
\]
After division by \(fk\) this is bounded below by \(\ell(\ell-3)-6(k-1)>0\) for \(\ell\ge k/2\), \(k\ge80\), since \(d\le f\). Thus equality requires neither a merge nor completion, which gives exactly the stated lollipop.

**Remaining question.** No step here proves that an unrestricted maximizer admits this decomposition. In particular, a cycle or another nontrivial block on the sparse side of the graph, or an outside component joined to the core by more than one edge, is not handled.
