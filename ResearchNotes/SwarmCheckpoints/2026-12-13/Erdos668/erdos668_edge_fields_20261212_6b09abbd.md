# From individual edge fields to one field in a dense unit-distance graph

Research draft for Erdős problem 668 · 12 December 2026 (New York)

Let \(K\subset\mathbb C\) be any subfield stable under complex
conjugation. A directed unit difference \(v\) has degree at most \(a\)
over \(K\) if \([K(v):K]\le a\). This is unchanged on reversing the
edge. Fields for different edges may be completely different.

## 1. A fact about bounded Galois extensions

**Lemma 1.** For each integer \(D\ge1\) there is \(b(D)<\infty\)
with the following property. Let \(F,E_1,\ldots,E_s\) be finite Galois
extensions of \(K\) in \(\mathbb C\) of degrees at most \(D\).
Repetitions are permitted. Suppose \(F\not\subset E_i\) for every \(i\),
but \(F\subset E_i E_j E_k\) whenever \(i,j,k\) are distinct indices.
Then \(s\le b(D)\).

*Proof.* Use induction on \(D\), the case \(D=1\) being immediate.
The case \(s\le2\) can always be included in the bound. Choose a
maximal list of indices whose compositum \(A\) does not contain \(F\).
There are one or two of them. Put \(B=AF\), so that
\([B:K]\le D^3\). For every remaining \(i\),
\[
                 A\subset B\subset A E_i,\qquad B=A(B\cap E_i).
\]
For the second identity, use \(BE_i=AE_i\) and the degree formula
for a Galois extension to get
\([B:A]=[B\cap E_i:A\cap E_i]\). The intersection \(B\cap E_i\) is
Galois over \(K\), so \(A(B\cap E_i)\) has that degree over \(A\).

The possible fields \(H=B\cap E_i\) number at most \(2^{D^3}\), by
Galois correspondence. Each strictly contains \(K\), since \(B\ne A\).
In a group of indices with identical \(H\), replace the base by \(H\)
and \(F\) by \(FH\). All degrees of the \(E_i/H\) are at most
\(\lfloor D/2\rfloor\). The degree of \(FH/H\) may be larger. To be
precise, run induction on the maximum allowed degree of the \(E_i\)
with a separate fixed upper bound \(D\) on the target degree. This
target bound is preserved since \([FH:H]\le[F:K]\). All extensions
in the new problem are Galois, no \(E_i\) contains \(FH\), and every
triple still contains it in its compositum. Induction bounds each
group, proving the claim. For example, the recurrence
\(b_D(1)=2,\ b_D(q)=2+2^{D^3}b_D(\lfloor q/2\rfloor)\)
for \(2\le q\le D\) suffices, with \(b(D)=b_D(D)\). \(\square\)

## 2. Field classes of vertices

Suppose distinct complex vertices \(p_x\) in a unit-distance graph
lie individually in conjugation-stable finite Galois extensions of
\(K\) of degree at most \(D\). Let \(F_x\) be the normal closure over
\(K\) of \(K(p_x,\bar p_x)\). It is conjugation-stable, is contained in
the specified extension at \(x\), and has degree at most \(D\).

**Lemma 2.** At each vertex \(x\), at most \(b(D)\) neighbors \(y\)
fail to satisfy \(F_x\subset F_y\). Consequently at most \(b(D)\)
times the number of vertices are edges joining different field classes.

*Proof.* Any three distinct neighbors \(p_i,p_j,p_k\) of \(p_x\)
are noncollinear, being on a circle. Subtract the first of the three
equations
\[
                     (z-p_i)(w-\bar p_i)=1
\]
from each of the other two, with \(z=p_x,w=\bar p_x\).
This gives two nonsingular linear equations over the compositum
\(F_iF_jF_k\). Thus \(p_x,\bar p_x\), and by normality all of \(F_x\),
lie in that compositum. Apply Lemma 1 to the exceptional neighbors
at \(x\). An edge joining distinct fields must be exceptional at at
least one end. \(\square\)

## 3. Extraction with arbitrarily small exponent loss

**Theorem 3.** Let \(a\ge1\) be a fixed integer and \(\rho>0\).
Suppose a graph on \(n\) distinct points has \(m\) unit edges whose
differences individually have degree at most \(a\) over \(K\). If
\(m/n^{1+\rho}\) exceeds a constant depending only on \(a,\rho\),
a subset \(S\) of its vertices lies, after a translation, in a single
conjugation-stable Galois extension of \(K\) of degree at most
\[
                      D=(a!)^{\lceil 1/\rho\rceil+1}
\]
and spans at least \(m|S|/(8n^{1+\rho})\) of the specified edges.

*Proof.* Retain only the specified edges, and repeatedly remove
vertices of current degree below \(m/(2n)\). A nonempty graph
remains. Choose a root and take its graph balls \(B_j\) in the
remaining graph. For some \(0\le j\le\lceil1/\rho\rceil\),
\(|B_{j+1}|\le n^\rho |B_j|\), by multiplying the successive growth
factors. The graph on \(B_{j+1}\) spans at least
\[
             \frac{m|B_j|}{4n}
               \ge \frac{m|B_{j+1}|}{4n^{1+\rho}}
\]
edges, since every neighbor of \(B_j\) lies in \(B_{j+1}\).

Translate the root to zero. Each point of \(B_{j+1}\) is a sum of at
most \(\lceil1/\rho\rceil+1\) specified unit differences. Each such
difference \(v\) has normal closure of degree at most \(a!\), stable
under conjugation because \(\bar v=v^{-1}\) and conjugation preserves
\(K\). Thus each point individually has the field bound \(D\) by
taking a compositum along its path. Lemma 2 removes at most
\(b(D)|B_{j+1}|\) edges between field classes. For the asserted
threshold this loses at most half the edges. Take a field class with
edge count per vertex at least the remaining average. \(\square\)

A useful consequence is that a bound \(N^{1+o(1)}\) for a family of
unit directions lying jointly in any one extension of each fixed
bounded degree, uniformly over such extensions, gives the same bound
when the degree hypothesis is imposed separately on the directions.
Indeed a graph with \(m\ge n^{1+\epsilon}\) would give, with
\(\rho=\epsilon/2\), a growing subset \(S\) with at least
\(|S|n^{\epsilon/2}/8\) edges, contradicting the uniform bound.

For example, use \(K=\mathbb Q(\mu_\infty)\). Fix \(a,M\in\mathbb N\)
and \(H\ge1\). On **any** \(n\) planar points there are at most
\(n^{1+o(1)}\) unit edges whose directions \(v\) obey individually
\[
 [K(v):K]\le a,\qquad Mv\text{ an algebraic integer},\qquad
 \max_{\sigma}|\sigma(v)|\le H .
\]
Here \(\sigma\) ranges over all algebraic conjugates. This follows
by Theorem 3 and Theorem A of the companion cyclotomic note. In the
single field obtained by Theorem 3, only a bounded number of classes
of directions modulo roots of unity occur. They generate a group of
bounded multiplicative rank, to which Schwartz [1, Theorem 2] applies.

## 4. A dichotomy for actual maximizers at record orders

Let \(u(n)\) be the maximum unit-pair count. Choose \(\delta>0\) such
that \(u(n)\gg n^{1+\delta}\) for all large \(n\), available by
Lee, Pohoata and Zhu [2, Theorem 2]. For \(0<\eta<\delta\), call \(n\)
a record when \(u(n)/n^{1+\eta}\) exceeds every preceding value.
There are infinitely many such \(n\).

At a record, every maximizer \(P\) of size \(n\), with \(d_n=u(n)/n\),
satisfies for each nonempty subset \(S\subset P\)
\[
 e(S)\le u(n)(|S|/n)^{1+\eta},\qquad
 e(S,P\setminus S)\ge (1-2^{-\eta})d_n
                                \min(|S|,n-|S|).
\]
For the cut inequality subtract the two induced-subgraph estimates
from \(u(n)\), bounding the smaller proportion to the power \(1+\eta\)
by \(2^{-\eta}\) times that proportion.

**Theorem 4.** Put \(\rho=\eta\delta/4\) and let \(a\) be fixed. At
each sufficiently large record order, after any chosen rotation,
one of the following holds for a maximizer.

* Every point lies, up to a common translation, in a single
  conjugation-stable Galois extension of \(K\) of degree at most
  \((a!)^{\lceil1/\rho\rceil+1}\).
* Fewer than \(n^{-\rho}u(n)\) unit edges have individual degree
  at most \(a\) over \(K\).

Indeed, if the second conclusion fails, Theorem 3 finds a set \(S\)
in one translated extension with
\(e(S)/|S|\ge d_n/(8n^{2\rho})\). The first record inequality forces
\[
                   |S|\ge 8^{-1/\eta}n^{1-\delta/2}.
\]
Take the full intersection \(T\) of \(P\) with that translated field.
Each outside point has at most two neighbors in \(T\), by the same
trilateration argument as in Lemma 2. Consequently
\(e(T,P\setminus T)\le2(n-|T|)\). The cut inequality first rules
out \(|T|\le n/2\), since \(d_n|T|\gg n^{1+\delta/2}\), and then
rules out \(n/2<|T|<n\). Hence \(T=P\).

In particular this applies to \(K=\mathbb Q\) and to the cyclotomic
closure. It forces globally low algebraic complexity or a power-saving
upper bound on the proportion of edges of any fixed low degree at
these orders. It leaves open how to force multiple congruence classes
in either branch of the dichotomy.

## References and companion draft

1. R. Schwartz, [Using the subspace theorem to bound unit distances, Theorem 2](https://arxiv.org/pdf/1211.4948#page=2).
2. S. Lee, C. Pohoata, D. G. Zhu, [The Minkowski grid has robustly many repeated distances, Theorem 2](https://arxiv.org/pdf/2607.05374#page=2), 2026.
3. P. Erdős, [Some Unsolved Problems, p. 5](https://assets.cambridge.org/97805216/07667/excerpt/9780521607667_excerpt.pdf#page=5), 1997. See also [Erdős Problem 668](https://www.erdosproblems.com/668).
4. [Unit directions over fields of bounded degree over the cyclotomic closure](erdos668_cyclotomic_20261212_6b09abbd.md), companion research draft.
