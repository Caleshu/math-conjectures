# Schur positivity of monomial immanants of Jacobi–Trudi matrices

**Status:** Open generally. The proof covers order at most ten and the cited all-size families.

[Verified scope and sources](../../ResearchNotes/SchurMonomialImmanantRanges.md)

## Statement

Original wording (verbatim from the source):

```latex
Stanley's Problem~18 asks whether \emph{monomial immanants} of \emph{Jacobi--Trudi matrices} $H_{\mu/\nu}$ are \emph{Schur-positive}: whether their expansions in Schur symmetric functions $s_\theta$ have nonnegative coefficients.
```

Normalized:

Is it true that for every integer $n\geq1$, every skew shape $D=\mu/\nu$ represented by partitions $\nu\subseteq\mu$ padded to length $n$, every immanant index $\lambda\vdash n$, and every coefficient partition $\theta\vdash |D|$, one has $[s_\theta]\operatorname{Imm}_{\phi^\lambda}(H_D)\geq0$?

Source: Michael Ruofan Zeng, Junaid Hasan, Xuanyu Yang, Emily Xia Meng, Henry Kvinge, *PatternMiner: Automated Mathematical Discovery Through LLM-Guided Training and Interpretation of Small Models*, arXiv:2611.33966, p. 9, 4.5 Monomial immanants

## Definitions

- **Jacobi–Trudi matrix**: $(H_D)_{ij}=h_{\mu_i-\nu_j-i+j}$ for $1\leq i,j\leq n$, where $h_r$ is the complete homogeneous symmetric function, $h_0=1$, and $h_r=0$ for $r<0$.
- **Monomial immanant**: $\phi^\lambda$ is the virtual character of $S_n$ with Frobenius characteristic the monomial symmetric function $m_\lambda$. For $A=(a_{ij})$, $\operatorname{Imm}_{\phi^\lambda}(A)=\sum_{w\in S_n}\phi^\lambda(w)\prod_{i=1}^n a_{i,w(i)}$.
- **$[s_\theta]$**: Extraction of the coefficient of the Schur function $s_\theta$. The size of $\theta$ is the number of boxes of $D$, while the size of $\lambda$ is the matrix dimension $n$.

## Known results

- For every nonempty skew shape and every $\theta$ with $\theta_2\leq2$, taking a missing second part as zero, Theorem B.5.2 proves the inequality for every $\lambda\vdash n$. It extends the hook case by decomposing the immanant character into a nonnegative integer combination of Stanley–Stembridge characters. *(Michael Ruofan Zeng, Junaid Hasan, Xuanyu Yang, PatternMiner: Automated Mathematical Discovery Through LLM-Guided Training and Interpretation of Small Models, arXiv:2611.33966 (B.5.3, Theorems B.5.1–B.5.2, p. 39))*
- All 776,891 tested decomposition coefficients were nonnegative across 1,587 shape instances. *(Michael Ruofan Zeng, Junaid Hasan, Xuanyu Yang, PatternMiner: Automated Mathematical Discovery Through LLM-Guided Training and Interpretation of Small Models, arXiv:2611.33966 (B.5.2, Table 21, p. 38); computational; reproduced: None)*

## Historical novelty pre-check

Verdict: **likely_open**. R2 proves a conditional result for hook-shaped coefficient partitions θ. R17 proves Kazhdan–Lusztig positivity for hook-shaped immanant indices λ. These results cover different indices and leave the case where both are non-hooks unresolved. R3 and R5 do not identify a theorem covering every monomial immanant. The absence of such a theorem in the supplied records is not proof of openness.

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Exact minimum in the eight-by-eight box** [succeeded, finite computation]: Exact exhaustive minima and attaining pairs. ([code](computations/mrl_5e261778.py), [result](computations/mrl_5e261778.result.json))
  - [Computational Mathematician] Exact exhaustive verification for the specified box, area, and two indices. The run finished, evaluated $24{,}737$ classes of blocks, and recovered the independent count of $1{,}834{,}995$ padded pairs after weighting each class by its placements. The character, Kostka, and direct-versus-block sanity checks passed. The histogram contains $67{,}878$ strictly positive values counted with multiplicity, and all other pairs have value zero. The code also generated full Schur coefficient tables for connected eight-row rectangle-containing shapes and for the requested smaller component indices. The supplied output excerpt ends inside the nonzero class table, before those expansion tables. An unprinted class entry therefore cannot be read as zero from this excerpt.
- **Independent test of the rectangle-free expansion** [succeeded, heuristic search]: Exact equality on every tested input. Shape selection was sampled. ([code](computations/mrl_065edcd1.py), [result](computations/mrl_065edcd1.result.json))
  - [Computational Mathematician] The direct permutation sum and the displayed contracted-determinant formula agreed as symmetric functions on all $2{,}604$ tested shape-index pairs. The counts for $n=1,2,3,4,5,6$ were respectively $27,180,288,485,623,1001$. The run sampled rectangle-free shapes with seed $431642$ and tested every $\lambda\vdash n$ on each selected shape. Equality was exact in the complete homogeneous basis. Shape coverage was sampled. The formula checked is specified in the run, while the lead solver's statement labeled C1 was not supplied for comparison.
- **Generic polynomial coefficients for C1 and C2, and the Kazhdan–Lusztig character test** [succeeded, finite computation]: Finished the requested ranges. Identity discrepancies are counted exactly. KL negative lists use one-based permutations. ([code](computations/mrl_b7a6577c.py), [result](computations/mrl_b7a6577c.result.json))
  - [Computational Mathematician] For C1 the run compared every permutation-monomial coefficient for every $\lambda\vdash n$ on a generic full matrix, for $1\le n\le5$. The counts by dimension were $1,4,18,120,840$, all with zero discrepancies. For C2 it did the same on a generic upper-Hessenberg matrix for $1\le n\le6$, with counts $1,4,12,40,112,352$ and zero discrepancies. Independent entries make these exact polynomial checks. For the normalization $C'_s(1)=1+s$, the run also evaluated every $\phi^\lambda(C'_w(1))$ for $w\in S_n$, $\lambda\vdash n$, $1\le n\le6$. The negative list is empty in each dimension, so there is no negative witness to classify relative to $w_c$. The run checked $w\le w_c\iff w(i)\ge i-2$ for every permutation in that range. The KL sign question beyond $n=6$ remains open in this analysis.
- **All rectangle-free Jacobi–Trudi specializations in the six-column box** [succeeded, finite computation]: Exhaustive through the configured bounds. ([code](computations/mrl_f24d1167.py), [result](computations/mrl_f24d1167.result.json))
  - [Computational Mathematician] The supplied run reports completion for the requested box $1\le n\le6$, $\nu\subseteq\mu\subseteq(6^n)$, $(\mu_{i+2}-\nu_i)_+\le1$, including empty shapes, all $\lambda\vdash n$, and all $\theta\vdash|D|$. It constructs the contracted partitions, checks the subdiagonal degrees, compares specialized determinant monomials with the direct permutation monomials, and converts both sums to Schur coefficients by Pieri. Completion certifies that the termwise assertions passed. Every fully displayed dimension-and-area record has zero Schur discrepancies and zero negatives. The excerpt ends during $n=5$ and the program records final sign failures without asserting their absence, so the omitted $n=6$ counters cannot be read from the completion flag. The proof below establishes equality and nonnegativity throughout the requested box and for arbitrary width and dimension.
- **Unsigned lower KL traces, independent word certificates, and exact rook-cone membership** [succeeded, finite computation]: Completed all requested degrees. Per-degree minima, singular indices and their vectors, exact word tests, checksum tests, and rook-cone certificates are in degrees. ([code](computations/mrl_be155b27.py), [result](computations/mrl_be155b27.result.json))
  - [Computational Mathematician] The completion message and assertions certify exact KL-column support, coefficientwise equality with an independently constructed group-algebra word, both trace checksums, and agreement of the singularity test with occurrence of $3412$ throughout $1\le n\le7$. There are $729$ columns and $9{,}563$ trace entries in this range. The visible minima for $n=1,2,3,4$ are $1,0,0,0$, and all $1,2,6,18$ corresponding cone decisions are YES. The excerpt omits the degree summaries for $n=5,6,7$. The LP code checks any returned primal or separating certificate in exact rational arithmetic, but it also permits UNKNOWN. The historical audit processed zero tuples.
- **Positive symbolic word certificates checked against the insertion-weight cycle polynomial** [succeeded, heuristic search]: 2181 of 2187 indices have positive certificates with exactly matching cycle polynomials. ([code](computations/mrl_1ef5aee6.py), [result](computations/mrl_1ef5aee6.result.json))
- **Exhaustive Hessenberg traces and exact multiplicities of monotone interval products** [succeeded, finite computation]: 2055 boards and 3352 interval transitions checked, with 0 negative traces and 0 product failures. ([code](computations/mrl_21649063.py), [result](computations/mrl_21649063.result.json))

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-28 run 8c9afb79](research/2026-11-28-run-8c9afb79.md): completed. focused round complete
- [2026-11-28 run cf0837e5](research/2026-11-28-run-cf0837e5.md): completed. focused round complete
- [2026-11-28 run 14071972](research/2026-11-28-run-14071972.md): completed. focused round complete
- [2026-11-28 run 0f25b78d](research/2026-11-28-run-0f25b78d.md): failed. Codex call failed: Reconnecting... 2/5 (stream disconnected before completion: websocket closed by server before response.completed)

