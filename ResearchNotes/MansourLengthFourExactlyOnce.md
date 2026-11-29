# Mansour's length-four classification for exactly one occurrence

An RGF is a word starting at 1 whose next letter is at most one more than the current maximum. We use classical subsequence occurrences that preserve equalities and the numerical order of letters, as in Mansour and Dorward. Two patterns are 1-Wilf equivalent when, at every ambient word length, the numbers of RGFs containing exactly one occurrence agree. Mansour's Research Direction 6.6 asks whether the only nonsingleton 1-Wilf classes among the length-four patterns are {1121,1211} and {1223,1234}. The answer is yes. The first pair is covered by the published gap-reflection involution. The second follows from the theorem below. The supplied exact checker distinguishes every other pair using ambient lengths at most eight. This proves the entire stated length-four classification.

## An infinite family equivalent at zero and one

For any a≥2, let τ_a be 1,2,…,a,a,a+1 and let ι_{a+2} be the increasing pattern 1,2,…,a+2. The number of length-n RGFs containing either pattern exactly once is S(n−1,a+1) for n≥1, where S denotes a Stirling number of the second kind. Both patterns also have the same avoidance counts, Σ_{j=0}^{a+1} S(n,j).

Write P_k(x)=∏_{i=1}^k (1−ix), with P_0=1. The ordinary length generating function for RGFs with exactly k distinct letters is x^k/P_k. This follows by inserting arbitrary repetitions of the letters already introduced in the gaps after their first occurrences.

For ι_{a+2}, an RGF with exactly one occurrence must have maximum a+2. The unique occurrence uses the canonical first occurrences. Between the first appearances of j and j+1, a second j would create another occurrence, and after the first a+2 a second a+2 is forbidden for the same reason. Conversely, if those repeats are absent, any increasing selection must use every label and must pick the unique a+2, then the unique a+1 before it, and so on. The gaps introduce factors 1/(1−ix) for i=0,…,a+1. This gives the generating function x^(a+2)/P_(a+1)(x).

For τ_a, a candidate repeated label b must satisfy b≥a. If b>a, the first appearances of labels 1,…,b−1 occur before the first b and supply at least binom(b−1,a−1)≥2 distinct choices for the lower increasing prefix. An occurrence with b>a is therefore impossible in a word with exactly one occurrence.

The only repeated label in the occurrence is consequently a. The first two copies of a and the last higher letter always give an eligible suffix if any such suffix exists. Hence the increasing prefix before the first a must be unique. Including the first a, that prefix contributes x^a/P_(a−2)(x) by the same gap rules as for the increasing pattern, with no tail factor. Now erase every label at most a and subtract a from the higher letters. The resulting RGF H must avoid 112, because a pair of equal higher letters before a still larger one would yield an occurrence with repeated label b>a. Conversely this avoidance excludes all occurrences with b>a. The 112-avoidance count for H of length j≥1 is 2^(j−1). Indeed, all 1s after the first must follow the last higher letter. Removing the 1s and subtracting one gives an arbitrary 112-avoiding RGF of length 0 through j−1. This gives the recurrence A_j=Σ_{k=0}^{j−1} A_k with A_0=1.

In the projection to letters at least a, the first two occurrences of a must be the only copies of a before the last higher letter. The second a immediately precedes that last higher letter in the projection. Otherwise either the two copies of a have at least two higher letters after them, or there are at least three copies of a before the final higher letter. Both produce multiple occurrences. Thus after the first a, the nonlower entries are uniquely built from H by inserting a before its last letter and then appending t≥0 copies of a. These conditions are sufficient: the selected prefix is unique, the two copies of a and the final higher letter form the only possible suffix, and H forbids any higher repeated label. All lower letters can be inserted freely in the gaps after the first a. With λ=x/(1−(a−1)x), this gives

(x^a/P_(a−2)(x)) · (1/(1−(a−1)x)) · λ · (λ/(1−2λ)) · (1/(1−λ))
= x^(a+2)/P_(a+1)(x).

This proves equality at multiplicity one for every n and a≥2.

For avoidance, τ_a occurs exactly when the projection to letters at least a contains 112. If it contains equal labels b≥a followed by a larger label, the first appearances of 1,…,a−1 give a lower prefix. The converse is immediate. Words of maximum at most a−1 contribute Σ_{j=0}^{a−1} x^j/P_j. Otherwise the prefix before the first a has maximum a−1, and the nonempty remaining projection is a 112-avoider. Interleaving lower labels after the first a gives the extra term (x^(a−1)/P_(a−1)) λ/(1−2λ). This equals x^a/P_a+x^(a+1)/P_(a+1). Hence avoidance also agrees with the increasing pattern. The known avoidance side is included as a direct check; the exactly-once claim is the target.

For a=2 this proves Mansour's 1223/1234 pair. For a=3 it also proves the proposed length-five pair 12334/12345. The length-four pair is not equivalent at every multiplicity. There are 122 RGFs of length seven containing exactly two occurrences of 1223, versus 123 for 1234, as checked by the literal subsequence program. Both the zero and one formulas were checked literally for 40 combinations of pattern and length with 2≤a≤6 and n≤9.

## A second family at exactly one

For the patterns 1^p 2 1^q with p,q≥1 and fixed s=p+q, every choice of p,q has identical avoidance and exactly-once counts, even after fixing the ordered multiplicities of all letters. In the published fixed-profile gap enumerator, when a repeated lower letter occurs t times, the slot weights are binom(j,p)binom(t−j,q). The number of positive-weight slots is max(0,t−s+1), independent of p,q. A slot has weight one precisely when t=s and j=p, so the number of weight-one slots is also independent of p,q. For total occurrence count zero or one, only the counts of weight-zero and weight-one slots can matter in the product of weak-composition enumerators. This proves, in particular, the length-five class {11121,11211,12111} at multiplicity one. It does not classify all length-five 1-Wilf pairs.

## Sources and scope

- [Mansour, Combinatorics of Set Partitions, Research Direction 6.6 and Table 6.10, pp. 302–303](https://dokumen.pub/combinatorics-of-set-partitions-9781439863343-1439863342.html)
- [Dorward, Section 2 for the RGF convention and classical 112 avoidance](https://arxiv.org/pdf/2003.05073#page=4)
- [Published all-multiplicity gap reflection](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/DorwardAllKWilf.md)
- [Published fixed-profile product](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/DorwardAllKWilfClassification.md)
- [Exact checker](./check-mansour-1-wilf.cjs), run with `node ResearchNotes/check-mansour-1-wilf.cjs`.

Literature priority for the new exactly-once proof is unverified. Both published length-four candidates are also avoidance-equivalent, so this is consistent with Dorward's Question 5.1 in that case and does not resolve it in general.

See the [length-five follow-up](./MansourLengthFiveExactlyOnce.md) for the counterexample to the proposed list, or the [complete length-five classification](./MansourLengthFiveComplete.md) for the corrected answer.
