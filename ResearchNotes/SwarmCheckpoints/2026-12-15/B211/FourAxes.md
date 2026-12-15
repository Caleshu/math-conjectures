# Four axes of index 212

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

No 212-coloring of the prime exponent lattice L can have a common
period subgroup of index 212 on its first four axes (primes 2,3,5,7).
No condition here is imposed on the other 43 axes. This is the case of
index exactly 212. Indices 53 and 106 are also impossible, respectively
by counting and the smooth-label check of period.py.

Write h for the quotient map on these four axes, H for its target, and
B for the 68 vectors of 7-smooth labels up to 211. The set h(B) must
consist of 68 distinct points. The coreindex.cpp check for order 212
in SixAxes.md gives h(B)−h(B)=H already on four axes. Alternatively run
the same check and stop after four primes, keeping all incomplete differences.
Each layer y on the outer axes then gives a bijection from H to the
212 colors.

Fix a single color, and let z(y) be its position in layer y. For each
outer prime p put r_p(y)=z(y)−z(y+e_p). At fixed y, as one varies the base
point of T over all H, the base points that hit this color at different
labels are distinct. Negating them and adding z(y), one obtains

* the 68 points h(B),
* the disjoint translates r_p(y)+h(B_p) where B_p is the set of cofactor
  vectors for 7-smooth cofactors at most floor(211/p),
* five more points for labels 121,143,187,209,169.

Here B_11 has labels {1,...,10,12,14,15,16,18}, B_13 drops 18,
B_17 has {1,...,10,12}, B_19 has {1,...,10}. For p≥23 the entire range
1 through floor(211/p) works.

For each h, make a list of states (r_11,r_13,r_17,r_19) satisfying
the first two conditions, ignoring the five remaining points. The
test only needs existence of positions for p≥23. For any state r at
y, there must be two states s,t from the same list at y+e_11,y+e_13.
They satisfy r_11+s_13=r_13+t_11. The five missing points are

    r_11+s_j    (j=11,13,17,19),    r_13+t_13.

Add these to the first four blocks and smooth labels, and retest
existence of positions for p≥23. This leaves no case.

## Reproduction

Compile fourgradient.cpp with clang++ -std=c++17 -O3. Run
./fourgradient C r 0 212 30 for r=0,1,2, and
./fourgradient V r 0 212 30 for r=0,1. The last parameter caps CPU time.
Require j=212 and fitting=0 for each. See fourgradient.log. The program
also contains tests after the fitting counter increments. They are
never reached. Single-state lists are tested as well.

Use H=C4 × C53 or C2² × C53, encoded by 53 times the row plus the column.
The weight h(2) has order at least eight, hence its column may be
normalized to one. The possible rows up to automorphisms are exactly
the above r. Try all weights on 3,5,7, discarding collisions among
smooth labels. With each new prime, labels are processed in increasing
order to allow multiplication by the current prime repeatedly.

The fill recursion tests larger-prime blocks by size, ordering interchangeable
roots within each identical size. For a size k block the legal roots are
the intersection over j=1,...,k of the remaining points translated by
−h(j). For intermediate capacity tests, the required number of available
roots for the first two or three labels is at least the remaining number
of blocks that large. At the last eight doubleton blocks only a matching
is needed, on remaining points joined by step h(2). Each path may first
match an endpoint if nonisolated. If only cycles remain choose any edge
in any cycle, which belongs to a maximum matching by rotational symmetry.
The 20 singletons can always use distinct leftovers.

The index-212 assumption is essential to the argument as written. The
palette need not be a bijection on a larger or aperiodic layer.
