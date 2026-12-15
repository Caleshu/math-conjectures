# A run of four and completion of the 108-phase theorem

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

For every 108-element subset S of the phases of the published map
h, the induced subgraph needs exactly 108 colors. This file proves
the remaining case of a run of four. Use Phase107.md for no runs of
three or more, Phase107period.md for its equally spaced exception,
and PhaseTriple.md for one run of three. Those files use
PrimeFrequency.md, PrimeDensity.md, Phase106.md and the elementary
carry table in Reflection71.md.

Indeed, in units of 101 two consecutive unoccupied phases give
a clique of size 108. Otherwise the number of consecutive occupied
pairs is exactly three. The possibilities for the lengths above
one of the occupied runs are (2,2,2), (3,2) and (4).
The upper bound always holds using the original phase itself.

## Equations for a run of four

Translate to make the run 0,1,2,3. Thus S consists of 0,2 and all
odd indices from 1 to 211. The exceptional rows are E={0,1,2}.
The two interior phases are 1 and 2. As in PhaseTriple.md, if a
107-coloring exists then on M=ker h each color has indicator column
f satisfying R(T)f=1 for all forward and reverse full rows. Each
full row contains all occupied phases except one of the 106 boundary
phases, and each boundary phase is omitted somewhere. The augmented
matrix has rank 106 over every field. Either interior phase by itself
gives a constant integral solution.

We prove that at any nontrivial prime-power character of M the
matrix has column rank 108, except possibly at b modulo two from
Phase106.md. The mean argument of PhaseTriple.md then applies.
In fact subtract the constant solution to homogenize and use
PrimeDensity.md on the maximal minors. Each boundary mean for
a fixed color has denominator dividing two and they all agree.
They are at most 1/105, hence zero, which is impossible for every
color at once.

## First order and reflection

Suppose a nontrivial p-power character gives a nonzero null vector.
Use π=ζ−1 for a primitive root of the character order as in
PhaseTriple.md. Scale the vector over the local cyclotomic field
so every coordinate is integral at π and some coordinate is a unit.
For example the norm of 1−ζ is p and p is a unit times
(1−ζ)^φ, φ the degree, so the powers of π give the local valuation.
Equivalently use a vector of cyclotomic integers and divide out
common powers of π until at least one entry has nonzero reduction.
The nonzero reduced vector W has common boundary entry t and
entries u,v on 1,2 satisfying u+v=−105t. It lifts to integers
obeying that exact relation, so the constant term can be canceled
exactly in all expansions. Extend W by zero off S.

Let λ:M→F_p be given by the character exponents modulo p, nonzero
by exactness of order. Put L_(r_i)=λ(a_i+a_(i')) as before, using
r_i=(h(i)−101)/101, a_i=t_i−t_85, r_(i')=1−r_i. We have
L_0=L_1=L_107=0 and L_r=L_(1−r). The first-order subtraction
of forward and reverse rows, valid without any extension of λ,
gives D_j=Σ_r L_r W_(j+r) supported on E. We prove L=0.

If t=0, the two interior values are nonzero opposites. Thus the
equations off E give L_(1−j)=L_(2−j) for j=3 through 212. This
makes L constant on indices 2 through 212, hence zero by L_107=0.

If t≠0 normalize it to one. Using bar for inversion and J for the
ones array as in PhaseTriple.md, we have W(1)=1 and

    D=bar(L) W,
    F=(1+z^(−1))W−J=u−106z+v z²,
    bar(A)W=−F,     A=J−1−z,
    D bar(F)=bar(D) F.

First suppose u≠v. Writing D=d0+d1 z+d2 z², comparison at
distance two gives d0 v=d2 u, so (d0,d2) is proportional to (u,v).
At distance one the equation then fixes d1 with the same factor
since u≠v. Thus D=d F. As before K=L+d A satisfies K W=K bar(W)=0
and K(1)=0. Hence K annihilates F and z² bar(F). Subtract to get
K(1−z²)=0, making K a constant array since 213 is odd. Its holes
make it zero, and L_107=0 gives d=0.

Now suppose u=v=σ. The characteristic is odd, since u+v=−105.
Write T0=Σ L_r. For ordinary indices 3≤r≤211, adding two consecutive
full-row equations gives

    σ(L_(r−1)+L_(r+1))−106 L_r = −T0.                        (1)

In fact take rows j and j+1 with r=1−j. If σ=0 the odd characteristic
divides 105, so 106 is invertible and L is constant on this interval.
The center gives zero and then T0=0, forcing L_2=L_212=0 too.

For σ≠0, use the three equalities

    L_212=L_115,       L_153=L_56,       L_56=L_172.           (2)

These come from the reflected label pairs (1,114) and (2,57),
and the three pairs (32,112), (64,56), (128,28), respectively.
Each chain has a fixed pair sum before applying λ. Phase h has
offset 116h−1 modulo 213.

Reindex by n=r−107, for −105≤n≤105. The sequence is symmetric.
Over an algebraic closure the characteristic equation of (1)
is σ(q+1/q)=106. The value −1 is impossible since −2σ=105.
For distinct roots and q≠1 the solution is a constant plus
a multiple of q^n+q^(−n), by symmetry. If this multiple is nonzero,
equality at n,m requires q^(n−m)=1 or q^(n+m)=1. Hence the order
would have to divide one integer in each of the pairs

    (97,113),       (97,5),       (116,14).

No integer greater than one does so. In the repeated-root case
q=1, the sequence is a constant plus a multiple of n² by (1)
and odd characteristic. If the multiple were nonzero, the
characteristic would have to divide one member in each of the
same three pairs. Again this is impossible. Thus L is constant
on 2 through 212 and zero at the center. This proves L=0
in all cases.

## Only the prime two remains

The quotient calculation in Phase106.md gives λ proportional to b
on M. Normalize the coefficient to one. Use B_r=b(a_i) at offsets
r_i with B_38=B_154=1, B_60=B_176=−1 and the rest zero.
On each isolated occupied phase s=5,7,...,211 the first-order
forward equations omitting s require

    Σ_r B_r (W_(s−1+r)−W_(s+r))=0.                           (3)

The coset origins cancel exactly as in PhaseTriple.md.

If t=0 take s=39. The term r=176 sees u−v=2u and the others
vanish. If t=1 take s=41. For r=176 the difference of entries
is 1, as s+r=4 modulo 213. For the other three offsets the
difference is −1. These give −2 after weighting. Thus (3) is
impossible in odd characteristic.

## No character of order four or higher

As in PhaseTriple.md, at a character of order 2^k≥4 extend to
the whole lattice and remove the coset-origin factors. Expand
the vector as W+πV+π²U modulo π³ and the label terms as

    1+π B_r+π²(binomial(B_r,2)+μ(a_i)),

where μ is additive to F2. Because 2 is divisible by π², all
first-order and second-order coefficients after the exact
constant cancellation use only reductions modulo two. In the
forward and reverse equations the B terms and binomial terms
agree. Thus the preceding reflection calculation applies with μ
in place of λ, proving μ is a multiple of b modulo two on M and
then on the whole lattice.

Over F2 the possible W form a plane with basis W^0 and W^2.
Here W^c is the indicator of the 107-element list

    w_i^c=c+1+2i   (modulo 213),   0≤i≤106.

These are the occupied set with phase 2 deleted for c=0 or phase
1 deleted for c=2. Each list alternates except at c,c+1. Write
W=a W^0+d W^2 with (a,d)≠(0,0). With D0={19,30,77,88}, define
a binary vector V^c by giving it value one on w_i^c for

    i=19,...,29    or    i=77,...,87,

and zero elsewhere. The first-order equations for W^c have
V^c as a solution. Indeed its coordinate sum vanishes and
Σ_r B_r W^c_(w_i^c+r) counts modulo two the t in D0 with i+t≤106.
The same sum with base w_i^c−1 agrees, as verified for an alternating
list in PhaseTriple.md. Every boundary omission uses one of those
two bases. Thus V=a V^0+d V^2 up to addition of a vector in the
plane spanned by W^0,W^2. That addition makes no difference when
comparing second-order equations for paired rows, since (3) holds
for both basis vectors modulo two by the same alternating-list rule.

For each isolated s=5,7,...,211 the second-order difference for
rows s−1,s cancels the U terms. The binomial and μ contributions
also cancel for each W^c. In fact the relevant pair sum of W^c at
offset r is 1+[s−1+r=c]. For the four even offsets the bracket
vanishes, since c+1−r lies outside the list W^c while s lies
inside. The two coefficient arrays both have even total.

It remains to compute the V terms. Write V_i for the binary sequence
of the two displayed intervals modulo 107 and define

    Z_i=Σ_(t∈D0) V_(i+t)    in F2.

For s=w_i^c, the difference contributed by V^c is Z_i: the two
positions s−1+2t,s+2t supply precisely V_(i+t mod 107), with the
first position supplying it after wrap and the second before wrap.
Now s=w_i^0=w_(i−1)^2 for i=2 through 105. We must therefore have

    a Z_i+d Z_(i−1)=0     for i=2,...,105.

But Z_i+Z_(i+1)=Σ_(t∈D0)[i+2t=106], since the first difference
of V has impulses at 106−t and the double shift sum cancels
cross-terms in F2. Thus Z changes at 37,46,59,68 and has at least
18 ones. A single shift cannot vanish on the indicated interval,
and the sum of the two shifts has changes of value detectable at
38,47,60,69 inside the interval. This rules out every nonzero pair
(a,d), as required.

We have proved the prime-power rank assertion. The mean argument
therefore finishes the run of four and the 108-phase theorem.
