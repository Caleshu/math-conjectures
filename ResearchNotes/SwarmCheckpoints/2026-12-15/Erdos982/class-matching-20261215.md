# Matchings on the chords of isosceles classes

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This gives a local extension of angle738-20261215.md and a necessary finite obstruction to [Erdős 982](https://www.erdosproblems.com/982). A missing matching is not itself a counterexample.

## 1. Families and assignments

Take a finite set \(P\) in strictly convex position. A family \(\mathcal A\) consists of pairs \((p,C)\), where the distinct targets in \(C\subseteq P\setminus\{p\}\) are at the same distance from \(p\), and \(|C|\ge2\). A directed leg \((p,x)\) can be used in at most one such pair. A true distance class can thus be omitted, restricted or partitioned into arbitrarily many disjoint parts. Write
\[
 d(\mathcal A)=\sum_{p,C}(|C|-1),\qquad
 E(\mathcal A)=\bigcup_{p,C}\binom{\{p\}\cup C}{2},\qquad
 \delta(\mathcal A)=d(\mathcal A)-|E(\mathcal A)|.
\]
The binomial on a finite set denotes all its two-element subsets. Each part requests \(|C|-1\) different chords from its own complete list. No chord may be used twice anywhere. Hall's theorem says that such a matching exists exactly when every subfamily has \(\delta\le0\), by taking \(|C|-1\) copies of a part and noting their identical neighbourhoods.

For the family of all actual nonsingleton classes,
\[
                   d(\mathcal A)=n(n-1)-\sum_pD(p).
\]
A counterexample to the sum inequality gives \(\delta>0\) since \(|E|\le\binom n2\). Failure at every pin for the maximum conjecture in particular requires \(\delta\ge n/2\) at even order, or \(\delta\ge n\) at odd order. The converse is not asserted. A local failure on a selected family may leave many chords outside it available to raise the true sum.

## 2. A matching with a local angular hypothesis

**Theorem.** If each selected part has angular width at most \(73.8^\circ\) at its own pin, the matching exists. No angle bound is imposed on any other isosceles triangle.

It suffices to prove \(d\le |E|\) for each such family. Use just the chords of \(E\), each available in both directions. At each pin use the selected parts and regard all remaining covered legs as individual singleton classes, regardless of their actual distances. Let \(S\) count these formal singletons and \(M\) count the internal members of the selected parts in angular order. Then
\[
                           2\delta=M-S .
\]
We check the applicability of the assignment proof in angle738-20261215.md.

* An eligible bisector witness for a pair \(x,y\) means a pin with both \(x,y\) in the **same selected part**. Each companion chord is covered. It has at most one eligible witness when one target is internal, by the angular argument in §1 of that proof. Thus first assignments to formal singletons are disjoint. At a blocked occurrence both reverse incidences from the companions are in selected parts. The constructions of \(w,v\) in §2 use only these two parts and the original one.
* Group blocked occurrences by \(x\) and the selected part at \(x\) containing their pins, using a separate singleton group at each uncovered-by-a-part leg \(x\to p\) of \(E\). All elements of a nonsingleton group are on the same circle about \(x\) and have the pairwise angular bound. Sections 2–3 therefore still prove the short arc condition, and exclude an eligible bisector witness of \(px\). No assertion about an excluded or unrecorded tie is needed.
* In §4 a chord in the group is covered by its defining part at \(x\). For the two singleton tests, any competing target needs exclusion only when in a common selected part with the target of the leg in question. Thus every angle cap used there holds, including the apex condition at an intervening endpoint. The geometric distinction of two possible targets for a shared group chord is unchanged. Two groups at the same target have disjoint elements by construction.
* Every assigned singleton in §5 lies in \(E\). The count of at most \(k-2\) earlier assignments within a group of size \(k\) is unchanged, using eligible witnesses. A one-point group uses the ordered leg to the original pin, which belongs to \(E\).

It follows that \(M\le S\). Applying this to every subfamily and then Hall proves the theorem.

For an arbitrary family define \(g(p,C)\) as the fewest groups of angular width at most \(73.8^\circ\) into which it can be partitioned, now allowing singletons. This is given by scanning in order from the first ray and taking the longest possible consecutive prefix at each step. Indeed all points covered by any group containing the first ray can be included in that prefix, leaving a weakly smaller tail. Since the whole sector has width less than 180, \(g\le3\). Split each part by this rule and omit the resulting singletons. If \(E'\) is the new chord union, the theorem gives
\[
              \delta(\mathcal A)\le
              \sum_{p,C}(g(p,C)-1)-|E(\mathcal A)\setminus E'|.    \tag{1}
\]
The saving from omitted chords matters. For instance splitting a two-member part with a private chord costs no net loss. The same calculation can be used on each subfamily independently. It is also valid with any other partition into narrow subgroups.

## 3. What a local failure would require

Suppose some family has \(\delta>0\). Pass to a positive-defect refinement of least \(d\), allowing deletion of parts, removal of targets and splitting of parts. The family after each operation ignores singletons. Write \(\mathcal A\) for the resulting family. The following facts do not assume an angle cap.

1. \(\delta=1\). Removing a single target costs exactly one unit of \(d\) even for a two-member part. If the original defect exceeded one, this would leave a positive defect.
2. Every chord belongs to the lists of at least two parts. In fact deleting one target from a part must leave **all** covered chords in the union. Otherwise the loss of one unit of \(d\) would be compensated. Every covered chord of any part is incident to a target of that part. The same argument shows that splitting any part into two nonempty pieces, ignoring singletons, leaves every chord covered.
3. Each such single deletion or split produces a matching onto the **entire original chord union**. Its defect is zero and every subfamily has nonpositive defect by minimality. More generally for any nontrivial refinement of cost loss \(j\) the number of disappearing chords is at most \(j-1\).
4. In the graph of parts joined when their lists have a chord in common, the family is connected. Otherwise each component is a proper subfamily and the defects add. If two proper subfamilies partition the family and their chord lists intersect in one chord, each must have defect zero.
5. For a participating vertex \(p\), let \(d_p\) be its degree in the chord union, \(r_p\) its number of selected parts as pin, \(l_p\) the number of its used outgoing legs, and \(t_p\) the number of parts at other pins that contain it as target. Removing the vertex altogether drops \(d\) by \(l_p-r_p+t_p\), and loses at least \(d_p\) chords. Thus
\[
                     l_p-r_p+t_p\ge d_p+1 .
\]
As \(l_p,t_p\le d_p\), both \(l_p\) and \(t_p\) are at least \(r_p+1\). In particular \(p\) must itself be a pin and must occur as a target at least twice.
6. In every such minimal family at least one part has angular span above \(73.8^\circ\), by §2. At least one part has size at least three, since two-member parts require two directed legs per unit of \(d\). The two properties need not occur at the same part on the basis of these counts alone.

The statements apply to a refinement, not necessarily to the polygon with its complete distance classes. Selecting a smaller family can discard a large fraction of the original defect. One may also restrict to a chord component before refining whenever that component has a positive defect.

## 4. Replay

Run the standalone control in this directory with assertions enabled.

```
python3 -B check_class_matching.py
```

The function `transversal` returns a matching and a subfamily with maximal defect. It finds alternating paths from unmatched copies. At termination the reachable copies and all their incident chords certify the deficit. Every chord reached is matched to a reached copy, and the difference in their cardinalities is the number of unmatched copies. Including the entire part when any copy is reached preserves that count, since identical copies have identical lists. The function checks the size identity as well as membership and distinctness of matched chords.

The test ran on 5438 strictly convex subsets in square and triangular coordinates and checked 11944 assigned units. On 5287 inputs with at most six parts it also checked the maximum defect by direct enumeration of all subfamilies. A separate synthetic input treats four abstract points as pairwise equidistant. Its matching deficit is two. Exhaustive refinement produces a defect-one obstruction for the checks of §3. This synthetic family is not realisable in the Euclidean plane.

This reduction does not prove that all actual families are matchable. A remaining task is to exclude or handle a minimal obstruction containing both wide angles and high multiplicity.
