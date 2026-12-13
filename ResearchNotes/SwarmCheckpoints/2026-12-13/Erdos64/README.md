# Erdős #64 research notes

Private draft, 13 December 2026. **No unrestricted proof or counterexample has been established.** The goal is a simple cycle of length \(2^j\) for some \(j\ge2\) in every nonempty finite simple graph of minimum degree at least three. The separate notes give proposed restricted results, with proofs and some independent finite checks. They are unreviewed. A cubic result does not imply the minimum-degree-three conjecture. No witness is claimed and none of the examples is offered as a counterexample.

## What the sources already cover

* [Ducoffe and Dumitru, Theorem 5.1](https://arxiv.org/pdf/2609.28594) report exclusions through order 40 for the general problem, 48 for cubic graphs and 66 for bipartite graphs. Their Theorem 3.8 prohibits uniform power-of-two subdivisions of a smaller minimum-degree-three graph in a smallest counterexample.
* [Fang, 10 December, version 1](https://hexagonmath.org/pdf/2612.01080v1) treats regular abelian Petersen covers, several more general cover conditions and pathwidth at most three. Section 6 gives a generation through 24 for biconnected blocks with exactly two degree-two vertices and all others cubic. Corollary 6.9 gives lower bounds of 100 for a cubic bipartite counterexample and 108 with Olsen's additional one-defect computation. These bounds do not apply to arbitrary bipartite graphs. Sections 10 and 11 analyze repeated two-terminal networks and limitations of uniform two-edge subdivisions. The [landing page](https://hexagonmath.org/2612.01080) gives the preprint's provenance.
* [Olsen's computational report](https://github.com/mcolsen/erdos-gyarfas/blob/main/REPORT.md) includes the cubic census checks for arc-transitive graphs through 10,000 vertices and vertex-transitive graphs through 1,280. Those are restricted families. [Garcia](https://arxiv.org/pdf/2609.04686) gives an exact path-interval calculation for the small three-terminal replacement blocks.
* The source bounds were screened to avoid duplicating them. They were not rerun here. The local tests below probe assertions and constructions in these notes.

## Main arguments

1. [Sufficiently large girth](large-girth.md) treats unbounded maximum degree as well. It relies on the high-average-degree theorem of [Liu and Montgomery](https://arxiv.org/pdf/2010.15802). It gives a positive-density packing of bounded-length cycles in any possible counterexample, with ineffective practical constants.
2. [Expansion](expansion.md) treats sufficiently large 2-connected graphs with a fixed maximum degree and expansion profile, allowing a small fraction of degree defects. This proof uses the [marked path lemma](marked-paths.md) and has no girth hypothesis. It does not show that an arbitrary counterexample contains a sufficiently large expanding part with sufficiently few defects.
3. [Fixed terminal residues](modular-obstruction.md) gives a linear lower bound on the number of degree-two vertices needed to force all terminal paths into one residue modulo \(q\ge3\). [Two prescribed edges](two-edges.md) treats the total length of two disjoint crossings and gives a cycle-length gcd result for 3-edge-connected cubic graphs without 4- or 8-cycles. Gcd control alone does not place a power of two in a finite spectrum.
4. [Periodic strips](periodic-strips.md) gives the main arithmetic idea for at least three disjoint crossings. [Arbitrary orders](bounded-strips.md) removes periodicity for tiles of bounded size. [Two crossings](two-rail.md) gives a quantitative bound with a small-cut hypothesis. [Fixed pathwidth](bounded-pathwidth.md) deduces the sufficiently large, 3-edge-connected cubic case at each fixed pathwidth. These arguments do not bound the width of general graphs.
5. [Pentagon and heptagon factors](pentagon-factor.md) includes a construction for every cubic graph tiled by pentagons, a consequence for vertex-transitive cubic graphs of girth five, and the heptagon result under its own stated hypothesis. [Mixed small blocks](triad-blocks.md) rules out broad mixtures of Garcia's blocks and studies the different behavior of four- and eight-edge subdivisions.

## Reproducing checks

Run from this directory with assertions enabled. The first three Python checks use only the standard library. The last two require nauty's **geng** on PATH. The Lean file uses the installed toolchain and does not import mathlib.

~~~sh
python3 -B factor_cycles.py
python3 -B tripods.py
python3 -B two_lanes_checks.py
python3 -B check_modular.py 15
python3 -B -c 'import four_ports as f; lib=f.examine(16); f.chain_graph(lib, joins=(2,)); f.chain_graph(lib)'
lean +leanprover/lean4:v4.36.0 Arithmetic.lean
~~~

* The factor script checks the short tables and verifies returned cycles on 384 seeded samples. The tripods script checks exact turn intervals, internal cycles, explicit arms and the six remaining local four-edge signatures of the 15-vertex block.
* The two-lane script independently enumerates paths in the two exceptional theta graphs and the last local rung configurations. Only two mirror-image partial configurations survive before checking the required paired rungs. Neither survives afterwards.
* The modular stress test covers 840,702 eligible terminal pairs among 59,077 input graphs through 15 vertices, including a case attaining the stated bound. This is a test of the bound, not the reason it holds for larger graphs.
* The four-port experiment screens a restricted library of connected subcubic pieces with four distinct degree-two ports. Its state records available cap lengths on a boundary and rejects extensions that close a cycle of length 4, 8, 16, 32 or 64. The finite alphabet calculation should not be extrapolated to all graphs or all joining conventions.
* [Arithmetic.lean](Arithmetic.lean) checks pentagon closure arithmetic and some adjustment and parity lemmas. The graph arguments are handwritten. The conjecture statement in the research repository was left untouched.
