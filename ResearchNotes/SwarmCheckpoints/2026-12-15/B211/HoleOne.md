# One dense independent set with periodic holes

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let T be the exponent labels of 1,...,211 in L, and let P sum the
translations by T. Let f be the indicator of any independent set,
so P f and P* f are binary. Suppose f has upper density at least
1/212 along boxes of growing minimum side length.

**Theorem.** Neither 1−P f nor 1−P* f can have a subgroup of periods
of index at most 422. In particular a single equation

    P f = 1−1_(h=0)                                          (1)

is impossible for binary f and any surjection h onto a group of
order 212. There is no coloring hypothesis. This strengthens
Hole422.md, which assumed periodicity for the whole missing
assignment. It does not impose an upper bound on periods.

## Reduction to one phase

Reflect if needed. For a periodic hole set of index m with b positive
phases the proof of (2) in HolePalette.md with s=1 gives 211|m−b,
by summing f over representatives. The case b=0 is impossible by
the same proof with m=1. The frequency of f is (m−b)/(211m) on
all growing boxes by summing P f, so a=(m−b)/211 is positive.
If m≤422 then a=1, whence m≤212 by density and m≥212 by b>0.
This gives (1) after translation. Conversely (1) itself gives
independence and density 1/212. The theorem on a nonnegative
lattice follows as well by translating into its interior, using
a fixed residue of the translations and taking a pointwise limit.
For that assertion the limiting density is determined by (1) or
its periodic analogue through the same averaging on boxes.

Write G=C53 × K with |K|=4 and h=(Y,A_K). Let A be the histogram
of h(t) on T. By the phase averaging in HolePalette.md, if u_z
is the frequency of f conditional on h(x)=−z, then

    A*u=J−δ_0,       Σ u=1.                                   (2)

Here J is the all-ones vector on G and * denotes convolution.
All Fourier multipliers of A are nonzero by (2), so u is unique
and rational. By the argument on reverse events in HolePalette.md
the reverse hole is a binary phase function with just one positive
phase. In particular A has the reflection symmetry in HoleReverse.md.
Pass to a translation limit by ker h so f is supported on phases
−supp u. This is possible since every excluded phase has zero hit
frequency, simultaneously on every finite box after suitable
translation. All the preceding conclusions persist.

## Which histogram calculations apply

The following details identify where the proofs for a full coloring
require changes. No other color indicators may be assumed.

Project (2) to C53. The resulting vectors a and U satisfy
a*U=4J−δ_0. For each unit modulo 53 the integrality in (3) of
Hole53.md is obtained first on G by dilating the bounded rational
difference f−u_(−h(·)), then projecting. Choose a lift of the unit
that is one modulo four. Thus the integer vectors N,M of that note
satisfy

    a=c J+d N,   U=M/d,   ΣM=d,   N*M=(4−c)J−δ_0.

The case d=1 would put every hit on a single Y phase. OneClass.md
excludes this since the difference subgroup would have index
divisible by 53. The other small exclusions in Hole53.md use only
label arithmetic. This leaves exactly the list there. In particular
c=2 or 3.

In the case c=3,d=2 the argument in HoleTwo.md through its two
palette calculations uses only (2). It gives u supported at two
points, each of mass 1/2. The subgraph on the two corresponding
phases must then be bipartite. Indeed on each edge within these
phases the sum of f at the endpoints is at most one and its
average over ker h translations tends to one. Take a translation
limit as before to attain equality simultaneously on all those
edges. The indicator gives two colors, contrary to TwoFibers.md.
This replaces the use of BinaryShift.md at the end of HoleTwo.md.

For the other cases we need the nonvanishing step of HoleSign.md.
For each z∈G separately choose a base x_z with h(x_z)=−z, and set

    V(z)=Σ_(t∈T) f(x_z+53t).

By Frobenius modulo 53 in (1), V≡J−A^(*52) componentwise. Thus
the sums over K and the sums weighted by η in (2) of HoleSign.md
have the same residues as there. In particular if M_j=0 then
V(j,v)=0 for all v, since all the tested sites have first phase
−j. For a j with M_j=1, write n=(211−53c)/d. In the cases c=2
and c=3 with d=4 or 52 we have n odd below 53, and such a j exists
by the vector argument in HoleSign.md. The sum over K of V(j,v)
is congruent to n modulo 53. Its average, choosing bases separately
on the four phases, is

    211/d = n+53c/d < n+53.

Indeed the K shifts by the labels permute the four phases for
each fixed label. Hence for some choices the sum is exactly n.
This is the only point at which one otherwise would use the sum
over all ordinary colors. The weighted sum on that column cannot
vanish modulo 53 as n is odd and below 53. The absent column
argument in HoleSign.md proves the same unit condition on w_0
as before.

All further divisibilities of HoleSign.md follow directly from
(2) and the dilation of f above. The supplementary computation for
d=13,26 and the rest of HoleTriple.md likewise require only these
vector data. The histogram and probability conclusions of
HoleDouble.md up to the final paragraph about an actual coloring
also apply to (2).

## Extracting exact block tilings from a single indicator

For c=3 the resulting description, translating the K coordinates
of A and u oppositely, is as follows. Let H=C53 × {0}. There are
three full rows S_i with one label at each position of their
respective cosets of H, none of these cosets H itself. The remaining
row E consists of d-element blocks B each over a point of H.
For c=2 take H=C53 × K_0 of order 106 as in HoleDouble.md. There
is just one full row S outside H with one label per phase there,
and again E consists of d-element blocks B over points of H.
We may actually translate T and translate f in the opposite
argument so the chosen coordinates have these descriptions while
(1) remains true. More explicitly replacing T by T+v and f(x)
by f(x−v) shifts the label histogram by h(v) and the index of u
by −h(v).

In both cases D=supp u⊂H has size d, all entries 1/d. Adding D
to the set of block phases h(B) gives unique sums on H except
for zero, which is omitted. Thus, writing f_v(x)=f(x)1_(h(x)=−v)
for v∈D and P_B for the sum of translations by labels in B,

    P_B f_v(x)=1_(h(x)=−v−h(B)).                            (3)

Indeed only on that phase can a term occur, and the unique-sum
condition then forces that block and value by (1). Similarly

    P_(S_i) f(x)=1_(−h(x)∈h(S_i))                           (4)

for any full row. The right side of (4) is the indicator that
−h(x) belongs to that coset. For any fixed v∈D and a complete
list r_z of representatives of the G phases define

    F(x)=Σ_(z∈G) f_v(x+r_z).

This is binary since exactly one summand can be nonzero.
Equation (3) gives P_B F=1 for every block simultaneously.

## The rows of size 53

For c=3 let R be the subgroup generated by the internal differences
of the three full rows. Each full row has size 53 and (4) depends
only on the K component. Applying P_(S_i) once more yields zero
modulo 53 since all its shifts have the same K component. By
Frobenius all the values of f at x+53t for t∈S_i coincide.
Hence 53R consists of periods of f and, since 53R⊂ker h, of F.

Choose one block B_0 and label its members by the d distinct
first coordinates of D, namely M. Let D_1(x) be the label of
the unique b∈B_0 with F(x+b)=1. On every translate of every
block B this function runs through M, since P_B F=1 for each
translate by b. It does so on 53B as well. Indeed P_B^53 F is
the constant d^52≡1 modulo 53, and d<53. Apply this also on
translates by b.

Now (Y(x)+D_1(53x), A_K(x)) is a proper coloring. The correction
is invariant under R, so full rows are separated. The block
phases plus D have unique sums on the short row. On every R coset
the residual function is affine with nonzero linear part given by Y.
This contradicts the cylinder restriction in Cylinders.md as at
the end of Hole422.md.

## The rows of sizes 106 and 105

For c=2 we recover the simultaneous character of HoleOdd.md.
Put q_v=f_v−1_(h=−v)/d for v∈D, extended by zero for other v∈H.
By (3) each P_B kills each q_v, and by (4) P_S kills Σ_v q_v.
Choose s_0∈S and put g_s=h(s)−h(s_0)∈H for s∈S. Then for every
nontrivial character η of H,

    (Σ_(s∈S) η(g_s) T^s) Σ_v η(v) q_v = 0,

where T^s means translation. In fact any contributing term has
g_s+v=−h(x)−h(s_0), a fixed value when such terms are possible.
This reduces the equation to P_S Σ_v q_v=0.

Exactly as in HoleOdd.md, for q=53 and 106 let R_q be the product
of the displayed operators for characters of order q. These have
integer coefficients. There is a singleton first-coordinate fiber
v_0 of D since d is odd and each fiber has room for two. There is
also an absent first coordinate since d<53. Fourier inversion on
the 53 coordinates, using sums and differences separately, gives
R_53 q_(v_0)=R_106 q_(v_0)=0. Summing the translates of d q_(v_0)
over the representatives as above, each R_q and each P_B therefore
kills d F−1.

For each prime l dividing d, PrimeFrequency.md gives an l-power
character χ with vanishing sums on all B and vanishing R_53,R_106.
Since l is prime to 106, the same cyclotomic coprimality argument
as in HoleOdd.md makes χ constant on each of the two K coordinates
in S. This is exactly the input to HoleArithmetic.md, which gives
a contradiction. Undoing a common translation of the labels
preserves both the vanishing and the constancy properties.

This finishes the single-set result. The finite checks used are
those in the cited earlier arguments. No new search is needed.
Nothing in the proof implies that any hole set has a small period.
