# Isosceles triples and the rank of a complex distance lift

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private reduction, 15 December 2026, related to [Erdős problem 982](https://www.erdosproblems.com/982). This works on arbitrary distinct points of the plane, with a noncollinearity assumption only for one field consequence. It is a restriction on a minimal failure, not an existence statement.

## 1. A decomposition

For a finite set \(S\) write \(T(S)=\sum_{p\in S}D_S(p)\) and \(E(S)=\binom{|S|}2\). Choose **one spanning tree** on every distance class of targets at every pin, using the empty tree on a singleton. A selected edge \(xy\) in such a tree with pin \(p\) specifies the isosceles triple \(p;x,y\). The number of selected triples, counted with pin, is \(2E(S)-T(S)\).

Initialize a family of sets with the underlying three-element sets of the selected triples and all two-element subsets of \(S\). Repeatedly merge any two sets sharing at least two elements, replacing them by the union. Stop when no such pair remains. Call the resulting sets blocks. Every unordered pair of points lies in exactly one block. The family at termination does not depend on merge order. In fact every set occurring in the procedure lies in a block of any other terminal family, by induction through the merges. Two sets being merged must lie in the same block of that family by their shared pair.

At any pin \(p\), all members of a given class lie with \(p\) in one block, by following its spanning tree. A neighbouring pair of tree edges yields two triples sharing the pin and a target. Conversely every block containing \(p\) and one member of that class must contain them all. Thus
\[
                     T(S)=\sum_B T(B),\qquad E(S)=\sum_B E(B).
\]
In particular the terminal family is the same as for the use of all isosceles triples, independently of the choice of trees.

Take an inclusion-minimal failure \(S\) of \(T(S)\ge E(S)\) if there is one. It has at least three points. Every such block decomposition must consist of the single set \(S\). Moreover, if the deficiency is \(\delta=E(S)-T(S)\), then **deleting any \(\delta-1\) selected triples** still produces one block. Otherwise, every proper block \(B\) contains at most \(E(B)\) remaining triples. Indeed, at each pin the retained tree edges inside \(B\) are a forest on each of its distance classes in \(B\), so their number is at most \(2E(B)-T(B)\le E(B)\). Summing would give at most \(E(S)\) retained triples, whereas at least \(E(S)+1\) remain. This last argument applies to any choice of the trees.

If all pins of a strictly convex polygon fail the floor bound, then its sum is below \(E\) by at least \(n/2\) for even \(n\) and at least \(n\) for odd \(n\). One can pass to a minimal sum failure, which remains strictly convex. That subset need not itself fail the maximum conjecture or retain the original deficiency.

## 2. Two ranks

Write the points as distinct complex numbers \(z_i\). For each selected triple \(p;x,y\), form two rows supported at these three indices, specified by the equations on unknowns \(w_i\)
\[
 \begin{split}
 \mathcal D:\quad &(z_x-z_p)(w_x-w_p)=(z_y-z_p)(w_y-w_p),\\
 \mathcal L:\quad &(z_y-z_p)(w_x-w_p)=(z_x-z_p)(w_y-w_p).
 \end{split}                                                     \tag{1}
\]
The first is the mixed-coordinate lift of equality of squared distances. It always has \(w=\overline z\) as a solution, while the second has \(w=z\). Constants also solve both systems.

**Proposition.** For a minimal sum failure as above, each matrix has rank \(|S|-2\) over \(\mathbb C\). This remains true after deleting any \(\delta-1\) selected rows.

For \(\mathcal D\), a solution on a triple has \(w_i=a\overline z_i+b\) there. This follows because it holds with unique \(a,b\) on any two of its indices and the third is uniquely forced by (1). All three coefficients are nonzero because the \(z\)'s are distinct. The same proof for \(\mathcal L\) uses \(w_i=az_i+b\). Two affine descriptions of either kind agree on a union whenever they agree on two distinct points. Thus they extend through all the merges in §1. There is a single affine description on \(S\), proving the ranks.

In particular normalize \(z_0=0,\ z_1=1\) by a direct similarity. Any nonsingular choice of \(|S|-2\) rows of \(\mathcal D\) after dropping columns 0 and 1 recovers all the \(\overline z_i\) from the \(z_i\) by Cramer's rule with \(w_0=0,\ w_1=1\). The determinant and the numerators are polynomials of degree at most \(|S|-2\) in those normalized coordinates over \(\mathbb Z\). This gives a finite holomorphic test on a proposed distance partition. The remaining rows must also be satisfied, and the recovered coordinates must actually be conjugates. A rank test alone need not ensure real Euclidean realization.

## 3. Field of the rotations

On each selected triple write
\[
                         u_{p;x,y}=\frac{z_x-z_p}{z_y-z_p}.
\]
It has modulus 1. For a minimal failure the normalized coordinate field is
\[
                 \mathbb Q(z_i:i\in S)=\mathbb Q(u_{p;x,y}:
                                             \text{selected triples}).
\]
The result holds with the same deletions as above on the right. Indeed the inclusion from right to left is automatic. For the reverse, each triple is, up to a complex affine similarity, a set over the field of the selected ratios. Two blocks over this field up to similarity that have two points in common can be put into the same field coordinates using those two as 0 and 1. Induct through the merges. The normalized field is consequently stable under conjugation, which acts by inversion on the displayed generators.

More generally, for any subfield \(F\subset\mathbb C\), if every selected ratio lies in \(F\), the entire sum problem for that set reduces to the sum problem for sets over \(F\) in their own similarity coordinates, using the individual terminal blocks. If at least one normalized coordinate of a minimal failure is outside \(F\), **at least \(\delta\) selected ratios** are outside \(F\) in every choice of trees. This can be used, for instance, with a prescribed cyclotomic field or a field covered by one of the dyadic tests of partitions-20261215.md. Algebraicity of all the ratios only gives algebraicity of normalized coordinates. It does not imply rationality of coordinates or rational multiples of \(\pi\) for all chord directions.

## 4. Scope

No rank or field contradiction for arbitrary real polygons follows here. Regular odd polygons already illustrate why a connected set of isosceles relations is compatible with very few distances. The advantage of the decomposition is that the full rank of each matrix is necessary without assuming any infinitesimal rigidity theorem or genericity of points.
