# Counterexample to Mansour’s proposed length-five 1-Wilf list

These proofs are follow-ups to the [length-four classification](./MansourLengthFourExactlyOnce.md). The arguments below prove two further equivalences on restricted growth functions (RGFs), for every ambient length. They do not complete the length-five classification.

[Mansour’s Research Direction 6.6 and Table 6.11](https://www.oreilly.com/library/view/combinatorics-of-set/9781439863343/chapter-71.html) propose an exhaustive list of four nonsingleton classes for exactly-once occurrences at pattern length five. **The stated list is false:** 12232 and 12322 form another nonsingleton class, missing from it. Their common exactly-once count at ambient length seven is 45, whereas the four named groups in the proposed list have counts 43, 55, 53, and 65 at that length, respectively. The literal checker verifies these counts. This refutes the proposed list, not necessarily the number four taken on its own.


## 12232 and 12322

Delete every 1 from a word $w$, and subtract 1 from the remaining letters, to obtain an RGF $H$. The suffix after the initial smallest letter in 12232 standardizes to 1121; for 12322 it standardizes to 1211. Every such suffix occurrence in $H$ can be extended by at least one initial 1 in $w$.

If $w$ has exactly one occurrence of the target, $H$ must therefore have exactly one occurrence of the suffix pattern. In that occurrence the repeated lower letter of the suffix, interpreted as a label $b$ of $w$, must be 2. If $b>2$, the first appearances of 1 and 2 each precede the first $b$, giving at least two ways to extend the suffix. Also, any slot containing the selected higher letter contributes $\binom{j}{p}\binom{t-j}{q}$ suffix occurrences, where $t$ is the multiplicity of $b$, $j$ copies precede the slot, and $(p,q)$ is $(2,1)$ or $(1,2)$. This contribution equals one only if $j=p$ and $t=p+q=3$. Thus the suffix uses all copies of 2, in particular the first 2. Uniqueness of the extension is equivalent to the word starting with 12.

Conversely, these conditions on $w$ and $H$ ensure exactly one target occurrence. The [gap-reflection involution](./DorwardAllKWilf.md) on $H$ preserves multiplicities and sends a unique 1121 with repeated label 1 to a unique 1211 with repeated label 1, and vice versa. Keep all occurrences of 1 in $w$ in their original positions and place the transformed, shifted $H$ back in the other positions. This preserves the initial 12 and gives a bijection.

## 12342 and 12343

Any unique occurrence must repeat label 2 for 12342, or label 3 for 12343. A higher repeated label would admit at least two choices of the increasing lower prefix, by taking first appearances of lower labels. For either minimal repeated label $r$, the unique occurrence must use the first and last copies of $r$: replacing the chosen endpoints by the extreme copies always gives another valid choice unless both endpoints were already extreme. The higher-letter projection between them must have exactly one increasing subsequence of length 2 (for $r=2$) or length 1 (for $r=3$). Any extra copies of $r$ can be only strictly between the first and last selected higher letters, or they would give a second choice of endpoint.

For 12342 the word starts with 12 because there must be just one 1 before the first 2. The subsequence of letters above 2 between the extreme 2s, after subtracting 2, is itself an RGF, with exactly one rising pair. An RGF with exactly one rising pair must be 12 followed by zero or more 1s: a third label, a second 1 before the first 2, or any extra 2 would give a second pair. Extra copies of the repeated label 2 can occur only between the two selected higher letters, the first 3 and the sole 4 of this interval. Thus the prefix through the last 2 is
$$
12\,\{1\}^*\,3\,\{1,2\}^*\,4\,\{1,3\}^*\,2,
$$
where $\{u,v\}^*$ denotes an arbitrary finite word on the listed letters.

For 12343 the prefix before first 3 must have exactly one rising pair, forcing 12 followed by zero or more 1s by the same observation. The sole higher letter between the first and last 3 is the first 4, and no extra copies of 3 are possible. Hence the prefix through the last 3 is
$$
12\,\{1\}^*\,3\,\{1,2\}^*\,4\,\{1,2\}^*\,3.
$$

It remains to count tails that do not create occurrences using a larger repeated label. In the first family, a repeat of label $b>2$ around two strictly increasing letters above $b$ would always yield the unwanted occurrence, by prefixing the first 1. The symmetric condition for the second family is a repeat of label $b>3$ around any letter above $b$, by prefixing the first 1 and 2. More generally, for $b$ above the minimal repeated label and $s$ strictly increasing higher letters required in the middle, appending an old label $b$ creates such a subsequence exactly when the running maximum $M$ satisfies $M-b\ge s$. Indeed first appearances of $b,b+1,\ldots,b+s$ then give its initial part, and when $M-b<s$ there are not enough larger labels. The first prefix is safe up to and including its final 2: among the labels above 2, any repeated 3 has at most one distinct larger label available. The second prefix is likewise safe: there is only one label above 3 and it occurs once.

The first tail may append label 1, either of the two greatest labels already present, or the next new label. Label 2 itself is excluded because we marked the last 2. This is exactly four choices at each position, since $M\ge4$. The second tail may append label 1 or 2, the greatest label already present, or the next new label, again four choices at each position. These are precisely the legal tails, since they cannot create additional occurrences with the original repeated label either. The two displayed prefix languages have identical length generating functions, and hence the common exactly-once generating function is
$$
\frac{x^5}{(1-x)(1-2x)^2(1-4x)}.
$$

## Scope

The prefix bijection and generating function apply at every ambient length, not just through the finite comparison. A literal subsequence check on all 52 length-five patterns through ambient length ten leaves five nonsingleton candidate classes. Four are proved here or in the [length-four note](./MansourLengthFourExactlyOnce.md): {12232,12322}, {11121,11211,12111}, {12334,12345}, and {12342,12343}. The remaining candidate {12123,12323} is not settled here. See the [standalone checker](./check-mansour-1-wilf.cjs). No priority claim is made.
