# Real-rootedness of the average of acyclic-orientation matching determinants

**Theorem (Mira-Albanés Conjecture 6.6).** For every finite simple graph \(G\), the polynomial \(\bar A(G;x,-1)\) of [Jhon Jader Mira-Albanés, arXiv:2612.29742v1](https://arxiv.org/html/2612.29742v1#S6) is real-rooted. In fact its multiaffine version, with one diagonal variable per vertex, is real stable.

The proof is an application of the classical stability of Hermitian determinantal polynomials and closure under differentiation. The underlying principal-submatrix averaging principle is also a special case of [Ravichandran (2017), Theorem 21](https://arxiv.org/pdf/1704.06195), on strongly Rayleigh sampling. The new application here is the realization of random label orientations by independently choosing one vertex in each block of a larger Hermitian matrix, followed by a discrete-to-continuous limit. AI-assisted written proof; no human peer review or priority claim. Source latest version checked December 21, 2026.

## 1. A block selection lemma

Let \(H\) be a Hermitian matrix indexed by a disjoint union of \(n\) blocks \(B_1,\dots,B_n\) of size \(m\ge1\). For a transversal \(T=\{t_1,\dots,t_n\}\), \(t_i\in B_i\), let \(H[T]\) be its principal submatrix ordered by the blocks. Denote \(X=\operatorname{diag}(x_1,\dots,x_n)\). Then
\[
P_H(x_1,\ldots,x_n)
=\frac1{m^n}\sum_{T}\det(X+H[T])
\]
is real stable (nonzero when all \(x_i\) have positive imaginary parts).

Indeed, put \(D=\bigoplus_i x_i I_m\) and \(F=\det(D+H)\). If \((D+H)w=0\) with \(w\ne0\), then
\[
0=\operatorname{Im}(w^*(D+H)w)=\sum_i \operatorname{Im}(x_i)\|w|_{B_i}\|^2>0
\]
when all diagonal variables are in the upper half-plane, a contradiction. Hence \(F\) is stable; it has real coefficients because for real variables the matrix is Hermitian. The same is true for its normalized derivative
\[
Q(x)=\frac1{(m!)^n}\left(\prod_{i=1}^n\partial_{x_i}^{\,m-1}\right)F(x),
\]
using closure of real stability under partial differentiation (e.g. Borcea–Brändén, [arXiv:math/0606360](https://arxiv.org/abs/math/0606360)). The derivative is nonzero because the monomial \(\prod_i x_i^m\) contributes \(\prod_i x_i\).

To identify \(Q\), expand \(F\) by principal minors:
\[
F=\sum_{S\subseteq \bigsqcup_i B_i}\det H[S]\prod_i x_i^{m-|S\cap B_i|}.
\]
Differentiation kills every term with two or more selected indices in one block. For each surviving partial transversal \(S\) the normalized coefficient is \(m^{-|S|}\det H[S]\), times \(\prod_{i:S\cap B_i=\varnothing}x_i\). In the average defining \(P_H\), precisely \(m^{n-|S|}\) full transversals include \(S\). Expanding each small determinant by principal minors therefore gives exactly the same coefficient. Thus \(Q=P_H\), proving the lemma. In particular its diagonal specialization is a monic real-rooted polynomial of degree \(n\).

This lemma is also the uniform transversal case of Ravichandran's Theorem 21: the sampling measure has generating polynomial \(\prod_i (m^{-1}\sum_{j\in B_i}z_j)\), which is real stable. We included the short direct proof to make the application self-contained.

## 2. Proof of Conjecture 6.6

Let \(A_G\) be the ordinary real symmetric adjacency matrix. For each integer \(m\ge1\), define the Hermitian matrix \(C_m\) by
\[
(C_m)_{ab}=\mathrm{i}\,\operatorname{sgn}(b-a),\qquad 1\le a,b\le m,\quad \mathrm{i}^2=-1.
\]
The matrix \(H_m=A_G\otimes C_m\) is Hermitian. Its blocks are indexed by vertices of \(G\), one block of size \(m\) per vertex. Choose a label \(L_v\) independently and uniformly in \(\{1,\ldots,m\}\) at each vertex. Then the corresponding transversal submatrix is
\[
(H_m[T])_{uv}=\mathrm{i}(A_G)_{uv}\operatorname{sgn}(L_v-L_u).
\]
In other words, it is the oriented skew adjacency multiplied by \(\mathrm{i}\), except that a tie in the random labels gives a zero edge entry instead. By the lemma,
\[
P_m(\mathbf x)=\mathbb E_{L}\det\left(X+H_m[T]\right)
\]
is real stable and multiaffine.

The probability of any tie is at most \(\binom n2/m\), by a union bound over pairs. Conditional on having no ties, the relative ordering of the labels is uniform among all \(n!\) vertex orderings: each distinct-label set has exactly one assignment for each ordering, and all assignments are equally probable. Thus the conditional expectation equals
\[
P_\infty(\mathbf x)=\frac1{n!}\sum_\lambda\det(X+\mathrm{i}B(G,\lambda)).
\]
For fixed \(G\) the possible edge entries of all the matrices lie in \(\{0,\pm\mathrm{i}\}\); each coefficient of each determinant is bounded independently of \(m\) (e.g. by \(n!\)). Consequently \(P_m\to P_\infty\) coefficientwise.

For completeness this limit is real stable: for all real vectors \(a\) and strictly positive real vectors \(b\), \(P_m(a+zb)\) is a real-rooted univariate polynomial with leading coefficient \(\prod_i b_i\ne0\). Its coefficientwise limit has the same degree and is real-rooted, by continuity of polynomial zeros. If \(P_\infty\) vanished at any point of the product of upper half-planes, take that point to be \(a+\mathrm{i}b\), contradicting real-rootedness on that line. Finally taking all \(x_i=x\) gives \(\bar A(G;x,-1)\), exactly the polynomial in Conjecture 6.6. \(\square\)

The argument applies equally to a real symmetric weighted adjacency matrix: no step used unweighted edges except for the simple uniform coefficient bound (fixed finite weights also give such a bound).

## 3. A consequence for Remark 6.7

If “supported on the edges” means entries vanish on nonedges (but may vanish on some edges), there is also a real skew-symmetric determinant representation as asked in Remark 6.7, without any requirement of an automorphism-equivariant choice.

Write \(\bar A(G;x,-1)=x^{n-2r}\prod_{j=1}^r(x^2-\rho_j^2)\), listing the positive roots with multiplicities. The polynomial is monic and has parity \(n\), since every skew-symmetric matrix has an even characteristic factor apart from possible zero roots. For any \(\lambda\), a nonzero principal minor of its real skew-adjacency on \(2k\) vertices has a nonzero Pfaffian, so the underlying induced graph has a perfect matching on those vertices. Therefore all coefficients corresponding to \(k>\nu(G)\) vanish, where \(\nu(G)\) is the maximum matching size. In particular \(r\le\nu(G)\).

Select \(r\) disjoint edges and put \(\rho_j,-\rho_j\) in the two entries for the \(j\)-th chosen edge, zero elsewhere. Each \(2\times2\) block gives \(x^2-\rho_j^2\) in \(\det(xI+\mathrm{i}X_0)\). Hence \(\det(w_1 I+sX_0)=w_1^{n-2r}\prod_j(w_1^2+s^2\rho_j^2)\), equal to \(\bar A(G;w_1,s^2)\) by homogeneity and the specialization \(w_2=-1\). A deterministic rule on labeled vertices can choose the lexicographically first suitable matching, sorted roots and orientations. This does **not** establish a nonzero entry on every edge or an automorphism-equivariant construction. In fact strict invariance under all graph automorphisms is impossible in general: for \(K_2\) its endpoint swap negates any supported skew matrix, forcing zero if invariant, whereas the polynomial is \(w_1^2+w_2\).


## Exact number of nonzero roots

Put \(k=\nu(G)\), with the matching number taken in the nonzero support if weights are used. The Pfaffian argument above shows that \(P(x)=\bar A(G;x,-1)\) is divisible by \(x^{n-2k}\). To see that the multiplicity is exactly \(n-2k\), choose a maximum matching \(M\) and order its endpoints as \(k\) consecutive pairs, with the unmatched vertices last. Swap each pair independently. In fixed vertex coordinates, only the signs of the edges of \(M\) change. In the Pfaffian on the \(2k\) endpoints, the coefficient of the product of the \(k\) sign variables is the signed product of the \(k\) nonzero matched weights: no other matching in the Pfaffian uses all these edges. Distinct square-free sign monomials are linearly independent as functions on \(\{-1,1\}^{k}\), so at least one order gives a nonzero Pfaffian. The coefficient of \(x^{n-2k}\) in \(P\) is \((-1)^k\) times a sum of averages of squared real Pfaffians, one for each set of \(2k\) vertices. It cannot vanish. Thus there are exactly \(2k\) nonzero roots counted with multiplicity.

## Using every edge when positive roots are distinct

If the \(k\) positive roots of \(P\) are distinct, the full-support representation follows directly from [Monfared–Mallik, Theorem 3.6](https://arxiv.org/abs/1602.03590): prescribe the skew eigenvalues \(\pm i\rho_j\) and \(n-2k\) zeros on the given graph. The matching number calculation verifies the hypothesis. This argument also applies separately to each connected component, allowing repetitions between components. It does not establish full support in the presence of repeated positive roots within a component, or a canonical choice of the matrix.

## Acyclic orientation with a bounded spectral radius

For any nonempty graph let \(\rho\) be the largest root of \(P\). Some vertex ordering has skew-adjacency spectral radius at most \(\rho\); equivalently, the largest eigenvalue of its Hermitian skew-adjacency is at most \(\rho\).

In the block selection lemma use states \((v,a)\), where \(a\) is a label and \(v\) has a fixed index. The entry between \((u,a)\) and \((v,b)\) is \(i A_{uv}\) times the sign of the comparison of \((b,v)\) with \((a,u)\) in lexicographic order. This is Hermitian and every transversal now gives an actual total order, even at ties. The lemma holds for arbitrary independent laws on the finite label sets: for rational probabilities replicate states with a common block size and the same entries, and then use coefficient limits for real probabilities. In particular a label law may be deterministic.

Expose the labels one vertex at a time. For a fixed prefix, every convex combination of the child conditional characteristic averages is real-rooted, because it merely changes the independent law of the next label. These monic polynomials therefore have a common interlacing, and some child has largest root at most the parent's, by the interlacing-family lemmas of [Marcus–Spielman–Srivastava](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/Marcus_Spielman_SrivastavaIFI.pdf). Repeating gives an actual order whose largest root is at most that of the finite-label average. Under independent uniform labels the average converges to \(P\) as the label set grows, since ties have probability at most \(\binom n2/m\). Root continuity and finiteness of the set of vertex orders give the claimed inequality. The spectrum of \(iB\) is symmetric about zero, so the largest root equals the spectral radius. This result uses the largest root of the acyclic-order average, not the universal-cover bound for unrestricted orientations.

## References and checks

- J. J. Mira-Albanés, *On matching polynomials and matching matrices of graphs*, arXiv:2612.29742v1, Conjecture 6.6 and Remark 6.7.
- M. Ravichandran, *An analytical Lieb-Sokal lemma*, arXiv:1704.06195v1 (2017), Theorem 21 and Proposition 23.
- J. Borcea and P. Brändén, *Multivariate Pólya–Schur classification problems in the Weyl algebra*, arXiv:math/0606360.

The [exact supplementary checker](check-block-determinants.py) compares the derivatives (via the principal-minor formula) to direct label averaging on every graph through four vertices with two and three labels (150 graph/label-size identities), and verifies the limiting \(C_4\) polynomial from the source. The general proof uses no enumeration.
