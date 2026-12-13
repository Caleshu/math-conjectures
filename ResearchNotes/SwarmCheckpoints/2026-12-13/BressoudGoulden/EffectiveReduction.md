# An explicit finite reduction for arbitrary tournamented major index

Research draft, 2026-12-13. This is a proposed quantitative partial theorem for [issue 1263](https://github.com/1337isnot1337/solved-conjectures/issues/1263). It is not a proof for all finite lengths, and I make no priority claim.

For a finite tournament and a multiset word, project onto each pair of letters and add the positions at which the next letter beats the current letter. Sum these major indices over all pairs. Let \(F\) enumerate the words by this statistic. Delete letters of zero multiplicity. This is the major-index part of [Bressoud and Goulden, Section 3](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15).

**Theorem.** The following explicitly specified integer bounds the length of any counterexample, without restriction on the orientations or multiplicities. For integers \(A\ge10^6\) define
\[
 B(A)=10^{A^{10}},\qquad K(A)=B(A)^{10000},\qquad T(A)=10^{K(A)^{1000}}.
\]
Set
\[
 H_0=10^{200000},\quad \theta=H_0^{-2},\quad A_0=H_0^4,\quad R_0=T(A_0),
 \quad L=(R_0/\theta)^{10},\quad p=10L^2,\quad A_1=10^6 p H_0.
\]
For total word length \(N\ge T(A_1)\), \(F\) is unimodal.

This bound is far too large for enumeration. It quantifies the existing [eventual theorem of Cinna Davis](https://github.com/1337isnot1337/solved-conjectures/blob/8360bb8f976c56f9083ef4798b5fa5d17529650c/research/bressoud-goulden/eventual.md), which established the existence of an absolute threshold. The [published effective criterion](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective.md) uses minimum retained Gaussian variance and can be far stronger where it applies. Its minimum can vanish, for example with a single repeated species. This argument permits such orders and also the case of no repeated species. It uses the lab's [subset recurrence](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/RecurrenceAndSupport.md), [sparse spacing projection](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/SparseLimit.md), [lattice estimates](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/SparseCentralShape.md) and [central comparisons](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/CentralUnimodality.md).

## Inputs proved in this folder

Normalize nonnegative polynomials by evaluation at one. A bond \(k-1,k\) has coordinate \(x=k-1/2-\mu\) relative to the current mean. We seek weak decrease on the right and weak increase on the left, except in a possible central mode region.

* [Part I](EffectiveRectangles.md) gives first- and second-difference normal estimates for products of rectangles with no dominant short side of small height. Precisely, the products may consist of individual Gaussian rectangles with smaller side at least 256 and groups in which the largest individual variance is at most \(1/512\) of the group variance. For accuracy \(10^{-20}\), it suffices that every sum of rectangle sides divided by the product standard deviation is at most \(10^{-70000}\).
* [Part II](EffectiveSparse.md) controls high frequencies with arbitrary singleton incidences, using Section 1 of [AngularSingletons](AngularSingletons.md).
* [Part III](EffectiveLaw.md) proves the low-frequency comparison, including the nonnormal case, using the quantitative Gaussian replacement in AngularSingletons and the long-rectangle comparison in [DominantLetter](DominantLetter.md).
* [Part IV](EffectiveSigns.md) proves two central statements at length \(N\ge T(A)\), writing \(\sigma\) for the standard deviation of \(F\). First, the first differences in \(|x|\le A\sigma\) cannot decrease through zero and later become positive again. More precisely no strictly negative difference is followed there by a strictly positive one. Second, for any symmetric unimodal nonnegative multiplier \(J\), the outer signs hold for \(FJ\) on
\[
 4\sigma_{FJ}\le|x|\le A\sigma_F ,
\]
where \(x\) is measured from the product mean. The standard deviation on the right of this comparison belongs to \(F\) alone.

The other uses of part III are the elementary variance bounds \(\sigma_F\ge N/10\) for at least two species, \(\sigma_F^2\le N^3\), and the one-deletion estimates. In the last-letter recurrence the mean displacement has magnitude at most \(N/2\) and the variance change has magnitude at most \(N^2\) when retaining the new rectangle. The new rectangle is \(G(a-1,N-a)\) on deleting count \(a\).

## 1. Tail descent with a fixed product

Call a rectangle tall if its smaller side is at least \(H_0\). Fix an admissible product \(Z\) as in part I with \(\sigma_Z\ge R_0^2/\theta\) and all its side sums at most \(10^{-70000}\sigma_Z\). We claim that for **any remaining tournament and profile**, at any length, and any product \(Y\) of tall rectangles, \(P=FZY\) has the outer signs for \(|x|\ge4\sigma_P\).

Otherwise minimize the number of species of \(F\), keeping \(Z\) fixed and allowing all \(Y\). Zero or one species is impossible by symmetry and unimodality of the rectangle products. By reflecting the tournament if necessary, take a strictly positive difference on the right. Reflection holds by complementing the shift in each order in the last-occurrence formula. Write \(n\) for the current remaining mass.

Apply the recurrence once. A strictly positive difference survives in some child. Keep the new rectangle if tall. Otherwise expand it into monomials and take a surviving translate, at a further cost at most \(H_0 n/2\) in centered coordinate. The resulting child has standard deviation at most \(\sigma_P+n\). By minimality of the number of species, its coordinate is below four times its standard deviation. Hence
\[
 4\sigma_P\le x <4\sigma_P+(H_0+5)n.
\]
If \(\sigma_F\ge\theta\sigma_P\), then \(\sigma_F\ge R_0^2\), so \(n\ge R_0\) from the variance upper bound. Also \(x/\sigma_F<4/\theta+10(H_0+5)<A_0\), contradicting part IV with \(J=ZY\).

If \(\sigma_F<\theta\sigma_P\), then \(4\le x/\sigma_P<4.1\). Put \(S=\sigma_{ZY}\). Every added tall rectangle has side sum at most \(5/\sqrt{H_0}\) times its own standard deviation. Therefore part I gives the stated \(10^{-20}\) first-difference estimate for \(ZY\). Convolve with \(F\). In scale \(S^2\) the change from evaluating the normal first derivative at \(x/S\) is at most \(10^{-20}+2\sigma_F/S<10^{-20}+4\theta\), by the Lipschitz bound for that derivative and Cauchy–Schwarz. But \(4\le x/S\le4.2\), where the normal first derivative is below \(-10^{-5}\). This contradiction proves the claim. Charging a small rectangle its whole degree only at the step where it appears is what makes this descent independent of the number and relative widths of the tall rectangles.

## 2. Getting the fixed product from an arbitrary order

Return to \(N\ge T(A_1)\). If the number of species is at most \(4p\), expand the full recurrence. Each term is a translated symmetric unimodal product of rectangles with center within \(2pN\) of the initial mean. Since \(2pN<A_1\sigma_F\) for at least two species, part IV finishes. One species is trivial.

Otherwise expand \(2p\) successive deletions. Group consecutive choices into pairs. Whenever both are singleton species, sum their two orders. Their internal edge yields a factor \(1+q=G(1,1)\) up to a common translation, and all outside contributions agree. This is the paired grouping from the eventual theorem. Every grouped term consists of a monomial, the acquired rectangles including these pair factors, and the remaining tournament polynomial. Its mean differs from the original by at most \(pN\) by averaging the individual order bounds. Its variance is at most \(\sigma_F^2+2pN^2+p/4\) by the one-step estimates and the added pair factors.

Every grouped term supplies a product \(Z\) meeting Section 1.

1. If some deleted species has count at least \(L+1\), its rectangle has smaller side at least \(L\), since at least \(2p\) species remain. Its variance is at least \(L^3/6\), and its side sum divided by its standard deviation is at most \(5/\sqrt L\). Use this rectangle alone.
2. Otherwise, if at least \(p/2\) pairs were singleton pairs, use all those \([2]\) factors. Their combined variance is at least \(p/8\).
3. In the remaining case at least \(p/2\) deleted species were repeated, each of count at most \(L\). Use their rectangles together. Each remaining mass exceeds \(N/2\) since \(2pL<N/2\), so each variance is at least \(N^2/100\) and at most \(L N^2\). The largest fraction of the group variance is at most \(200L/p<1/512\), and each side sum is at most \(N\).

The size choices ensure in all three cases both \(\sigma_Z\ge R_0^2/\theta\) and the stated side-sum bound. Keep any remaining tall factors as \(Y\). Expand all other acquired factors into monomials, changing centered coordinates by at most another \(pH_0N\). Each resulting term therefore has the outer signs at all original coordinates \(|x|\ge A_1\sigma_F\). Indeed
\[
 A_1\sigma_F-pN-pH_0 N>
 4\sqrt{\sigma_F^2+2pN^2+p/4}
\]
by \(N\le10\sigma_F\). Apply Section 1 and sum. Part IV at the initial \(F\) rules out a dip inside this band. This proves the theorem.

## Scope and reproduction

The unconditional reduction uses only the formulas and inequalities in this folder and the indicated standard results. The arithmetic scripts verify explicit inequalities and small identities. They do not enumerate the remaining finite range. An exact nonunimodal \(F\) below the bound would refute the conjecture. The obstructions in [FixedPrefixObstructions](FixedPrefixObstructions.md) and [HamiltonianIdentity](HamiltonianIdentity.md) rule out individual approaches only.
