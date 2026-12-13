# Dense unit-distance graphs can determine a single unlabeled point set

Research draft for Erdős problem 668 · 12 December 2026 (New York)

For a finite set \(W\) in the complex plane let \(G(W)\) join the
unordered pairs at distance one. An injective unit realization of
\(G(W)\) is an injection \(f:W\to\mathbb C\) preserving all its unit
distances. We allow additional unit pairs in the definition of \(f\).

**Theorem.** There are an absolute \(\epsilon>0\) and arbitrarily large
\(n\)-point sets \(W\) such that

1. every injective unit realization of \(G(W)\) has image congruent to \(W\),
2. \(G(W)\) has vertex connectivity at least \(n^\epsilon\), hence at
   least \(n^{1+\epsilon}/2\) edges, and diameter \(O(\log\log n)\),
3. \(e(W)/u(n)\to0\), where \(u(n)\) is the maximum number of unit
   distances on \(n\) points.

This shows why a large minimum degree, strong vertex connectivity and
short paths alone cannot settle the multiplicity question [1]. These
examples do not give a bounded subsequence of counts of maximizers.

## 1. The dense input and its arithmetic

We use Lee, Pohoata and Zhu [2, Proposition 4, Lemma 6 and proof of
Theorem 2]. For arbitrarily large powers of two \(d\) one can take
a totally real **Galois** field \(K/\mathbb Q\) of degree \(d\), an
integer \(N=\exp(\Theta(d))\), and an \(N\)-point set
\(Y\subset\mathcal O_K+i\mathcal O_K\) with all real and imaginary
parts bounded by an absolute constant in every embedding. Some positive
length occurs on at least \(cN^{1+\delta}\) unordered pairs for absolute
\(c,\delta>0\). To specify the input precisely, use the Galois pro-2
extension in the proof of Proposition 4, taking finite Galois subfields
of unbounded degree (open normal subgroups). They inherit the same root
discriminant bound and completely split primes. Lemma 6 and the final
choice \(N=(10Q)^{2d}\) in that proof apply to each such field, with
\(Q\) fixed there. The box bound \(N^{1/(2d)}\sqrt D\) is constant.

Divide by a difference \(\alpha\) of the repeated length so that these
pairs have length one. Among subsets of \(Y/\alpha\) choose \(A\) to
maximize
\[
            e(A)/|A|^{1+\theta},\qquad \theta=\delta/2 .
\]
Here \(e\) counts unit pairs. Put \(m=|A|\), \(D_0=e(A)/m\), so
\(D_0\ge c N^\theta\). Every subset \(S\subset A\) satisfies
\(e(S)\le e(A)(|S|/m)^{1+\theta}\). Therefore for \(s=|S|\le m/2\)
\[
  e(S,A\setminus S)
  \ge e(A)[1-(s/m)^{1+\theta}-(1-s/m)^{1+\theta}]
  \ge (1-2^{-\theta})D_0 s .                                    \tag{1}
\]
It follows that removal of fewer than
\(k=\lfloor(1-2^{-\theta})D_0/2\rfloor\) vertices leaves a connected
graph. Otherwise a component of size at most \(m/2\) would contradict
(1). Also \(m>2k\).

For the diameter, every vertex has degree at least \(D_0\) by the bound
on the complement of a singleton. The closed neighborhood \(S'\) of
\(S\) spans at least \(D_0 s/2\) edges, so
\[
               |S'|/m\ge (s/(2m))^{1/(1+\theta)} .
\]
Iterating on graph balls brings their relative size above a fixed
positive constant in \(O_\theta(\log\log m)\) steps, by taking negative
logarithms. Until a ball has more than half the vertices, (1) then
adds a fixed fraction of \(e(A)\) to its induced edge count at each
step. Any two balls of size greater than \(m/2\) meet.

Translate \(A\) by one of its vertices to include \(0\). Let \(X\) be
the union of its conjugates under \(\operatorname{Gal}(K(i)/\mathbb Q)\)
and let \(\Delta\) consist of the directed unit differences within
the individual copies. Complex conjugation commutes with every field
automorphism, hence each copy has the same unit graph. We have
\[
        |X|\le 2d N,\qquad |\Delta|\le 2d N^2 .
\]
All elements of \(\Delta\) have modulus one in every embedding. Their
real and imaginary components have a common algebraic-integer
denominator
\(M=|\operatorname{Norm}_{K/\mathbb Q}(\alpha\bar\alpha)|\le \exp(O(d))\).
Indeed, rationalizing the original differences divides integral real
and imaginary components by \(\alpha\bar\alpha\), and the norm clears
each conjugate denominator.

## 2. Finite constraints using only unit pairs

We record a geometric construction. For prescribed \(a,b\in\mathbb C\)
with \(|a|,|b|\le1\), a bounded set containing \(0,a,b,a+b\) can force
\[
                   f(a+b)=f(a)+f(b)-f(0)
\]
under every injective unit realization. In addition, once the inputs
are fixed, the auxiliary points are determined as a set. All
constructions take actual set unions, so coincident labels impose
equalities, and distinct points must have distinct images.

First a unit step \(v\) from \(0\) can be continued to \(2v\).
Include both equilateral tips \(r,s\) on \(0,v\), then \(v+r,v+s\).
The latter two are the other common unit neighbors of \(v,r\) and
of \(v,s\), respectively, besides \(0\). Their common unit neighbors
are \(v,2v\). This fixes \(2v\) and the auxiliary set. Translation
gives the same construction starting anywhere.

For a nonzero \(a\), include both common unit neighbors of \(0,a\).
Their sum is \(a\), and both two-step unit paths to \(a\) are available.
Do the same for \(b\). For **all** choices of the two paths
\(x_0,x_1,x_2\) and \(y_0,y_1,y_2\) include the grid of sums
\(x_j+y_\ell\). Each elementary cell with nonparallel steps is a unit
rhombus. Its fourth point is the other intersection of two unit
circles, forcing the parallelogram identity in every realization.
With equal steps, use the preceding continuation construction at the
common starting point. With opposite steps, apply it along the three
collinear points starting at one of the two adjacent corners, through
the starting point to the other corner. These rules force the same
identity also for degenerate cells. Include both orientations of a
collinear continuation if needed. A zero input needs no construction.

Consequently all grid vertices have the asserted sum images. When
images of the inputs are known, both possible path choices were
included and the continuation constructions were symmetric. Thus
each auxiliary image belongs to the corresponding construction for
the image inputs, even if the two intermediate points switch places.
This observation will only be used when the image inputs belong to a
prescribed list of constructions with the same degeneracies.

It follows that any prescribed rational linear equation on \(l\)
points of modulus at most one, valid at the actual points, can be
forced for maps fixing \(0\), using a number of vertices polynomial
in \(l\) and the bit sizes of the coefficients. Clear denominators,
separate positive and negative terms, and divide both sides by a
power of two larger than the sum of the absolute integer coefficients.
Force the dyadic divisions by \(h+h=x\), then sum the chosen binary
terms, identifying the final endpoints. All partial sums have modulus
at most one. Every new distinguished intermediate label is a rational
linear combination of the original ones. All vertices lie a bounded
number of unit steps from \(0\), since each addition is based there
and uses boundedly many vertices. Unused nonzero input labels can
always be joined to \(0\) by including both common unit neighbors.

## 3. Forcing a single field embedding on the directions

Let \(F\subset K\) be generated by the real and imaginary components
of \(\Delta\). This is a totally real Galois field because that set
of generators is stable under \(\operatorname{Gal}(K/\mathbb Q)\).
Write \(r=[F:\mathbb Q]\le d\) and \(L=F(i)\). Choose a rational
basis \(a_1=1,\ldots,a_r\) of \(F\) among products of at most \(r\)
generators, including the empty product. Indeed the spans of products
of increasing length grow strictly until they form the entire field.
Every conjugate of every \(a_j\) has modulus at most one and
\(M^r a_j\) is integral. Use the basis \(a_j,ia_j\) of \(L\).

Besides \(\Delta\) and the basis, consider the norm-one tests
\[
      z(t)=\frac{1+it}{1-it},\qquad
      t=\sum_{j=1}^r b_j a_j,\qquad b_j\in\{0,1,\ldots,4r\}.
\]
Only \(O(r^2)\) tests are required. For a variable real-linear map
\(T:L\otimes_\mathbb Q\mathbb R\to\mathbb C\), take a basis among the
polynomials \(|T(z(t))|^2-1\) in its \(4r\) real coefficients. Their
degree is two, so vanishing on this sublist implies vanishing on the
whole grid.

Prescribe the rational coordinates of each selected test and each
direction in the above basis by the linear constructions of Section 2.
Include the conjugates of the basis and their coordinate equations
as well. Include the entire list of equations and constructions for
all Galois transforms of their inputs, with the same arithmetic order.
All transformations of an equation are valid, and the modulus bound
on the inputs holds in every embedding.

The coordinate bit sizes are polynomial in \(d\). For clarity, the
two parts of \(z(t)\) have denominators cleared by the norm of the
nonzero algebraic integer \(M^{2r}(1+t^2)\). This norm has polynomial
bit length since \(|\sigma(t)|\le4r^2\) for every \(\sigma\). For any
required real or imaginary part \(y\), solve the linear system with
matrix \(\operatorname{Tr}_{F/\mathbb Q}(a_j a_k)\) and right side
\(\operatorname{Tr}_{F/\mathbb Q}(y a_k)\). Its matrix is nonsingular
by positive definiteness. The stated denominator bounds and the
bounds on conjugates give polynomial bit sizes by Cramer's rule.

Let \(Q_0\) be the resulting set including \(0,1\). Its size is
\(O((1+|\Delta|)\operatorname{poly}(d))\). Any realization fixing
\(0,1\) defines \(T\) on the chosen basis by the images of the basis
vertices. All prescribed images are therefore given by \(T\), and all
tests have modulus one because they are unit neighbors of \(0\).

Identify \(L\otimes_\mathbb Q\mathbb R\) with \(\mathbb C^r\) using
the real embeddings of \(F\) extended by fixing \(i\). In the test,
the \(r\) real coordinates \(t_j\) of \(t\) are invertible real-linear
functions of the variables \(b_j\). Clearing
\(\prod_j(1+t_j^2)^2\) in \(|T(z(t))|^2-1\) gives a polynomial of
total degree at most \(4r\) in the \(b_j\). By grid interpolation it
vanishes identically. The Cayley parametrizations are dense in the
product of the unit circles. Thus
\[
    \left|\sum_j(c_j\zeta_j+d_j\bar\zeta_j)\right|=1
          \qquad\text{for all }|\zeta_j|=1 ,
\]
where the expression inside is the general form of the real-linear
map \(T\). The second Fourier coefficient in angle \(j\) of its
squared modulus is \(c_j\overline{d_j}=0\). For a nonzero remaining
coefficient, the first Fourier coefficient in that angle then forces
the sum of the other terms to vanish identically. Since \(T(1)=1\),
the map is precisely one coordinate projection or its conjugate.
It restricts to an automorphism \(\sigma\) of \(L\).

All rational arithmetic labels now have their \(\sigma\)-images.
The auxiliary sets in Section 2 map into the corresponding included
constructions, because vanishing, equality and parallel-step
degeneracies in a unit grid are respected by the forced identities
and injectivity. More explicitly, the two path intermediates must
go to the two common unit neighbors for the image input, in some
order. Each grid image is then a sum of the corresponding path
images. Parallelism of two unit steps here is exactly coincidence
of one diagonal's endpoints, preserved in both directions. Thus the
included symmetric continuations also contain all auxiliary images.
It follows by finiteness and injectivity that
\[
             f(Q_0)=Q_0,\qquad f(v)=\sigma(v)\quad(v\in\Delta).
\]
The statement about the set does not require the auxiliary vertices
themselves to lie in \(L\).

## 4. A connected set of shifts and a size adjustment

Enlarge \(Q_0\) by both equilateral tips of every unit edge of \(Q_0\).
This preserves invariance as a set under realizations fixing \(0,1\).
The enlarged set has \(N^{4+o(1)}\) points at most. It is still of
bounded graph diameter. After removal of all edges parallel to any
one line, it is connected, because every removed original edge has
a two-edge detour and every added vertex has two nonparallel edges
to original vertices.

The following adjustment is only to guarantee the nonextremality
claim in part 3 of the theorem. Fix an integer \(B>6/\delta+6\) and
let \(R=N^B\). Include \(p_j=j/R\) for \(0\le j\le R\), and at
each \(p_j\), \(0\le j\le R-2\), include the translated construction
of Section 2 for adding \(1/R\) to itself. The images of the \(p_j\)
are now an arithmetic progression from \(0\) to \(1\), hence fixed.
The associated auxiliary set is fixed as a set. Before adjoining any
other vertices, this connected strip lies on \(O(1)\) horizontal
lines because every construction is a horizontal translate of the
same bounded set. Add both equilateral tips on every unit edge of
the strip. This enlarged strip still lies on \(O(1)\) horizontal
lines: for a fixed ordered pair of heights the horizontal difference
of a unit pair has at most two values. There are \(O(R)\) points,
since a unit circle meets each line at most twice. The enlarged strip
is likewise invariant and connected after deleting any one direction.

Finally include both common unit neighbors of \(0,p_j\) for each
\(1\le j\le R\). These vertices lie on the unit circle about \(0\)
and connect by nonparallel edges to \(0,p_j\). This gives the enlarged
strip bounded graph diameter, since each constituent construction has
bounded size and is within boundedly many steps of a \(p_j\).

Call the union of the two enlarged sets and these last vertices \(Q\).
It contains \(0,1,\Delta\), has bounded graph diameter, and remains
connected after removing any one direction. For normalized
realizations it has \(f(Q)=Q\) and the assertion about \(\Delta\)
from Section 3. Also \(|Q|=O(R)\).

## 5. Transporting all the constraints

Take \(W=Q+X\). There is no assumption that sums have unique
representations. Normalize an injective unit realization by fixing
\(0,1\). For a directed unit edge \(x,x+v\) of one of the conjugate
copies in \(X\), compare
\[
                   f(q+x+v)-f(q+x)
\]
at \(q,q'\in Q\) with \(q'-q\) a unit step nonparallel to \(v\).
The four distinct original vertices form a unit rhombus, so the
difference is the same at \(q,q'\). By connectivity after deleting
this direction the difference is independent of \(q\). Consequently
\(f(q+x)-f(x)\) is independent of \(x\) along every such edge, and
the copies are all connected through \(0\). Thus
\[
                        f(q+x)=f(q)+f(x).
\]
Now \(v\in Q\), so along the same edge
\(f(x+v)=f(x)+f(v)=f(x)+\sigma(v)\). Following unit paths from
\(0\) gives \(f(x)=\sigma(x)\) for all \(x\in X\). Indeed \(X\subset L\)
by summing these steps, and every automorphism of \(L\) extends to
\(K(i)\), so \(\sigma(X)=X\). This proves \(f(W)=W\).

For connectivity, each translate by \(q\) of each individual copy
of \(A\) stays connected after deleting fewer than \(k\) arbitrary
points of \(W\). For adjacent \(q,q'\), the \(m\) corresponding unit
pairs between these translates lose at most two pairs per deleted
point. Hence a pair survives, since \(m>2k\). For each separate
copy the surviving translates are therefore connected over all
of \(Q\). Different copies meet at every surviving \(q\), and
\(|Q|>k\). This proves the connectivity assertion. Paths in the
two summands give diameter \(O(\log\log N)\).

Finally \(R\le n=|W|\le O(R)\cdot 2dN\), so \(k\ge n^\epsilon\)
for some absolute \(\epsilon>0\) and all sufficiently large \(N\).
The set \(W\) is covered by \(N^{4+o(1)}|X|\) exceptional points,
\(O(|X|)\) lines and at most \(|X|\) unit circles centered at \(X\).
For a point outside \(X\), its unit circle meets each covering line
or circle at most twice. For the points of \(X\) use the trivial
bound \(n\) on degree. Thus \(e(W)\le nN^{5+o(1)}\), whereas
\(u(n)\gg n^{1+\delta}\ge nN^{B\delta}\) by [2, Theorem 2].
This proves part 3 and completes the proof.

## References

1. P. Erdős, [Some Unsolved Problems, p. 5](https://assets.cambridge.org/97805216/07667/excerpt/9780521607667_excerpt.pdf#page=5), 1997. See also [Erdős Problem 668](https://www.erdosproblems.com/668).
2. S. Lee, C. Pohoata, D. G. Zhu, [The Minkowski grid has robustly many repeated distances](https://arxiv.org/pdf/2607.05374), 2026. See especially pp. 4–7.
