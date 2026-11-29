# Short all-multiplicity Wilf classes and exact gap enumerators

A restricted growth function (RGF) is a word starting with 1 in which each later letter is at most one plus the maximum so far. An occurrence is an increasing subsequence of indices whose letters have the same weak numerical order as the pattern. Two distinct patterns are equivalent at all multiplicities if the entire count distribution agrees for RGFs of every length.

## Complete classification through pattern length six

The only nonsingleton classes of RGF patterns of length at most six are

| Pattern length | Equivalent pairs |
|---|---|
| 4 | 1121, 1211 |
| 5 | 11121, 12111 |
| 6 | 111121, 121111 and 111211, 112111 |

Every pair listed is equivalent at every multiplicity by the published gap-reflection involution for 1^p 2 1^q and 1^q 2 1^p with p,q≥1. Patterns of different lengths cannot be equivalent because the shorter pattern occurs at its own length and the longer one cannot. To exclude every unlisted pair of the same length, enumerate all ambient RGFs through length ten. The exact histogram at one of those lengths distinguishes every such pair.

The checker generates words by appending an integer from 1 through one plus the existing maximum. For each word it visits every index combination and replaces each distinct letter by its rank among the selected letters. Histograms include zero counts. It refines candidate classes at each ambient length, discarding only pairs already distinguished. This is a finite exhaustive certificate for a full classification within this range. It makes no inference about patterns of larger length.

## Classification for the entire singleton-middle family

Among the patterns 1^p 2 1^q with p,q≥1, two are equivalent at all multiplicities exactly when their unordered pairs {p,q} agree. The positive direction is the published involution. For the converse, differing sums give differing pattern lengths. If p+q=s is fixed, consider ambient length s+2, one more than the pattern length. In fact the positive-multiplicity part of its occurrence histogram polynomial is

(2s−1)z + 2z² + z^(p+1) + z^(q+1).

To see this, count by the multiplicity r of the lower letter a used in the occurrence. It must be s or s+1. In the second case only one larger letter remains, so the word uses r copies of 1 and one 2. Putting the 2 after p or p+1 ones gives respectively q+1 or p+1 occurrences. Every other placement gives zero. In the first case, if a=1, the other two letters form 22 or 23 after removing the ones. For each choice, both larger entries in gap p give one word with multiplicity two. Exactly one entry in gap p gives s−1 words with multiplicity one. If a=2, the other two letters must be the initial 1 and a single 3. There is one positive word, with the 3 after p copies of 2, and exactly one occurrence. No larger a has room for the necessary smaller labels and one larger letter. At this ambient length the cases cannot overlap across lower letters. In fact, two distinct eligible lower letters would need at least 2s+1 letters: s copies of each and one letter larger than the greater of the two. This exceeds s+2 because s≥2.

The largest multiplicity is therefore 1+max(p,q). With s known, it determines the unordered pair. The checker verifies the formula for all positive p,q with p+q≤5 by literal subsequence enumeration.

## Exact occurrence generating function for each multiplicity profile

Fix the ordered letter multiplicities t₁,…,t_M, all positive. Let T_a=Σ_{b>a}t_b. In the subword retaining only letters at least a, encode a by the counts g_(a,j) of higher letters after its j-th copy and before the next copy, including the final gap. That subword starts with a. For each a the vector is any weak composition of T_a into t_a slots, and these choices at different levels are independent. To reconstruct, start with the copies of M and insert lower letters one level at a time, using the specified lengths to interleave the already constructed higher subword without reordering it. This proves a bijection with the product of the composition sets.

Set c_(a,j)=binom(j,p)binom(t_a−j,q). A higher letter in gap j contributes c_(a,j) occurrences with repeated lower letter a. Thus the conditioned occurrence enumerator is

∏_(a=1)^M h_(T_a)(z^{c_(a,1)},…,z^{c_(a,t_a)}),

where h_r is the complete homogeneous symmetric polynomial. Each factor can be computed as the coefficient of u^{T_a} in ∏_j(1−u z^{c_(a,j)})^(−1). This gives a direct product computation for exact counts given an ordered profile. Reflecting the internal slots swaps p,q and leaves each factor unchanged. The same argument gives a joint distribution by attaching one formal variable to each pair p,q and using the corresponding monomial weight in each slot. An independent enumeration agreed for 1,020 combinations of positive profiles, lengths through eight, and p,q≤2.

## Sources and scope

- [Dorward's Question 5.2 and definitions](https://arxiv.org/pdf/2003.05073#page=22)
- [Published gap-reflection proof](https://github.com/Caleshu/math-conjectures/blob/706b6c41a6405a23d513249310a966f3f0468d30/ResearchNotes/DorwardAllKWilf.md)
- [Shattuck's related restricted result](https://pefmath.etf.bg.ac.rs/vol19num1/AADM-Vol19-No1-1-20.pdf) counts consecutive subwords on noncrossing partitions. The counts here use arbitrary subsequences on all RGFs.
- [Standalone checker](./check-dorward-short-all-k-classes.cjs), run with `node ResearchNotes/check-dorward-short-all-k-classes.cjs` from the repository root. It checks the short-pattern classification, the one-extra-letter formula at small parameters, and the 1,020 conditioned cases.

Priority for the classification and profile formula is unverified. Dorward's Question 5.1 about implication between two fixed multiplicities is separate.
