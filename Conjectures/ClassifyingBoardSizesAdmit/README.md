# Classifying board sizes that admit a full placement of modular hyperplane queens

**Status:** Open generally. Exact maxima are proved at the threshold and for an odd near-threshold family. The d=3, n=49 case remains open.

[Proof, exact ranges, and checker](../../ResearchNotes/ModularHyperplaneQueensNearThreshold.md)

[Order 49: the 33-point witness and the additive digit-block obstruction](../../ResearchNotes/ModularHyperplaneQueensDigitBlocks.md)

## Statement

Original wording (verbatim from the source):

```latex
It remains an intriguing open question (and one which may be amenable to our techniques) to determine for which $n$ one can place $n$ non-attacking hyperplane queens in $(\ZZ/n\ZZ)^d$.
```

Normalized:

For each integer $d\geq 2$, characterize all integers $n\geq 2$ for which there exists a set $S\subseteq(\mathbb Z/n\mathbb Z)^d$ of size $n$ such that, for every nonzero $v\in\{-1,0,1\}^d$, the map $x\mapsto\langle v,x\rangle\pmod n$ is injective on $S$.

Source: Zachary Halberstam, Mitchell Lee, Carl Schildkraut, *Modular $n$-queens in higher dimensions*, arXiv:2611.14754, p. 6, 4. Extensions and variants

## Definitions

- **Modular hyperplane orthogonal to $v$**: A level set $\{x\in(\mathbb Z/n\mathbb Z)^d:\langle v,x\rangle=a\}$ for some $a\in\mathbb Z/n\mathbb Z$.
- **Hyperplane attack**: Distinct cells attack if they lie in a common modular hyperplane orthogonal to at least one nonzero $v\in\{-1,0,1\}^d$.

## Known results

- If $n$ has no prime factor less than $2^d$, a placement of $n$ mutually non-attacking hyperplane queens exists. *(Zachary Halberstam, Mitchell Lee, Carl Schildkraut, Modular $n$-queens in higher dimensions, arXiv:2611.14754 (Section 4, p. 6, citing [Nud95, Theorem 4]))*
- If $n$ has a prime factor less than $2d$, at most $n-1$ mutually non-attacking hyperplane queens can be placed. *(Zachary Halberstam, Mitchell Lee, Carl Schildkraut, Modular $n$-queens in higher dimensions, arXiv:2611.14754 (Section 4, p. 6, citing [Nud95, Theorem 11]))*

## Historical novelty pre-check

Verdict: **likely_open**. The source poses the classification as open. The repository results and recorded counts concern queens attacking along lines. In dimension three, those full placements have n² points, while this question asks for n points with 13 bijective projections. None of the returned records addresses that classification. The absence of a relevant result is not proof of openness.

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Projective support enumeration and exact orbit-lift search** [succeeded, finite computation]: Projective supports and bounded exact lift searches. Indices are zero-based. ([code](computations/mrl_38f029f8.py), [result](computations/mrl_38f029f8.result.json))
  - [Computational Mathematician] The run enumerated all eight-point subsets of $PG(2,7)$ meeting each of the $13$ specified lines exactly once. The signed-permutation orbits contain $11{,}008$ distinct supports in total. The source emits INFEASIBLE only when enumeration finishes and the lift search exhausts every orbit representative. Thus the negative result is exact for the entire $\mu_6$ family at $(d,n)=(3,49)$. The run also checked all $342$ nonzero differences modulo $7$ and verified $(q(2),q(3),q(4),q(5),q(6))=(2,6,4,6,1)$. The excerpt gives no result for $P(b)$, and the supplied material gives no defining formula for $P$, so its proposed value table remains unverified.
- **Fiber-sum certificates, plane lifts, and a complete exact-cover model** [succeeded, finite computation]: Full status concerns existence on the board. Plane and additional-support statuses concern only their specified supports. Linear FEASIBLE means the fiber equations are consistent. ([code](computations/mrl_66019fb2.py), [result](computations/mrl_66019fb2.result.json))
  - [Computational Mathematician] The $91$ fiber equations were consistent for all $308$ balanced affine planes and for the two displayed nonplane supports. With plane normals $(0,1,2),(1,1,2),(1,1,3),(1,2,3)$ in that order, the ranks were $57,54,57,59$ out of $147$ unknowns. The two nonplane ranks were $65,70$. Each of the six fixed-support lift models retained $12{,}852$ candidate rows from $16{,}807$ raw lifts and stopped at node $25{,}001$. The unrestricted model retained $86{,}944$ rows and stopped at the same node count. Both size-$11$ control cases returned their expected outcomes. All seven size-$49$ exact-cover searches returned UNKNOWN, with neither a placement nor an unrestricted UNSAT certificate.
- **Nonlinear lifts on four plane types and three families of parallel-layer lines** [succeeded, finite computation]: Each reported witness passed direct modular projection checks. CP-SAT infeasibility alone is recorded without certificate. ([code](computations/mrl_6fba59a2.py), [result](computations/mrl_6fba59a2.result.json))
- **Certified exact cover for the unrestricted board, symmetry orbits, and restricted supports** [running, finite computation] ([code](computations/mrl_43a729ee.py), [result](computations/mrl_43a729ee.result.json))

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-30 run 317b5569](research/2026-11-30-run-317b5569.md): completed. focused round complete
- [2026-11-30 run ab9ba5c7](research/2026-11-30-run-ab9ba5c7.md): running. 

