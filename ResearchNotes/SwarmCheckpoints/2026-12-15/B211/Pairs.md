# Arbitrary binary residual functions are impossible for additive 106 columns

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Suppose a palette of 212 colors can be partitioned into 106 pairs with
the pair index of the coloring given by an additive map Y:L→C106.
Inside a pair allow an entirely arbitrary bit b:L→C2. If Y(t)=Y(u) for
different inputs, b(x+t−u)=b(x)+1 for every x. Thus each Y column contains
at most two input labels. For D the set of these pair differences and
M=⟨D⟩, there is a homomorphism β:M→C2 sending every d in D to 1.
Indeed any integer relation of odd coefficient sum would force a bit
to equal its complement by composing translations.

Conversely, such a β extends after division by two to a character
λ:L→R/Z with values of power-of-two order. In a Smith basis solve for
each basis character by taking a root of 0 or 1/2 in the dyadic subgroup,
which is divisible. Set λ=0 in free complementary directions. The coloring
(Y(x), floor(2λ(x))) is then proper, with λ represented in [0,1).

Normalize C106=C53 × C2 so that the C53 coordinate at t(2) is one.
It cannot be zero since the eight powers of 2 would otherwise have at
most four colors. Both parities at 2 are tried. For each prefix of the
primes, pairphase.cpp inserts all smooth labels with that largest prime.
The 106 columns have capacity two. On meeting a second point in a column,
insert the exponent difference as an integer row with right-hand side 1
modulo 2. Differences of pairs with a common factor already occur after
cancellation and may be skipped. A triangular integer basis is kept by
the Euclidean algorithm, with the same row operations on the right-hand
sides. A zero row with nonzero right-hand side is impossible. All stored
entries are bounded by 10^9 and products and differences use signed
64-bit temporaries. An OVERFLOW exit invalidates the run.

An additional necessary test uses SixAxes.md. If there are pivots in
positions zero through five, their six triangular rows generate a subgroup
N of the six-prime lattice L0. Its index is the absolute product of those
pivots. Consider the character pair (Y,λ) restricted to L0 in any
extension. On N it takes at most two values as Y vanishes there and
λ is 0 or 1/2. The 2-part of its image order therefore divides twice
the 2-part of [L0:N]. The odd part divides 53 since λ is dyadic.
When the sum of 2-adic pivot valuations is at most one this gives a
period quotient on the first six axes of order at most 212, already
excluded. This test does not assume the original bit b is periodic.
It uses the existence of the separate character construction above.

After prime 13 only interchangeable blocks of equal size are sorted.
Equal first weights remain allowed if the bit can distinguish them.
No branch assigns all primes through 23. See pairphase.log and run

    clang++ -O3 -std=c++17 pairphase.cpp -o pairphase
    ./pairphase 0 0 53 27 60
    ./pairphase 1 0 53 27 60

Require DONE with passes=0 both times. The last parameter is a CPU cap.
An arbitrary 212-coloring need not have the pair partition assumed here.
