# Sun’s Conjecture 3 on truncated j-series

Both assertions of [Zhi-Wei Sun’s MathOverflow Conjecture 3](https://mathoverflow.net/questions/484846/on-the-coefficients-of-the-j-function) hold at every index. For P_n(q)=Σ_{k=0}^n c(k)q^k, the difference P_n(q)^2−P_{n−1}(q)P_{n+1}(q) has strictly positive coefficients exactly at exponents n through 2n. For j_n(q)=q^−1+P_n(q), the difference j_n(q)^2−j_{n−1}(q)j_{n+1}(q) has strictly positive coefficients exactly at exponents n−1 through 2n. Thus the latter differences are polynomials, despite each j_n being Laurent. Both statements are for n≥1.

## Proof

Set c(−1)=1, and use either lower endpoint m=0 or m=−1. Let S_n(q)=Σ_{k=m}^n c(k)q^k. Using S_{n−1}=S_n−c(n)q^n and S_{n+1}=S_n+c(n+1)q^{n+1}, we have

    S_n²−S_{n−1}S_{n+1} =
      q^n[(c(n)−c(n+1)q)S_n+c(n)c(n+1)q^(n+1)].

The final term cancels exactly the coefficient at q^(2n+1). The coefficient at exponent n+m is c(n)c(m)>0. For m<k≤n the coefficient at exponent n+k is

    c(n)c(k)−c(n+1)c(k−1)
      = c(n)c(k−1)[c(k)/c(k−1)−c(n+1)/c(n)].

The ratios strictly decrease from k=1 onward by [Zhongjie Li’s Theorem 3.1](https://arxiv.org/html/2506.19292v1#S3) and the exact endpoint check in the [Lab’s independent proof and replay](https://github.com/Caleshu/math-conjectures/blob/747837aa3d79a7767a46366a4efcdf807029ff24/ResearchNotes/A000521StrictRatios.md). The extra ratio needed when m=−1 is greater than the next one since c(0)^2−c(−1)c(1)=744²−196884=356652>0. Hence every displayed coefficient is strictly positive, and all other coefficients vanish. The two choices of m give the claimed intervals.

The expansion is also a general equivalence for every positive coefficient sequence on consecutive indices. If every truncation difference is coefficientwise nonnegative, its coefficient at degree 2n is c(n)^2−c(n−1)c(n+1), which forces ordinary log-concavity at every interior index tested. Conversely ordinary log-concavity makes every ratio comparison in the formula nonnegative.

## Verification and scope

An exact integer replay independently multiplied the truncations through n=100 for both families. All 20,800 coefficient comparisons, including 10,400 strictly positive coefficients, matched the formula. Run `node ResearchNotes/check-a000521-truncations.cjs` from the repository root. The proof covers all n.

Targeted literature searches located Li’s ratio theorem and Sun’s original statement, with no separate write-up of this truncation argument found. Attribute the ratio theorem to Li. Priority for this direct implication has not been established. Sun’s Conjecture 3 is fully answered. It is separate from the perfect-power assertion in OEIS A000521.
