# A 2-power character test with only the missing group prescribed

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Suppose that the group of the forward missing color is given by a
surjection h:L→F53, with four colors per group. Assume the case
c=3,d=2 in Hole53.md. No assumption is made on the residual symbols
or on any period of the ordinary coloring. After a translation limit,
normalize the labels and colors as below. Write T_j for the labels
in phase j, indices written from 0 through 52. There are three
labels in even phases and five in odd phases.

For a character χ of L of 2-power order put

    B_j(χ)=Σ_(t in T_j) χ(t).

Let X be the set of these characters with B_j=B_0 ρ^j for a fixed
ρ depending on χ, all j=0,...,52. All B_j are nonzero. We prove

* There is a nontrivial member of X with ρ=1.
* There are members of X with ρ≠1. In fact any integral Laurent
  polynomial Q vanishing at all members with ρ≠1 has Q(1) divisible
  by four. For a polynomial vanishing at all nontrivial members of X
  the required divisor is eight.
* In every case ρ lies in the image of χ. For each row j remove
  opposite pairs from the multiset of χ(t)ρ^(−j), t∈T_j. The same
  multiset of one or three roots remains at every j. In particular
  the normalized values have at least one root with multiplicity
  at least 53 across the rows.

These conditions do not exclude all h.

## Normalization and equations

By Hole53.md, scale by the inverse difference of the two offsets
and subtract the first offset from all group labels. The ordinary
group now equals h(x)+s(x), s(x)∈{0,1}. Translate T by a constant
to restore the forward missing group to h(x). All such changes of
the label set and palette preserve the coloring tests. The row
sizes satisfy a_j+a_(j−1)=8 except for 6 at j=0. The path of
ordinary edges implies the stated sizes three and five. The reverse
missing group is h(x)+1. Indeed for each group the two missing
indicators are related by P b_−=P* b_+ with P summing over T.
The proposed value works because a_j=a_(52−j). Phase convolution
is invertible as in Hole53.md, so the pointwise argument of
HolePalette.md proves the assertion.

Select one ordinary color in each group. Let f_i be the indicator
that C is selected and s=i. Let g be the indicator that the forward
missing color is selected. Write P_j for the sum of translations
by T_j and let U_i=8f_i−1. At each translate all four colors
of every nonexceptional group occur. For j=1,...,52 we get

    P_j U_0 + P_(j−1) U_1=0,
    P_(j−1)* U_0 + P_j* U_1=0.

For the reverse equation use the group at displacement 1−j from
the center. For the exceptional forward group we have

    P_0 U_0 + P_52 U_1 = −2(4g−1).                           (1)

Doing the forward computation for all four colors in a group
together gives P_j u=P_(j−1)u for u=(−1)^s. Indeed u is one on
offset zero and minus one on offset one, and the two row sizes
sum to eight. PrimeFrequency.md applied to u=2·1_(s=0)−1 gives
the first character asserted above. At least one of these
differences of operators has nonzero augmentation.

## A divisibility observation

If bounded integral U=af−b, for integral f and coprime positive
a,b, is killed by integral Laurent polynomials D_i, and Q vanishes
on their common 2-power character zeros, then the 2-part of a
divides Q(1). Here and below only finite lists are used.

Indeed repeat the finite dilations and the Vandermonde grouping
in PrimeFrequency.md for U and the D_i. The product F of cyclotomic
factors there for nondyadic within-block ratios has odd augmentation.
For every remaining complex torus zero z of the dilated equations,
z on the subgroup of within-block differences is a character of
2-power order. All of its 2-power extensions are common zeros of
the original D_i. They are Zariski dense in the set of all complex
extensions of this restriction, when the subgroup is saturated
in the lattice. In general one must take account of the odd parts
of the Smith indices as well. In a Smith basis with generators
m_j e_j of the subgroup, z(e_j) has finite order dividing m_j times
the dilation modulus. Include in F every factor Φ_d(T^(e_j)) for
these possible orders d that are not 2-powers, for each of the
finitely many possible block partitions. This still has odd
augmentation. At zeros surviving these extra factors the fixed
coordinates already have 2-power order. The other coordinates
are free, so Q vanishes there by the univariate polynomial root
bound applied in each free coordinate to all 2-power roots. Thus
FQ vanishes on every common torus zero. The Nullstellensatz yields
(FQ)^N U=0, and the bounded integer radical argument of HoleReverse.md
gives FQ U=0. Reduction modulo the 2-part of a proves the observation.

Use the two-column coefficient matrix of the full-row equations.
All two-by-two minors kill each U_i. At 2-power characters each B_j
is nonzero because its length is odd. The minors vanish precisely
for the geometric sequences above with |ρ|=1, by comparing the
forward and reverse equations. The trivial character is not among
these common zeros. Thus the test with divisor eight follows.

Put W=P_0^53−P_1^53. The first forward equation and the remaining
ones imply

    P_0 P_j U_0=P_1 P_(j−1) U_0   (1≤j≤52).

Consequently P_0^52 times the left side of (1) equals W U_0.
If Q vanishes on the members with ρ≠1, then QW vanishes at all
2-power character zeros of the minors. The same proof as in the
divisibility observation yields F QW U_0=0 with F(1) odd. Hence
F Q P_0^52 kills 4g−1, giving 4|Q(1) since P_0(1)=3.

## The ratio is a root of unity

We include the detail that two-power character values alone do not
automatically make a ratio of their sums a root of unity. Let ζ
generate the image of χ, of order N. For the 27 even indices j
the triples giving B_j have the same squared modulus. If this
number is irrational, expand it in the power basis
1,ζ,...,ζ^(N/2−1). A nonzero nonconstant coefficient forces a common
oriented chord among all triples. In fact a positive coefficient
at ζ^r requires two terms with ratio ζ^r, and a negative one requires
ratio −ζ^r. This chord is not antipodal. Rotate each triple by
a power of ζ to put the chord at 1,v. The third point lies on the
unit circle and on a circle centered at −1−v≠0 of the prescribed
radius. There are at most two possibilities.

For rational squared modulus, antipodal triples have modulus one
and all B_j of this length are roots. For clarity, a triple with
all entries equal has squared modulus nine. With exactly two equal
and no antipodal terms, rationality requires the third to be
perpendicular to the repeated term, giving five. For three distinct
entries without antipodal terms, the three unordered chord pairs
contribute to the nonconstant coefficients in the same power basis.
Each nonperpendicular chord contributes two signed units on the
two positions indexed by r and N/2−r, with opposite signs. To
cancel, the nonperpendicular chords must occur in even number.
Hence at least one perpendicular chord occurs and the squared
modulus is three. Thus in the cases three or five the same common
chord argument works with v a primitive fourth root. Order two
has only the immediate antipodal and equal cases.

In every case two of the even B_j differ by multiplication by an
Nth root. Thus a nonzero power of ρ is a root of unity and so is
ρ. As ρ belongs to the field generated by ζ, its order divides N
by cyclotomic degrees. Finally division by ρ^j leaves identical
sums in every row. Comparing the same power basis shows the claimed
common multiset after removal of antipodal pairs. The shorter rows
give its size bound.

This is a necessary condition only. The 2-power character tests
do not make the ordinary coloring periodic or determine the
missing residual color.
