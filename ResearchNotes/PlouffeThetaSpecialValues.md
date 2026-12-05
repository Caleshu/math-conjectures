# Exact derivations for Plouffe’s A033716, A034896 and A320239 evaluations

The evaluations labeled empirical in connection with A033716 and A320239 both follow from three classical theta values and the multiplication formulas for Gamma. This note verifies Plouffe’s actual long Gamma formulas and the shorter form already listed in A389055. These are applications of known evaluations. The exact combined derivation's priority has not been established. [A033716](https://oeis.org/A033716) · [A388392](https://oeis.org/A388392) · [A320239](https://oeis.org/A320239) · [A389055](https://oeis.org/A389055) · [Plouffe’s paper, A320239 on PDF p. 21](https://arxiv.org/pdf/2509.15609#page=21)

## Classical input

Write q=e^(−π), φ(z)=Σ_{j∈ℤ} z^(j²), r=√3, s=√5, and
`g=Γ(3/4), h=Γ(1/4), A=Γ(7/12), B=Γ(11/12), C=Γ(2/3)`.
The series in the two entries equal S₂=φ(q)φ(q³) and S₃=φ(q)φ(q³)φ(q⁵). This follows by multiplying the absolutely convergent series and grouping by a²+3b² and a²+3b²+5c², respectively. Berndt and Rebák give φ(q)=π^(1/4)/g in Section 4. Their equations (5.24) and (5.23), respectively, give
`φ(q³)/φ(q)=(6r−9)^(−1/4)=√(1+r)/108^(1/8)`,
`φ(q⁵)/φ(q)=(5s−10)^(−1/2)=√((2+s)/5)=(1+s)^(3/2)/(2^(3/2)√5)`.
All roots here are positive. The authors credit Ramanujan for the values and identify the first printed proof for the cubic evaluation. [Berndt and Rebák, sections 4–5](https://www.plouffe.fr/simon/Citations/hal-03498537.pdf#page=4) · [Journal record](https://hrj.episciences.org/8923)

## The first empirical formula

Triplication at 1/4 and reflection at 1/4 give
`AB=2π·3^(−1/4)g/h` and `gh=√2π`.
Duplication at 1/12 and reflection at 1/12 give
`A/B=2^(5/6)Γ(1/6) sin(π/12)/√π`.
Duplication at 1/6 and reflection at 1/3 give
`Γ(1/6)C²=2^(5/3)π^(3/2)/√3`.
Combining them gives
`(C/B)²=(A/B)C²/(AB)=4π·3^(−1/4) sin(π/12)/g²`.
Using sin(π/12)=(r−1)/(2√2), and taking the positive root, rewrite Plouffe’s proposed value as
`3^(3/4)(1+r)C/(6Bg)=(√π/g²)√(1+r)/108^(1/8)=S₂`.
In the simplification, (1+r)²(r−1)=2(1+r). Substituting gh=√2π also gives Kotesovec’s form in A388392, `√(1+r)h²/(2^(5/4)3^(3/8)π^(3/2))`. [NIST DLMF 5.5.3, 5.5.5 and 5.5.6](https://dlmf.nist.gov/5.5)

## The second empirical formula and the constant entry

The algebraic prefactor of π^(1/4)A³B²C/g⁸ as printed in A320239 is `r·5^(3/4)(1+r)^3(2−r)(5−s)^(3/2)(1+s)^3/6400`. It simplifies to
`r(1+r)(1+s)^(3/2)/(16√5)`.
Use (1+r)³(2−r)=2(1+r) and √5(5−s)(1+s)²=20(1+s). The prefactor in the definition of A389055 has the same value, using √(3(9+4s))=r(2+s), (1+r)²=2(2+r), and 2+s=(1+s)³/8.

Divide this simplified A320239 candidate by the already verified A033716 value. The ratio is
`(3/8)3^(−1/4) · (1+s)^(3/2)/√5 · π^(1/4)(AB)³/g⁷`.
Substitute AB=2π·3^(−1/4)g/h and gh=√2π. The result is
`[(1+s)^(3/2)/(2^(3/2)√5)]·π^(1/4)/g = φ(q⁵)`.
This proves that both long formulas equal S₃. Multiplying the three classical factors and using reflection also proves the form attributed to Václav Kotesovec in A389055,
`S₃=√(1+r)(1+s)^(3/2)h³/(2^(13/4)3^(3/8)√5 π^(9/4))`.

A double-precision calculation from finite series and a Gamma evaluation provides a numerical cross-check. A320239 begins 1.0866104882516379 and A033716 begins 1.0866101607435812. The identities follow from the exact algebra above.

## The square of the first evaluation

[A034896](https://oeis.org/A034896) has generating function φ(z)²φ(z³)², so its weighted sum at q is S₂². Squaring the established A033716 form gives `r(1+r)²C²/(12B²g²)`, the claimed value. Since Γ(−1/12)=−12B and r(1+r)²=2(3+2r), the same value is `24(3+2r)C²/(Γ(−1/12)²g²)`, the definition of [A388397](https://oeis.org/A388397).

## Attribution for the neighboring A000122 entry

Fried’s 2026 preprint is linked from A000122, but Section 3.1, Theorem 40 is explicitly about Bala’s different formal generating-function identity, A(x)=exp(2Σ_{n≥0} x^(2n+1)/((2n+1)(1+x^(2n+1)))). The reference for Plouffe’s q=e^(−π) Gamma value remains the classical theta evaluation. [Fried, Section 3.1](https://arxiv.org/html/2607.24832v1#S3.SS1) · [A000122](https://oeis.org/A000122)

In contrast, [the printed A320140 equality is false](./PlouffeA320140Disproof.md): its Gamma expression is the exact reciprocal of the intended sum.

The [AGM and table-bounds companion](./PlouffeGammaAGMAndTableBounds.md) uses classical identities to compute the Gamma value without an exponential and rigorously explains the two convergence tables.
