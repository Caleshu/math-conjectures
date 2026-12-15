# One run of three in 108 occupied phases

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use H=C213, the units of 101, the published map h and the centered
labels a_i=t_i−t_85 from Phase107.md. Suppose S has 108 phases, its
complement has no consecutive pair and it has a run of exactly
three occupied phases. Then the induced subgraph needs 108 colors.
As in the previous notes the coloring may be arbitrary inside the
occupied phases.

Translate so that the triple is 0,1,2. There are exactly three edges
of consecutive occupied phases, since 108−105=3. Thus one further
pair c,c+1 occurs and all other occupied phases are isolated.
Here c is even and 4≤c≤210, by alternation on either side of the
pair. Put E={0,1,c}. Use subscripts for indicator entries on H.
Let M=ker h.

## Integer equations and the prime-power tests

Suppose 107 colors suffice. Every full row (base j outside E) of
both forward and reverse cliques gives an equation R(T)f=1 for
each single color, using its 108 indicators on cosets of M.
The label offsets in these rows are r_i=(h(i)−101)/101 for the
forward rows and 1−r_i for the reverse rows. Each row contains
all occupied phases except one boundary phase. Here a boundary
phase means any occupied phase other than 1. Each of the 107
boundary phases is omitted by some row. At augmentation the
107 distinct equations therefore say that the sum of coordinates
less one boundary entry equals one.

The constant vector concentrated at phase 1 is an integral solution.
After subtracting it we have homogeneous equations and can apply
PrimeDensity.md to each component. At augmentation and over every
field the matrix has rank 107, with null vector W on the occupied
phases given by

    W=S−107 δ_1,

that is, value 1 on every boundary phase and −106 at phase 1.
We extend W by zero elsewhere. The sum of all entries is one.

We show that every nontrivial prime-power character at which R
drops below column rank 108 has order two, with its restriction
to M prescribed by b modulo two as in Phase106.md. Then the means
of all boundary indicators have denominators dividing two, because
PrimeDensity.md applies at all primes to the maximal minors. In
particular each such mean is either zero or at least 1/2. But all
107 boundary means for a fixed color agree by the full rows and are
at most 1/106 by nonnegativity. All must vanish, impossible on
summing over colors.

## The first-order calculation

Take an exact p^k-th order character of M, p^k>1, at which there
is a null vector. Write ζ for a primitive p^k-th root and π=ζ−1.
Localize Z[ζ] at (π), whose residue field is F_p. A null vector
can be normalized to have one chosen boundary entry one and to
reduce to W. This follows by solving 107 independent pivot equations
whose minor after deleting that column is invertible modulo π.
If the character is ζ raised to exponents, let λ:M→F_p be those
exponents reduced modulo p, which is nonzero by exactness of order.

Write the null vector as W+πv modulo π² using the integral W. The
constant term cancels exactly because R(1)W=0 over the integers.
After dividing by π, the first-order equation of a row has the
augmented sum of v and the sum of λ on its offsets weighted by W.
This works even for p^k=2. No splitting of M in the lattice is
presumed at the primes 3 or 71.

Let i' be the reflected label with r_(i')=1−r_i. Define the array

    L_(r_i)=λ(a_i+a_(i')),      L_0=L_1=0.

The argument is legal since these pair sums lie in M. Subtracting
forward and reverse equations cancels all coset-origin choices
and gives D_j=0 off E for

    D_j=Σ_r L_r W_(j+r).

Use arrays as polynomials in z modulo z^213−1 over F_p. Write a bar
for z↦1/z, J for the ones array and A=J−1−z. We have

    D=bar(L) W,    F=(1+z^(−1))W−J=−106(1+z)+z^c,
    bar(A)W=−F.

Since L_r=L_(1−r) this gives D bar(F)=bar(D) F. The six ordered
nonzero differences on E are distinct. Indeed a repetition would
make 0,1,c an arithmetic progression, requiring c to be 2,212
or 107. Comparing coefficients at differences involving c, where
F_c=1, gives D=d F. Put K=L+d A. Then bar(K)W=0, K(1)=0 and
K=z bar(K). Multiplying by 1+z^(−1) and conjugating gives

    K(z^c−106(1+z))=0,     K(z^(−c)−106(1+z^(−1)))=0.

Consequently K=106²(2+z+z^(−1))K. If 106 vanishes in the field
this forces K=0. Otherwise this two-sided recurrence and the two
consecutive zeros K_0=K_1=0 also give K=0. At offset 107, the
self-paired label 85 has a_85=0. Thus d=0 and L=0.

The quotient calculation in Phase106.md now applies on M itself.
Modulo the subgroup of all these pair sums, M is infinite cyclic
with coordinate b. This follows there from Lattice/D=C213 × Z
with h the first projection. Thus λ is a nonzero multiple of b
modulo p. It extends to the whole lattice regardless of p. After
scaling, the label values B_r=b(a_i) at offsets r_i are

    B_38=B_154=1,      B_60=B_176=−1,       all others zero.

Comparing the forward first-order equations omitting the same
isolated phase s now gives

    α_(s−1)=α_s,    α_j=Σ_r B_r W_(j+r).                     (1)

In detail, the base-origin term has coefficient the sum of W on
the full row, zero. The input-origin terms agree because precisely
the same occupied phases occur.

## Excluding odd primes

Write α^0 for the array in (1) with S in place of W. Its integer
support has size at least 44 by the interval argument at the end
of Phase107.md. Indeed the intervals corresponding to 0 and 1
overlap. For clarity the symmetric difference V of the three
length-22 intervals satisfies

    |supp α^0| ≥ 2|V|−2|V∩(V−116)|.

If just one pair overlaps their starts differ by one, |V|=24 and
the intersection size is at most two. If at least two pairs
overlap all starts lie in a span of at most 42, |V|≥22 and the
intersection is empty. The entries of α^0 have magnitude at most
two, so the bound holds in any odd characteristic.

There are 103 isolated phases, leaving seven rows outside their
disjoint pairs. At most four rows change when replacing S by W,
so at most eight rows of paired equations are affected. Also

    α^0_(s−1)+α^0_s=Σ_r B_r E_(s−1+r)

can be nonzero at no more than 12 choices of s. Outside these
exceptions (1) makes both entries zero in odd characteristic.
This gives support at most 7+8+24=39, a contradiction. Hence
p=2 is necessary.

## The second-order calculation at two

Suppose the character has order 2^k≥4. Then 2 belongs to (π²).
Since [Lattice:M]=213 is odd, extend the character to the whole
lattice with the same order. The order expansion at label a_i is

    1 + π B_r + π² (binom(B_r,2)+μ(a_i))    modulo π³,

for some additive μ to F2, where r=r_i. In fact the first-order
map agrees with b modulo two on the whole lattice. In the exponents
of ζ subtract b and divide by two, reducing modulo two to obtain
μ. In the expansion the extra 2π terms vanish modulo π³. Integer
entries of W are retained in the constant term, so this calculation
also works at order four. The chosen coset origins can be removed
by row and column character factors, since the character extends.
Renormalize the null vector as W+πv+π²u modulo π³.

The reverse rows use −B_(1−r)=B_r. Thus at second order the v
terms and the binomial terms agree in the two rows. Subtracting
gives precisely the earlier L-array equation with μ restricted
to M in place of λ. Hence μ on M is a multiple of b modulo two,
allowing the zero multiple, and the same holds on the whole lattice.

All following calculations are over F2. The reduction of W is the
indicator of the boundary set alone. Index those phases as

    w_i=c+1+2i  (modulo 213),    0≤i≤106,

with w_106=c. They alternate except for c,c+1. Let
D0={19,30,77,88}, so that 2D0 is the support of B. The first-order
equations give

    v_(w_i)=C+α_(w_i),       C=Σ_(s in S) v_s.

For this identity use the full row at w_i or w_i−1, which agree
on α even at the endpoints since
α_(s−1)+α_s=Σ_r B_r [s−1+r=c]. For each even shift r=2t
in the support, c+1−r is outside the boundary set. Also
w_i+2t belongs to the boundary set exactly when i+t≤106.
Consequently α_(w_i) equals the parity of the number of t in D0
with i+t≤106. Its ones occur at

    i=19,...,29   and   i=77,...,87.

There are 22 such indices, so the equation for C implies v_1=0.
We may set C=0 by adding a multiple of W to v, equivalently rescaling
the null vector by a unit congruent to one modulo π.

Compare the second-order forward rows omitting the same isolated
phase s=w_i. The u terms cancel. The contributions from binom(B_r,2)
and μ are zero in the difference since each is supported on 2D0
and W_(s−1+r)+W_(s+r)=1+[s−1+r=c]. Here the bracket is zero and
the sum of each of those coefficient lists is even. Thus

    Σ_(t∈D0) (v_(s−1+2t)+v_(s+2t))=0.

Write V_i=v_(w_i) as a cyclic sequence modulo 107. In each summand
the value is V_(i+t mod 107). Indeed for i+t≤106 it comes from
s+2t, and otherwise from s−1+2t, with v_1=0 available when an
unoccupied boundary position is the interior phase. Therefore
U_i=Σ_(t∈D0) V_(i+t) is zero except possibly on the four nonisolated
boundary phases.

But V_i+V_(i+1)=Σ_(t∈D0) [i+t=106] modulo 107 in the index.
Applying the shift sum again in characteristic two cancels all
cross-terms and gives

    U_i+U_(i+1)=Σ_(t∈D0) [i+2t=106].

Its four jumps occur at 37,46,59,68. The alternating arcs have
lengths 9,13,9,76, so U has at least 18 ones. This contradicts the
bound four. Thus only the order-two character induced by b remains,
as was required for the mean argument. This proves the claimed
chromatic number.

The last 108-phase arrangement, with one run of four and no other
adjacent occupied pair, has two interior coordinates. It is outside
the rank-one kernel argument in this note.
