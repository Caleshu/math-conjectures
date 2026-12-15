# Complete exclusion of the additive index of size 53

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Restricted theorem.** No proper 212-coloring has a partition of its
palette into 53 groups of four such that the group index on the exponent
lattice is additive modulo 53, even after translating all indices. The
four-color residual choice can be arbitrary and need not be periodic.

Use the necessary conditions and the reduction to four point equations
in Spectral.md and Fourier.md. In particular, we allow *all* real circle
values in the three phase coordinates, with no a priori period bound.
These necessary conditions are infeasible even on the labels using
only the first 27 prime axes, through prime 103. In fact no tested
assignment gets through prime 61. The last 20 primes occur singly and
can be ignored for this exclusion.

## Exhaustion and reproduction

Three versions of the same exact test were used. The following table
refers only to lines explicitly marked COMPLETE_PREFIX. In each program
that line occurs after the whole branch, including all possibilities for
the auxiliary characters and the exception, has returned.

| Y(3), inclusive bounds | Program | Log |
|---|---|---|
| 0 to 7 | gfull.cpp | gfull.log |
| 8 | gshort.cpp | gshort.log |
| 9 to 43 | gshort.cpp | gcontinue.log |
| 44 to 52 | grepeat.cpp | grepeat.log |

The first run hit its integer guard during 8. The second and third
hit their time limits during 9 and 44 respectively. No incomplete
branch counts as an exclusion. The next run in each case started
that value afresh. Run python3 spectral_logs.py for a coverage check.
The program only validates the recorded ranges. To reproduce the
mathematical search in a single program use

    clang++ -O3 -std=c++17 grepeat.cpp -o grepeat
    ./grepeat 0 53 27 3600 0

The Y(3) interval is half-open, and the fourth argument is a CPU time
cap in seconds. One can split at any intermediate Y(3) values. Require
all 53 COMPLETE_PREFIX labels between the runs and no candidate.
An uncapped search is unnecessary. Assertions should stay on.
The full continuous-parameter search in the table used the stated
different versions rather than a separate repeat of this command.

## Additional verification details

The profile of allowed equations and the grid prefilter are described
in Spectral.md. The following details concern the final implementations.

1. At any time a partial column of size two must have a half on an
   axis, unless exceptional. If marked exceptional at this stage, the
   flag pairmark keeps only branches in which no half is forced later
   on this first pair. Any solution with such a half was also covered
   by an ordinary branch at the earlier step and can designate its
   exceptional column later if needed. In grepeat.cpp only, no early
   designation is tried when the pair n,m satisfies
   max(n,m)/gcd(n,m)≤105. Both the reduced pair and its double are
   then in T, their columns differ by Y(2)=1, and their exponent
   differences agree. At least one is a full-column pair, so a half
   is mandatory. This is the only change from gshort.cpp.
2. If only the first phase axis has appeared in selected equations,
   the other two axes are symmetric. An equation on a second axis
   breaks this remaining symmetry. All permutations become available
   as distinct trials after a triple or a grid choice. A binary
   difference fixed in all coordinates can be used in the selected
   pairing by the quartet description in Spectral.md.
3. One root choice can be suppressed when the eliminated coefficient
   gcd is two and the congruence right side z/m has odd numerator
   with even m. The roots z/(2m) and (z+m)/(2m) are interchanged by
   multiplication by m+1 on the 2m-torsion, which fixes the m-torsion.
   This extends to an automorphism on the finitely generated subgroup
   of the circle containing all parameters of a putative solution and
   the constants: choose a unit on its finite cyclic torsion group
   congruent to m+1 modulo 2m by the Chinese remainder theorem and use
   the identity on a free complement. Thus all tested equalities and
   inequalities against 0 and 1/2 are preserved. We use only the
   relaxed alternatives on E, not an inequality about complex lengths.
4. gshort.cpp adds invertible integer row subtractions to shorten the
   free parameter basis of gfull.cpp after solving a gcd equation. The
   squared norms and absolute inner products are at most
   54·(10^8)^2. All temporary arithmetic fits signed 64 bits. The
   magnitude guard on stored coefficients and the common denominator
   is 10^8. A run with an integer guard failure proves nothing about
   any uncompleted branch.
5. At depth i between 3 and 9 a rigid fourth-root model may be memoized.
   The exact key consists of i, all Y prefix values, the marked column
   and pairmark, and all its phase values on the kernel basis, minimized
   over permutations of the three axes and simultaneous negation.
   At i between 3 and 8 a model with denominator dividing four and one
   or two free parameters may instead be stored with its full coefficient
   array (only if all magnitudes ≤120), its denominator-normalized
   constants in quarters and the same prefix and exception data. With
   one parameter a unit entry can be given positive sign and its constant
   set to zero by changing the free variable. This is an invertible
   reparameterization. Hashes locate slots, but only full matches prune.
   The phase and prefix encodings fit in unsigned 64 bits. A repeat at
   the same depth can occur only after the previous branch returned.
6. To see the bit-mask filter in the code, an old column on the grid has
   a 16-bit mask of occupied points of C4 × C4. Precompute all 4-cliques
   for the rule that each pair has a half on some axis, and for every
   subset of a clique union the remaining vertices into its availability
   mask. Each valid two-point or three-point partial column can be
   extended to a grid quartet on its allowed equations when the existing
   points are on the grid. For a pair with one half use the binary step
   zero on that axis, half on each other axis, to supply the remaining
   two points. For a triple the same step completes its unpaired point.
   Displace the masks by the old cofactor values and intersect across
   exponent-one labels in the new prime. One eligible old column can be
   skipped if E has yet to be chosen, and repeated encounters with such
   a column may be ignored after the first. This only relaxes the filter.
   If a continuous solution needs the new weight off grid, the scalar
   equations on that individual weight can fix at most one of its three
   phase axes. All four grid points with that scalar value would pass
   the filter. Thus a mask with fewer than four options can safely be
   tested directly by enumerating its grid points. In all cases the
   ordinary column checks still run on every surviving choice.

This theorem is also applicable to a dense independent set confined to a
coset of an index-53 subgroup by OneClass.md. It supplies no argument
that such a coset, or a palette partition of the specified type, exists
in every proper coloring.
