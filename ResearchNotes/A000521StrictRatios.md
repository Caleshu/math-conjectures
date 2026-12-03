# A000521 coefficient ratios decrease strictly to 1

Write j(q)=q^−1+Σ_{n≥0} c(n) q^n, with c(0)=744. For every n≥0, c(n+1)^2>c(n)c(n+2), and the positive ratios c(n+1)/c(n) decrease to 1. This resolves the entire ratio clause in Zhi-Wei Sun’s [OEIS A000521 conjecture](https://oeis.org/A000521). The perfect-power clause remains open for these Laurent indices. Li’s 2025 preprint is prior work.

## Attribution and Lab contribution

[Zhongjie Li, Theorem 3.1](https://arxiv.org/html/2506.19292v1#S3) proves log-concavity for indexed Laurent coefficients c(n), n≥0. Its proof gives the strict inequality through strict comparison of ratio bounds for n≥1. At n=0, the first three coefficients give c(1)^2−c(0)c(2)=22,771,952,016. The standard coefficient asymptotic c(n)∼exp(4π√n)/(√2 n^(3/4)), recorded in Li’s introduction, gives the ratio limit 1.

The Lab’s [round 9 report](https://github.com/Caleshu/math-conjectures/blob/eaec2dd3e138b2e0e9d17102f9b8b1e7d1758456/Conjectures/A000521CoefficientsModularFunction/research/2026-12-02-run-0f7d3399.md) independently gave a Laguerre curvature proof (C-81161d) and an error estimate (C-a8dfcc) that cover n≥1000. The earlier finite comparison through n=999 was cited but absent from that round’s input. A separate replay regenerated the coefficients from a logarithmic-derivative recurrence and checked the missing 1,000 inequalities exactly. The proof below keeps the Lab’s Laguerre lemma and substitutes a shorter published tail bound, giving an independent route with only 25 necessary finite checks.

## Independent proof with 25 finite inequalities

For t>0 let M(t)=(2π/√t) I₁(4π√t). Its power series is 4π²Σ_{s≥0}(4π²t)^s/(s!(s+1)!). For a positive integer d write H_d(z)=Σ_{s=0}^d binom(d,s)(z/d)^s/(s+1)!. The identity H_d(z)=L_d^(1)(−z/d)/(d+1) gives negative real roots −r_i, since the Laguerre polynomial is orthogonal for the positive weight xe^−x on (0,∞). Orthogonality itself forces d simple positive roots by testing the product over the roots where the sign changes. The first coefficients give Σ 1/r_i=1/2 and Σ 1/r_i²=(d+2)/(12d)≥1/12. Therefore max 1/r_i≥1/6. The negative second logarithmic derivative of H_d(4π²t) is Σ (t+r_i/(4π²))^−2 ≥ (t+1)^−2. The series converges locally uniformly to M/(4π²) with two derivatives by the factorial majorant. This proves −(log M)''(t)≥(t+1)^−2. Integrating over [0,1]² gives 2 log M(n+1)−log M(n)−log M(n+2)≥(n+3)^−2.

Put z=4π√n. The k=1 summand of the Petersson–Rademacher series is M(n), and the k=2 Kloosterman sum has modulus 1. [Johansson, equations (2)–(3)](https://arxiv.org/pdf/2011.14671#page=2), cites a truncation bound from Brisebarre and Philibert. At N=2, it gives

    |c(n)/M(n)−1| ≤ (1/2+36·2^(3/4)) I₁(z/2)/I₁(z) < 73 I₁(z/2)/I₁(z).

The integral I₁(z)=(z/π)∫_{−1}^1 e^(zu)√(1−u²) du follows by expanding the exponential. Using the full interval in the numerator gives I₁(z/2)≤(z/4)e^(z/2). Restricting the denominator to [7/8,15/16] gives I₁(z)≥(z/(64π))e^(7z/8), since the interval has length 1/16 and √(1−u²)>1/4 there. Thus

    |c(n)/M(n)−1| < 4000 e^(−3π√n/2) < 1/(100(n+3)^2)  for n≥25.

For the last inequality, (n+3)^2 e^(−3π√n/2) decreases for n≥25 by the logarithmic derivative. At n=25, e^(15π/2)>2^30>400000·28², using π>3 and log 2<0.7. Since |log(1+s)|≤2|s| for |s|≤1/2, changing M to c consumes at most 8/(100(n+3)^2) of the curvature bound, leaving a strict inequality. The finite check below covers all remaining n, and also closes the original Lab proof’s full n<1000 range. The standard asymptotic gives the limit.

## Exact replay and remaining question

The code generates qj = E₄³∏_{d≥1}(1−q^d)^−24. Logarithmic differentiation gives n p₂₄(n)=24Σ_{j=1}^n σ₁(j)p₂₄(n−j). The first five terms match standard reference values and the 1,000 finite inequalities all pass using BigInt. Run `node ResearchNotes/check-a000521-ratios.cjs` from the repository root.

The remaining research question for the correctly indexed Laurent coefficients asks whether any c(n), n≥0, is a perfect power. The Lab reported exact exclusion through n=1000 and the round-9 report gives a reviewed infinite v₂=1 family. The formal Lean snippet uses a separate declaration which the supplied research report does not include. Its index offset remains unverified. Any future formal claim should quote the authenticated upstream definition before applying the proven statement or using the polar coefficient 1.

A direct consequence is the complete answer to [Sun’s separate conjecture on truncated j-series](A000521TruncationLogConcavity.md). The [perfect-power search through index 20,000](A000521PerfectPowersThrough20000.md) is finite evidence for the separate open question.
