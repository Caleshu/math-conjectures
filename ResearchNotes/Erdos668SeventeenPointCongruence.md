# Exactly 14 maximizers of unit distances at 17 points

Let \(C(n)\) count planar \(n\)-point sets with a maximum number of unit distances, up to Euclidean congruence including reflections. **\(C(17)=14\).** This is an exact finite case of the count in [Erdős #668](https://www.erdosproblems.com/668). The input is [Alexeev, Mixon and Parshall, Theorem 1 and Appendix A, Table 2](https://arxiv.org/html/2412.11914v2#A1): the maximum is 43, and there are exactly seven abstract unit-distance graphs attaining it at 17 points.

The [exact checker](check-erdos668-n17.py) uses the same [four-cycle elimination and normalized triangle pairs](Erdos668EighteenPointCongruence.md) as at \(n=18\). Five graphs again have four free point variables after translation, two invertible triangle pairs, and a nondegenerate equation \(|a+bC|=1\) to determine the relative angle. The first and seventh graph6 rows have five free point variables after translation, so they need one more step.

For each of the first and seventh graphs, the checker gives the free positions as \(A,B,C,D,F,E\) and verifies the list of unit forms by elimination. Translate \(E\) to \(0\), take \(D=1\), and orient the equilateral triangle on \(B,D,0\) so that \(B=(1+i\sqrt3)/2\). For row 1 set \(X=C-D\); for row 7 set \(X=B+C-D\). In either case \(X,F,0\) is equilateral, so \(F=X(1+\varepsilon i\sqrt3)/2\), with \(|X|=1\). The equation for the relative angle is
\[
|2B-D+2X-F|=1\quad\text{(row 1)},\qquad
|2X-F+D-2B|=1\quad\text{(row 7)} .
\]
Each branch is exhausted by the formula at \(n=18\). This determines all free positions except \(A\).

For the last position let \(Y=A-C\), \(Z=2C-D-F\). The two remaining unit constraints are \(|Y|=|Y+Z|=1\). Here \(Z\ne0\); the solutions, whenever \(|Z|\le2\), are
\[
Y=\tfrac12 Z(-1\pm i\sqrt{4/|Z|^2-1}).
\]
In row 7, \(|Z|=1\) by the angle equation. In row 1 the exact squared lengths are \(4\pm\sqrt{33}/3\); the plus case has no solution. For the minus case, set \(L^2=(11+4\sqrt{33})/37\), so the last radical is \(L\). This is a genuine quadratic extension of the totally real field \(K=\mathbb{Q}(\sqrt3,\sqrt{11})\): \(L^2\) has a negative conjugate in \(K\), whereas every conjugate of a square in \(K\) is nonnegative. Thus comparisons by coordinates on the basis of \(K\), with and without a factor of \(L\), are exact.

The checker tests for coincidences and extra unit edges and compares the full exact distance matrices by exhaustive bijection with safe pruning. In Table 2 order the class counts are
\[
(1,4,2,2,2,2,1),
\]
so the total is 14. The \(n=18,19\) counts are [35](Erdos668EighteenPointCongruence.md) and [6](Erdos668NineteenPointCongruence.md). None of these finite values decides the asymptotic question.

Run with Python 3 and no external packages: `python3 check-erdos668-n17.py`.
