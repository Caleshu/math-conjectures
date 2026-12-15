# An additive column and a continuous circle of length four

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Suppose homomorphisms Y:L→C53 and λ:L→R/4Z send the 211 labels to
points with circular separation at least one whenever their Y-coordinates
coincide. Flooring the second coordinate would give a 212-coloring.
There is no such pair, with no restriction to rational λ.

Each Y-column has at most four labels. Exactly one column E has three,
and every other has four. In a column with four, all λ-values differ by
integers, with each nonzero difference nonzero modulo four. We normalize
Y(2)=1, possible since there are eight powers of 2 including 1.
The search below only imposes capacity on E, and only integer difference
conditions on the full columns.

For any initial segment of prime axes put K=ker Y on these axes. Use
basis 53e_2, e_p−Y(p)e_2 for p>2, taking integer representatives in
[0,52]. For n on these axes define x(n) by the exponents at p>2 together
with floor(Σ_p v_p(n)Y(p)/53) as its first coordinate. For a difference
t(n)−t(m) in K the coordinates in this basis are x(n)−x(m).

Maintain an integral row lattice M≤K of differences on which λ is
required to take assigned values in Z/4. Process every prime in order,
adding all labels with this largest prime. For each occupied Y-column
retain its first label as reference with relative value 0. Each new
label in it must have relative value distinct from previously assigned
ones. If this difference belongs to M the value is forced. Otherwise
branch over possible residues, changing sign by symmetry so that the
first odd value assigned is 1. Add this equation by Euclidean elimination,
updating the assigned values by identical operations modulo four.

One more branch allows the first unforced difference in a column to
mark it as E if its current size permits this and E has not been marked.
Once marked, all later differences there are ignored. This is exhaustive
because any time a hypothetical solution first has a nonintegral
difference from its reference, this difference cannot be in M. If no
such difference ever occurs the ordinary branches suffice. The capacity
test for all labels of the current largest prime is done before marking.

## Two terminating tests

The rows with pivots at or below a given axis span a sublattice of the
kernel on that initial segment. If all these pivots occur, the index
is the product of the absolute pivots.

* If the first four pivots have product one, λ is integral on the
  kernel on four axes. The period index of (Y,λ) on those axes is then
  53,106 or 212. The floor coloring contradicts FourAxes.md.
* If the first six have product q≤3, then qλ modulo one on those axes
  vanishes on the kernel. It must equal aY/53 modulo one for an integer a.
  Subtract the global homomorphism 4bY/53 modulo four from λ, choosing
  4qb=a modulo 53. This preserves all within-column distances and puts
  the first six λ weights on the grid of multiples of 1/q. Round all
  later prime weights down to that grid. Each label has at most one
  prime factor above 13 with multiplicity, so its image is rounded down
  by exactly the same rule. Separation by one on the circle is preserved
  since the threshold and circumference are grid multiples. We now have
  a coloring through C53 × C_(4q), of order at most 636, contradicting
  Period.md.

These tests use divisibility conditions only. The lattice need not have
full rank on later axes. The proof does not require each surviving node
to extend to a solution.

## Reproduction

Use the checks in FourAxes.md and Period.md, then compile phasor.cpp
with clang++ -O3 -std=c++17 and run ./phasor 0 53 27 90. The arguments
give a half-open range of Y(3), a number of primes, and a CPU limit.
Require DONE with no candidates. See phasor.log. Only three nodes
survive through 19 and none through 23. Entries use signed 32-bit storage
with explicit magnitude caps of 10^9, and signed 64-bit intermediates
for elimination. The quotient and remainder operations need not make
the pivots positive. Swaps and row subtraction suffice.

This result still assumes a continuous additive lift of the four-color
choice. An arbitrary residual coloring is outside its scope.
