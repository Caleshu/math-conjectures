# The least marked prime must be 5 or 7

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue FiberArith.md. Both larger possibilities q=11,13 are
impossible, whether |P| is 105 or 106.

## The case q=13 via ratios

Use fractions n/m with

    n in {1,...,12,14,15,16},    m in {1,...,12},    gcd(n,m)=1.

For these numerators in order the counts are

    12,6,8,6,10,4,11,6,8,5,11,4,5,6,6,

summing to 108. All primes involved are at most 11 and each
cross product of a numerator and a denominator is at most 192.
Thus their exponent differences t_n−t_m are a clique of size
108 whose h-values all have J=0 and hence at most 53 possibilities.
Some three have the same h. Translate these three into the zero
fiber to contradict its two colors.

In particular the clique on the first five prime axes alone
already exceeds 106, regardless of the two-color hypothesis.

## The case q=11 via a copied block

Here c=19. Among primes at most 23 the only possible w-prime is
23 itself. If it is absent the result of FiberRigid.md applies.
Otherwise use the projected columns (A,Y) on the prime axes
through 19. They contain at most two labels and duplicates have
a well-defined sign character on their differences.

Assign 23 exactly the same column as 11. Its block consists
of 23n for n=1,...,9. These labels now pair with 11n, all with
J=v, and there were no other occupants of those columns since
the row J=v has no duplicates and w was absent. Distinct n give
distinct columns. The only new duplicate difference up to sign
is t_23−t_11. It can be assigned negative sign, as it has a new
coordinate.

This is thus a prefix passing all insertion tests through prime
23 in the two computations of Pairs.md. The index test is still
impossible by the argument of FiberRigid.md. Indeed if the
subgroup of pair differences meets the six small axes in finite
index with 2-adic valuation at most one, its intersection has
odd index inside the kernel of (A,Y) there. The sign character
extends to this kernel. On the four axes through 7 the resulting
quotient of index at most 106 distinguishes all 68 smooth labels,
contrary to counting or smooth106 in period.py. Thus this prefix
would not be cut and contradicts the logged absence of any
uncut prefix through 23.
