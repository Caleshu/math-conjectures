# An arbitrary transitive palette action over a 210-residue phase

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Let h:L→C210 be any additive phase assigning the labels T
of 1,...,211 all 210 values with one repetition. No proper 212-coloring
is equivariant under a transitive action of ker h on the colors.
Equivariance means that each translation by k∈ker h acts on colors
by a permutation independent of the starting point.

This includes cases where the action does not extend to an action of
the full lattice on the colors, so the reduction to b+F(h) alone is
insufficient. No action is assumed to exist for a general coloring.
Skew210.md gives an independent and shorter treatment of the split case.

## Passage to a finite group

The image of ker h acts faithfully, transitively and abelianly, hence
regularly. Quotient L by the kernel of that action. We obtain a finite
abelian group G with an epimorphism to H=C210 whose kernel K has order
212. Every color class in G, in particular a fixed class U, meets each
H-fiber once. The image A of T has 211 distinct members and the sum
A+U has unique representations. The same holds for −A+U.

If G splits as K × H use Skew210.md. In general write

    G = D × C105 × C53,    |D|=8,

where the projection to H is the parity character π:D→C2 paired with
the C105 coordinate. Indeed 210 and 212 have only one common factor
two, and we can identify H with C2 × C105. If D has an involution of
parity one then the extension splits. Otherwise D is C4 × C2 with
π the parity of the first factor, or D=C8 with its parity.

Translate A so its repeated H position is zero. Each H-fiber has
exactly 211 elements of A+U and likewise of −A+U, counted once.
Let V,V' be the holes, one point per fiber. Write s=Σ A, σ=Σ U
as sums in G, and κ=Σ K. For a fiber containing u∈U the sum of its
212 elements is κ+212u. The 211 sums in A+U inside it use every
member of U once and u a second time. Thus, with c=κ−s−σ,

    V = c+211U,          V' = c+2s+211U.                      (1)

Here c∈K since the projection of each of s,σ is the sum of H and
twice this element is zero. Multiplication by 211 is an involution
on G since 211²−1=44520=|G|.

Write A(ξ), U(ξ) for unnormalized character sums. For ξ nontrivial
with U(ξ) nonzero the packing and its reverse give

    A(ξ) U(ξ) = −ξ(c) U(ξ^211),
    conjugate(A(ξ)) U(ξ) = −ξ(c+2s) U(ξ^211).

The first identity at ξ^211 also ensures U(ξ^211)≠0. Therefore

    A(ξ) A(ξ^211) = 1,     ξ(s) A(ξ) is real.                (2)

For the first identity use 212c=0. For the second use
conjugate(A(ξ))=ξ(2s) A(ξ). At a nontrivial pure C53 character
the U sum cannot vanish since 53 does not divide 210. Thus the
C53 coordinates Y_i of A occur four times each except one three-list,
as in Skew210.md by Parseval. Translate in C53 to put this three-list
at zero, giving s_53=0. Also s_105=0 and π(s_D)=1.

## Characters of order dividing four

For a nontrivial character η of D of order two or four with U(η)≠0,
put M=A(η), a_j=conjugate(M) Σ_(Y_i=j) η(d_i), where d_i∈D are the
coordinates of A. Then M is a Gaussian unit and the proof of (3) in
Skew210.md applies:

    E_η=Σ_j |a_j|² is 1 or 421.                               (3)

To check the transfer of that proof, in (2) use ξ=(η,χ,ψ).
The power 211 sends ξ to (conjugate η,χ,conjugate ψ).
Hence A(η,χ,ψ) times the conjugate of A(η,conjugate χ,ψ) equals one
at all contributing frequencies. The ratio of the conjugate of
A(η,χ,ψ) to itself is η(2s_D), independent of χ,ψ, even when the
constant D coordinate includes the centering translation. For the
exceptional congruence step each residue class mod r=3,5,7 of the
105-coordinate contains 210/r members of U. These are exactly the
facts used in that argument. In particular E_η=1 for a sign, and
also for an order-four character if every full list has an even
number of real phases.

Suppose D=C4 × C2. Let η be I raised to the first coordinate.
Choose a sign λ of the second coordinate, optionally multiplied by
the parity sign of the first, such that U(λ)≠0. This is possible
because the 105 terms in each parity group have nonzero sign sum.
Both U(η),U(ηλ) are nonzero, by odd numbers of real and imaginary
terms. The λ signs balance on every four-list and have sum ±1 on
the three-list. As in Skew210.md, summing the energies for η and ηλ
gives at most 842. On each full list split the η-sum into the two
λ buckets. To achieve the maximum each bucket has two identical
phases, forcing an even number of real terms. If either energy is
one, cancellation in each full list forces this parity as well.
Consequently both energies are one by (3).

Hence on every four-list each λ bucket is an antipodal pair of η
phases. On the exceptional list one bucket is an antipodal pair and
the other a singleton, by the same two-unit calculation as in the
last case of Skew210.md. The λ bit and the upper bit of the C4
coordinate separate all these lists under every base translation.
This contradicts Fourier.md with the additive index Y. Translation
of the labels by a fixed element does not affect the argument, since
the rule on D works at every base position.

## The C8 extension

Use θ=exp(2πI/8), with I the imaginary unit. The character η(d)=θ^d
has U(η)≠0. Its sum has the form z+θz' with z,z' Gaussian sums of
105 units each. Neither is zero and 1,θ are independent over Q(I).
The same oddness gives U(η²)≠0. Put c0=s_D in C8, which is odd,
and center the label exponents by replacing d_i by e_i=d_i+c0.
This last change is only for weighted sums. Thus a label of even
e_i has odd original phase parity, and conversely.

### If all nontrivial C53 frequencies contribute at η

Assume U(η,1,ψ)≠0 for every nontrivial ψ. In the group ring on C53
write

    P(X)=Σ θ^(e_i) X^(Y_i)=α(X)+θ β(X),    X^53=1,

with α,β having Gaussian integer coefficients. By (2) the values
of P at all 53rd roots are real, including at 1. This gives the
coefficient symmetry of P under conjugation and inversion of X.

Let τ send θ to θ^5 while fixing the 53rd roots. Applying the first
part of (2) and the reality at the second character gives

    P(X) P^τ(X) = α(X)² − I β(X)² = −1.                      (4)

Indeed ξ=(η,1,ψ) has ξ^211=(η³,1,conjugate ψ).
Conjugating the centered sum at the latter character changes η³
to η^5 and ψ back to ψ. Centering multiplies the product by
θ^(4c0)=−1. This proves (4) at all 53rd roots and hence in the
group ring.

Reduce (4) modulo 2. Each Gaussian square reduces to 0 or 1 according
to the parity of its number of unit summands. The elements 1,I are
linearly independent over F2 in Z[I]/2. Doubling permutes the 53
positions. Thus each full list has an even number of both exponent
parities. It follows from (3) that E_(η²)=1, so the centered fourth-root
sums I^(e_i) cancel on every full list and sum to a unit on the
three-list. On a full list with two of each parity, the two within
each parity must be perpendicular eighth roots, i.e. the exponents
differ by two modulo four. If all four have the same parity the
fourth-root balance means two of each exponent class modulo four
in that parity.

Write R(X) for the indicator of the nonzero C53 positions with a
two-two parity split. On these positions α,β are both congruent to
1+I modulo 2. Elsewhere off zero they are even. At zero α_0 has an
odd number of terms by (4) modulo two, and by the coefficient symmetry
it is real. Also β_0 is divisible by 1+I. Thus

    α=α_0+2A_1+(1+I)R,        β=β_0+2B_1+(1+I)R,

where A_1,B_1 are integral with zero constant term. Substituting
modulo four in (4), the nonconstant coefficients give

    2(1+I)(α_0 R + R²) = 0 mod 4.

Consequently R(X)=R(X²) modulo two. As 2 has order 52 modulo 53,
either all nonzero lists split or none do. In both cases counting
the 105 labels of even e_i shows the three-list has one even and
two odd exponents. Thus α_0=±1 and β_0=±(1−I), using the coefficient
symmetry and fourth-root balance.

If all split, the coordinates e_i modulo four are distinct on each
list, including the three-list. This gives an additive injection of
order 212, impossible. Suppose none split. Then R=0, and since
α_0²−Iβ_0²=−1, (4) yields

    α_0 A_1 + A_1² − I β_0 B_1 − I B_1² = 0.

Modulo two write A_1=a+Ib, B_1=c+Id with binary coefficient functions
a,b,c,d on the 53 positions. At j≠0 the real and imaginary equations are

    a_j+(c_j+d_j)+(a_(j/2)+b_(j/2))=0,
    b_j+(c_j+d_j)+(c_(j/2)+d_(j/2))=0.

If any a_j+b_j or c_j+d_j is one, their sum at j is one since
the lists are monochromatic in exponent parity. Hence a_(2j)+b_(2j)
is one by adding the two equations. Iterating around the doubling orbit
forces all full lists to have even exponents, contradicting the counts.
Thus both sums vanish everywhere. The equations then give a=b=0.
The coefficients of A_1 have each component in {−1,0,1}, by
fourth-root balance and monochromatic parity. So A_1=0 exactly.

Now B_1(β_0+B_1)=0. At a primitive 53rd root this forces B_1 to
evaluate to zero or −β_0. By irreducibility over the Gaussian field
all its nonconstant coefficients are equal. Some vanish because
some full lists contain only even exponents. Thus B_1=0 as well.
Within each full list the four positions in its exponent parity
are therefore used once each. The three-list consists of one even
exponent and two odd ones, with the even root ±1 and the two odd
ones summing to ±θ(1−I). The two odd positions are symmetric about
0 or 4 in C8. Thus the only odd differences of that three-list are
one of the pairs {±1},{±3}. The other pair of odd steps occurs in no
within-list difference. Partition C8 into four pairs of that unused
step by alternating around the cycle. The corresponding coloring
together with Y is proper and has period quotient of order at most
424, excluded by Period.md.

### If some C53 frequency is absent at η

Now suppose U(η,1,ψ)=0 for some nontrivial ψ. In each parity separately,
the Gaussian sums over U with a given C53 coordinate are constant over
the 53 coordinates. This uses independence of 1,θ over the field of
Gaussian and 53rd roots, followed by cyclotomic irreducibility.
A parity group contains 105 elements. Thus its common Gaussian sum is
a unit, since its total is nonzero and the l1 norm of the common sum
is at most 105/53. In particular each of the 53 buckets of each parity
is nonempty, and each parity has at least one singleton bucket.

We claim U(η,χ,ψ)≠0 for every nontrivial character χ of C105 and
nontrivial ψ of C53. Otherwise the sums weighted by χ would again
be constant across the 53 positions in each parity, by coprimality
of the cyclotomic orders 8,105,53. For χ of order r=3,5,7, the same
coefficient comparison as in Skew210.md implies that within each
parity and each residue mod r the unweighted Gaussian totals are
multiples of 53. This is impossible since 105/r is odd and less than 53.
For any other nontrivial order m dividing 105, the singleton bucket
in a given parity shows that the Gaussian phase sequence of length
105 there has a character sum of modulus 53 at χ. The same holds
at all φ(m) conjugates fixing I, since that sum is 53 times a root
of unity. Even four such terms violate Parseval, as 4·53²>105².
Here φ(m)≥8. This proves the claim.

By (2) the centered θ-weighted A sum is consequently real at all
mixed nontrivial χ,ψ. Form the array on C105 × C53 which at position
(t,j) is the sum of θ^(e_i) on that position minus the conjugate of
the analogous sum at (−t,−j). Its mixed Fourier coefficients vanish,
so it is a sum of a function of t and a function of j. Every row
has support size at most six since the phases used all residues
once plus one repeat. Any two rows have a common zero, hence are
identical. Every column has support size at most eight since the
Y lists have size at most four, so the array vanishes.

Again the even and odd powers of θ separate over the Gaussian field.
Each phase h≠0 in C210 has just one label. Its opposite phase must
therefore have the opposite Y coordinate. In the uncentered
coordinates, if d is the repeated phase, there must be a constant y
such that

    Y(n)+Y(m)=2y  whenever h(n)+h(m)=2d and h(n)≠d.            (5)

The arithmetic check below rules this out.

## Arithmetic verification of (5)

Run

    clang++ -O3 -std=c++17 hsym2.cpp -o hsym2
    ./hsym2 1 30 10 19 35

Keep assertions enabled and increase the last CPU timeout if needed.
Require DONE 0. The file hsym2.log records the run. Also use the
small checks in Skew210.md, Fourier.md, Period.md and SixAxes.md.
For the separate classical discrete logarithm the 27-variable linear
test logrank.py already excludes (5). It uses only the 191 labels
other than the singleton primes and is independent of the search below.

The search does not assume a discrete logarithm. It assigns weights of
h on increasing primes and retains at most one collision, which cannot
be between two labels ≤105 because multiplying both by two would
produce a second collision. Powers of two require order at least seven,
so units of C210 allow h(2) to be a divisor from 1 through 30.
For h(3) take a minimum under the stabilizer of h(2). Equal-sized
cofactor blocks at primes ≥17 may be interchanged. The occupied sets
use bits 0 through 209, and rotated(r) gives candidate values x with
x+r occupied. Before an insertion the first-power cofactors alone
can already rule out a second collision or one between low labels.
The full insertion tests all labels, including repeated factors.

At depths 10,13,16,19 try the known duplicate d, or every possible d
if none is yet forced. Insert (5) into a homogeneous linear system
over F53 in the prime weights of Y and one variable for y.
An equation forcing Y(2)=0 is impossible by the eight powers of two
and the capacity of four. Reduce the exponent vectors of the assigned
labels by triangular elimination modulo the row span. Five identical
reduced vectors would likewise violate capacity. When h already has
a duplicate it is safe to test just one representative of that phase
in this capacity test. The final counts of assignments passing these
four checkpoints were 39,5,4,0. All these tests are necessary
consequences of (5).

This proves the transitive-action theorem only.
