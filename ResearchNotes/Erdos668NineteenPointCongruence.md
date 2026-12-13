# Exactly six 19-point unit-distance maximizers up to congruence

**Theorem.** There are exactly six congruence classes of planar sets of 19 points attaining the maximum number of unit distances. Congruence here includes reflections.

This treats one finite case of the count in [Erdős Problem #668](https://www.erdosproblems.com/668), not its asymptotic question. We use [Alexeev, Mixon and Parshall, Theorem 1 and Appendix A](https://arxiv.org/html/2412.11914v2#A1): the maximum at 19 points is 50, and there are exactly three abstract graphs, given by the three graph6 rows for 19 in Table 2. Their graph count does not identify realizations up to Euclidean congruence. The proof below exhausts those realizations.

## Linear reduction for all embeddings

Label the vertices in each graph6 row in its given order, starting at zero. Any unit four-cycle on distinct planar points is a parallelogram: its two opposite vertices have the other pair as the two intersections of their unit circles. Thus the sums of the opposite points agree. This gives a homogeneous linear relation over the rationals for each coordinate. The [checker](check-erdos668-n19.cjs) decodes the rows, forms these relations for all four-cycles, and performs exact integer row elimination. Here are the results, with the free coordinates named \(A,B,C,D,E\) in order. Translate so that \(E=0\). In the table, every listed expression has length one; the seven expressions in each row are all the graph's required edge vectors up to sign after elimination.

| Graph | Free vertex labels | Unit edge expressions with \(E=0\) |
|---|---|---|
| 1 | 13, 14, 16, 17, 18 | \(A,C,A-C,B,D,B-D,A+2B-2C-D\) |
| 2 | 12, 14, 16, 17, 18 | \(A,C,A-C,B,D,B-D,A-2B-2C+D\) |
| 3 | 13, 14, 16, 17, 18 | \(A,D,A-D,C,J,J-C,2J-C-2A+D\), where \(J=A+B-D\) |

Each system has 42 four-cycles and rank 14. The linear constraints are necessary even for embeddings that do not resemble a given drawing. Conversely any solution of the seven remaining unit equations lifts via the same homogeneous linear system; the checker separately verifies distinctness and the absence of extra unit edges.

## Complete list of normalized embeddings

Use complex coordinates and write \(\omega_\varepsilon=(1+\varepsilon i\sqrt3)/2\) for \(\varepsilon=\pm1\). For graphs 1 and 2, use rotation and reflection to fix \(D=1,B=\omega_+\). The equilateral triangle on \(A,C,0\) has \(A=C\omega_\varepsilon\). For graph 3, fix \(A=1,D=\omega_+\) instead, and use \(J=C\omega_\varepsilon\), so \(B=C\omega_\varepsilon-A+D\). In each case \(|C|=1\), and the seventh unit equation is \(|a+bC|=1\) for
\[
(a,b)=
\begin{cases}
(2\omega_+-1,\ \omega_\varepsilon-2),&1,\\
(1-2\omega_+,\ \omega_\varepsilon-2),&2,\\
(\omega_+-2,\ 2\omega_\varepsilon-1),&3.
\end{cases}
\]
Both coefficients have squared modulus 3. On expanding the squared length, \(\overline a b C/3\) must be a unit complex number with real part \(-5/6\). Thus the two choices are exactly
\[
C=\frac{a\overline b}{3}\frac{-5+\sigma i\sqrt{11}}{6},\qquad \sigma\in\{-1,1\}.
\]
Each graph therefore has at most four normalized placements, in those two independent signs.

## Congruence and validity

The exact checker substitutes all 12 possibilities over \(\mathbb Q(\sqrt3,\sqrt{11})\) and verifies, among all 171 pairs per placement, that no points coincide and that the unit pairs are precisely the 50 edges. For each graph the signs \((+,+)\) and \((-,-)\) give identical distance matrices after a specified permutation, as do \((+,-)\) and \((-,+)\). Equality of distance matrices under a permutation gives Euclidean congruence, including reflection. The two representatives \((+,+)\) and \((+,-)\) have different multisets of squared distances, so are not congruent. Across graphs, a congruence would give an isomorphism of the unit-distance graphs, which are distinct by the cited classification. This yields \(2+2+2=6\).

Run the certificate with Node.js, no dependencies:
~~~sh
node check-erdos668-n19.cjs
~~~


## Independent proof using a truncated product

An independent Persistent Astra calculation found a shorter geometric description of all three graphs. Take the cells \(ij\) of a \(4\times5\) array, indexed from zero, omitting \(34\). Within each column use row-index edges \(D=\{01,02,03,12,13\}\); within each row use column-index edges \(D\cup\{04,24\}\). Add, respectively, \(23-32,\ 22-33,\ 24-31\). These graphs correspond to the three Table 2 rows via the following maps from row-major cell order to zero-based graph6 labels:
~~~text
17 12 15  9  2   18 13 16 10  3   14  4 11  5  1    7  8  6  0
17 11 15  9  3   18 12 16 10  4   14  6 13  0  2    7  8  1  5
17 11 15  9  3   18 12 16 10  4   13  6  5  0  7    8 14  2  1
~~~

Normalize \(p_{00}=0,\ p_{10}=1\). For every existing \(ij\) with \(i,j>0\), the four-cycle \(00,i0,ij,0j\) implies \(p_{ij}=p_{i0}+p_{0j}\). Put \(w=(1+i\sqrt3)/2\). The triangles on the two axes force the row points to be \(A=(0,1,w,1-w)\) after reflection, and the column points to be a unit rotation of \(B=(0,1,w,1-w,w-1)\) or of its complex conjugate. The latter possibility is equivalent to the former: reindex rows 0 and 1 and apply \(p\mapsto1-\bar p\). The reindexing preserves the edges and the omitted cell, and makes the normalized column points a rotation of \(B\).

Thus all embeddings have representatives \(p_{ij}=A_i+zB_j\), \(|z|=1\). For the extra edge \(2j-3k\), let \(U=2w-1,\ V=B_k-B_j\). The three values of \(V\) are \(U,-U,-wU\). The extra equation is \(|U-zV|=1\); since \(|U|^2=|V|^2=3\), it gives
\[
t=\frac{zV}{U}=\frac{5\pm i\sqrt{11}}6,\qquad
z=t,\ -t,\ w^2t
\]
for the three rows, respectively. All these \(z\) lie outside \(\mathbb Q(i\sqrt3)\), and the \(A_i,B_j\) lie inside it. Distinct columns therefore cannot collide; distinct cells in the same column cannot collide either. All 50 designated unit edges are realized, and there can be no extra ones by the bound of 50.

Finally, use \(S=\sum_{u<v}|p_u-p_v|^2=19\sum_u|p_u|^2-|\sum_u p_u|^2\) to distinguish the six candidates. Substitution of the displayed coordinates gives the pairs \(431\pm8\sqrt{33}/3,\ 391\pm8\sqrt{33}/3,\ 381\pm2\sqrt{33}/3\), respectively. All six values are distinct, so all six representatives are incongruent.
