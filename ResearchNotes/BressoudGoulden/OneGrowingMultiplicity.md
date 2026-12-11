# Eventual unimodality with one variable multiplicity | 2026-12-10

**Theorem.** Fix any finite tournament, designate one vertex h, and fix the multiplicities of all other vertices. Then the tournamented-major-index enumerator is unimodal for every sufficiently large multiplicity c at h. No uniform threshold is claimed. This is not the unrestricted conjecture. Discard zero-count vertices.

## Last occurrence, degree, and reflection

By [Bressoud–Goulden, Theorem 3.2](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15), in earliest-to-latest last-occurrence order each term is a shifted Gaussian product. At a vertex v with count a_v and total earlier count S_v, the factor is [S_v+a_v−1 choose a_v−1]_q, and the shift adds the sum of a_u over earlier vertices u beaten by v. Let D=Σ_{u<v}a_ua_v, and r=Σ_{v≠h}a_v. The product degree is D−Σ_v S_v. Reversing every tournament edge complements the shift to Σ_v S_v, while each Gaussian is reciprocal. Thus F_{T^op}(q)=q^D F_T(1/q), including zero exterior coefficients. We do not assume F_T itself reciprocal; [the reciprocity assertion is false](https://itsdavis.com/solved-conjectures/results/bressoud-goulden-unimodality/proof/).

Call a Gaussian long when it has a parameter that grows with c. If exactly k vertices follow h, the long factors have a total of m=r−k numerator factors 1−q^{c+O(1)} and denominator factors 1−q^j arranged as products (q)_b=∏_{j=1}^b(1−q^j), with summed b=m. Indeed the h factor uses b=S_h, width c−1, and each later vertex uses b=a_v−1, width S_v≥c. The terms with h latest sum to q^s [c+r−1 choose r]_q H(q), where s is the fixed sum of the counts of vertices beaten by h and H is the enumerator for the remaining tournament. H(1)=r!/∏_{v≠h}a_v!.

## Exact tails

For n<c, the first differences of all terms with m≥1 are nonnegative. Their unshifted Gaussian product has degree at least m(c−1) and is symmetric unimodal. If m≥2 this puts its center at or beyond c−1, and all shifts are nonnegative. If m=1 its unique long Gaussian is an interval with degree at least c−1; convolution with the fixed nonnegative factors and shifting preserve the needed increase up to c−1. If m=0, h is earliest and every other count is one. The term has shift ≥c unless h beats everyone. In that universal case the [ordinal-sum identity](RecurrenceAndSupport.md) gives F=[c+r choose r]_q H, whose first difference is likewise nonnegative for n<c when r≥2, since the Gaussian’s center is rc/2. The same argument for T^op handles the right tail by reflection. Cases r≤2 already follow from the two-letter formula or the [triangle cases](DirectedTriangles.md).

## Bulk and midpoint for r≥4

Let Δ^jF_n=[q^n](1−q)^jF, and f_r be the density of a sum of r independent unit uniforms. Uniformly for 0≤n≤D+1, for j=1,2,
Δ^jF_n=c^{r−1−j} f_r^{(j)}(n/c)/∏_{v≠h}a_v! + O(c^{r−2−j}),
with constants depending on the fixed instance.

For h latest, expand (1−q)^j q^s H/(q)_r in partial fractions. The pole at 1 has order r−j and leading constant H(1)/r!, and all other poles have order at most floor(r/2)≤r−3 when r≥5. Expanding the numerator product and removing bounded shifts gives the usual alternating truncated-power formula for f_r^{(j)}; each bounded shift costs O(c^{r−2−j}) uniformly, including near knots. The lower partial fractions obey the same error bound. For h not latest, the pole order at 1 is at most m−j and at other roots at most floor(m/2); these yield O(c^{r−2−j}) because m≤r−1 and floor((r−1)/2)≤r−3, including r=4. Fixed polynomial factors, boundedly many shifts and any m=0 terms do not increase the order.
For r=4, the only problematic pole for the leading term is −1 of order two. The rare-count partitions (4) and (2,2) have at most two rare vertices, hence are already covered by the two-letter or small-count triangle cases. For (3,1), H=[4]_q vanishes at −1. For (2,1,1), the transitive q-multinomial vanishes there by counting denominator/numerator factors, and the directed-triangle formula vanishes there as well. For four singletons, H(−1)=0 by the sign-reversing involution swapping the first adjacent pair of the permutation: the statistic equals tournamented inversion on singletons, so exactly one pair changes. Hence the estimate holds in all remaining r=4 cases.

The first estimate gives positive differences on [1,r/2−ε] in n/c and negative ones on [r/2+ε,r−1/2] for a fixed sufficiently small ε. The right endpoint of this range covers up to the reflected exact tail for large c (D=rc+O(1)). The density derivative has these signs by convolution and strict symmetry-unimodality of the sum-of-uniforms densities. At the midpoint its second derivative is 2(f_{r−2}(r/2)−f_{r−2}((r−2)/2))<0. By continuity and the second estimate, first differences strictly decrease throughout the intervening neighborhood, so the sequence changes sign at most once. This argument does not need symmetry of F_T.

## Three singleton rare vertices

For r=3 only three singleton rare vertices give a previously uncovered case. The first-difference estimate remains valid with error O(1): the leading denominator has only simple nontrivial roots and the nonleading terms have m≤2, so after a first difference their poles are all simple. This covers away from the midpoint and leaves 5c/4≤n≤7c/4 for large c. Put s=# rare vertices beaten by h.

- In the h-latest term the rare enumerator is [2][3] if transitive and 3q[2] if cyclic. Taking first differences leaves the numerator (1−q^c)(1−q^{c+1})(1−q^{c+2}) times q^s/(1−q)^2 or 3q^{s+1}/((1−q)(1−q^3)), respectively. Only zero- and one-shift terms contribute centrally. Their sums are 3c−2n+2s+1 in the transitive case, and 3c−2n+2s+2−((n−s−1) mod 3) in the cyclic case.
- When h is second latest, fix the latest rare vertex x. The two orders of the remaining pair shift by exponents differing by one, with common linear shift c iff x beats h. After taking differences the paired contribution is −1 if x loses to h and +1 if x beats h: cancel the interval (1+q) against (1−q²) to get the shifted numerator (1−q^c)(1−q^{c+1})/(1−q). The aggregate constant is 3−2s. When h is even earlier, first differences are supported within bounded distance of integer multiples of c and contribute nothing centrally.
- The resulting central first difference is 3c−2n+4 or 3c−2n+5−((n−s−1) mod 3), respectively. Both are nonincreasing. Together with the exact tails and the bulk derivative signs this proves the claim for this final case.

Every finite test is corroboration only, not a premise. No optimized or uniform threshold is established. In particular, a search over one unbounded count can now focus on controlling the threshold, rather than assuming the full conjecture reduces to this case.
