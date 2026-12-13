# Exactly 35 maximizers of unit distances at 18 points

Let \(C(n)\) count planar \(n\)-point sets with the maximum possible number of unit distances, up to Euclidean congruence including reflections. **\(C(18)=35\).** This is a finite case of the count in [Erdős #668](https://www.erdosproblems.com/668); it does not resolve the asymptotic question. The input is [Alexeev, Mixon and Parshall, Theorem 1 and Appendix A, Table 2](https://arxiv.org/html/2412.11914v2#A1), which gives the maximum 46 and the 16 distinct abstract unit-distance graphs attaining it at 18 points.

## Exhausting the embeddings

Use the [unit four-cycle relation](Erdos668NineteenPointCongruence.md#linear-reduction-for-all-embeddings) to linearize every listed graph. For each pair of vertices with two common neighbors, their two point positions sum to those of the common neighbors: the latter are exactly the two intersections of unit circles around the pair. With the given graph6 labeling, the [standalone exact Python checker](check-erdos668-n18.py) finds rank 13 for those relations in each graph. This expresses all coordinates in terms of five free point positions, or four after translation.

Each graph's required unit edge vectors become finitely many linear forms, up to sign, in those four positions. The checker finds two pairs of forms \((u,v)\), \((s,t)\) for which each difference \(u-v\), \(s-t\) is also a required unit form and the four forms \(u,v,s,t\) give an invertible linear change of variables. Since \(u,v,u-v\) have unit length, normalize by an isometry so that \(u=1\) and \(v=(1+i\sqrt3)/2\). From the other triangle, \(s=C\) and \(t=C(1+\varepsilon i\sqrt3)/2\), for \(|C|=1\) and \(\varepsilon\in\{-1,1\}\).

For each \(\varepsilon\), some required unit form has expression \(a+bC\) with \(a,b\ne0\); this existence is checked in each branch. Write \(A=|a|^2\), \(B=|b|^2\), and \(\xi=1-A-B\). The equation \(|a+bC|=1\) implies
\[
C=\frac{a\overline b}{2AB}\bigl(\xi\pm i\sqrt{4AB-\xi^2}\bigr).
\]
These are all candidates. A negative radicand gives no solution and a zero gives at most one. The nonnegative cases here give radicals in the fixed field \(\mathbb Q(\sqrt3,\sqrt{11})\). The checker reconstructs the points, then rejects a candidate if any points coincide or its unit graph differs from the input. All calculations are exact.

## Counting up to congruence

Two realizations are congruent exactly when some permutation makes their full squared-distance matrices equal. The checker searches all possible bijections, pruning only by each vertex's multiset of distances and by conflicts with already matched entries. Distinct abstract input graphs cannot produce congruent point sets. The resulting counts in the order of the 16 graph6 rows are
\[
(2,4,2,1,2,4,4,2,1,2,1,2,2,2,2,2),
\]
which sum to 35. This method also gave [\(C(19)=6\)](Erdos668NineteenPointCongruence.md).

Run: `python3 check-erdos668-n18.py` (standard library only).
