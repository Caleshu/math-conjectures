# Erdős #151: K₄-free clique transversal

**Status:** Open generally. An external Lean proof and published Ramsey inputs give the inequality through order 60 except at 53.

[Verified scope and sources](../../ResearchNotes/Erdos151K4FreePartial.md)

## Statement

Original wording (verbatim from the source):

```latex
Erdős and Gallai made no progress on the question even when $G$ is $K_4$-free [Er88].

Lean (formal-conjectures):
theorem erdos_151.variants.cliqueFree_four :
    ∀ (n : ℕ) (G : SimpleGraph (Fin n)), G.CliqueFree 4 →
      cliqueTransversalNumber G ≤ n - H n
```

Normalized:

Erdős and Gallai made no progress on the question even when $G$ is $K_4$-free [Er88].

## Historical novelty pre-check

Verdict: **likely_open**. No supplied R-ref indicates a resolution, and the repository index has no matching problem. The earlier assessment reports a conditional bound for n < R(3,11) under the convention that a transversal meets every maximal clique of size at least two. The displayed Lean declaration leaves the singleton convention implicit. Absence of a reported resolution is not proof of openness.

## Computations

Run in the MathResearchLab sandbox. Code and results are in `computations/`.

- **Exact extremal values through seven vertices** [succeeded, finite computation]: Exhausted graph-atlas isomorphism classes through order 7. Orders with a violation: []. ([code](computations/mrl_d806c2d8.py), [result](computations/mrl_d806c2d8.result.json))
  - [Computational Mathematician] This was an exhaustive computation over graph-atlas isomorphism classes for $0\le n\le7$. The program checked the atlas counts, verified the maximal cliques of size at least two by a second description on every retained graph, and independently checked the independence number on every triangle-free graph. The reported minima and multiplicities are exact within this range.
- **Exact counterexample feasibility at orders nine and ten** [succeeded, finite computation]: Sanity passed: True. Orders verified by infeasibility: [9, 10]. Orders with checked counterexamples: []. Unresolved orders: []. ([code](computations/mrl_487532a4.py), [result](computations/mrl_487532a4.result.json))
  - [Computational Mathematician] For each $n\in\{9,10\}$, CP-SAT returned INFEASIBLE for a triangle-containing $K_4$-free graph with $b(G)\le3$. The Boolean variables encode triangles and maximal edges in both directions. Requiring every four-set to contain one of them is exactly the condition $b(G)\le3$. Any graph containing a triangle can label it $0,1,2$ and sort degrees within that triple and its complement, so the symmetry constraints preserve feasibility. Both fixed-graph sanity checks passed. This is a solver-proved finite result for the two specified orders.
- **Eight-vertex neighborhoods that obstruct a one-vertex coloring extension** [succeeded, finite computation]: Exhaustive up to isomorphism. Found 7 obstructing types at order eight and 0 in total at smaller orders. Each has a verified edge coloring and two implication paths. ([code](computations/mrl_7f0e1d47.py), [result](computations/mrl_7f0e1d47.result.json))
  - [Computational Mathematician] The run completed an exhaustive finite classification up to isomorphism. At orders $0,1,\ldots,8$ it checked $1,1,2,3,7,14,38,107,410$ types, respectively. For each reported witness, a separate check tested all $2^8=256$ assignments to the incident edges and found zero extensions. The search recognized the explicit obstruction, all $32$ edge colorings of the five-cycle extended, and two counts of labeled triangle-free graphs on five vertices agreed at $388$. The result identifies exactly when a fixed coloring can block this local step at degree eight. The clique-transversal conjecture remains open in this analysis.
- **Kernel-check the singleton using the Erdős 151 import** [succeeded, finite computation]: The formal singleton inequality remains unchecked. ([code](computations/mrl_e154e615.py), [result](computations/mrl_e154e615.result.json))
  - [Computational Mathematician] The Python sanity check passed for $n=1$, covering one graph and two vertex subsets. Requiring the singleton clique to be met gave transversal number $1$. Requiring only maximal cliques of size at least two to be met gave $0$. The Lean executable was absent at the specified path and `attempts` was empty. The run therefore supplies no kernel verdict and does not identify the imported convention.
- **Check the empty witness against the imported definition** [succeeded, finite computation]: Missing staged Lean executable at toolchain/bin/lean ([code](computations/mrl_fe7af131.py), [result](computations/mrl_fe7af131.result.json))
  - [Computational Mathematician] The intended scope was one graph, the edgeless graph on $\mathrm{Fin}\,1$, and one candidate, $\varnothing$. The wrapper exited with code 0 after detecting that `toolchain/bin/lean` was missing. It checked zero instances. The import, definition lookup, sanity check, and proof attempts never ran.  (marked UNTRUSTWORTHY by the agent)
- **Kernel check of the empty candidate on the singleton graph** [succeeded, finite computation]: No kernel verdict. Missing from the working tree: an executable lean, FormalConjectures/ErdosProblems/151.olean. ([code](computations/mrl_72752b63.py), [result](computations/mrl_72752b63.result.json))
  - [Computational Mathematician] The wrapper exited with code 0 after reporting `missing_dependency`. Its working-tree search found neither a Lean executable nor `FormalConjectures/ErdosProblems/151.olean`. It stopped before inspecting `cliqueTransversalNumber`, running the sanity checks, or submitting either polarity to the kernel.  (marked UNTRUSTWORTHY by the agent)
- **Extract the singleton eligibility predicate and certify its polarity** [succeeded, finite computation]: No executable Lean kernel driver was found inside the workspace. The attached probe has no kernel verdict. ([code](computations/mrl_4f7b9ff8.py), [result](computations/mrl_4f7b9ff8.result.json))
  - [Computational Mathematician] The wrapper exited with code 0 after finding no Lean executable in its workspace search. It reported empty source and import-artifact lists. The `lean_input` field contains the proposed probe. Lean checked zero instances of the single intended case $n=1$, $G=\bot$, $s=\varnothing$.  (marked UNTRUSTWORTHY by the agent)
- **Extract and certify the empty candidate on the singleton graph** [succeeded, finite computation]: No certified polarity. Inspect the blocker, imported body, or Lean diagnostic. ([code](computations/mrl_c11752fd.py), [result](computations/mrl_c11752fd.result.json))
  - [Computational Mathematician] The intended scope was exactly $n=1$, $G=(\bot : \mathrm{SimpleGraph}\,(\mathrm{Fin}\,1))$, and $s=\varnothing$. The wrapper caught the missing-executable error and exited with code 0 after recording `UNRESOLVED`. It emitted no source excerpt. Neither the singleton controls nor the declaration `verdict` reached Lean. The number of kernel-checked instances was zero.  (marked UNTRUSTWORTHY by the agent)
- **Extract the candidate before specializing to the singleton graph** [succeeded, finite computation]: Kernel check unavailable. Any source excerpt is raw evidence only. ([code](computations/mrl_1173f0eb.py), [result](computations/mrl_1173f0eb.result.json))
  - [Computational Mathematician] The wrapper exited with code 0 after reporting `UNCHECKED`. It found neither a staged Lean executable nor the imported `151.olean` and emitted no definition excerpt. Lean never ran, so the number of candidate instances checked was zero.  (marked UNTRUSTWORTHY by the agent)

## AI research runs

Reports from the six-agent research team. Everything in them is AI-generated and unverified unless the report lists it under *Established facts*.

- [2026-11-27 run c28f698d](research/2026-11-27-run-c28f698d.md): completed. orchestrator: Iteration $2$ of $2$ is complete. The record supports partial bounds, and the outstanding classification check would settle only which eight-vertex neighborhoods can obstruct extension of a given coloring.
- [2026-11-27 run 1e1b30e5](research/2026-11-27-run-1e1b30e5.md): completed. focused round complete
- [2026-11-27 run 8bae3789](research/2026-11-27-run-8bae3789.md): completed. focused round complete
- [2026-11-27 run f7450353](research/2026-11-27-run-f7450353.md): completed. focused round complete
- [2026-11-27 run 686326ed](research/2026-11-27-run-686326ed.md): completed. focused round complete
- [2026-11-27 run cdbd3205](research/2026-11-27-run-cdbd3205.md): completed. focused round complete
- [2026-11-27 run 5c40d3b9](research/2026-11-27-run-5c40d3b9.md): completed. focused round complete

