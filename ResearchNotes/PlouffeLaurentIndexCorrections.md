# Seven Plouffe formulas use the first listed coefficient as index zero

Seven OEIS formulas from Simon Plouffe’s base-e^π project equate a constant to Σ_(n≥0) a(n)e^(−nπ), although the named sequences start below zero. In all seven cases the printed constant exactly evaluates the series obtained by moving the first listed term to index zero. The literal sum over the existing indices n≥0 has a different value. The distinction gives a one-line correction to each entry and its linked decimal constant. This is an indexing discrepancy, separate from the reciprocal error in A320140. [A320140 disproof](https://github.com/Caleshu/math-conjectures/blob/4b8734d25f9d2101a7cc5be127730bc3381a048f/ResearchNotes/PlouffeA320140Disproof.md)

## Exact corrected formulas

Set q=e^(−π) and T=θ₃(0,q)=π^(1/4)/Γ(3/4). If a starts at −d and F(q)=Σ_(n≥−d) a(n)q^n, the reindexed sum is q^d F(q)=Σ_(n≥0) a(n−d)q^n. The literal sum Σ_(n≥0) a(n)q^n is F(q) minus its finite negative-power part. Here are both exact evaluations.

| Sequence and constant | d | Published constant, exactly | Literal sum from n=0, exactly |
| --- | --- | --- | --- |
| [A007191](https://oeis.org/A007191) / [A388178](https://oeis.org/A388178) | 1 | 8q | 8−q⁻¹ |
| [A007246](https://oeis.org/A007246) / [A388179](https://oeis.org/A388179) | 1 | 32q | 32−q⁻¹ |
| [A029845](https://oeis.org/A029845) / [A388179](https://oeis.org/A388179) | 1 | 32q | 32−q⁻¹ |
| [A007267](https://oeis.org/A007267) / [A388184](https://oeis.org/A388184) | 1 | 648q | 648−q⁻¹ |
| [A107080](https://oeis.org/A107080) / [A388507](https://oeis.org/A388507) | 1 | 40q | 40−q⁻¹ |
| [A319294](https://oeis.org/A319294) / [A389033](https://oeis.org/A389033) | 2 | 768q²/T⁴ | 768/T⁴−q⁻² |
| [A319306](https://oeis.org/A319306) / [A389034](https://oeis.org/A389034) | 4 | 2²⁰q⁴/T²⁰ | 2²⁰/T²⁰−q⁻⁴+232q⁻² |

For example, the literal A007191 sum is negative, since e^π>8, whereas the posted constant is positive. The A319306 pair evaluates to approximately 0.6966602705 and 37,250.99833. The checker proves all seven inequalities using rational enclosures rather than treating those decimals as certificates.

## Evaluating the Laurent series

For A007191 use t(x)=η(τ)²⁴/η(2τ)²⁴ with x=e^(2πiτ). The classical identities j(x)=(t+256)³/t² and j(x²)=(t+16)³/t are also in the entry. At x=q, j(q²)=j(i)=1728. Since t is positive, (t+16)³−1728t=(t−8)²(t+64)=0 gives t(q)=8. A007246 is t+24, so its full Laurent series equals 32. [A007191](https://oeis.org/A007191) · [A007246 internal formulas](https://oeis.org/A007246/internal) · [Modular invariants](https://dlmf.nist.gov/23.15)

For A029845 its displayed product is 16(θ₃(0,x)/θ₂(0,x))⁴ by the Jacobi triple product. At x=q, modular inversion gives θ₂(0,q)=θ₄(0,q), and the quartic identity gives θ₂(0,q)⁴=T⁴/2. Thus A029845 evaluates to 32. The elliptic modulus and its complement at q both equal 1/√2, so substituting them into the displayed A007267 formula 16(1+k²)⁴/(k(k′)²)² gives 648. [A029845](https://oeis.org/A029845) · [A007267](https://oeis.org/A007267) · [Theta products and inversion](https://dlmf.nist.gov/20.7)

For A107080 its full series is [η(2τ)²/(η(τ)η(4τ))]²⁴−24 with x=e^(2πiτ). At x=q, τ=i/2, so η(i/2)=√2η(2i). The product formulas give 2η(2i)²=η(i)θ₂(0,q) and 2η(i)³=θ₂(0,q)Tθ₄(0,q). Hence η(i)=T/√2 and the eta quotient is 2^(1/4). Its 24th power minus 24 is 40. [A107080](https://oeis.org/A107080) · [Eta inversion](https://dlmf.nist.gov/23.18) · [Theta and eta product identity](https://www.emis.de/journals/SIGMA/2018/090/sigma18-090.pdf#page=6)

For A319294 substitute θ₂⁴=θ₄⁴=T⁴/2 into the defining expression. The second numerator vanishes, and the first evaluates to 768/T⁴. Its only pole term in the entry is q⁻². For A319306 the defining expression is half the modular form ψ_I in the proof of the 24-dimensional sphere packing theorem. At i, Δ=η(i)²⁴=T²⁴/2¹². Its three numerator terms sum to 16(T⁴/2)⁷, so division by 2Δ² gives 2²⁰/T²⁰. The leading negative terms of the normalized expression are q⁻⁴−232q⁻². [A319294](https://oeis.org/A319294) · [A319306](https://oeis.org/A319306) · [Cohn, Kumar, Miller, Radchenko and Viazovska, equation (3.1)](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n3-p08-p.pdf#page=8)

## Verifying the differences

The rational interval 43/1000<q<44/1000 follows by summing exp through degree 16 and bounding the omitted tail geometrically at the rational endpoints 157/50<π<22/7. The theta sum obeys T≤1+2q/(1−q³)<109/100 because consecutive positive squares differ by at least three. The rational checks for d=1 bound the published and literal sides directly. For A319294 the same bounds give 768/T⁴−q⁻²>768q²/T⁴. For A319306, if P=2²⁰q⁴/T²⁰ is the printed right hand side, the literal sum minus P is q⁻⁴[(1−q⁴)P−1+232q²], and plugging in the indicated rational bounds makes the bracket positive. As a separate numerical check, the checker recomputes all seven original special values from their theta, eta, or product formulas.

These are repairs to notation in the OEIS claims. A concise edit can retain each posted Gamma expression and change a(n) to a(n−d). A388179 points to two different sequences with the same corrected evaluation, so their offsets both matter. For comparison, Plouffe’s A000521 formula explicitly starts at n=−1 and is correct, as Jianing Song already notes in the OEIS. The same t(q)=8 gives j(q)=(8+256)³/8²=66³. This concerns the weighted sum and is separate from the open perfect-power question for its coefficients. [A000521](https://oeis.org/A000521) · [Checker](./check-plouffe-laurent-index.cjs)

In the earlier May 2023 appendix, [four different experimental formulas omit positive terms](./Plouffe2023BinaryMonomialErrata.md); neither an offset change nor a change between the two bases repairs them.
