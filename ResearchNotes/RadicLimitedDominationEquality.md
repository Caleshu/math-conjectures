# A characterization of the upper-extremal \(k\)-limited domination graphs

**Source:** Gordana Radić, [An improved lower and upper bound of the k-limited domination number](https://arxiv.org/abs/2610.01442), October 1, 2026, §5 Open Problem 2. Proposition 3 of the source gives equality for graphs with at least k universal vertices. [Božović–Radić–Kovijanić-Vukićević–Tepeh (2026)](https://link.springer.com/article/10.1007/s40314-026-03902-2), Theorem 17, also characterizes the k=1 case. The source characterizes the case \(k<\delta(G)\) and asks for the intermediate range \(\delta(G)\le k<\Delta(G)\). We give a recursive structural test, a strict upper bound in the isolate-free and universal-free intermediate case, and a recognition-complexity result. AI-assisted written proof independently audited; not human-refereed or Lean-formalized; no priority claim.

For a finite simple graph \(G\), a \(k\)-limited dominating set \(D\) dominates every vertex outside \(D\) and each vertex in \(D\) has at most \(k\) neighbors outside it. Its minimum size is \(\gamma_k^L(G)\). Call \(S=V(G)\setminus D\) *admissible at parameter \(k\)* if every member of \(S\) has an outside neighbor and every vertex outside \(S\) has at most \(k\) neighbors in \(S\). The maximum admissible cardinality is \(a_k(G)=n-\gamma_k^L(G)\).

## 1. The intermediate-degree construction

**Lemma.** If \(F\) has no isolated or universal vertices and \(1\le\delta(F)\le q<\Delta(F)\), then \(a_q(F)\ge q+1\). Equivalently, \(\gamma_q^L(F)\le |V(F)|-q-1\).

Write \(d=\Delta(F)\), choose a vertex \(w\) of degree \(d\), and set \(B=N(w)\), \(C=V(F)\setminus N[w]\). Here \(C\ne\varnothing\); \(d>q\). For a set \(S\) of size \(q+1\), admissibility requires every member to have an outside neighbor and that no vertex (necessarily outside \(S\)) be adjacent to all of \(S\).

**Case 1.** Some \(x\in C\) has degree at most \(q\). Every neighbor \(y\) of \(x\) misses at least one member of \(B\), since being adjacent to all \(d\) members and also \(x\notin B\) would contradict its degree bound. If \(N(x)\not\subseteq B\), choose one missed member of \(B\) for each \(y\in N(x)\), and extend to a \(q\)-set \(A\subseteq B\). The members of \(A\) have outside neighbor \(w\), \(x\) has an outside neighbor not in \(B\), and no vertex sees all of \(S=A\cup\{x\}\).

If instead \(N(x)\subseteq B\), choose \(y_0\in N(x)\) (it exists since there are no isolates). The vertex \(y_0\) misses some \(z\in B\setminus\{y_0\}\), because otherwise its degree would be at least \(d-1+2=d+1\), counting its neighbors \(w,x\). Extend \((N(x)\setminus\{y_0\})\cup\{z\}\) to a \(q\)-set \(A\subseteq B\setminus\{y_0\}\), possible since the starting set has at most \(q\) vertices and \(d-1\ge q\). Each neighbor of \(x\) except \(y_0\) belongs to \(A\) and hence misses itself; \(y_0\) misses \(z\). Thus \(S=A\cup\{x\}\) has no common neighbor, and every member has an outside neighbor (\(w\) for \(A\), \(y_0\) for \(x\)).

**Case 2.** Every vertex of \(C\) has degree at least \(q+1\). Choose \(v\in B\) of degree at most \(q\), which exists by the minimum-degree hypothesis (neither \(w\) nor vertices of \(C\) qualify). Choose any \(x\in C\). As \(w\in N(v)\setminus N(x)\), there are at most \(q-1\) common neighbors of \(v,x\). Each misses some member of \(B\setminus\{v\}\), since otherwise it sees all \(d\) members of \(B\) and also \(x\). Pick one such missed vertex per common neighbor and extend to a \((q-1)\)-set \(A\subseteq B\setminus\{v\}\). Then \(S=A\cup\{v,x\}\) has \(q+1\) vertices, no common neighbor, and every member has an outside neighbor: \(w\) for \(A\cup\{v\}\), and some vertex outside \(S\) for \(x\) because \(\deg(x)>q\). This gives the lemma.

In particular, a connected graph in Radić's requested intermediate range can attain equality only if it has a universal vertex.

## 2. Complete recursive characterization

Let \(P(F,q)\) be the property that no admissible set has size greater than \(q\). In the requested range, \(a_k(G)\ge k\) because \(k\) neighbors of a maximum-degree vertex form an admissible set, so \(\gamma_k^L(G)=n-k\) iff \(P(G,k)\).

Apply the first applicable rule below, repeating after each deletion, starting with \((F,q)=(G,k)\).

1. If \(F\) is empty or \(q=0\), **accept**.
2. If \(F\) has an isolated vertex, delete it and leave \(q\) unchanged.
3. If \(F\) has a universal vertex, delete it and replace \(q\) by \(q-1\).
4. If \(\Delta(F)\le q\), **accept** iff \(F\) contains no star forest with \(q+1\) edges as a (not necessarily induced) subgraph.
5. If \(\delta(F)\le q<\Delta(F)\), **reject**.
6. Otherwise \(q<\delta(F)\). **Accept** iff both of the following hold:
   * (a) Every \((q+1)\)-subset has a common neighbor.
   * (b) For every \(q\)-clique \(Q\), set \(W_Q=\bigcap_{v\in Q}N(v)\). If \(F[W_Q]\) is disconnected, for every connected component \(C\) of \(F[W_Q]\) run the following closure test. Mark \(Q\cup V(C)\), then repeatedly mark a vertex with at least \(q+1\) marked neighbors until no further marking is possible. The final marked set must contain a full closed neighborhood \(N_F[z]\) of some vertex \(z\).

Rules terminate; accepting is equivalent to the desired equality. This tests graph structures and monotone closures rather than enumerating all candidate dominating sets, and takes \(O_k(n^{k+3})\) time for fixed \(k\).

**Proof.** Rules 1–3 preserve \(P\). At \(q=0\) an admissible nonempty set is impossible (an outside neighbor would exceed capacity). Isolated vertices cannot lie in an admissible set. For a universal vertex \(u\), any admissible \(S\) of size \(>q\ge1\) must contain \(u\): an outside universal vertex sees every member. Removing \(u\) from \(S\) and \(F\) preserves each other member's outside neighbor and reduces every outside vertex's load by one. Conversely an admissible set of size \(>q-1\) in \(F-u\) lifts by adjoining \(u\), whose outside-neighbor condition follows from the nonempty complement. This proves the equivalence.

In Rule 4 capacity is automatic. If any admissible set has size at least \(q+1\), choose \(q+1\) of its vertices and for each choose one edge to the original complement. These edges form a disjoint collection of stars, with selected vertices as leaves. Conversely choose \(q+1\) leaves of a star forest with exactly \(q+1\) edges (choosing either end as leaf for a single edge); each has a neighbor outside, and \(\Delta(F)\le q\) makes it admissible. Rule 5 follows from the lemma above.

For Rule 6, failure of (a) gives an admissible \((q+1)\)-set immediately: minimum degree \(>q\) guarantees outside neighbors and absence of common neighbor guarantees capacity. Assume (a). For any initial marked set \(A\), its closure \(M\) is the unique smallest superset of \(A\) for which every outside vertex has at most \(q\) neighbors in the set. Each marking is forced in every such superset, and the terminal set itself has this property. In (b) the initial marked set has \(q+1\) or more vertices, so if a test's closure contains no full closed neighborhood, the closed-neighborhood condition is exactly that each marked vertex has an unmarked neighbor. Thus the closure is admissible of size \(>q\), disproving \(P\).

Conversely suppose there exists an admissible \(S\) of size \(>q\), and set \(D=V(F)\setminus S\). Every \((q+1)\)-subset of \(S\) has a common neighbor by (a), necessarily in \(S\) due to capacity at \(D\). Hence any clique in \(S\) of size at most \(q\) can be extended within \(S\): enlarge it temporarily to \(q+1\) vertices of \(S\) and take a common neighbor, which lies outside that temporary set because there are no loops. In particular \(S\) has a \(q\)-clique.

Choose any \(y\in D\) (there is an outside vertex by admissibility) and a \(q\)-clique \(Q\subseteq S\) maximizing the number of neighbors of \(y\) in \(Q\). We claim \(W_Q\cap D\ne\varnothing\). Otherwise \(y\) is not a common neighbor of \(Q\), hence \(Q\setminus N(y)\ne\varnothing\). By (a), \(Q\cup\{y\}\) has a common neighbor \(x\); our supposition forces \(x\in S\). Replacing a member of \(Q\setminus N(y)\) by \(x\) gives a \(q\)-clique inside \(S\) with strictly more neighbors of \(y\), contradiction. Also \(W_Q\cap S\ne\varnothing\) by the clique extension argument. Every vertex of \(W_Q\cap D\) already has \(q\) neighbors in \(Q\) and therefore has no edge to \(W_Q\cap S\). Thus \(F[W_Q]\) is disconnected, and some component \(C\) lies wholly in \(S\). The marking process starting from \(Q\cup V(C)\) remains in \(S\), since the latter satisfies capacity. Its closure contains no closed neighborhood because \(S\) itself contains none. This test violates (b), proving the converse.

For the time bound, after at most \(n\) deletions there is one terminal case. Rule 4 checks at most \(\binom{nq/2}{q+1}\) edge choices; Rule 6(a) checks at most \(\binom n{q+1}\) subsets, and (b) at most \(n\binom n q\) component tests. Each closure and final neighborhood check takes \(O(n^2)\) with counters, so the stated fixed-\(k\) bound follows.

## 3. Complexity when the parameter is part of the input

The equality recognition problem in the intermediate range is coNP-complete. Its complement has a polynomial certificate \(S\) admissible at parameter \(k\) with \(|S|>k\). For hardness, from a graph \(H\) of order \(m\ge2\) and an integer \(1\le t\le m\), form \(F=H\sqcup tK_2\) and adjoin a universal vertex to give \(G\); set \(k=m\). Then \(\delta(G)\le2\le k<\Delta(G)=m+2t\), as required. The universal deletion gives \((F,m-1)\), where capacity is automatic because \(\Delta(F)\le m-1\). Therefore
\[
a_{m-1}(F)=|V(F)|-\gamma(F)=m+2t-(\gamma(H)+t)=m+t-\gamma(H).
\]
By the deletion equivalence, \(\gamma_k^L(G)=|V(G)|-k\) holds exactly when \(a_{m-1}(F)\le m-1\), that is, \(\gamma(H)>t\). This is a polynomial reduction from the complement of ordinary Dominating Set. Thus the fixed-parameter-degree polynomial recognition bound should not be mistaken for a uniform polynomial algorithm.

## 4. Independent checks

The [checker](check-radic-limited-domination-equality.js) enumerates every labeled graph on 3–6 vertices and every eligible \(k\ge1\), compares a brute enumeration of all admissible sets against the recursive structural test, and finds no discrepancies across 77,432 graph/parameter pairs (3, 66, 1,745, 75,618 by order). The proof itself does not rely on these computations.
