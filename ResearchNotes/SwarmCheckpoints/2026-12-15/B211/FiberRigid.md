# A low-rank test on the first six primes

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiberArith.md and put L6 equal to the lattice on the first
six primes, K=ker(h) ∩ L6. Then [L6:K]=106, since J takes only
values 0,v there and Y(2) is nonzero by the powers of 2.

## The earlier pair calculation implies an odd index

Suppose no prime p≤23 has J(p)=w. This always holds for q=5,7.
Let M be the subgroup of duplicate differences of h. Then K ∩ M
has finite index in K, prime to 2 and 53.

Indeed the labels on the primes through 23 have no w-value.
Hence the projected columns (A,Y) have multiplicity at most two,
and all duplicates there are h duplicates. They thus carry the
sign character of SmallFiber.md. Normalize Y(2)=1, possible as
before. Apply exactly the two logged runs in Pairs.md, but use
only their information on prefixes. There is no ordering of
interchangeable primes at or below 23 in these runs. No partial
system reaches the end of prime 23. Our partial system is valid
for all insertions, so the only possible cut is the index test
in pairphase.cpp, at 13,17 or 19. The prefix subgroup N of
duplicate differences through that prime has N ∩ L6 of full
rank six and the 2-adic valuation of [L6:N ∩ L6] is at most
one. This follows from the reverse triangular pivots as in
Pairs.md. The index is divisible by 106 since N ∩ L6 lies
in K. This already proves the assertion about 2.

Here is why its 53-adic valuation is also just one. If N has
rank 6+j, project to all six small axes and j selected further
axes so that the projection of N still has rank 6+j, using
independent coordinates on its projection outside L6. In that
projection the index of N is a multiple of [L6:N ∩ L6],
since a projection zero on the selected further axes must
be zero on all the further axes within N. Choose 6+j independent
projected generating rows, each a difference of exponent vectors
of two labels at most 211. Their absolute determinant bounds this
index above.

Scale coordinate p by log(p)/log(211). Each scaled exponent vector
lies in the standard simplex with vertices zero and the coordinate
unit vectors. The scaled determinant has magnitude at most one.
Indeed by multilinearity it suffices to check differences of these
vertices. Such a square matrix is a reduced directed incidence
matrix with determinant zero or ±1, also immediate by expanding
a column with at most one nonzero entry and observing that otherwise
the row sums vanish. Thus the unscaled determinant is at most

    ∏_(p≤19) log(211)/log(p) < 5618 = 2·53².

All unused factors are bigger than one. For instance upper bounds
for the eight factors are 7.722, 4.872, 3.326, 2.751, 2.232,
2.087, 1.890, 1.818. Their product is below 5618. The numerical
bounds can also be checked with the series for log x obtained
by summing 2((x−1)/(x+1))^(2j+1)/(2j+1), using 2000 terms
and a geometric bound for the remainder. This proves the
53-adic assertion and hence both claims for K ∩ M.

For q=11 or 13 this implies that a w-prime at most 23 is
necessary, even when |P|=105. Indeed if not, the sign character
on K ∩ M extends to a sign character on K by its odd index.
Take the odd-index power of each element to define it. On the
first four axes, contained in the unmarked lattice, this character
on the kernel of Y distinguishes all Y-duplicates. The kernel
of the character has index at most 106 on these axes and makes
the 68 labels injective. Index 53 fails by counting and 106 by
smooth106 in period.py.

## The reduction with a full paired row

Assume |P|=106, no w-prime through 23, and the hypothesis of (1)
of FiberTile.md, namely the duplicate sign is nontrivial on
M ∩ ⟨S−S⟩. This case is impossible. In particular for q=5 or 7
and the full prime row S at J=v this settles the case.

To prove this, take the sign function b of the two colors on their
union U of h=0 and D in FiberTile.md. By (1) of that file U is
invariant by M and b transforms on it by the fixed sign ε on M.
Moreover g=1_D tiles with the 53-element set of representatives
of the P duplicates because its P sums are two. The prime tiling
argument gives periods for g equal to 53 times the internal
differences of the representatives. Since duplicates differ by M,
all of 53⟨P−P⟩ acts by periods. This includes 53K. Indeed P
includes 1, each unmarked prime through 13 and each product of
two marked primes through 13, including squares. These generate
the kernel of A on L6. Thus U is invariant by K, since
(K ∩ M)+53K=K by the index calculation.

On U take the product of b translated by one representative of
each coset of K ∩ M in K. This is a new proper binary coloring
of U, since there are an odd number of factors and each reverses
sign on every edge. Translation by an element of K permutes the
factors up to constant signs by the rule on K ∩ M. Thus the two
new symbols are each periodic on a subgroup of index at most
2·106=212 on the six small axes.

The density of U is 2/212, from the h=0 fiber and the exact
S tiling on L_δ. One new symbol therefore has upper box density
at least 1/212. Its independence and period contradict OneSix.md.

This argument uses the prefix data of pairphase.log and the
other finite checks previously recorded. It does not run a new
enumeration or impose a period on the original coloring.
