# Fields of individual unit directions and the multiplicity problem of Erdős

Research draft · 12 December 2026 (New York)

Let \(K=\mathbb Q(\mu_\infty)\) be the cyclotomic closure of \(\mathbb Q\).
For an algebraic number \(v\), write \(\|v\|_{\rm h}=\max_\sigma|\sigma(v)|\)
for its house. This is the maximum absolute value among all algebraic
conjugates. Identify the plane with \(\mathbb C\) and orient each unit
edge either way, obtaining a unit complex difference \(v\).

**Main bound.** Fix positive integers \(a,M\) and a real \(H\ge1\).
On any \(n\) planar points, count just those unit edges satisfying
\[
        [K(v):K]\le a,\qquad Mv\text{ an algebraic integer},
                       \qquad \|v\|_{\rm h}\le H.                  \tag{1}
\]
The count is at most \(n^{1+o(1)}\), uniformly in the point set.
Different edges may belong to different fields. More precisely the
upper bounds obtained here are
\[
 \begin{array}{ll}
  n^{1+O_{a,M}(1/\log\log n)}       &\text{if } H=1,\\[2pt]
  n^{1+O_{a,M,H}(1/\log\log\log n)} &\text{in general}.
 \end{array}                                                       \tag{2}
\]
The first estimate also holds with an individual integer denominator
\(1\le M_v\le(\log n)^{1/40}\) for each edge, with implicit constant
depending only on \(a\).

Consequently a vanishing fraction of all edges of an actual maximizing
configuration can satisfy (1), even after an arbitrary common rotation.
This uses the lower bound \(u(n)\gg n^{1+\delta}\) for the maximum
number of unit distances, for some \(\delta>0\), from Lee, Pohoata
and Zhu [1, Theorem 2], by using their whole set and scaling a most
frequent length to one. Section 5 gives a conditional lower bound on
the number of congruence classes. The full limit in problem 668 [2]
remains open in this argument.

## 1. A uniform finiteness bound modulo roots of unity

Here is a short proof independent of the sequence-field argument
in the earlier cyclotomic note. Two nonzero elements are equivalent
if their ratio is a root of unity. For \(E/K\) of degree at most \(D\)
inside \(\mathbb C\), the number \(B\) of equivalence classes of
\(v\in E\) with
\[
              |v|=1,\quad Mv\text{ integral},\quad
              \|v\|_{\rm h}\le H
\]
satisfies, for \(B\ge1\),
\[
    \log B\le \exp(O_{M,H}(D)),\qquad
    \log B\ll D^{12} M^{18}\quad\text{when } H=1.                 \tag{3}
\]
In particular the bound is uniform in the extension itself.
For comparison, Stan and Zaharescu [3] prove finiteness in each
fixed finite extension for \(m\)-Weil numbers. To apply (3) to those
algebraic integers (all of whose conjugates have modulus \(\sqrt m\)),
divide by \(\sqrt m\), adjoining it to \(E\) if needed, and use
\(2D,m,1\) in place of \(D,M,H\). No priority claim is made here.

We use two published bounds.

1. By Loxton [4, Theorem 1], each cyclotomic integer of house at most
   \(R\ge1\) is a sum of \(O(R^3)\) roots of unity. Indeed his lower
   bound on the squared house, for a shortest expression of length
   \(s\), is \(s^{1-o(1)}\), so this weakening suffices.
2. A polynomial of degree at most \(q+1\) in \(q\) variables over
   \(\mathbb C\) has its torsion zeros covered by at most
   \(\exp(O(q^3))\) torsion cosets contained in its zero set inside
   the algebraic torus \((\mathbb C^\times)^q\). A torsion point
   has every coordinate a root of unity. A torsion coset is such
   a point times a connected algebraic subtorus. This bound follows
   from Martínez [5, Theorem 1.3 and the introduction]: the
   Zariski closure of the torsion points is a union of such cosets,
   and summing the degree bounds for its equidimensional parts
   bounds their number. His constant has logarithm \(O(q^3)\).
   Handle a zero polynomial or \(q=1\) directly.

**A consequence of the second bound.** Fix arbitrary complex
coefficients \(c_1,\ldots,c_q\). The numbers of modulus one among
\(\sum c_j\zeta_j\), with \(\zeta_j\in\mu_\infty\), fall into at most
\(\exp(O(q^3))\) equivalence classes. In fact, for
\(f(X)=\sum c_j X_j\), the torsion tuples in question satisfy
\[
                  f(X)\sum_j\bar c_j X_j^{-1}=1 .
\]
Multiplication by \(X_1\cdots X_q\) clears denominators and gives the
required degree bound. On each torsion coset in the hypersurface,
\(f\) is invertible in the Laurent polynomial ring of that coset.
Every such unit is a constant times a monomial, so its values at
torsion points differ by roots of unity.

**The trace argument.** Take any finite family \(V\) of the \(v\)'s
under consideration. Work in \(E'=K(V)\), of degree \(r\le D\).
Choose a \(K\)-basis \(u_1,\ldots,u_r\) of products of at most
\(r\) of the \(Mv\)'s, allowing repetition and the empty product.
The spans of products of successive lengths increase strictly until
closed under multiplication by all generators, which proves existence.
For each \(v\in V\),
\[
               b_j(v)=\operatorname{Tr}_{E'/K}(u_j Mv)
\]
is a cyclotomic integer of house at most \(D(MH)^{D+1}\).
The trace matrix of the basis is nonsingular by separability.
There are therefore fixed complex numbers \(\gamma_j\), independent
of \(v\), with \(v=\sum_j \gamma_j b_j(v)\).

Applying Loxton, each \(b_j(v)\) can be expressed by the same number
of roots of unity, at most \(O((D(MH)^{D+1})^3)\). To pad the lengths,
take an upper bound plus two and use zero sums of lengths two and
three, since every integer at least two is a sum of twos and threes.
Thus the preceding consequence applies with
\(q=O(D^4(MH)^{3D+3})\), giving the first bound in (3).

When \(H=1\), every conjugate of every \(v\) has modulus one, since
\(v^{-1}=\bar v\) also has house at most one. Take as \(u_j\) a basis
of the \(K\)-linear span of \(V\) chosen from \(V\) itself. Use
\[
                  b_j(v)=\operatorname{Tr}_{E'/K}(M^2 v/u_j).
\]
This is integral of house at most \(D M^2\), because \(M/u_j\) is
the complex conjugate of the algebraic integer \(M u_j\). The matrix
\((\operatorname{Tr}(u_i/u_j))_{i,j}\) is the Hermitian Gram matrix
of the vectors \((\sigma(u_i))_\sigma\) over the embeddings of \(E'\)
fixing \(K\). They are independent over \(\mathbb C\), as is seen by
extending the \(u_i\)'s to a basis of \(E'/K\) and using the
nonsingular embedding matrix of a separable extension. Thus once
again \(v=\sum_j\gamma_j b_j(v)\), this time with
\(q=O(D^4 M^6)\) roots. This gives the second bound in (3).
The bounds for finite subfamilies prove the assertion for all \(v\).

## 2. Concentrating the vertices in one field

First, a fact about finite Galois extensions. Suppose \(F,E_1,\ldots,E_s\)
are Galois over \(K\) of degrees at most \(D\). Repetitions are allowed.
If no \(E_i\) contains \(F\) but every triple of distinct indices has
\(F\subset E_i E_j E_k\), then
\[
                           s\le b(D)=\exp(O(D^3\log(2D))).          \tag{4}
\]
Induct on the degree cap \(q\le D\) for the \(E_i\), retaining the
fixed cap \(D\) for \(F\). If \(s\le2\) or \(q=1\) the bound is
immediate. Otherwise take a maximal list of indices whose compositum
\(A\) misses \(F\). It has one or two members. Put \(B'=AF\).
For each remaining \(i\), \(A\subset B'\subset A E_i\), whence
\[
                        B'=A(B'\cap E_i).
\]
Indeed \(B'E_i=AE_i\) gives
\([B':A]=[B'\cap E_i:A\cap E_i]\) by the Galois degree formula.
The intersection \(B'\cap E_i\) is Galois over \(K\), so adjoining
it to \(A\) gives precisely that degree.

Since \([B':K]\le D^3\), there are at most \(2^{D^3}\) possibilities
for \(J=B'\cap E_i\), each strictly larger than \(K\). Within a
group with the same \(J\), take base \(J\) and target \(FJ\). The
target still has degree at most \(D\), and the \(E_i\)'s now have
degree at most \(q/2\). The noncontainment and triple hypotheses
persist. Iterating this recursion proves (4).

Suppose now that every vertex \(p_x\) of a unit-distance graph lies
in some conjugation-stable Galois extension of \(K\) of degree at
most \(D\), allowed to vary with \(x\). Let \(F_x\) be the normal
closure of \(K(p_x,\bar p_x)\) over \(K\). Any three neighbors of
\(x\) are noncollinear, being distinct points on a unit circle.
Subtracting one of the equations
\[
                    (z-p_i)(w-\bar p_i)=1
\]
for those neighbors from the other two recovers \(z=p_x,w=\bar p_x\)
linearly. Thus \(F_x\) is contained in the compositum of the fields
of any three neighbors. By (4), at most \(b(D)\) neighbors \(y\) fail
to satisfy \(F_x\subset F_y\). Summing, at most \(b(D)\) times the
number of vertices are edges with \(F_x\ne F_y\).

## 3. Proof of the main bound

Retain only the \(m\) edges satisfying (1). If \(m>0\), repeatedly
remove vertices of degree below \(m/(2n)\). A nonempty graph remains.
For any integer \(R\ge1\), the graph balls \(B_j\) about a fixed
remaining root satisfy \(|B_{j+1}|\le n^{1/R}|B_j|\) for some
\(0\le j<R\), by multiplying their successive size ratios. The
ball \(B_{j+1}\) spans at least \(m|B_{j+1}|/(4n^{1+1/R})\) edges.

Translate the root to zero. Every point in the ball is a sum of at
most \(R\) selected unit differences. The normal closure of each
difference \(v\) over \(K\) has degree at most \(a!\), and is stable
under conjugation as \(\bar v=v^{-1}\). Thus the vertices have the
individual field bound \(D=(a!)^R\) from Section 2.

Discard edges between distinct field classes at cost at most
\(b(D)|B_{j+1}|\). In each remaining class, Section 1 limits the
directions to \(B\) equivalence classes. For each direction class
a rotation reduces the unit pairs to rational angles. By Schwartz,
Solymosi and de Zeeuw [6, Theorem 2.1], their number on \(s\) points
is at most \(s\exp(O(\sqrt{\log n}))\) for \(2\le s\le n\).
Summing and dividing by the ball size gives
\[
         m\le 4 n^{1+1/R}
                \left(b(D)+B\exp(O(\sqrt{\log n}))\right).         \tag{5}
\]
In general choose \(R\) a small fixed multiple of \(\log\log\log n\)
rounded down, depending on \(a\), so \(D\le(\log\log n)^{1/2}\).
Then \(\log B\le\exp(O_{M,H}(\sqrt{\log\log n}))\), which is
\(o(\sqrt{\log n})\), and (4) also suffices. For \(H=1\) choose
\(R\) a small fixed multiple of \(\log\log n\) so that
\(D\le(\log n)^{1/40}\). For \(M\le(\log n)^{1/40}\) we have
\(\log B\ll(\log n)^{3/4}\), again sufficient in (5). Summing over
those possible integers \(M\) proves the varying-denominator version.

## 4. A necessary condition for maximizers

Normalize one edge to \(0,1\), let \(\mathcal D\) be the full set of
directed unit differences, and suppose these lie in a number field
\(L\). Define
\[
 A=\sum_{\mathfrak p}\max_{v\in\mathcal D}
    |\operatorname{ord}_{\mathfrak p}v|\log\operatorname N\mathfrak p
   +\sum_{\sigma:L\hookrightarrow\mathbb C}
          \max_{v\in\mathcal D}|\log|\sigma(v)|| .
\]
The finite valuations have value group \(\mathbb Z\).
The sum is **not** divided by the field degree. For a CM field with
all conjugates of the directions on the unit circle, \(A\) is at most
twice the logarithm of the norm of the common denominator ideal, since
complex conjugation reverses the finite valuations in pairs.

Suppose \(A\le C\log n\) for fixed \(C\) along a family of maximizers.
Then
\[
       D=[LK:K]\gg_C\log\log n,\qquad
       D\gg_C(\log n)^{1/12}\quad\text{if all direction
                           conjugates have modulus one}.         \tag{6}
\]
Indeed, let \(m_\mathfrak p\) denote the maximum absolute valuation
at \(\mathfrak p\) and \(t_\sigma\) the maximum absolute logarithm
at \(\sigma\). Fix a large integer \(J\). For each direction, record
the exact valuations at primes of norm greater than \(J\) or with
\(m_\mathfrak p>J\), omitting primes with \(m_\mathfrak p=0\).
The log number of records is at most the sum of
\(\log(2m_\mathfrak p+1)\) over these primes. It is
\(o_{J\to\infty}(1)A\), since \(\log(2m+1)/(m\log q)\to0\)
uniformly as \(\max(m,q)\to\infty\) for \(m\ge1,q\ge2\).
For \(t_\sigma>J\) also record
\(\lfloor\log|\sigma(v)|/J\rfloor\), at added log cost at most
\(\sum_{t_\sigma>J}\log(2+2t_\sigma/J)\ll A/J\).

Choose \(J\) large enough that the number of records is at most
\(n^{\delta/3}\). Within each record divide all directions by one
representative. Their ratios have house at most \(e^{2J}\), and
\(M=\prod_{p\le J,\ p\ {\rm prime}}p^{2J}\) clears their denominators.
The house bound improves to 1 when all conjugates are unit. These
ratios lie in the single field \(LK\). Hence by (3) and [6],
\[
             n^{1+\delta}\ll u(n)
                     \le n^{\delta/3} B n \exp(O(\sqrt{\log n})).
\]
This forces \(\log B\gg\log n\), which proves (6).

## 5. What this gives for congruence classes

Write \(P=(p_i)=(x_i+iy_i)\) with \(p_0=0,p_1=1\) for the maximizing
set and \(D_{ij}=|p_i-p_j|^2\). When there are finitely many
congruence classes, the normalized labeled realizations of any
maximizing graph form a finite semialgebraic set over the rationals,
so all coordinates are algebraic. Put \(F=\mathbb Q(D_{ij})\),
choose \(y_2>0\) by relabeling and reflecting as needed, and let
\(h=y_2^2\). Large maximizing sets are noncollinear by [1].
Subtracting squared distances gives
\[
   x_j=(1+D_{0j}-D_{1j})/2,\qquad
   y_i y_j=(D_{0i}+D_{0j}-D_{ij})/2-x_i x_j .
\]
Thus \(h,x_i,y_i/y_2\in F\), and \(p_i\in L=F(\sqrt{-h})\).

Let \(t\) count the real embeddings of \(F\) sending \(h\) to a
positive number. Let \(\mathcal J\) be the group of field automorphisms
of \(F\) carrying the matrix \((D_{ij})\) to itself up to permutation
of the vertices. Let \(\mathcal J_0\) be the subgroup fixing
\(F\cap K\) pointwise. Then the number \(C(n)\) of incongruent
maximizers obeys
\[
           C(n)\ge\frac{t}{|\mathcal J|}
               \ge \frac{t}{[F:\mathbb Q]}\,
                            \frac{[FK:K]}{|\mathcal J_0|}.           \tag{7}
\]
For the first inequality, apply each admissible embedding to
\(x_i,y_i/y_2,h\) and take the positive square root of the image of
\(h\). The resulting squared distances are the images of the
original entries. Distinct points and unit pairs are preserved by
injectivity of field maps. Congruence up to relabeling of two such
matrices forces the embedded fields to agree since they are generated
by the entries. Thus the embeddings differ by precomposition with
a member of \(\mathcal J\). For the second inequality, use
\(|\mathcal J|/|\mathcal J_0|\le [F\cap K:\mathbb Q]\) and
\([FK:K]=[F:F\cap K]\) since \(K/\mathbb Q\) is Galois.

For example, if \(A=O(\log n)\), \(F\) is totally real with \(h\)
totally positive and \(|\mathcal J_0|\) bounded, (6) and (7) give
\[
                           C(n)\gg (\log n)^{1/12},
\]
because \([LK:K]\le2[FK:K]\) and every direction conjugate is unit.
More generally a positive lower bound for \(t/[F:\mathbb Q]\) and
bounded \(|\mathcal J_0|\), with \(A=O(\log n)\), give
\(C(n)\gg\log\log n\). The unresolved step is to prove comparable
control, or a different multiplicity mechanism, without these
additional hypotheses.

## References

1. S. Lee, C. Pohoata and D. G. Zhu, [The Minkowski grid has robustly many repeated distances, Theorem 2](https://arxiv.org/pdf/2607.05374#page=2).
2. P. Erdős, [Some Unsolved Problems, p. 5](https://assets.cambridge.org/97805216/07667/excerpt/9780521607667_excerpt.pdf#page=5), 1997. See also [Erdős Problem 668](https://www.erdosproblems.com/668).
3. F. Stan and A. Zaharescu, [Weil numbers in finite extensions of the maximal abelian extension of the rationals, the Loxton–Kedlaya phenomenon](https://doi.org/10.1090/S0002-9947-2014-06414-3), Trans. Amer. Math. Soc. 367 (2015), 4359–4376.
4. J. H. Loxton, [On the maximum modulus of cyclotomic integers, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa22/aa2216.pdf#page=1), Acta Arith. 22 (1972).
5. C. Martínez, [The number of maximal torsion cosets in subvarieties of tori, Theorem 1.3](https://arxiv.org/pdf/1509.05898#page=3).
6. R. Schwartz, J. Solymosi and F. de Zeeuw, [Rational distances with rational angles, Theorem 2.1](https://arxiv.org/pdf/1008.3671#page=2).
