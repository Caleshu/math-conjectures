# Many unit distances require large fields or large individual heights

Research draft for Erdős problem 668 · 12 December 2026 (New York)

Identify the plane with \(\mathbb C\). An edge has direction
\(v=z_x-z_y\), where \(|v|=1\), and may be oriented either way.
Write \(h(v)\) for the absolute logarithmic Weil height. All counts
below count unordered edges with multiplicity across equal directions.

## Results

**Theorem 1.** For fixed \(a,C\), on \(n\) distinct points there are
at most \(n^{1+o(1)}\) unit edges with
\[
           [\mathbb Q(v):\mathbb Q]\le a,\qquad h(v)\le C\log n .
\]
In fact the same holds with the height cutoff replaced by any
\(o(\log n\log\log n)\). Each edge may use a different number field
and different denominator primes.

**Theorem 2.** Suppose the counted unit differences lie in one
conjugation-stable number field \(L\) of degree \(D\) over \(\mathbb Q\).
For each fixed \(\delta>0\) there is \(c_\delta>0\) such that if
\(D\le c_\delta\log n\), fewer than \(n^{1+\delta}\) of the edges
can have
\[
       D h(v)\le c_\delta\log n\,
                    \log\!\left(\frac{\log n}{D}\right)           \tag{1}
\]
for all sufficiently large \(n\). When \(D\) is fixed, the number
with \(h(v)\le C\log n\) is at most
\[
        n\exp\!\left(O_{C,D}\!\left(
           \frac{\log n\log\log\log n}{\log\log n}\right)\right).
                                                                    \tag{2}
\]
No common denominator is assumed.

**Theorem 3.** In the same field, let each counted direction have
nonzero finite valuations at at most \(k\) conjugate pairs of primes,
with the primes and exponents permitted to vary from edge to edge.
With no height bound at all, the number of these edges is at most
\[
                    n\exp(O((D+k)\log\log(3n))).                  \tag{3}
\]
The prime set need not be shared between the edges. For comparison,
Schwartz [1] proves a near-linear bound for directions from one
multiplicative group of sufficiently small rank.

By Lee, Pohoata and Zhu [2, Theorem 2], the actual maximum satisfies
\(u(n)\gg n^{1+\delta_0}\) for some absolute \(\delta_0>0\). One
takes the whole set and rescales a most frequent length. It follows
that at most a vanishing proportion of edges in a maximizer can meet
the bounds of Theorem 1, after any common rotation. In particular,
if all the unit differences are in \(\mathbb Q(i)\), all but a
vanishing proportion must have rational coordinate denominators
whose least common multiple for that individual edge exceeds
\(n^{c\log\log n}\) for some \(c>0\). Indeed, \(h(v)\le\log q\) if
\(qv\in\mathbb Z[i]\) and \(|v|=1\). Apply (1) with
\(D=2\) and any \(0<\delta<\delta_0\).
These restrictions leave open the number of maximizing configurations
up to congruence [3].

## 1. Conventions and a graph reduction

Write \(N\mathfrak p\) for the norm of a finite prime of \(L\) and
let \(\operatorname{ord}_{\mathfrak p}\) take integer values. Our
normalization is
\[
  Dh(v)=\sum_{\mathfrak p}\max(0,-\operatorname{ord}_{\mathfrak p}v)
                        \log N\mathfrak p
          +\sum_{\sigma:L\to\mathbb C}\log^+|\sigma(v)|.
\]
This is independent of the choice of field after division by \(D\).
Since \(\bar v=v^{-1}\), the two valuations at conjugate finite
primes are opposites, and the same holds for logarithms at the
embeddings \(\sigma,\sigma\circ c\), with \(c\) complex conjugation
in \(L\). A fixed finite prime of \(c\) contributes zero. If \(c\)
is trivial, all unit differences are \(\pm1\) and there are at most
\(n\) edges. Otherwise all archimedean embeddings pair up. Translations
allow the positions in each connected component to be in \(L\), by
summing its unit differences from a root.

We first explain how to handle any set of unrecorded finite prime
pairs, when at most \(k\) of these pairs are active (nonzero
valuation) on each edge. Other finite valuations, if any, will
already be fixed on the graph under consideration.

For each unrecorded pair designate at random one prime
\(\mathfrak p\) as the denominator side and keep an edge if all
its negative valuations in these pairs are on the designated sides.
Only finitely many pairs occur. There is a choice retaining at least
\(2^{-k}\) of the edges in proportion. Now
\[
            \ell_{\mathfrak p}(xy)
                       =-\operatorname{ord}_{\mathfrak p}(z_x-z_y)
                       \ge0
\]
for every designated prime. The relation of having the same label at
\(\mathfrak p\) means \(\operatorname{ord}_{\mathfrak p}(z_x-z_y)\ge0\)
for points in the same component. It is an equivalence relation,
using value \(+\infty\) at zero. On retained edges, distinct labels
at \(\mathfrak p\) mean precisely \(\ell_{\mathfrak p}>0\).

Take \(0<\eta\le1\). If \(m_0>0\) edges remain, choose a vertex
subset \(P\) maximizing \(e(P)/|P|^{1+\eta}\) for the retained graph.
Hereafter \(e\) in graph reductions counts just the retained edges.
Write \(s=|P|,\ m=e(P),\ d=m/s\). Thus
\(d\ge m_0/n^{1+\eta}\). For \(T\subset P\) we have
\[
 e(T)\le m(|T|/s)^{1+\eta}\le d|T|,\qquad
 e(T,P\setminus T)\ge(1-2^{-\eta})d\min(|T|,s-|T|).                \tag{4}
\]
For the second inequality subtract the two internal bounds and use
\(t^{1+\eta}\le 2^{-\eta}t\) for \(t\le1/2\).
In particular this graph is connected.

## 2. Separating the changing prime labels

At each designated prime pick a most frequent label in \(P\)
as default. Let \(U_{\mathfrak p}\) be the vertices with another
label and let \(m_{\mathfrak p}\) be the number of edges with different
labels there. Every nondefault label class has size at most \(s/2\).
Sum (4) over those classes and use \(1-2^{-\eta}\gg\eta\). This gives
\[
  d|U_{\mathfrak p}|\ll m_{\mathfrak p}/\eta,\qquad
  \sum_{x\in U_{\mathfrak p}}\deg(x)
        \le2d|U_{\mathfrak p}|+m_{\mathfrak p}
        \ll m_{\mathfrak p}/\eta .
\]
The degree is in the graph on \(P\). Since
\(\sum m_{\mathfrak p}\le km\), deleting the vertices having
more than \(Ck/\eta\) nondefault labels costs at most \(m/4\) edges
for a sufficiently large absolute \(C\). If \(k=0\) there is nothing
to delete.

Independently mark each pair (prime, nondefault label) with probability
\(\eta/2\). Keep an edge if every nondefault label shared by both
endpoints is unmarked, and every nondefault label occurring at only
one endpoint is marked. There are \(O(k/\eta)\) shared labels and
at most \(2k\) nonshared ones. Thus for some marking a fraction
at least \(\exp(-O(k))(\eta/2)^{2k}\) survives. An unmarked nondefault
label on a vertex now propagates along every surviving edge, and
is constant throughout that component. In a component where the
prime is active anywhere, every nondefault vertex at that prime
therefore has a marked label, and no edge joins two equal nondefault
labels.

Finally choose independently at each prime one of the following two
types with equal probabilities. Edges with equal labels are always
kept. An edge with distinct labels is retained at this prime only
in the indicated case.

* Type I allows one default and one nondefault label.
* Type II allows two nondefault labels.

Some choice retains a further fraction \(2^{-k}\) or more.
Within a connected component of the resulting graph, each prime is
inactive everywhere or has the following structure.

* For type I, choose a point \(z_*\) of the default label. Define
  \(b_{\mathfrak p}(x)=\max(0,-\operatorname{ord}_{\mathfrak p}
  (z_x-z_*))\). Every active edge joins a positive value to zero,
  and \(\ell_{\mathfrak p}(xy)=b_{\mathfrak p}(x)+b_{\mathfrak p}(y)\).
  All neighbors of a vertex with positive value have the default
  label.
* For type II, every edge is active. Indeed if one active edge
  occurs, its endpoints are nondefault, and no surviving edge leads
  from a nondefault label to a default one.

Thus there are at most \(k\) active type II primes per component.
The total cost of Sections 1–2, apart from passage to \(P\), is a
factor \(\exp(O(k\log(2/\eta)))\).

## 3. A packing principle

We will arrange, within each final component, constants
\(t_{\mathfrak p}\) and nonnegative vertex weights
\(b_{\mathfrak p}(x)\) satisfying
\[
 \ell_{\mathfrak p}(xy)=t_{\mathfrak p}
                       +b_{\mathfrak p}(x)+b_{\mathfrak p}(y),
 \quad b_{\mathfrak p}(x)b_{\mathfrak p}(y)=0.                    \tag{5}
\]
We also require that whenever \(b_{\mathfrak p}(x)>0\), any two
neighbors \(y,y'\) of \(x\) satisfy
\[
           -\operatorname{ord}_{\mathfrak p}(z_y-z_{y'})
                                  \le t_{\mathfrak p}.            \tag{6}
\]
Type I already has these properties with \(t_{\mathfrak p}=0\).
Constant valuations take all weights zero. Finite prime pairs whose
valuations were recorded initially likewise take weights zero,
designating the denominator side if needed.

For one \(\sigma\) from each archimedean pair, suppose we have real
\(t_\sigma\) and nonnegative \(b_\sigma(x)\) such that
\[
   |\sigma(z_x-z_y)|\asymp
              \exp(t_\sigma+b_\sigma(x)+b_\sigma(y)),\qquad
   b_\sigma(x)b_\sigma(y)=0.                                      \tag{7}
\]
When \(b_\sigma(x)>0\) all the \(\sigma(z_y)\) for neighbors \(y\)
must have diameter \(O(\exp t_\sigma)\). The implied constants are
absolute. For example, if the log absolute values on edges lie in
one unit interval, use its left endpoint as \(t_\sigma\) and all
weights zero.

**Claim.** In a graph satisfying these conditions the number of edges
is at most \(C_0^D\) times the number of vertices for an absolute
constant \(C_0\).

Choose a vertex \(x\) of maximum weight
\[
       W_x=\sum_{\mathfrak p}b_{\mathfrak p}(x)\log N\mathfrak p
                         +\sum_{\sigma} b_\sigma(x),
\]
with one representative per pair in each sum. For two distinct
neighbors \(y,y'\) set \(v=z_x-z_y,\ v'=z_x-z_{y'}\) and
\(\rho=v/v'\ne1\).

At \(\mathfrak p\) with \(b_{\mathfrak p}(x)>0\), (5)–(6) give
\(\operatorname{ord}_{\mathfrak p}(1-\rho)\ge b_{\mathfrak p}(x)\).
The same holds at \(\bar{\mathfrak p}\), because \(\rho\) is a unit
at this pair of primes and \(1-\bar\rho=-(1-\rho)/\rho\).
Otherwise the sum of the two valuations of \(1-\rho\) is bounded
below by \(-|b_{\mathfrak p}(y)-b_{\mathfrak p}(y')|\), using (5)
for the opposite valuations of \(\rho\). In both cases this gives
\[
  \operatorname{ord}_{\mathfrak p}(1-\rho)+
  \operatorname{ord}_{\bar{\mathfrak p}}(1-\rho)
   \ge 2b_{\mathfrak p}(x)-b_{\mathfrak p}(y)-b_{\mathfrak p}(y').
                                                                    \tag{8}
\]
At primes fixed by conjugation the valuation of \(1-\rho\) is
nonnegative.

For the archimedean pair set \(u=\sigma(v), w=\sigma(v')\).
Its contribution to the absolute norm of \(1-\rho\) is
\[
         |1-u/w||1-w/u|=\frac{|u-w|^2}{|u||w|}.
\]
For fixed \(x,\sigma\) assign each neighbor \(y\) a bounded complex
coordinate \(T_\sigma(y)\). If \(b_\sigma(x)=0\), use
\(T_\sigma(y)=e^{t_\sigma}/u\). If \(b_\sigma(x)>0\), use
\(T_\sigma(y)=e^{-t_\sigma}(\sigma(z_y)-\sigma(z_{y_0}))\) with
any one fixed neighbor \(y_0\). In either case (7) gives
\[
  \frac{|u-w|^2}{|u||w|}
    \le C_1 e^{-2b_\sigma(x)+b_\sigma(y)+b_\sigma(y')}
                     |T_\sigma(y)-T_\sigma(y')|^2 .               \tag{9}
\]
For the first case use \(|u-w|^2/(|u||w|)=
|u||w||1/u-1/w|^2\). The second follows from the formula directly.

The absolute norm is both the product of the archimedean factors
and the product of powers of finite prime norms with their valuations.
Combining (8) and (9) yields
\[
       \prod_\sigma C_1 |T_\sigma(y)-T_\sigma(y')|^2
             \ge e^{2W_x-W_y-W_{y'}}\ge1 .
\]
Thus the bounded vectors \((T_\sigma(y))_\sigma\) are pairwise
separated by an absolute positive constant in supremum norm.
Partition each bounded coordinate disk into a constant number of
cells of smaller diameter. At most \(C_0^D\) vectors are possible.
The same weights and conditions persist after any vertex deletions,
so repeatedly remove a maximum-weight vertex to prove the claim.

## 4. Edges of bounded height

Suppose each counted edge satisfies \(D h(v)\le W\), where \(W\ge1\).
Fix \(Y\ge2\). First record the exact signed valuations for prime
pairs of norm at most \(Y\) and the integer parts rounded down of
\(\log|\sigma(v)|\) for one embedding from each pair. There are
at most \(Q=\lceil D(Y+1)\rceil\) entries, since there are at most
\(D\) primes over any rational prime. The sum of their absolute
values is \(O(W+D)\). Hence the number of records is at most
\[
        \exp\!\left(O\left(Q\log(2+(W+D)/Q)\right)\right),
\]
by counting weak compositions and including signs. Keep the most
frequent record. This ensures (7) with weights zero.

For the remaining primes the sum of all positive denominator
exponents per edge is at most \(k=\lfloor W/\log Y\rfloor\).
Apply Sections 1–2. In each resulting component, consider the primes
of type II active there. At most \(k\) of them occur, and on any edge
their exponents are positive integers of sum at most \(k\). There
are at most \(2^k\) possible vectors by counting compositions. Keep
the most frequent vector in each component. Now (5)–(6) hold, with
constant valuations for these type II primes. Apply the packing claim.

If \(m_{\rm all}\) is the original count, tracking the factors lost
before and after choosing \(P\) gives
\[
 \log(m_{\rm all}/n)
 \le \eta\log n+
 O\!\left(D+Q\log(2+(W+D)/Q)+k\log(2/\eta)\right).                \tag{10}
\]
This holds for positive count and \(0<\eta\le1\), with absolute
constants. Indeed after the initial records and orientation step
the density \(d=m/s\) on \(P\) is at least \(m_0/n^{1+\eta}\).
The further retained fraction of \(m\) is at least
\(\exp(-O(k\log(2/\eta)))\) and the final count at most \(C_0^D s\).

For (1) write \(r=(\log n)/D\), choose \(Y=\sqrt r\) and take
\(W=c_\delta\log n\log r\). Assume \(r\ge 1/c_\delta\) and
\(c_\delta\) small. Then \(Q=O(\log n/\sqrt r)\),
\(k\le 2c_\delta\log n\), and the term involving \(Q\), divided by
\(\log n\), is at most
\(O(r^{-1/2}\log(2+\sqrt r\log r))\). Choose a fixed
\(\eta<\min(1,\delta/2)\) and then \(c_\delta\) small to make (10)
strictly less than \(\delta\log n\). For (2), take
\(Y=\sqrt{\log n}\), \(W=CD\log n\) and \(\eta=1/\log\log n\).
For fixed \(D\) and \(W=o(\log n\log\log n)\), (1) directly gives
the near-linear bound.

## 5. Removing all bounds on the exponents

We prove (3) using only the number of active prime pairs. Run
Sections 1–2 with every finite prime pair unrecorded and
\(\eta=\min(1,1/\log n)\). We explain how to obtain (5)–(7) at
additional cost \(\exp(O((D+k)\log\log(3n)))\).

**Tree observation.** Take a rooted finite tree with at most \(n\)
leaves. Each branching node has a real height, nonincreasing going
down a path. Ignore unary nodes. Assign a pair of distinct leaves
the height of their lowest common ancestor. The pairs can be colored
with \(O(\log^2(3n))\) colors so that in each component of one
color there are earlier and later leaves, all its edges go between
the two kinds, and there is \(t\) with these properties:

* Each earlier leaf \(x\) has the same height \(h_x\ge t\) on all
  its incident pairs of this component.
* The height between any two distinct later leaves is at most \(t\).

For a proof, follow a path from the root, always entering a child
with the largest leaf count, until a single leaf remains. List the
off-path subtrees in order of departure from the path, breaking ties
arbitrarily, with the terminal leaf last. The height between leaves
in different listed parts is the height of the departure of the
earlier part. Recurse within each off-path subtree. Its leaf count
is at most half the preceding one, so there are \(O(\log(3n))\)
recursion levels.

Color a pair by the recursion level where it first lies in different
listed parts and the first differing bit of the binary indices of
those parts, padded to equal length. On a connected component of
one color the recursion node and preceding binary prefix are fixed.
Thus the two bit values split the parts into an earlier and a later
interval. Take \(t\) equal to the largest departure height of the
later parts, assigning the terminal leaf any height below all
branching heights. This proves the observation. A subset of the
pairs has the same conclusion, as do parallel occurrences of a pair
of labels. A forest is also allowed if all the pairs lie within
individual trees.

**Finite primes.** For an active type II prime in one component,
use the distinct labels as leaves. For two distinct labels the
number \(-\operatorname{ord}_{\mathfrak p}(z_y-z_{y'})>0\) is
well-defined independently of representatives. It is the height of
the lowest common ancestor in the usual tree of nested valuation
balls: split a cluster into the classes of having pair height
strictly less than the maximum in that cluster, then recurse.
Apply the tree observation, keeping a most frequent color for each
prime successively. For an earlier vertex put
\(b_{\mathfrak p}(x)=h_x-t\) and for a later vertex put zero.
This proves (5)–(6), since coincident later labels give a height
at most zero (take terminal height zero here). There are at most
\(k\) primes per original component to handle.

**Archimedean pairs.** For one \(\sigma\) from each pair, use the
complex points \(\sigma(z_x)\). Choose a randomly shifted square grid
with dyadically nested side lengths. More explicitly, choose a
largest side \(L_0\) larger than eight times the maximum pair
distance and a shift uniform modulo \(L_0\) in each coordinate,
using the same shift for each grid with side \(L_0/2^j\).
For any pair at distance \(r'>0\) take the side length in
\([4r',8r')\). With probability at least \((3/4)^2\) the pair lies
in one square at that scale. For some shift a constant fraction of
the edges succeed. On those edges the side of the smallest common
square is between \(r'/\sqrt2\) and \(8r'\).

Use the forest of occupied nested squares, terminating when each
leaf is a singleton. Use log side length as the height. The tree
observation and retention of a most frequent color again give
\(t_\sigma=t,\ b_\sigma(x)=h_x-t\) on earlier vertices, with zero
on later ones. The log side estimate gives (7). Two later vertices
share a square of side at most \(e^t\), so their distance is at most
\(\sqrt2 e^t\). This gives the required diameter estimate. All
conditions persist under retaining a subgraph. Handle at most \(D\)
embeddings successively and apply the packing claim. The factor
\(n^\eta\) is bounded, and the combined color and marking costs are
\(\exp(O((D+k)\log\log(3n)))\), proving (3).

## 6. Different fields for individual edges

We give the reduction to a common bounded-degree field to make the
argument independent of the companion field-intersection note.
For each fixed integer \(D\) the following number is bounded in terms
of \(D\) alone. Let \(F,E_1,\ldots,E_s\) be finite Galois extensions
of \(\mathbb Q\) of degree at most \(D\), allowing repetitions.
Suppose none of the \(E_i\) contains \(F\), but the compositum of
every three distinct indices does. Then \(s\le b(D)\).

Indeed, induct on a degree cap \(q\le D\) on the \(E_i\), allowing
an arbitrary base field and the unchanged cap \(D\) on \(F\).
The cases \(q=1\) or \(s\le2\) are immediate. Choose a maximal list
of indices whose compositum \(A\) misses \(F\). It has one or two
members. Put \(B=AF\), of degree at most \(D^3\) over the base. For
every remaining \(i\), \(B\subset AE_i\), so \(B=A(B\cap E_i)\) by
the Galois degree formula applied to \(BE_i=AE_i\). The intersection
\(J=B\cap E_i\) strictly contains the base and has at most
\(2^{D^3}\) possibilities by Galois correspondence. Within each
group of identical \(J\), use base \(J\) and target \(FJ\).
The cap on the other field degrees falls to \(\lfloor q/2\rfloor\),
and all the hypotheses persist. This proves the asserted bound.

Suppose now at least \(n^{1+\epsilon}\) edges meet the individual
degree bound \(a\) and the height bound \(h(v)\le f(n)\), with
\(f(n)=o(\log n\log\log n)\). Delete vertices of current selected
degree below \(n^\epsilon/2\) until the remaining nonempty graph
has that minimum degree. For a root in it let \(B_j\) be its graph
balls. There exists \(0\le j<\lceil2/\epsilon\rceil+1\) with
\(|B_{j+1}|\le n^{\epsilon/2}|B_j|\), by multiplying the successive
growth factors. The graph on \(B_{j+1}\) therefore has at least
\(|B_{j+1}|n^{\epsilon/2}/4\) edges.

Translate that root to zero. Each position \(p_x\) of \(B_{j+1}\)
is a sum of at most \(\lceil2/\epsilon\rceil+1\) selected differences.
Thus the normal closure \(F_x\) of \(\mathbb Q(p_x,\bar p_x)\) has
degree bounded by \(D=(a!)^{\lceil2/\epsilon\rceil+1}\). Indeed each
summand and its conjugate (its inverse) lie in its normal closure
of degree at most \(a!\).

Any three distinct neighbors of \(x\) are noncollinear. Subtracting
one of their equations \((z-p_i)(w-\bar p_i)=1\) from the other two
recovers \(z=p_x,w=\bar p_x\) linearly. By normality \(F_x\) lies in
the compositum of the three neighbor fields. Thus at most \(b(D)\)
neighbors \(y\) fail to satisfy \(F_x\subset F_y\). Every edge joining
unequal fields fails this containment in at least one direction.
Deleting these edges costs at most \(b(D)|B_{j+1}|\).

For large \(n\) a class of identical fields therefore contains
\(N\) vertices and at least \(Nn^{\epsilon/2}/8\) selected edges.
Then \(N\gg n^{\epsilon/2}\) and
\(f(n)=o(\log N\log\log N)\). Applying Theorem 2 in this common
bounded-degree field, for instance with \(\delta=\epsilon/4\),
is a contradiction. This proves Theorem 1.

## References

1. R. Schwartz, [Using the subspace theorem to bound unit distances, Theorem 2](https://arxiv.org/pdf/1211.4948#page=2).
2. S. Lee, C. Pohoata and D. G. Zhu, [The Minkowski grid has robustly many repeated distances, Theorem 2](https://arxiv.org/pdf/2607.05374#page=2).
3. P. Erdős, [Some Unsolved Problems, p. 5](https://assets.cambridge.org/97805216/07667/excerpt/9780521607667_excerpt.pdf#page=5), 1997. See also [Erdős Problem 668](https://www.erdosproblems.com/668).
4. For related methods using prime thresholds, arithmetic heights and the product formula, see OpenAI, [A power saving for planar unit distances, Sections 4–6](https://mathcommunity.github.io/oai-math-revised/papers/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf).
