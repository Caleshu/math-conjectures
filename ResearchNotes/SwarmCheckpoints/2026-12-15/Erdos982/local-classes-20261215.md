# Distributing the distance count over compatible chord neighbourhoods

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026, concerning [Erdős problem 982](https://www.erdosproblems.com/982). The theorem here has an angular hypothesis, with no upper or lower cutoff on the order apart from \(n\ge3\). The method in §§1–3 can be used for other families. The certificate files in §4 are part of this proof.

## Statement

For a finite set \(P\) in strictly convex position, let \(D(p)\) count the distinct positive distances from \(p\) to \(P\). Say that a tie has order dividing \(h\) if
\[
 p,x,y\in P,\quad x\ne y,\quad |px|=|py|
 \quad\Longrightarrow\quad ((x-p)/(y-p))^h=1
\]
for that triple, using the complex plane. Thus the two rays at the pin differ by an integral multiple of \(2\pi/h\).

**Theorem.** If for one \(h\in\{10,12,14,15\}\) all ties have order dividing \(h\), then
\[
                       \sum_p D(p)\ge\binom n2.                 \tag{1}
\]
In particular the vertex maximum is at least \(\lfloor n/2\rfloor\). There is no hypothesis on the directions of unrelated chords. There is also the following mixed version. Make a graph whose vertices are all unordered chords. Connect the three chords of each isosceles triangle, including equilateral triangles. If **each connected component** has its own \(h\) in \(\{10,12,14\}\) for all the ties in that component, (1) still holds. Different components may use different grids. The 15 case is stated separately because of the even roots of unity in \(\mathbb Q(\zeta_{15})\).

The proof has no perturbation step. Small denominators on rotations do not follow just from rationality of the vertex coordinates. Nor do the assumptions here allow arbitrary rational angles.

## 1. Cost of an edge

Write \(C_p(q)=\{x\in P:|px|=|pq|\}\) for the whole class at \(p\) containing the target \(q\). Give the unordered edge \(e=pq\) the deficit
\[
              d(e)=1-1/|C_p(q)|-1/|C_q(p)|.
\]
It suffices to bound the sum of the deficits above by zero. This works separately in each component. Every class contributes 1 through the reciprocal terms. In a component each class at a pin that uses a leg of that component has all its legs and all its pairs of targets in the component.

Define the neighbourhood \(F_e\) to consist of the two endpoints, their two indicated classes, every other vertex \(z\) on the perpendicular bisector of \(pq\), and the entire class \(C_z(p)=C_z(q)\) for each such vertex. There is at most one bisector vertex on each open side of \(pq\), since the bisector passes through the midpoint and the points are extreme. The four possible incident classes (two endpoints and up to two bisectors) and the deficit can be read from this one neighbourhood. For an extra point \(x\) outside \(F_e\) the following are all impossible.
* Its distance to an endpoint equals \(|pq|\).
* It lies on the perpendicular bisector of \(pq\).
* Its distance from a bisector vertex \(z\) in \(F_e\) equals \(|zp|\).

For the rest of the proof fix a component and its \(h\). Identify neighbourhoods up to complex similarities, allowing reflection and exchange of the endpoints. Write \(\mathcal F\) for any list containing every possible type, and \(x_F\) for the number of edges of each type in this component. Larger lists simply give zero counts at the unused types.

## 2. Balancing the appearances of a class

A nonsingleton class, with its centre, consists of a pin and \(k\ge2\) targets in an open sector of width less than \(\pi\). Up to reflection, translation, rotation and positive scaling the pin and targets can be labelled
\[
            0,\quad h\omega^{t_1},\ldots,h\omega^{t_k},
 \qquad \omega=\exp(2\pi\mathrm i/h),\quad
 0=t_1<t_2<\cdots<t_k<h/2.
\]
Take \(t=(t_1,\ldots,t_k)\) lexicographically no greater than its reversal \(t_k-t_k,t_k-t_{k-1},\ldots,t_k-t_1\). This convention gives one labelling when asymmetric and **two** labellings when symmetric. Both must be counted in the latter case, including when \(k=2\).

Call an unordered pair \(r\) of indices from \(0,\ldots,k\) a role, using index 0 for the pin. For each type \(F\), examine its incident classes in §1, omitting singletons. For each allowed labelling of each such class record
1. the list \(t\),
2. the role \(r\) played by the distinguished edge of \(F\),
3. the whole neighbourhood in the displayed coordinates.

Write \(S_{t,r}\) for the list of these entries, each of which remembers its type \(F\). **Keep multiplicities**, even for geometrically equal records. Switching the representative of a neighbourhood gives the same multiset of records by composition of similarities.

Write \([U]\) for the vector counting entries of a sublist \(U\) by their type \(F\). For every \(t\) and all roles \(r,b\) we have
\[
                 ([S_{t,r}]-[S_{t,b}])\cdot x=0.                \tag{2}
\]
Indeed every labelled class in the polygon gives one appearance for each role, on the corresponding chord of its vertex list. Conversely every listed occurrence for an actual edge corresponds to one such labelled class. The labellings agree in the normalised coordinates across roles.

For one sublist \(U\) of \(S_{t,r}\), let \(V\) consist of all entries of \(S_{t,b}\) compatible with at least one entry of \(U\). For the test on the two recorded neighbourhoods, require their union in the common class coordinates to be in strictly convex position and have only ties of order dividing \(h\). Also each point of either neighbourhood absent from the other must avoid the three impossibilities of §1 for the other neighbourhood. These are necessary conditions. The angular requirement for the mixed theorem is justified in §3. Every occurrence counted by \(U\) in an actual polygon must have its corresponding occurrence counted by \(V\). Distinct labelled classes remain distinct in this matching. Consequently
\[
                            ([U]-[V])\cdot x\le0.               \tag{3}
\]
There is no independence assumption on the neighbourhoods.

To finish the count, it suffices to exhibit a linear combination of (2) with arbitrary rational coefficients and (3) with **nonnegative** rational coefficients, whose coefficient at every type \(F\) is at least \(d(F)\). Dotting with the nonnegative counts gives \(\sum_e d(e)\le0\). This is the certificate checked below. The principles (2),(3) also apply to any finite classification with safe compatibility tests, provided every class appearance is recorded with the same multiplicity across its roles.

## 3. Completeness of the neighbourhood list

Normalise the edge as \(p=0,q=h\). Targets at the two endpoints must come respectively from the lists
\[
 P_i=h\omega^i,\qquad Q_i=h(1-\omega^i),\qquad 0\le i<h.
\]
A bisector vertex witnessing the tie has the form
\[
 Z_j=h/(1-\omega^j),\qquad j\ne0\pmod h,
\]
by solving the rotation equation. Omit \(j=h/2\) when integral, by strict convexity. The sign of the imaginary part is positive for \(0<j<h/2\) and negative for \(h/2<j<h\). Its class consists of some of \(Z_j(1-\omega^i)\), including \(i=0,j\). At every centre a list of exponents containing 0 in a sector of width less than \(\pi\) is obtained by taking a subset of \(0,\ldots,\lfloor(h-1)/2\rfloor\) containing 0 and subtracting one member modulo \(h\). This follows by choosing the first ray of the sector before subtraction.

The routine `catalog` enumerates these choices. For the endpoint lists \(L,U\) it requires \(L\cap\{Q_i\}=U\cap\{P_i\}\), since any shared possible point present anywhere must be in both lists. For each side of the chord it uses any bisector vertex already present, or tries absence and all bisector choices not already excluded by the endpoint lists. Let \(B\) be this set of vertices so far. A bisector class has to contain every appropriate radius target in \(B\), and cannot add any new point from the three lists \(P_i,Q_i,Z_j\) since their presence was already fully determined. Two chosen bisector classes may not create missing members in one another. At each stage it is safe to discard sets that fail strict convexity or the angular requirement. Finally the list is made unique modulo the symmetries \(z\mapsto h-z\) and \(z\mapsto\bar z\), acting on the normalised edge. This proves inclusion of every true type.

For the mixed theorem, all points of this calculation lie in the field \(\mathbb Q(\omega)\), including the normalised unions in (3) because a class normalisation is a similarity obtained by division by one of its legs, possibly with conjugation. Any tie in either set that occurs in the polygon has root-of-unity ratio by the assumption on **all** components. A root of unity in \(\mathbb Q(\omega)\) has order dividing \(h\) for even \(h\). Indeed, adjoining one of order \(m\) produces \(\mathbb Q(\zeta_{\mathrm{lcm}(m,h)})\), of strictly larger degree by Euler's totient formula if this least common multiple strictly exceeds even \(h\). Thus all the angular tests are necessary even on triangles that may belong to another component. This argument uses no such assertion for odd \(h=15\) when the single grid is imposed globally.

## 4. Exact replay

Use assertions enabled, from the private draft folder. Only Python's standard library is needed.

```
python3 -B check_local_classes.py
```

The checker reads the numerical triples in `local_class_weights.py`. An integer key denotes equation (2) against the first role as reference, in the explicit sorted list built by `assemble`, skipping zero rows. A tuple key gives \(t,r\), a tuple of distinct indices selecting \(U\), and role \(b\) for (3). The last two entries are the numerator and denominator of the weight. The checker rebuilds the two neighbourhood lists in every (3), calculates all compatible entries of the second, checks the required signs and tests every coordinate of the certificate with exact fractions. The code for searching for weights is separate and unnecessary for replay.

The expected counts are as follows. Strict means the certificate coefficient exceeds the deficit on that type. No rounding or tolerance is used on the slack.

| \(h\) | types | class shapes | nonzero equations available | equation terms used | (3) used | min slack | strict |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10 | 259 | 12 | 60 | 15 | 0 | 0 | 167 |
| 12 | 768 | 22 | 152 | 48 | 5 | 0 | 317 |
| 14 | 2537 | 42 | 386 | 159 | 76 | 0 | 2225 |
| 15 | 5347 | 27 | 144 | 64 | 31 | 0 | 2647 |

**Arithmetic details.** The ring coordinates are integer coefficient vectors in \(1,\omega,\ldots,\omega^{\varphi(h)-1}\) reduced by the monic cyclotomic polynomial. The routine generating it divides \(X^m-1\) by the previously computed factors of proper divisor orders. The integral expressions for the bisector vertices use
\[
 h/(1-\xi)=\sum_{j=0}^{h-1}(h-1-j)\xi^j \qquad(\xi^h=1,\ \xi\ne1).
\]
For normalisation at a bisector centre \(Z_j\), the scaling factor \(h/(0-Z_j)=\omega^j-1\) is integral in the same ring. Rotations and reflections are exact. The norm is computed by multiplication by the conjugate.

For order and orientation computations use \(x=2\cos(2\pi/h)\), the second largest root of \(U_{h-1}(x/2)\) where \(U_j\) is the Chebyshev polynomial of the second kind. The routine `sine_bounds` uses machine cosines only to propose disjoint intervals. Integer evaluation proves a strict sign change on each of \(h-1\) disjoint intervals in decreasing order. Degree \(h-1\) then isolates all the roots. After rational bisection, the recurrence \(s_{i+1}=x s_i-s_{i-1}\) with \(s_0=0,s_1=1\) bounds \(\sin(2\pi i/h)/\sin(2\pi/h)\) by outward integer interval operations. The two coordinate axes used for a point \(z\) are
\[
 \operatorname{Im}((\omega-\omega^{-1})z)/\sin(2\pi/h)=2\operatorname{Re}z,
 \qquad \operatorname{Im}z/\sin(2\pi/h).
\]
Positive rescalings preserve lexicographic order and determinant signs. Centre-radius multiplication bounds the orientation determinant with explicit errors. When intervals overlap or an area sign is unresolved the code **requires exact zero** of the relevant coordinate difference or determinant by a conjugation identity in the ring. Strict convexity is tested by the two monotone hull chains, discarding nonpositive turns.

**Optional discovery procedure.** With SciPy and NetworkX available, `from search_local_classes import refine` and then `refine(h)` searches for a certificate. It relaxes possible edge counts to a nonnegative vector of sum 1, imposes (2), and maximises the deficit. On a positive solution a capacitated bipartite matching problem between two roles proposes violating sublists for (3). After enough inequalities have been added, a linear program finds multipliers. The last step recovers rational coefficients and explicitly checks their combined vector. Numerical solver choices can change the list of multipliers. The proof above uses only the fixed integer data and the replay.

## Scope

The result is finite in the number of possible local configurations under a grid condition. It applies to unbounded polygon order. The family does not exhaust the possibilities for a minimal counterexample. In particular proving results on additional grids would not by itself give arbitrary angles, even if the tested grids had arbitrarily large denominators. No approximation of an arbitrary configuration by grid ones preserving ties is asserted.
