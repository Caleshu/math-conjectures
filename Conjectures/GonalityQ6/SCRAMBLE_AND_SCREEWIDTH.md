# The six-cube has scramble number and screewidth 30

**Theorem.** The six-dimensional hypercube satisfies
`sn(Q₆) = scw(Q₆) = 30`. In particular, both invariants are strictly less than the divisorial gonality, 32.

Cenek et al., [*Scramble number and tree-cut decompositions*, p. 29(b)](https://adam-journal.eu/index.php/ADAM/article/download/1792/1681#page=29), list the exact values for the six-cube as unknown. Lluis Eriksson’s [Walsh–Hadamard separator preprint, Theorem 4.1](https://airr.science/papers/ARR-2026-0F6MXGVEAH9YJ8AT/), already obtains the upper bound 30 using a distance-four code. The exact values here come from matching that bound using the egg lemmas from the signed-cube gonality argument.

## Lower bound

Take the scramble from [Sections 1–2 of the signed-cube proof](SIGNED_CUBE_PROOF.md): its eggs are the connected vertex sets that are not contained in any set of at most ten vertices with edge boundary at most 30, other than a closed neighborhood. Section 1 proves that every set of at least 33 vertices contains an egg. Taking complements, every hitting set has size at least 32.

Section 2 proves that a partition with an egg on each side either has edge boundary at least 32 or has a closed neighborhood as its smaller side. A closed neighborhood induces a six-edge star, so its edge boundary is `6·7 − 2·6 = 30`. Thus this scramble has order at least 30. The lower bound does not use the divisor or burning argument.

## Upper bound

For completeness, the distance-four construction takes the 30 even vertices other than `000000` and `001111` as a set S. The two retained even vertices have no common neighbor because their Hamming distance is four. The components of Q₆ − S are precisely two disjoint seven-vertex stars and twenty singleton odd vertices. Their boundaries have sizes 30 and 6, respectively.

Make a star-shaped tree-cut decomposition whose central bag is S and whose leaf bags are those components. There are no graph edges between leaf bags, so every node adhesion is empty. Link adhesions have sizes 30 or 6, and the largest bag has size 30. This decomposition has width 30. By [Cenek et al., Theorem 1.1](https://adam-journal.eu/index.php/ADAM/article/download/1792/1681#page=3), `sn(Q₆) ≤ scw(Q₆)`. Consequently `30 ≤ sn(Q₆) ≤ scw(Q₆) ≤ 30`.

The proof does not require an exhaustive search or a Lean formalization. As supplementary checks, an independent replay recovered the 22 components and their edge boundaries and reproduced the signed-cube table on all 36,457 anchored same-parity subsets of sizes one through five. This AI-assisted proof note has not been human-refereed or Lean-verified. Discovery priority for the exact values has not been established.
