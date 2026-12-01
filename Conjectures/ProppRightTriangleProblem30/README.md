# Blum’s right-triangle matching divisibility (Propp Problem 30)

**Status:** **Proved.** For the augmented right-triangle graph of order $n$ (OEIS [A071105](https://oeis.org/A071105)), the number of perfect matchings is divisible by 3 for every positive $n$. The exact power of two dividing the count is $2^{n/4}$ for $n\equiv0\pmod4$ and 1 for $n\equiv3\pmod4$. In the other two residue classes the graph has an odd number of vertices, so there are no perfect matchings.

[Propp's Problem 30](https://library.slmath.org/books/Book38/files/propp.pdf#page=31) records Matt Blum’s conjecture. [Dunkelberg’s preprint, §2](https://arxiv.org/html/2609.38493v1#S2) proves divisibility by 3, the oddness at $n\equiv3$, and the lower bound at $n\equiv0$. The last case is made exact by proving that the reflection-reduced graph has odd matching count for every $n\equiv0$. Its adjacency system over $\mathbb F_2$ reduces to an invertible bidiagonal matrix.

[Full proof](../../ResearchNotes/ProppRightTriangleProblem30.md) · [Standalone checker](../../ResearchNotes/check-propp-right-triangle-valuation.cjs)

This result is distinct from the conjecture about the odd part of the A071093 counts.
