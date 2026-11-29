# Erdős #614 one step beyond the formalized range, with equality cases

Let \(f(n,k)\) be the minimum number of edges of an \(n\)-vertex graph in which every \(k+2\) vertices induce a vertex of degree at least \(k\). For integers \(k\ge1\) and \(k+2\le n\) with \(2n\le3k+3\),
\[
 f(n,k)=\frac{(n-k-1)(n+k-2)}2.
\]
Moreover, every extremal graph is the complement of a clique on \(k+1\) vertices with trees attached to its clique vertices. Each attached tree has one root in the clique, and every nonclique vertex belongs to such a tree. Trees of size one at clique vertices are allowed.

The previous Lean theorem in the existing repository reaches \(2n\le3k+2\). This adds \(n=(3k+3)/2\) for odd \(k\). The first additional pair beyond the repository's exact small-\(n\) table is \((n,k)=(12,7)\), where \(f=34\). The proof below retains the complement setup and degree split from the existing argument. Its new ingredient is that tight cross-edge counts force isolated vertices in the low-degree induced subgraph, or a pair that can be added to the high-degree set. This also gives the equality classification. [Andrew's statement and prior range](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/Erdos614/README.md) · [Prior proof](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/Erdos614/PROOF.md) · [Original problem](https://www.erdosproblems.com/614)

## Complement form and an elementary gluing rule

Put \(M=k+1\) and \(J=n-k-2\). The complement \(H\) has \(M+1+J\) vertices and no induced subgraph on \(M+1\) vertices of minimum degree two. Our range is \(M\ge2J+2\). Set
\[
 T=\binom M2+J+1.
\]
We prove \(e(H)\le T\). In fact, if \(J\ge1\) and \(H\) has minimum degree at least two, we prove the strict inequality \(e(H)<T\).

For the minimum-degree-two case let \(F=\{v:d_H(v)\ge J+2\}\) and \(L=V(H)\setminus F\). Every vertex of \(F\) in an \(M+1\)-subset retains at least two neighbors there, since only \(J\) vertices are removed. Consequently, if \(W\subseteq L\) has \(d_{F\cup W}(w)\ge2\) for all \(w\in W\) and \(|F|+|W|=M+1\), then \(F\cup W\) is forbidden. Also, if all vertices of \(W\subseteq L\) have two neighbors within \(W\) and \(a+1\le |W|\le M+1\), where \(a=M-|F|\), then \(W\) can be filled with vertices of \(F\) to size \(M+1\) and is likewise forbidden.

In particular \(f=|F|\le M\). Set \(a=M-f\), \(l=|L|=J+1+a\), and let \(\Gamma\) comprise the vertices of \(L\) with at least two neighbors in \(F\). Put \(\gamma=|\Gamma|\) and \(X=e(F,L)\). The first gluing observation gives \(\gamma\le a\). Every vertex of \(L\) has degree at most \(J+1\), so for \(f\ge1\)
\[
 X\le l+\gamma(\min(f,J+1)-1).
\]
When \(f=0\), use \(X=0\).

If \(a=0\), \(|L|=J+1\) and each vertex of \(L\) has at most one neighbor in \(F\). Choose \(M+1-|L|\) vertices of \(F\) including every such neighbor. This is possible because at most \(J+1\) are needed and \(M+1-|L|=M-J\ge J+2\). The resulting \(M+1\)-set retains the full degree of every vertex of \(L\), and all chosen vertices of \(F\) retain degree at least two. This is a contradiction.

## Case \(1\le a\le J\)

Here \(f\ge J+2\) and \(l\le M+1\). No induced subgraph of \(H[L]\) of minimum degree two has more than \(a\) vertices, by gluing. The same holds in every induced subgraph on \(l'\ge a\) vertices of \(L\). Peel vertices of degree at most one until the 2-core remains. If the core has \(c\ge1\) vertices, it contributes at most \(\binom c2\), and peeling contributes at most \(l'-c\). The expression \(\binom c2-c\) is nondecreasing for \(c\ge1\). If the core is empty, the graph is a forest and has at most \(l'-1\) edges. Since \(\binom a2-a\ge-1\), we obtain
\[
 e(H[L'])\le \binom a2+l'-a
 \qquad(a\le|L'|=l',\ L'\subseteq L).
\]
Write \(X_0=l+aJ\) and \(Y_0=\binom a2+l-a\). Then \(X\le X_0\), \(e(H[L])\le Y_0\), and direct expansion gives
\[
 T-\left(\binom f2+X_0+Y_0\right)=fa-(a+1)(J+1).
\]

For \(2\le a\le J-1\), when this interval is nonempty, the right side is nonnegative. Indeed it is smallest over \(M\ge2J+2\) at \(M=2J+2\), where it is the concave quadratic \((a-1)(J+1-a)-a\). Both endpoints \(a=2,J-1\) give \(J-3\ge0\). If \(X<X_0\), the edge bound is strict. If \(X=X_0\), all \(a\) vertices of \(\Gamma\) use their full degree \(J+1\) in \(F\), so they are isolated in \(H[L]\). Taking \(l'=l-a=J+1\ge a\) in the peeling bound saves \(a\) edges and again gives strictness.

For \(a=1\) and for \(a=J\), the displayed arithmetic slack is at least \(-1\). In each case we save at least two edges from \(X_0+Y_0\).

- If \(a=1\), \(H[L]\) is a forest. If every vertex in \(L\) has a neighbor in \(F\), any edge of \(H[L]\) glues a pair to \(F\), which is impossible. With at most one vertex of \(\Gamma\), minimum degree two then fails at the other vertices of \(L\). In particular \(X=X_0\) is impossible, since it would give every vertex in \(L\) a neighbor in \(F\). If \(X=X_0-1\) and some vertex has no neighbor in \(F\), the single missing unit must come from that vertex. Indeed \(X_0-X=(1-\gamma)J+\sum_{v\in\Gamma}(J+1-d_F(v))+|\{v\in L:d_F(v)=0\}|\). Thus \(\gamma=1\) and its vertex has \(J+1\) neighbors in \(F\). It is isolated in the forest, saving one further edge. If all vertices had a neighbor, the earlier pair argument applies. Finally \(X\le X_0-2\) already suffices.
- If \(a=J\ge2\), equality \(X=X_0\) isolates all \(J\) vertices in \(\Gamma\), which saves \(J\ge2\) edges. For \(X=X_0-1\), \(\gamma=J\), because having fewer good vertices loses at least \(J\) cross edges. At most one good vertex can have fewer than \(J+1\) neighbors in \(F\). At least \(J-1\) good vertices are consequently isolated within \(L\). Removing those vertices in the peeling bound saves at least \(J-1\ge1\) edges. Together with the one missing cross edge this saves at least two. Again \(X\le X_0-2\) already suffices.

Thus \(e(H)<T\) throughout Case I.

## Case \(a\ge J+1\)

Summing the degrees on \(L\) gives
\[
 2e(H)\le f(f-1)+ X+(J+1)l.
\]
If \(f>J+1\), substitute \(X\le l+aJ\). The slack in twice the edge bound is
\[
 2T-\big(f(f-1)+X_0+(J+1)l\big)
 =a(2f+a-2J-3)-J(J+1)>0.
\]
Indeed \(f\ge J+2\) and \(a\ge J+1\) imply \(a(2f+a-2J-3)\ge a(a+1)>J(J+1)\).

If \(1\le f\le J+1\), use \(X\le l+a(f-1)\). The same bound also holds strictly at \(f=0\), since \(X=0<l-a=J+1\). The slack now is
\[
 a(M-J-2)-J(J+1)\ge0,
\]
since \(M\ge2J+2\) and \(a\ge J+1\). Equality requires \(M=2J+2\) and \(a=f=J+1\). For equality in the graph bound, each vertex of \(L\) has degree \(J+1\), and \(X=l+a(f-1)\) with \(f-1=J\ge1\). Thus there are \(a\) good vertices, all with their full degree in \(F\), and all other vertices of \(L\) have exactly one neighbor in \(F\). The \(a=J+1\) other vertices must form a clique since they have \(J\) neighbors in \(L\) and none can be good. Choose two vertices of that clique and \(J\) of the good vertices. This set of \(a+1\) vertices glues to all of \(F\), a contradiction. Strictness follows.

## Peeling and all equality cases

If \(J=0\), the \(M+1\)-vertex graph itself has some vertex of degree at most one. Deleting it gives \(e(H)\le\binom M2+1\), with equality exactly when the deleted vertex has degree one and the rest is \(K_M\).

For \(J\ge1\), the minimum-degree-two case is strictly below the target as shown above. Otherwise delete a vertex of degree at most one and induct on \(J\). The new graph has the same forbidden-set property and meets the required range with \(J-1\). This proves the upper bound. At equality each deletion has degree exactly one and the final graph is \(K_M\). Conversely, take \(K_M\) and add \(J+1\) vertices, one at a time, each with exactly one edge to an existing vertex. This gives exactly \(T\) edges. Any subset containing a nonclique vertex has a last-added such vertex with at most one neighbor in that subset, so the forbidden \(M+1\)-set cannot occur. This construction is precisely the clique with rooted trees attached.

For \(M\ge3\) the clique is the uniquely determined 2-core. For a fixed choice of its \(M\) labeled vertices, the rooted forest consists of trees with exactly one of those roots in each component. The number of forests is \(M n^{J}\): the rooted matrix-tree determinant is that of \(nI-\mathbf{1}\mathbf{1}^{\mathsf T}\) on the \(J+1\) nonroot vertices, with eigenvalues \(M\) once and \(n\) repeated \(J\) times. With the \(\binom nM\) ways to choose the clique, there are exactly \(\binom nM M n^J\) labeled extremal graphs. The special case \(M=2\) in this range is \((n,k)=(3,1)\), with three labeled extremal graphs.

Finally take the complement. Subtracting \(T\) from \(\binom n2\) gives the formula above. The proof and equality description are mathematical, with the finite check below serving as a cross-check. The extra range and equality classification are not currently formalized in Lean.

## Finite checks

I exhaustively enumerated all labeled graphs through \(n=7\) for the applicable parameters, screened each possible forbidden subset in the complement and checked the full deletion certificate on every graph meeting the extremal edge target. All results agreed, including all 360 labeled extremizers at \((n,k)=(6,3)\) and all 735 at \((7,4)\). The three arithmetic bounds were also checked across 211,950 triples with \(1\le J\le150\) and \(2J+2\le M\le2J+10\).


## Independent checks and the next boundary

The independent audit checked all three algebraic identities and their inequalities in 2,930,200 integer cases. A separate labeled-graph enumeration reproduced the optimum and all counts through \(n=7\), including 360 at \((6,3)\) and 735 at \((7,4)\). It directly tests each allowed window in the complement.

The uniform threshold cannot simply be replaced by \(2n\le3k+4\) for all \(k\): at \((n,k)=(5,2)\), the complement of two triangles sharing a vertex is admissible and has 4 edges, fewer than the displayed formula's 5. A four-vertex subset of the two triangles either misses the common vertex or has a vertex of degree at most one. The independent enumeration confirms \(f(5,2)=4\). This says nothing negative about the next boundary for larger \(k\).

For comparison, the older Pikhurko–Thomason sufficient condition becomes \(11k\ge 8n-14\) when their parameter \(j=2\). That condition does not cover the added boundary with \(J=n-k-2\ge1\). The Erdős–Reid–Schelp–Staton bound, as quoted in that paper, does cover the first boundary case \(J=1\) but not \(J\ge2\). This note makes no priority claim. [Pikhurko–Thomason, 2002](https://pikhurko.github.io/E/PikhurkoThomason02dm.pdf)
