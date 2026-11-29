# Erdős #614 at the second boundary, with all equality cases

For the ERSS band \(k+2\le n\le2k\), the formula
\[
 f(n,k)=\frac{(n-k-1)(n+k-2)}2
\]
holds whenever \(2n\le3k+4\). Every extremal graph in that range is the complement of a clique on \(k+1\) vertices with rooted trees attached. At the new boundary \(2n=3k+4\), the first case outside the repository's exact computer table is \((n,k)=(11,6)\), with \(f=30\) and \(3{,}074{,}610\) labeled extremizers. The subsequent boundary cases are \((14,8),(17,10),\ldots\). [Existing Lean range and small table](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/Erdos614/README.md) · [Proof of the preceding boundary](erdos-614-sharp-boundary-and-equality.md)

## Setup

Take the complement \(H\), which forbids an induced subgraph on \(M+1\) vertices of minimum degree at least two. Here \(M=k+1\) and \(J=n-k-2\). The added boundary is \(M=2J+1\). The condition \(n\le2k\) means \(J\ge2\) at this boundary. We give a uniform proof for \(J\ge3\) and an exhaustive check for the last case \(J=2\). Write \(T=\binom{M}{2}+J+1\) for the edge target in the complement. It suffices to prove strict inequality \(e(H)<T\) when \(H\) has minimum degree at least two. Otherwise deleting a vertex of degree at most one reduces to the previous boundary theorem, and an extremizer must have degree exactly one at that vertex. Conversely, the clique with rooted trees attains \(T\). Its labeled count is \(\binom{n}{M}M n^J\) by the matrix-tree calculation in the preceding note.

Put \(F=\{v:d_H(v)\ge J+2\}\), \(L=V(H)\setminus F\), \(f=|F|\), \(a=M-f\), and \(l=|L|=J+1+a\). Any vertex of \(F\) in an \((M+1)\)-set retains at least two neighbors, as exactly \(J\) vertices are removed. In particular \(f\le M\). A subset of \(L\) of size \(a+1\) with every vertex having two neighbors in its union with \(F\) would give a forbidden \((M+1)\)-set. Call the vertices of \(L\) with at least two neighbors in \(F\) the set \(G\); call those with exactly one neighbor the singles, and those with none the set \(Z\). Put \(\gamma=|G|\), \(z=|Z|\) and \(t=a-\gamma\). We have \(t\ge0\). If \(a=0\), include all \(J+1\) vertices of \(L\) together with \(J+1\) vertices from \(F\), including the at most \(J+1\) neighbors in \(F\) of vertices of \(L\). Since every \(L\) vertex has degree at least two, this is forbidden.

Here are three consequences of this gluing rule.

1. If \(t=0\), singles have no neighbors in \(G\) or among other singles. An edge to \(G\) would let its single join all of \(G\). An edge to another single would let the pair join \(a-1\) vertices of \(G\). A vertex of \(Z\) has at most one neighbor in \(G\), as two would let it join all of \(G\).
2. If \(t=1\), singles have no edges to each other, because a pair with an edge could join all of \(G\). At most one single has a neighbor in \(G\), because two with such neighbors could join all of \(G\).
3. If \(t=2\) and every single has at least three neighbors in \(L\) with \(z=0\), we can join three singles to all of \(G\), provided we have at least three singles. If the singles induce a component of size at least three, select a connected triple in it. Each selected single retains its neighbor in \(F\) and one in the triple. Otherwise the singles induce a graph of maximum degree at most one, so each single has at least two neighbors in \(G\).

## When \(1\le a\le J\)

Here \(f\ge J+1\) and \(l\le M+1\). The 2-core of every induced subgraph on \(L\) has at most \(a\) vertices. A larger core could be filled with vertices of \(F\) to size \(M+1\). As in the previous boundary proof, peeling gives \(e(H[L'])\le\binom a2+|L'|-a\) whenever \(a\le|L'|\) and \(L'\subseteq L\). An empty core gives a forest with at most \(|L'|-1\) edges, and a core of size \(c\ge1\) gives at most \(\binom c2+|L'|-c\). Both estimates imply the stated bound.

Let \(X=e(F,L)\), \(X_0=l+aJ\), and \(Y_0=\binom a2+l-a\). Put \(\Delta=\sum_{v\in G}(J+1-d_F(v))\). The cross-edge loss is \(X_0-X=tJ+z+\Delta\). At least \(\max(0,\gamma-\Delta)\) vertices of \(G\) are isolated in \(H[L]\), because a vertex with \(J+1\) neighbors in \(F\) has no neighbor in \(L\). Removing these isolates still leaves at least \(l-a=J+1\ge a\) vertices, so the bound with \(Y_0\) saves at least that many edges. The combined savings from \(X_0+Y_0\) are therefore at least \(a+t(J-1)+z\).

The raw slack \(T-\big(\binom f2+X_0+Y_0\big)\) is \(a(J-a)-(J+1)\). After the savings the slack is at least
\[
 (a-1)(J-a)-1+t(J-1)+z.
\]
If \(t\ge1\) or \(z\ge2\), this is positive for \(J\ge3\). In the remaining cases \(t=0,z\le1\), there are at least \(J\) singles. By rule 1 and minimum degree two, \(z=1\) and all singles are adjacent to the unique zero vertex. If \(a\ge2\), that vertex and two singles can join \(a-2\) vertices of \(G\) and all of \(F\), giving a forbidden set. If \(a=1\), the zero vertex and two singles can join \(f-1\) vertices of \(F\), by retaining both singles' neighbors in \(F\) and omitting some other vertex. The resulting set again has exactly \(M+1\) vertices and minimum degree at least two.

## When \(a\ge J+1\)

Here \(f\le J\). Set \(X_0=l+a(f-1)\), \(Q=\sum_{v\in L}(J+1-d_H(v))\ge0\). With \(X=e(F,L)\), we have
\[
 2e(H)=2e(H[F])+X+(J+1)l-Q.
\]
For \(f\ge1\), the cross-edge loss obeys \(X_0-X\ge t(f-1)+z\) since each member of \(G\) has at most \(f\) neighbors in \(F\). For \(f=0\), \(X=0<X_0=J+1\). The slack of the estimate with \(X_0\), full \(F\) and \(Q=0\) is
\[
 2T-\big(f(f-1)+X_0+(J+1)l\big)=a(J-1)-J(J+1).
\]
It is positive for \(a\ge J+3\) if \(J\ge4\). At \(J=3\) the only zero slack in that range occurs at \(a=6,f=1,l=10\). Equality would require \(X=l\) and \(Q=0\), so all ten vertices of \(L\) are singles and \(H[L]\) is 3-regular. It contains a seven-vertex induced subgraph with no isolated vertex. If a component has at least seven vertices, grow a connected set of seven within it. Otherwise there are two components, each of size at least four, and we can grow connected sets of three and four in distinct components. The seven singles can then join \(F\), a contradiction.

For \(a=J+1,f=J\), the raw slack is \(-(J+1)\). We show \(X_0-X+Q>J+1\).

- If \(t\ge2\), the cross-edge loss is at least \(2(J-1)>J+1\) for \(J\ge4\). At \(J=3\) only \(t=2,z=0\) can attain equality, and equality would also force \(Q=0\). Then all singles have three neighbors in \(L\), so rule 3 applies. There are \(J+1+t=6\) singles.
- If \(t=1\) and \(z\ge3\), the cross-edge loss alone suffices. For \(z\le2\), at least \(J+1-z\) singles have degree at most \(1+z\), by rule 2. Thus the combined loss is at least
\[
 J-1+z+(J+1-z)(J-z)>J+1.
\]
The last inequality follows from \(u=J-z\ge1\), since the expression becomes \(2J-1+u^2\).
- If \(t=0\), all \(J+1-z\) singles have degree at most \(1+z\). For \(z\le J-2\) the combined loss is at least
\[
 z+(J+1-z)(J-z)=J+(J-z)^2>J+1.
\]
For \(z\ge J-1\), the degree of a zero vertex is at most \(J+1\): at most \(z-1\) neighbors are in \(Z\), at most \(J+1-z\) are singles, and at most one is in \(G\). Any two zero vertices attaining degree \(J+1\) are adjacent and each has a neighbor in \(G\). The pair would glue to \(a-1\) vertices of \(G\) retaining those neighbors, and all of \(F\). Therefore at most one zero vertex attains full degree, giving \(Q\ge z-1\) from \(Z\) alone. At \(z=J-1\), the two singles also contribute at least two to \(Q\). Hence the loss is at least \(2J-1>J+1\) both at \(z=J-1\) and for \(z\ge J\).

For \(a=J+2,f=J-1\), the raw slack is \(-2\). We show \(X_0-X+Q>2\).

- If \(t\ge2\), the cross-edge loss is at least \(2(J-2)\), which suffices for \(J\ge4\). At \(J=3\) equality could only occur at \(t=2,z=0,Q=0\). The singles again have three neighbors in \(L\), and rule 3 gives a contradiction, with six singles available.
- If \(t=1,z\ge2\), the cross-edge loss is at least three. For \(z\le1\), rule 2 yields at least \(J+1-z\) singles of degree at most \(1+z\), so \(Q\ge(J+1-z)(J-z)>2\).
- If \(t=0,z\ge3\), the cross-edge loss suffices. For \(z\le2\), rule 1 yields combined loss at least \(z+(J+1-z)(J-z)=J+(J-z)^2>2\).

This proves strictness in all cases for \(J\ge3\).

## Finite endpoint and checks

For \((n,k)=(8,4)\), the public table already gives \(f=15\). An independent exhaustive scan of labeled complements proves that all 17,920 maximizers have 13 complement edges and peel to \(K_5\) by three degree-one deletions, agreeing with \(\binom85\cdot5\cdot8^2\). The scan adds vertices in order, tries every neighbor mask among earlier vertices, and rejects a branch whenever a newly formed six-vertex window has minimum degree at least two. It also rejects branches whose current size plus all unassigned edges is less than 13. It accepted 17,920 leaves and found zero peeling failures. [Runnable finite endpoint checker](erdos-614-n8-check.js)

I checked the arithmetic in the symbolic proof across 215,392,229 \((J,a,t,z)\) combinations with \(3\le J\le125\), treating the finite structural equality cases as such. The added theorem is a written proof, with a finite graph enumeration only for \((8,4)\). It has not been ported to Lean. It neither resolves the remaining ERSS band nor establishes publication priority.
