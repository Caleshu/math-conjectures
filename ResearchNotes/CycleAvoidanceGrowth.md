# Growth of cycle-avoidance for a single forbidden pattern

This note describes asymptotic growth for the single-pattern direction in [Elizalde–Quail–Rombach, §7](https://arxiv.org/html/2612.29990v1#S7). The forbidden permutation is fixed but can have any number of cycles. This is separate from the [nontrivial equivalence in Question 7.1](CycleWilfNontrivial.md). It does not classify equivalences, treat arbitrary families of forbidden patterns, or assert the existence of a cyclic Stanley–Wilf limit. AI-assisted proof, independently audited; not human-refereed or Lean-formalized.

Write \(v_n(\sigma)\) for the number of \(\sigma\)-avoiding permutations on \([n]\). Containment means deleting labels, dropping empty cycles, and standardizing the surviving labels by their numerical order. Distinct cycles of an occurrence come from distinct host cycles. All constants below may depend on the fixed pattern.

## The formulas

**Several cycles.** If \(\sigma\) has \(r\ge2\) cycles, write \(b_m\) for the number of \(m\)-cycles avoiding each of the individual cycles of \(\sigma\), standardized separately. Then, with natural logarithms,
\[
 v_n(\sigma)\sim \exp\!\left(\sum_{m\ge1}\frac{b_m}{m!}\right)
 \frac{(\log n)^{r-2}}{(r-2)!}(n-1)! .
\]
The constant depends only on the individual standardized cycles, not their relative label interleaving. In particular it equals \(1\) if any component is a singleton. If \(\sigma\) consists of \(r\) singletons, this recovers the asymptotic count of permutations with at most \(r-1\) cycles; for \(r=2\) the count is exactly \((n-1)!\) for \(n\ge1\).

**One cycle.** If \(\sigma\) is a cycle of size \(k\ge3\), let \(c_m\) count its avoiding \(m\)-cycles and set \(g(z)=\sum_{m\ge1} c_m z^m/m!\). Define \(x=x_n\) by \(xg'(x)=n\) and \(b=xg'(x)+x^2g''(x)\). Then
\[
 v_n(\sigma)\sim \frac{n!\exp(g(x))}{x^n\sqrt{2\pi b}},\qquad
 \log v_n=n\log n-n-n\log x+o(n)=n\log n-n\log\log n+O(n).
\]
For the one-cycle patterns of lengths \(1,2\), the respective counts are \(0,1\) for \(n\ge1\). All nonempty forbidden patterns have \(v_0=1\).

## Several cycles: remove and restore a longest cycle

Let \(\mathcal P_j\) be the set of standardized fragments obtained by deleting \(j\) complete cycles of \(\sigma\); let \(F_j\) be the exponential generating function for avoidance of all fragments in \(\mathcal P_j\). In particular \(F_r=0\) since every permutation contains the empty pattern. Put \(L(z)=\sum_{m\ge1}z^m/m\) and
\[
 G_j=\sum_{i=0}^{r-1-j}(-1)^i L^i F_{j+i}/i!,\qquad 0\le j<r.
\]
Binomial cancellation gives \(F_0=\sum_{j<r} L^j G_j/j!\), and
\(G_{r-1}=F_{r-1}=\exp(\sum b_m z^m/m!)\) by the labelled-set formula. If there is a one- or two-label component, \(b_m=0\) for all sufficiently large \(m\). Otherwise \(b_m\le C^m\) by [Marcus–Tardos](https://web.math.princeton.edu/~amarcus/papers/permmat/MarcusTardos_permmat.pdf): a linear representative of any circular avoider avoids any fixed linear representative of the cyclic pattern. Thus \(G_{r-1}\) is entire.

**Uniform spacing lemma.** On any set of positions place independent uniform labels in \((0,1)\). For any fixed family of ordered \(t\)-tuples of distinct positions, the probability that an increasing tuple exists but none has all successive gaps (including both endpoint gaps) at least \(\delta\) is \(O_t(\delta)\), uniformly in the family. For \(t=0\) it is immediate. For \(t\ge1\), independently assign colors from \([t]\) to the positions and retain tuples whose \(i\)th position has color \(i\). On the original failure event, a chosen increasing witness survives with probability \(t^{-t}\), and no spaced witness can appear in the subfamily. Now fix the colors. With \(p=1-(t+1)\delta>0\), independently at a color-\(i\) position replace its label \(U\) by \(pU+i\delta\) with probability \(p\), or a uniform point outside \([i\delta,i\delta+p]\) otherwise. The new labels are still independent uniforms. A chosen increasing witness becomes spaced with probability at least \(p^t\), hence the difference of probabilities of an increasing and a spaced witness is at most \(1-p^t=O_t(\delta)\). Averaging over colors and multiplying by \(t^t\) proves the claim; the case \(p\le0\) is absorbed in the constant.

**The signed coefficients.** For a uniform host of size \(s\), the coefficient \([z^s]G_j\) is the expected sum over subsets \(S\) of at most \(r-1-j\) host cycles, with summand \((-1)^{|S|}\) times the indicator that deleting \(S\) leaves an avoider of all \(\mathcal P_{j+|S|}\). Conditional on cycle lengths, fix cyclic positions and assign the ranks of independent uniforms as their labels. Choose a longest cycle \(D\) before assigning labels. Pair sets \(S\) not containing \(D\) with \(S\cup\{D\}\), including zero terms from \(F_r\) at the cutoff. Put \(h=j+|S|\). An occurrence of a fragment in \(\mathcal P_h\) before deleting \(D\) leaves one from \(\mathcal P_{h+1}\) afterward: discard its component on \(D\) or, if it does not use \(D\), any one component. Thus an uncanceled pair requires *avoidance before* deleting \(D\) and *containment of a fragment afterward*.

Let \(d\) be the number of host cycles. Since \(\mathbb E 2^d=s+1\), the probability \(d>K\log s\), multiplied by the worst-case \(O(s^{r-1})\) pairs, contributes \(O(s^{-3})\) for large fixed \(K\). Otherwise there are \(O((1+\log s)^{r-1})\) pairs. Call a cycle long if its length is at least \(T\log s\), for large fixed \(T\). If there are at least \(r\) long cycles, at least \(r-h\) remain after deleting \(S\). Choose one fixed fragment from \(\mathcal P_h\) and allocate one remaining long cycle to each component. Disjoint blocks of at most \(|\sigma|\) positions in each such cycle give \(\lfloor T\log s/|\sigma|\rfloor\) independent chances to realize that fragment, each of probability at least \(1/|\sigma|!\) by prescribing the relative order of its selected positions. The probability of avoidance is \(O(s^{-4})\).

For the remaining profiles, the probability of fewer than \(r\) long cycles is \(O((1+\log s)^r/s)\). Indeed the length of the cycle through 1 is uniform on \([s]\); conditional on its size, the complement is a uniform permutation of its size. Its probability of having fewer than \(r\) long cycles is obtained by the labelled-cycle formula. Summing over sizes \(0,\ldots,s-1\) and bounding the sum of nonnegative coefficients by evaluating the degree-truncated factors at \(1\) gives \(e^{H_m}\sum_{a<r}H_s^a/(a!s)\), where \(m=\lceil T\log s\rceil-1\) and \(H_i=\sum_{u\le i}1/u\).

Fix such a profile with \(d\le K\log s\) and a set \(S\), and put \(\delta=B(\log s)^2/s\), with fixed \(B\) sufficiently large. For each fragment in \(\mathcal P_{h+1}\), fix a way of obtaining it by deleting \(h+1\) original cycles and fix one of those cycles to restore. Occurrences of that fragment outside \(S\cup\{D\}\) are increasing tuples from a family determined by the cyclic positions. By the spacing lemma and a finite union bound, except with probability \(O(\delta)\), any occurrence can be replaced by a spaced one (possibly a different witness). Choose a spaced witness using only labels outside \(D\). To restore its chosen missing component, reserve disjoint intervals of length \(\delta/|\sigma|\) in the required gaps in label order; assign the missing letters, in their cyclic order, disjoint blocks of \(\lfloor |D|/|\sigma|\rfloor\) positions on \(D\). An interval is missed with probability at most \(\exp(-\delta\lfloor |D|/|\sigma|\rfloor/|\sigma|)\). Since \(|D|\ge s/(K\log s)\), all missing letters can be selected except with probability \(O(s^{-3})\), by the union bound and large \(B\). A successful restoration contradicts avoidance before deleting \(D\).

Combining the three cases proves \([z^s]G_j=O((1+\log s)^A/s^2)\) for some fixed \(A\). The bound on the rare length profiles matters: without it the spacing estimate alone would not suffice.

**Coefficient transfer.** Put \(q_j(n)=[z^n]L^j/j!\). For \(j\ge1\) differentiation gives \(nq_j(n)=\sum_{u<n}q_{j-1}(u)\) with \(q_0(n)=\mathbf1_{n=0}\). Induction using harmonic summation gives \(q_j(n)\sim(\log n)^{j-1}/((j-1)!\,n)\) and \(\sum_{u<n}q_j(u)=O((1+\log n)^j)\). In the convolution of \(G_j\) and \(q_j\), indices \(s\le n/2\), after division by \(q_j(n)\), converge to \(G_j(1)\) by absolute summability and the bounded ratio \(q_j(n-s)/q_j(n)\) on that range. Indices \(s>n/2\) give \(O((1+\log n)^{A+j}/n^2)=o(q_j(n))\). The \(j=0\) term is negligible. Thus the \(j=r-1\) term dominates and gives the first formula.

## One cycle: a saddle-point estimate

By [Lemma 4.5](https://arxiv.org/html/2612.29990v1#S4.SS2), the exponential generating function is \(e^{g(z)}\). One of the two monotone circular orders always avoids the fixed cycle of size \(k\ge3\); by Marcus–Tardos, \(1\le c_m\le C^m\). With \(\lambda_m=c_m x^m/m!\), the saddle equation is \(\sum m\lambda_m=n\). Its left side is strictly increasing from zero to infinity, between \(xe^x\) and \(Cxe^{Cx}\), so \(x=\Theta(\log n)\). Choose \(M>e^2C\). The terms \(m>Mx\) satisfy \(\lambda_m\le e^{-m}\) by the factorial lower bound. Hence \(n\le b=\sum m^2\lambda_m=O(nx)\) and \(\sum m^3\lambda_m=O(nx^2)\).

Cauchy's formula, after extracting \(e^{g(x)}x^{-n}\), integrates \(\exp(\sum_m\lambda_m(e^{im\theta}-1)-in\theta)\) over \([-\pi,\pi]\), divided by \(2\pi\). On \(|\theta|\le n^{-2/5}\) the exponent is \(-b\theta^2/2+O(nx^2|\theta|^3)\). The uniform error is \(o(1)\), and \(b n^{-4/5}\to\infty\), so this arc contributes \((1+o(1))/\sqrt{2\pi b}\). Up to \(|\theta|\le1/(Mx)\), \(1-\cos(m\theta)\gg m^2\theta^2\) for \(m\le Mx\), yielding Gaussian decay that makes the intermediate arc negligible. On the remaining arc, \(c_m\ge1\) gives damping at least \(e^x-e^{x\cos\theta}\gg e^x/x\), which exceeds a positive power of \(n\). Thus this arc is negligible as well. Finally, for fixed \(J\), \(g(x)\le O_J(x^J)+n/(J+1)\), proving \(g(x)=o(n)\). Stirling's formula gives the stated logarithmic estimate.

The logarithmic formula does not assert that the coefficient of the order-\(n\) correction is a constant. For example, when \(c_m^{1/m}\to\ell\), comparison with exponential series gives \(\log(xg'(x))/x\to\ell\), so the order-\(n\) term is \((\log\ell-1)n+o(n)\). Existence of that cyclic rate is not needed for the saddle equivalent.
