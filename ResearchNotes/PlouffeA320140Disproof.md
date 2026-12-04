# A320140’s proposed special value is false

Simon Plouffe’s 2025 paper and the OEIS give a proposed Gamma evaluation for the weighted sum of the counts of integer representations by x²+2y²+3z²+5w². The equality is false as printed: its right-hand side is the **exact reciprocal** of the weighted sum. The proposed value A389050 starts 0.916868576871…, whereas the sum starts 1.090668853995…. The missing equality concerns the evaluation only. The coefficients of A320140 retain their stated interpretation. This note derives the reciprocal identity and the correct closed form. [Original paper, PDF page 20](https://arxiv.org/pdf/2509.15609#page=20) · [A320140](https://oeis.org/A320140) · [A389050](https://oeis.org/A389050)

## Correct value and exact disproof

Write q=e^(−π), T=φ(q)=π^(1/4)/g with g=Γ(3/4), and let u=√2, r=√3 and s=√5. Here φ(v)=Σ_(j∈ℤ) v^(j²). Multiplying four absolutely convergent series gives the true sum
`S=φ(q)φ(q²)φ(q³)φ(q⁵)=T⁴·√(2+u)/[2(6r−9)^(1/4)√(5s−10)]`.
The factors come from Berndt and Rebák, Section 4 and equations (5.23), (5.24). Their classical doubling value can also be written φ(q²)/φ(q)=√(2+u)/2. [Theta evaluations](https://arxiv.org/pdf/2112.11882)

Let P denote the printed right hand side. Put A=Γ(7/12), B=Γ(11/12), C=Γ(2/3), and D=Γ(5/8)/Γ(7/8). With all factors positive the source expression is
`P=(128/15)(3−r)·10^(1/4)(2−u)^(9/2)(5/2+s)·π⁴(5−s)^(3/2)/[√(2+u)(1+s)³ D⁹ A³ B² C]`.
The previously audited Gamma identities and duplication at 1/8 give
`AB=√2·3^(−1/4)g²`,
`C/B=2^(1/4)√π·3^(−1/8)√(r−1)/g`,
`D=2^(1/4)√π√(2−u)/g`.
For the third, apply duplication to Γ(1/8)Γ(5/8) and reflection to Γ(1/8)Γ(7/8) and Γ(1/4)g. Then use sin(π/8)=√(2−u)/2. For the first two identities and historical sources, see the earlier companion. [Earlier companion](./PlouffeThetaSpecialValues.md) · [Gamma formulas](https://dlmf.nist.gov/5.5)

Substitution of D and A³B²C=(AB)³(C/B) gives
`P/S=K/T⁸,`
`K=16·2^(3/2)·25·3^(7/4)/[15(1+r)(2+u)(1+s)³]`.
For an explicit simplification, D⁹ cancels the entire (2−u)^(9/2) factor. Dividing by the true S and using (6r−9)^(1/4)=2^(1/4)3^(3/8)/√(1+r) reduces the terms involving r via (3−r)=r(r−1) and (r−1)(1+r)=2. For the terms involving s, use 5−s=s(s−1), (s−1)(1+s)=4, 5/2+s=s(1+s)³/16, and √(5s−10)=2^(3/2)s/(1+s)^(3/2). Write R=S/T⁴. Then
`R²=(2+u)/[4√(6r−9)(5s−10)]`.
Using √(6r−9)=2^(1/2)·3^(3/4)/(1+r) and 5s−10=40/(1+s)³ gives `K·R²=1`. Therefore `P·S=(K/T⁸)·(T⁴R)²=1`. The checker independently verifies the reciprocal identity by exact arithmetic in the field of three square roots.

The weighted series has constant term 1 and positive coefficient 2 at q. Thus S>1 and P=1/S<1, proving the strict discrepancy without numerical evaluation. In particular, inverting the printed expression gives the correct value.

## Adjacent formulas verified by the same reduction

Eleven additional printed formulas passed the exact comparison against products of the four classical factors. A minus sign on a listed index indicates the reciprocal of its theta factor, not a negative power of q.

| OEIS entry | Theta factors, listed by the powers of q |
| --- | --- |
| [A320069](https://oeis.org/A320069) | −1, −2 |
| [A320070](https://oeis.org/A320070) | −1, −2, −3 |
| [A236928](https://oeis.org/A236928) | 1, 1, 1, 2 |
| [A034933](https://oeis.org/A034933) | 1, 1, 3 |
| [A320124](https://oeis.org/A320124) | 1, 1, 2, 3 |
| [A320126](https://oeis.org/A320126) | 1, 1, 2, 5 |
| [A320138](https://oeis.org/A320138) | 1, 2, 3, 3 |
| [A320147](https://oeis.org/A320147) | 1, 1, 3, 5 |
| [A320149](https://oeis.org/A320149) | 1, 2, 2, 2 |
| [A320150](https://oeis.org/A320150) | 1, 2, 2, 3 |
| [A320151](https://oeis.org/A320151) | 1, 2, 2, 5 |

For A320147 only, the extra factor satisfies
`Γ(3/5)²Γ(7/10)/Γ(9/10)=2^(2/5)·π·(s−1)/[(1+s)sin(π/5)]`,
where sin(π/5)=√(10−2s)/4. For this identity first use reflection to replace Γ(7/10)/Γ(9/10) by Γ(1/10)sin(π/10)/(Γ(3/10)sin(3π/10)). Next use duplication at 1/10 and 3/10 and reflection at 1/5. The ratio of the two sines is (s−1)/(s+1). The checker cancels the powers of π and g symbolically, then raises to the 40th power and compares the coefficients in the positive real field Q(√2,√3,√5). Rational powers are taken on positive factors. The A320149 formulation in this check is the original paper’s PDF page 20 form.

A separate three-entry family also has a short exact derivation. For θ(t)=φ(e^(−πt)), Poisson summation gives θ(t)=t^(−1/2)θ(1/t). Differentiate at t=1 to get θ′(1)=−θ(1)/4. Thus Σ_(j≥1) j² q^(j²)=T/(8π), and for every positive m its m-th power evaluates to 1/[8^m π^(3m/4)g^m]. In particular this proves m=2, 3, 4 in A347801, A347802, A347803, including the linked constants A389057, A389058, A389059. [Theta inversion](https://dlmf.nist.gov/20.7.E32) · [Plouffe’s paper, PDF page 22](https://arxiv.org/pdf/2509.15609#page=22)

The exact discrepancy is in the source itself. The paper prints the same 0.916868576871… value as A389050. Priority for identifying the discrepancy and the separate combined derivations is unverified. [Exact checker](./check-plouffe-theta-audit.cjs)

A separate group of [seven indexing errata](./PlouffeLaurentIndexCorrections.md) has a different cause: the published constants are correct for the reindexed coefficient lists, not for the literal sums.
