# Square-free Hamiltonian cycles in every hypercube of dimension at least eight

**Status:** **Proved.** For every integer $n\ge8$, the Boolean cube $Q_n$ has a Hamiltonian cycle containing no two opposite edges of the same square.

The construction lifts a marked cycle from dimension $d$ to $d+4$. The marks allow the lift to repeat. Four explicit base cycles in dimensions 8–11 cover every residue class modulo four. The same construction yields at least $16\cdot 3^{2^{n-5}-12}$ distinct labeled cycles for every $n\ge12$.

[Proof, counting bound and reproduction instructions](../../ResearchNotes/HypercubeSquareFreeCycles.md) · [Executable generator and checker](../../ResearchNotes/check-hypercube-square-free-cycles.cjs)

This answers the follow-up on the [inscribed-square conjecture page](../HypercubeSquares/README.md). The original conjecture is false, as its Lean-verified $Q_8$ counterexample already shows. The all-dimension lift is a separate result and has not been formalized in Lean.
