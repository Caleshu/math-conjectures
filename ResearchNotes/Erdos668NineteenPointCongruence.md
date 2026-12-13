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
