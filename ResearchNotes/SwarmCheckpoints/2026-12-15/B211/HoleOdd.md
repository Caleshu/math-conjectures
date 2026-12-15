# A simultaneous odd-prime character for the two rows

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue HoleDouble.md. Let S be the 106 labels with distinct values
in a coset of H=C53 × K_0, cyclic of order 106. Each duplicate block B
in E consists of d labels at a single value, where d is an odd divisor
of 105 strictly between 1 and 105. For any prime l dividing d there
is a character χ of L of l-power order with these properties.

1. On each of the two K-values making up S, the value of χ on the
   labels is constant, possibly the same constant on both.
2. In every block B the sum of χ over its labels is zero.

Thus in each one of the two K-values of E a single χ value occurs
at most a fraction 1/l of the time. In particular the sum of the
two maximal multiplicities there is at most 105/l≤35.

## Proof

Translate the phases of S and the set of offsets D separately to
identify both with subsets of H. Denote the resulting positions
of s∈S by g_s, and the translated offset at x by V(x)∈D, using the
same letter for the translated set. The first claim on its multiset
of 53-coordinates in HoleDouble.md now holds up to translation.
Write f_v(x)=1_(V(x)=v) for v in H, extended by zero off D.
For each B we have

    Σ_(t∈B) f_v(x+t)=1     for v∈D.                            (1)

Also for every x the entries g_s+V(x+s), s∈S, use H once each.
Thus for every nontrivial character η of H,

    A_η(T) Σ_v η(v) f_v = 0,
    A_η(T)=Σ_(s∈S) η(g_s) T^s.

For q=53,106 form the Laurent polynomial R_q which is the product
of the A_η for all η of exact order q. Its coefficients are rational
integers since they are algebraic integers fixed by the cyclotomic
Galois group. Also R_q(1)=0 as g runs through the whole group.

There is a v_0 in D with a unique first coordinate among D, since
each of the 53 fibers of H has size two and d is odd. At least one
first coordinate is absent since d<53. We claim that both R_q(T)
kill f_(v_0). To see this for q=53, apply R_53 to the functions
f_v first. The resulting vector in v has all Fourier sums at
characters of order 53 zero. The sums in its 53 fibers are therefore
constant, hence zero by the absent coordinate. This gives the claim
at the singleton v_0. For q=106 apply the identical argument to
the differences instead of sums in the fibers, using the sign on
K_0. The order-106 characters are precisely the products of this
sign with the nontrivial order-53 characters.

Apply PrimeFrequency.md to the bounded integer function f_(v_0)
with parameters d,1 and prime l. The polynomials annihilating
d f_(v_0)−1 include R_53, R_106 and all the sums of translations
by B from (1). The latter have nonzero augmentation. The resulting
nontrivial l-power character χ therefore has property 2. One factor
of each R_q vanishes at it. Because l is prime to 106, cyclotomic
coprimality implies that all factors of that order vanish at χ.
Fourier inversion on H now makes the function g_s↦χ(s) depend
only on the K_0 coordinate, proving property 1.

Finally any vanishing sum of l-power roots is a multiset union of
cosets of the lth roots, with multiplicity. This follows by comparing
coefficients with the minimal polynomial Φ_(l^b) of a primitive root
of the order used. The count of any one value is at most d/l in a
block B. Summing the bounds proves the assertion for E.
