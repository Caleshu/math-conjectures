# Hypercube path extension: local degree test

**Status:** Disproved as scoped below.

The local degree test is insufficient; counterexamples exist in every dimension at least four.

**Verification:** Explicit construction and proof.

[Proof and verification](../../ResearchNotes/HypercubePrescribedPath.md)

## Counterexample in dimension four

Label the vertices by integers 0 through 15, with an edge when one binary bit changes. Prescribe the path 1–3–2–6–4–12–8. Its internal vertices include 2 and 4, two of the four neighbors of 0, and their prescribed degree is already two. Any Hamiltonian extension must therefore join 0 to both remaining neighbors, 1 and 8. This closes an eight-vertex cycle, leaving the other eight vertices outside it.

The local degree test still passes. Counting a prescribed edge as permissible and an unprescribed edge as permissible when neither endpoint already has prescribed degree two gives at least two permissible incident edges at every vertex. This can be checked directly from the path. [Current page](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/HypercubePathLocalDegreeCriterion) · [Published proof for every dimension](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/HypercubePrescribedPath.md)
