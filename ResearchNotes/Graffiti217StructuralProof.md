# Graffiti.pc 217: a short structural proof

**Status:** Complete alternate proof of a previously solved conjecture, not a first solution and not Lean-formalized here. [Kenta Kitamura's Lean proof](https://github.com/KitaKen1/wowii-graph-conjecture-217-lean) was publicly submitted on July 28, 2026 and [accepted by Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/pull/4656) on August 4. Kitamura's proof classifies 39 exceptional degree sequences. The proof below instead uses a two-group degree rigidity lemma and reduces the nontraceable closure to one graph. The draft was produced by a GPT-6.3 Astra run and checked and edited before posting.

**Theorem.** A connected finite simple graph with Havel–Hakimi residue 2 and no spanning path has a spanning tree with at least seven leaves. This is the nontrivial case of [Written on the Wall II, Conjecture 217](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=129).

Write \(L(G)\) for the maximum number of leaves of a spanning tree of \(G\), and \(d_1\ge\cdots\ge d_n\) for its degrees. The Havel–Hakimi residue is the number of zeros left upon repeatedly deleting a positive maximum degree and reducing that many largest remaining entries by one.

## 1. Two consequences of residue two

Define
\[
f(s)=\left\lfloor\frac{(s-1)^2}{4}\right\rfloor.
\]

### Lemma 1

If a graphical sequence of length \(s\ge2\) has residue two and degree sum \(2m\), then
\[
m\ge f(s).
\]
Moreover, if its maximum entry is \(D\), then
\[
m\ge D+f(s-1) \qquad (s\ge3).
\tag{1}
\]

**Proof.** The assertion is immediate for \(s=2,3\). One Havel–Hakimi reduction removes exactly \(D\) edges and preserves the residue. Inductively,
\[
m-D\ge f(s-1).
\]
Since \(D\ge 2m/s\), this gives
\[
m\ge \left\lceil\frac{s f(s-1)}{s-2}\right\rceil=f(s)
\]
for \(s\ge4\), where the last identity follows by separating even and odd \(s\). This also proves (1). \(\square\)

For reference, the values are
\[
\begin{array}{c|rrrrrrrrrrr}
s&2&3&4&5&6&7&8&9&10&11&12\\ \hline
f(s)&0&1&2&4&6&9&12&16&20&25&30.
\end{array}
\]

A useful iterated version is that for any set \(U\) of \(u\) vertices, with \(n-u\ge2\),
\[
|E(G)|\ge f(n-u)+\sum_{v\in U}d_G(v)-\binom u2.
\tag{2}
\]
Indeed, at the \(i\)-th reduction, starting with \(i=1\), the maximum remaining degree is at least \(d_i-(i-1)\): among the original \(i\) highest-degree vertices at least one remains, and its degree has decreased by at most \(i-1\). Summing the first \(u\) reductions proves (2).

The next lemma is the key restriction on degree sequences.

### Lemma 2 (two-group rigidity)

Suppose a graphical sequence of residue two is partitioned into groups \(A,B\), of sizes \(r,t\), respectively, where \(r\ge t\ge2\). Suppose:

* every entry of \(B\) is at most \(t-1\);
* at most \(r-t\) entries of \(A\) exceed \(r-1\).

Then every entry of \(A\) equals \(r-1\), and every entry of \(B\) equals \(t-1\).

**Proof.** Induct on \(r-t\).

If \(r=t\), every entry is at most \(t-1\). Lemma 1 gives
\[
m\ge f(2t)=t(t-1),
\]
which is also the maximum possible number of edges under that degree bound. Thus all entries equal \(t-1\).

Suppose \(r>t\). We first observe that the maximum degree must be attained in \(A\). Otherwise all entries are at most \(t-1\), contradicting Lemma 1, since
\[
(r+t)(t-1)<2f(r+t)
\]
when \(r>t\).

Perform a Havel–Hakimi reduction deleting a maximum entry from \(A\), breaking ties among entries to be reduced in favor of \(A\). Call the two remaining groups \(A'\) and \(B'\).

Every entry of \(B'\) is still at most \(t-1\). We claim that at most \(r-t-1\) entries of \(A'\) exceed \(r-2\).

If the deleted maximum was at most \(r-2\), this is immediate. Otherwise the reduction decreases every remaining entry of \(A\) that was at least \(r-1\): there are at most \(r-1\) such entries, and entries of \(B\) are at most \(t-1\le r-2\). Consequently only original entries exceeding \(r-1\) can now exceed \(r-2\), and if there were any such entries, one was deleted.

The induction hypothesis therefore applies. It gives
\[
A'=(r-2)^{\,r-1},\qquad B'=(t-1)^t.
\]

In particular, no entry of \(B\) was decreased. Hence the deleted degree was at most \(r-1\).

It cannot have been at most \(r-2\), because it was a maximum entry and every remaining entry of \(A'\) equals \(r-2\): reducing even one of them would require an original entry of at least \(r-1\).

Thus the deleted degree was exactly \(r-1\), and all \(r-1\) remaining entries of \(A\) were decreased. The original groups were precisely
\[
A=(r-1)^r,\qquad B=(t-1)^t.
\]
\(\square\)

Here and below, exponents in degree sequences denote multiplicities.

## 2. The leaf bound reduces the order to at most eleven

Assume from now on that
\[
R(G)=2,\qquad L(G)\le6.
\]

We use the elementary observation that for every nonempty connected vertex set \(S\),
\[
|N_G(S)\setminus S|\le L(G).
\tag{3}
\]
To see this, take a tree spanning \(S\), attach each external neighbor to it by one edge, and extend the resulting tree to a spanning tree. Extending a tree one vertex at a time cannot decrease its number of leaves.

In particular,
\[
\Delta(G)\le6.
\tag{4}
\]

First suppose \(\Delta(G)=6\), and choose a vertex \(v\) of degree six. Put
\[
A=N(v),\qquad B=V(G)\setminus N[v],\qquad b=|B|=n-7.
\]

Each vertex \(a\in A\) has at most one neighbor in \(B\), by applying (3) to \(\{v,a\}\). Thus there are at most six edges between \(A\) and \(B\).

Every vertex \(x\in B\) at distance two from \(v\) has at most one neighbor in \(B\). Indeed, take a path \(vax\) and apply (3) to its three vertices. The five vertices of \(A\setminus\{a\}\) are already external neighbors.

Every vertex \(x\in B\) at distance at least three from \(v\) has degree at most two. For a shortest \(v,x\)-path, the five neighbors of \(v\) off the path and the \(d(x)-1\) neighbors of \(x\) off the path are distinct external neighbors of that path. Thus
\[
5+d(x)-1\le6.
\]

It follows, even using the weaker bound of two for the number of neighbors within \(B\), that
\[
\sum_{x\in B}d(x)\le6+2b.
\]
Consequently,
\[
2|E(G)|\le42+6+2(n-7)=2n+34.
\]
For \(n\ge12\), this contradicts Lemma 1, since
\[
2f(n)>2n+34.
\]

If instead \(\Delta(G)\le5\), then
\[
2f(n)\le 2|E(G)|\le5n,
\]
which excludes \(n\ge13\). At \(n=12\), equality is necessary, so \(G\) is 5-regular.

We dispose of this equality case with a standard elementary observation.

### Lemma 3

Every connected \(d\)-regular graph on \(2d+2\) vertices has a Hamiltonian path.

**Proof.** The case \(d=1\) is vacuous, so suppose \(d\ge2\).

A longest path \(P=p_1\cdots p_k\) in a connected graph of minimum degree \(d\) has at least \(\min(n,2d+1)\) vertices. Indeed, if it is not spanning, the two endpoint-neighbor index sets that would produce a cycle through \(P\) must be disjoint, so \(k-1\ge2d\).

Thus, if \(G\) is not traceable, a longest path has exactly \(2d+1\) vertices, and there is exactly one vertex \(x\) outside it.

The \(d\) neighbors of \(x\) on \(P\) are internal and no two are consecutive. Let \(Y\) consist of their successors along \(P\).

Then
\[
\{x,p_1\}\cup Y
\]
is independent. Indeed, adjacency of two successors allows the corresponding segment of \(P\) to be reversed and \(x\) inserted, producing a spanning path. Adjacency of \(p_1\) to a successor similarly produces a spanning path starting at \(x\). The remaining nonadjacencies follow immediately from maximality of \(P\).

This gives an independent set of size \(d+2\). But in a \(d\)-regular graph with \(d>0\), an independent set cannot contain more than half the vertices, by counting its incident edges. Here half the order is \(d+1\), a contradiction. \(\square\)

We have proved that **any counterexample must have**
\[
n\le11.
\tag{5}
\]

## 3. Apply Hamiltonian-path closure

Let \(H\) be the Hamiltonian-path closure of \(G\): repeatedly add an edge between nonadjacent vertices whose degree sum is at least \(n-1\), until no such pair remains.

By the Bondy–Chvátal closure theorem for Hamiltonian paths,
\[
G\text{ is traceable}\quad\Longleftrightarrow\quad H\text{ is traceable}.
\]
This version also follows immediately by adjoining one universal vertex and applying the Hamiltonian-cycle closure theorem.

Suppose for a contradiction that \(H\) is not traceable.

Let \(U\) be the set of universal vertices of \(H\), and put \(u=|U|\). Let \(D\) be the maximum degree of a nonuniversal vertex of \(H\). Such a vertex exists since \(H\) is not complete.

Choose a nonuniversal vertex \(x\) of degree \(D\), and put
\[
r=D+1,\qquad t=n-1-D.
\]
Thus \(r+t=n\). The \(t\) nonneighbors of \(x\) have degree at most
\[
n-2-D=t-1
\tag{6}
\]
in \(H\), since \(H\) is closed.

In particular \(t\ge2\), because \(H\) is connected.

We now establish a strong restriction on \(D\).

### Claim
\[
2D<n+u-2.
\tag{7}
\]

**Proof.** Suppose instead that \(2D\ge n+u-2\). Equivalently,
\[
r-t\ge u.
\]

Partition the vertices into
\[
A=N_H[x],\qquad B=V(H)\setminus A.
\]
The degrees **in the original graph \(G\)** satisfy the hypotheses of Lemma 2:

* the \(t\) vertices of \(B\) have degree at most \(t-1\), by (6);
* among the \(r\) vertices of \(A\), only the \(u\) universal vertices of \(H\) can have degree exceeding \(D=r-1\);
* \(u\le r-t\).

Consequently Lemma 2 forces the original degree sequence, with this partition, to be
\[
d_G(a)=r-1\quad(a\in A),\qquad
d_G(b)=t-1\quad(b\in B).
\tag{8}
\]

If \(r=t\), then \(G\) is a connected \((t-1)\)-regular graph on \(2t\) vertices, and Lemma 3 gives a Hamiltonian path.

If \(r>t\), every pair of vertices of \(A\) has degree sum at least
\[
2r-2\ge n-1.
\]
Thus \(A\) is a clique in \(H\).

Every nonuniversal vertex of \(A\) already has all its \(D=r-1\) neighbors inside this clique. Hence the only edges between \(A\) and \(B\) in \(H\) are those incident with \(U\).

Furthermore, (6) and (8) show that every vertex of \(B\) has degree exactly \(t-1\) in \(H\). Therefore \(H[B]\) is \((t-1-u)\)-regular.

Connectivity implies that \(u\ge 1\), and the degree of a vertex of \(B\) implies \(u\le t-1\). To assemble a spanning path we need a cover of \(B\) by at most \(u\) paths. For \(u\le t-2\), add \(u-1\) universal vertices to \(H[B]\).

This works because every vertex of \(H[B]\) then has degree at least
\[
(t-1-u)+(u-1)=t-2
\]
in a graph of order \(t+u-1\). Since \(u\le t-1\), we have
\[
2(t-2)\ge t+u-2
\]
whenever \(u\le t-2\). Ore's Hamiltonian-path condition therefore gives a spanning path. Removing the added \(u-1\) universal vertices gives a cover of \(B\) by at most \(u\) paths.

The exceptional case is \(u=t-1\), when \(B\) is independent. In that case (8) and the fact that all edges from \(B\) must go to \(U\) force every vertex of \(B\) to be adjacent to every vertex of \(U\) already in \(G\). Each vertex in \(A\setminus U\) is also adjacent in \(G\) to every other vertex of \(A\), since it has degree \(r-1\) and cannot have neighbors in \(B\). Thus each vertex of \(U\) has at least
\[
(r-u)+t=r+1
\]
neighbors in \(G\), contradicting (8).

We may therefore cover \(B\) by at most \(u\) paths. The clique \(A\setminus U\) gives one more path. Using the universal vertices of \(U\) as connectors joins these paths into a Hamiltonian path of \(H\), a contradiction.

This proves (7). \(\square\)

## 4. The remaining closure has very few edges

Write
\[
F=H-U,\qquad N=|V(F)|=n-u.
\]

By (7), the maximum degree in \(F\) is bounded by
\[
\Delta(F)\le D-u
<\frac{N-2}{2}.
\]
Equivalently,
\[
\boxed{\Delta(F)\le\left\lfloor\frac{N-3}{2}\right\rfloor.}
\tag{10}
\]

Since \(H\) is the join of \(K_u\) and \(F\), if \(F\) could be covered by \(u+1\) paths, the universal vertices could join them into a spanning path. Hence
\[
\boxed{\operatorname{pc}(F)\ge u+2.}
\tag{11}
\]
In particular,
\[
N\ge u+2,\qquad u\le\left\lfloor\frac{n-2}{2}\right\rfloor.
\tag{12}
\]

We also have an edge lower bound for \(F\).

Apply (2) to the set \(U\) in the original graph \(G\). Since
\[
|E(G)|
\le |E(F)|+\sum_{v\in U}d_G(v),
\]
we obtain
\[
\boxed{|E(F)|\ge f(N)-\binom u2.}
\tag{13}
\]

The rest of the proof is a small case analysis using just (5), (10), (11), and (13). No graph enumeration is needed.

### Cases \(u=0,1,2\)

For \(u=0\), (10) immediately contradicts Lemma 1.

For \(u=1,2\), compare (10) with (13):
\[
f(N)-\binom u2
\le |E(F)|
\le \frac N2\left\lfloor\frac{N-3}{2}\right\rfloor.
\tag{14}
\]

For even \(N=2k\), the difference between \(f(N)\) and the rightmost expression is
\[
k(k-1)-k(k-2)=k.
\]
For odd \(N=2k+1\), it is
\[
k^2-\frac{(2k+1)(k-1)}2=\frac{k+1}{2}.
\]

For \(u=1\), both differences are positive. For \(u=2\), we have \(N\ge4\), and both differences are greater than one. Thus (14) is impossible in either case.

### Case \(u=3\)

By (5) and (12),
\[
5\le N\le8.
\]
The following bounds result:
\[
\begin{array}{c|c|c|c}
N&\Delta(F)\text{ at most}&
|E(F)|\text{ at least by (13)}&
\operatorname{pc}(F)\text{ at least}\\ \hline
5&1&1&5\\
6&1&3&5\\
7&2&6&5\\
8&2&9&5
\end{array}
\]

Each row is impossible:

* \(N=5\): a path-cover number of five requires an edgeless graph.
* \(N=6\): maximum degree one and at least three edges force a perfect matching, whose path-cover number is three.
* \(N=7\): a graph of maximum degree two is a disjoint union of paths and cycles. Its path-cover number is the number of components. With at least five components on seven vertices, it has at most three edges.
* \(N=8\): maximum degree two permits at most eight edges.

Thus \(u\ne3\).

### Case \(u=4\)

Here
\[
6\le N\le7.
\]

If \(N=7\), then
\[
\Delta(F)\le2,\qquad |E(F)|\ge f(7)-6=3,
\qquad \operatorname{pc}(F)\ge6.
\]
A graph of maximum degree two on seven vertices requiring at least six paths has at most one edge, a contradiction.

Therefore the only remaining possibility is
\[
u=4,\qquad N=6,\qquad n=10.
\]

By (11), \(F\) requires at least six paths, so it is edgeless. Consequently
\[
H=K_4\vee\overline{K_6}.
\tag{15}
\]

Finally, \(u\ge5\) is excluded by (5) and (12).

We have reduced every possible counterexample to a spanning subgraph of the single graph (15).

## 5. The last possibility forces at least seven leaves

Let \(A=U\), \(|A|=4\), and \(B=V(F)\), \(|B|=6\). The set \(B\) is independent in \(G\).

Write \(m=|E(G)|\), let \(\Delta=\Delta(G)\le6\), and let \(q\) be the number of edges of \(G[A]\).

Because every edge has an endpoint in \(A\),
\[
m\le\sum_{a\in A}d_G(a)\le4\Delta.
\]
On the other hand, (1) gives
\[
m\ge\Delta+f(9)=\Delta+16.
\]
Thus
\[
4\Delta\ge\Delta+16,
\]
forcing \(\Delta=6\), and consequently
\[
m\ge22.
\]

Let \(c\) denote the number of edges between \(A\) and \(B\). Then
\[
m=c+q,\qquad c+2q\le24.
\]
It follows that
\[
c=2m-(c+2q)\ge44-24=20.
\tag{16}
\]

Thus at most four of the twenty-four possible edges between \(A\) and \(B\) are missing.

In particular, at least two vertices of \(B\) are adjacent to every vertex of \(A\). Choose one such vertex \(b\).

If some vertex \(a\in A\) is adjacent to all six vertices of \(B\), then \(\{a,b\}\) is a connected dominating set. It gives a spanning tree with at least eight leaves.

Otherwise every vertex of \(A\) misses at least one vertex of \(B\). By (16), each misses exactly one. Since \(G\) is connected, these four missing neighbors cannot all be the same vertex of \(B\). Choose \(a_1,a_2\in A\) having different missing neighbors.

Then
\[
N_G(a_1)\cup N_G(a_2)\supseteq B.
\]
The three vertices
\[
\{a_1,b,a_2\}
\]
form a connected dominating set: \(b\) is adjacent to all of \(A\), and \(a_1,a_2\) together dominate \(B\).

Attaching every other vertex to this three-vertex connected set gives a spanning tree with at least
\[
10-3=7
\]
leaves.

Either way,
\[
L(G)\ge7,
\]
contrary to the hypothesis.

This eliminates the last possible counterexample and proves the theorem. \(\square\)

---

## 6. Conclusion for Conjecture 217

The conjectured hypothesis is
\[
L(G)\le 4\,\mathbf 1_{\{R(G)=2\}}+2.
\]

* If \(R(G)\ne2\), then \(L(G)\le2\). Every spanning tree is consequently a path, so \(G\) is traceable.
* If \(R(G)=2\), then \(L(G)\le6\), and the theorem above gives a Hamiltonian path.

Hence
\[
\boxed{
L(G)\le4\,\mathbf 1_{\{R(G)=2\}}+2
\quad\Longrightarrow\quad
G\text{ has a Hamiltonian path}.
}
\]

The argument uses the residue through actual Havel–Hakimi reductions and their induced degree bounds. It does not assume that residue two implies independence number two, nor does it rely on any external computation.
