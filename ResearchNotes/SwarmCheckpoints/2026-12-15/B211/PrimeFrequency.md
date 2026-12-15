# Forcing a prime-power frequency from bounded integer functions

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let M be a free abelian group of finite rank and let T^u denote
translation by u. Suppose a bounded integer function f on M and
integers s,b satisfy

    P_i(T)(s f−b)=0

for a finite list of integral Laurent polynomials P_i in these
translations. Let p be a prime dividing s and not b. Then the P_i
have a common zero on a character of p-power order (including one).
If any P_i has nonzero augmentation P_i(1) over the integers the
character is nontrivial. All equations are pointwise on M.

## Proof

Write g=s f−b. Choose an integer C larger than p and larger than
‖g‖∞ times the sum of absolute coefficients of each P_i. For every
prime ℓ>C the operator P_i(T^ℓ) equals P_i(T)^ℓ modulo ℓ, so applying
it to g gives zero modulo ℓ. By the bound on the integer result it
is exactly zero. The same reasoning applies after every such dilation.
Let L be the product of primes through C. Then P_i(T^(1+jL)) kills g
for every integer j≥0, since all prime factors of 1+jL exceed C.

Let r bound the numbers of monomials in the P_i, and consider any
common complex zero z in the algebraic torus of these dilates for
0≤j<r. View z as a homomorphism M→C*. Group the monomials z^u of
each P_i by equal values of (z^u)^L. The Vandermonde equations from
the dilates imply that in each block the sum of coefficients times
z^u vanishes separately. If all ratios within each such block are
of p-power order, the restriction of z to the subgroup generated
by these within-block differences has p-power order. Extend this
restriction to a character of p-power order of M by a Smith basis,
taking roots of p-power order of the assigned values. This is
possible for any root degree, by inverting the prime-to-p part
on the group of p-power roots of unity. Each block retains its zero
sum, giving a common zero of the original P_i as claimed.

Otherwise, some within-block ratio has order d dividing L which
is not a power of p. Consider the finite product F of the factors

    Φ_d(T^(u−v))

over all differences of distinct monomials of each polynomial and
all these d. This product has F(1) prime to p, since Φ_d(1) is a
prime q≠p for a power of q and is one for d with multiple prime
factors. The empty product is one.

If there is no common p-power zero then every torus zero of the
finite system of dilates is a zero of F. By the Nullstellensatz
for Laurent polynomials, some F^N lies in their ideal over C. One
can equivalently introduce inverse variables and the relations
T_j T'_j=1. Thus F(T)^N g=0 pointwise. This is impossible modulo p
since g is identically −b modulo p and F(1) is nonzero there.
This proves the assertion.

## Application to systems

Let R(T) be a matrix of integral Laurent polynomials with n columns.
Suppose a column f of n bounded integer functions satisfies
R(T)f=1, and R(1)e=s·1 for e the n-vector of ones. Every n-row
minor annihilates every component of g=s f−e by the adjugate identity.
If R(1) has column rank n over Q then for each prime p dividing s
there exists a nontrivial p-power character at which the rank drops.

If p is odd and R(1) over F_p has kernel spanned by e, there is a
nonzero homomorphism λ:M→F_p such that substituting

    T^u=1+ελ(u),     ε²=0,

permits a solution e+εv to R(T)(e+εv)=0. To see this, write the
p-power character as ζ raised to integral exponents for a primitive
p^a-th root ζ of its exact order. At least one generator has exponent
prime to p. Set one coordinate of the null vector equal to one and
solve n−1 independent pivot equations. The pivot minor removing
that column may be taken nonzero modulo p at augmentation since the
kernel there is spanned by e. Thus its value is a unit modulo ζ−1,
and reduction of the solution sends it to e. There is a ring map
from Z[ζ] to F_p[ε]/(ε²) sending ζ to 1+ε since Φ_(p^a) modulo p
is (X−1)^(p^(a−1)(p−1)). This map allows the pivot denominators.
The reduced exponents define the required nonzero λ.

The proof gives existence of a p-power frequency in the algebraic
zero set. It makes no periodicity assertion about f.
