# Arbitrary colors on a 107-phase subset of the published map

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let h:L→C213 be the published additive map in vector.py and let
T consist of the 211 exponent vectors t_i. Its image omits 101,202.
For EVERY subset S of 107 phases, the subgraph induced by h^(-1)(S)
has chromatic number exactly 107. This permits arbitrary colorings
inside each phase and makes no equivariance or periodicity assumption.
In particular, a putative 212-coloring of the whole graph cannot set
aside 106 phases each with its own separate color and use the other
106 colors on the remaining phases.

The upper bound follows from h. For the lower bound assume only 106
colors on the indicated subgraph. Every translate of T sees 107 phases
of S less the number missed by its two holes. Therefore H\S, where
H=C213, cannot contain a pair at distance 101 in the cyclic group.
That step generates H. Since the complement has size 106, its cyclic
gaps in these units have size two with just one gap of size three.
Translate the coloring to arrange that S in units of 101 consists of
the even representatives 0,2,...,212.

## Reflection for the exceptional row

Use A=T−t_85, whose phases omit 56 and 157, opposite to one another.
The sets x+A and x−A now use the same phases. Write

    j=(h(x)+56)/101   in C213,

so the two omitted phases in units of 101 are j and j+1. For j=0
through 211 exactly 106 labels from S occur. Both cliques use all
106 colors. For j=212 each uses 105 colors. On L, for one particular
color let f be its indicator, extended by zero outside the subgraph.
Write Bf(x)=Σ_(a∈A) f(x+a) and B*f(x)=Σ_(a∈A) f(x−a). Then

    Bf=1−m,     B*f=1−m',

where m,m' are binary and supported on the same exceptional phase
j=212. Since B and B* commute, we get B*m=B m'.

For each i denote by i' the label with h(i')=90−h(i). The two holes
correspond to each other, so i' exists and is unique. Set a_i=t_i−t_85.
In the commuting identity at a point x there is at most one possible
term on each side, by the distinct phases of A. In particular

    m(x−a_i)=m'(x+a_(i'))   for every x and i.

This also holds when neither point has exceptional phase. Taking
i=85 gives m=m', and m is invariant under

    D=⟨t_i+t_(i')−2t_85 : 1≤i≤211⟩.

## Exact calculation of the quotient by D

We claim that L/D is given by (h,b):L→C213 × Z where b is additive
with b(97)=1, b(193)=b(197)=−1 and all other prime weights zero.
On the labels its only nonzero entries are 97,194 and 193,197 with
respective phases 105,106 and 197,198. They pair in opposite signs,
so (h,b) kills D. It is onto by the prime axes 2 and 97.

For the converse, work in the abelian group L/D and put x=[t_2],
X=213x, u_n=[t_n]−h(n)x using representatives in [0,212].
Then u_2=0 and

    u_(nm)=u_n+u_m+[h(n)+h(m)≥213]X    for nm≤211.

Put R=2[t_85]−90x and a=u_3. Pairs whose ordinary phase sum is
90 have u sum R. The calculation below works with arbitrary torsion.

* (1,114), (8,67), (16,117), (128,28) give
  u_57=u_67=u_117=u_7=R.
* (70,7) and (140,135) give u_35=0, u_135=R, so
  u_5=−R−X, 3a=2R−X. Also u_13=R−2a−X, u_19=R−a−X.
* (184,147) gives u_23=−R−a−X. By (99,133), (198,207) we have
  u_133=u_207. The two sides are 2R−a and a−R, so 3R=2a.
* (51,162) gives u_17=R−5a−3X. Thus u_85=−5a−3X and 2u_85=R.
  Multiplying this last equation by three and using 3a=2R−X gives
  23R+8X=0. Also 3R=2a gives 5R+2X=0. Subtracting four times this
  relation from the preceding one yields 3R=0.
* (121,50) gives 2u_11=3R+X. The pair (18,187) gives
  u_11=3a+2X=2R+X, so X=−R. Then 3a=3R=0=2a, hence a=0.
  Now u_85=3R=0, so R=0 and X=0.

At this point all products have additive u values. The following
pairs give zero on the indicated additional primes in order. Either
ordinary sum 90 or 303 works since X=0.

    123,25   41      88,93   31       23,148   37
    43,143   43     116,120  29       59,60    59
    29,122   61      86,146  73       11,158   79
    47,203   47     159,111  53      106,89    89
    142,169  71      83,84   83      101,69   101
    103,34  103

For the singleton primes the following pairs give zero by the same
rule, apart from 193,197 which have u equal to −u_97.

    107,200    109,165    113,170    127,204    131,176
    137,185    139,125    149,21     151,71     157,45
    163,115    167,27     173,129    179,40     181,33
    191,187    193,194    197,97     199,141    211,154

Thus x and u_97 generate with 213x=0. The surjection above proves
the claimed quotient.

## Reducing to one integer coordinate

Average f under translations by D, along boxes in a basis of D,
and take a pointwise convergent subsequence on the countable L.
The result is D-invariant by the vanishing boundary fraction.
It remains between zero and one. Since m is already D-invariant,
the equation Bf=1−m holds with this averaged function and with the
original binary m. The averaged color function now consists of 107
bounded sequences p_i(y), y in Z, indexed by the phases 2i in S,
0≤i≤106. Outside S it is zero. On the exceptional phase m is a
binary sequence m(y). The integer coordinate y is b(x).

Use the shift E p(y)=p(y+1). Write R_j(E) for the row operator taking
p to the value of its B sum on phase row j. Its entries are Laurent
polynomials. At E=1 this row sums the coordinates whose phase occurs,
so for 0≤j≤211 we have

    R_j(1)p=Σ_i p_i−p_(ceil(j/2)).

At j=212 both coordinates 0 and 106 are omitted. For a precise
description of the shifts, the label of phase h(n) lies at phase

    j+(h(n)−101)/101  in units of 101.

Since 101^(-1)=116 modulo 213, the two shifts by +1, from 97 and
194, occur at offsets 38 and 154. The two shifts by −1, from 193
and 197, occur at offsets 176 and 60. An offset contributes only
if the resulting phase belongs to S. All other labels have shift
zero. Therefore R_j(E)p=1 on all full rows and R_212(E)p=1−m.

Averaging in y on long intervals gives mean 1/106 for each p_i
and for m. To see this, take any convergent subsequence of all
the interval averages. The shifts can be removed in the limit.
Every full row says that the sum of the means less one of them
is one, with every coordinate omitted in some such row. Thus all
means equal 1/106. The exceptional row now gives the same for m.

## An integral determinant contradiction

Form a square Laurent polynomial matrix N(z) with 107 columns.
Its first 106 rows are R_j(z) for j=0,2,...,210. Its last row is

    (R_38(z)−R_37(z))/(z−1).

The entries are integral Laurent polynomials because at z=1 both
rows omit coordinate 19. Put P(z)=det N(z). Then

    53 does not divide P(1).

Indeed in the kernel of the first 106 rows at z=1 modulo 53, the
first 106 coordinates all equal their total sum, which forces the
last coordinate to have the same value since 106=0 in F53. On the
constant vector of ones the last row evaluates to 2. In row 37 only
offset 176 contributes among the shifted labels, with shift −1.
In row 38 the offsets 38,154,60 contribute, with shifts +1,+1,−1.
Their difference of derivative sums is 1−(−1)=2.

Let q=(E−1)p. The full-row equations give N(E)q=0, including the
divided row by cancellation before evaluating. The adjugate identity
implies P(E)q=0. Applying this to the exceptional row shows that

    (E−1)P(E)m=0.

The sequence P(E)m is therefore a constant integer. Its mean must be
P(1)/106, impossible since 53 does not divide P(1). This completes
the proof. The same proof would apply to a coloring with a reserved
106-color palette for this induced subgraph irrespective of how
the other 106 phases are colored.

## Scope

A general 212-coloring need not reserve a palette for any such
subset. In particular the result gives a strict obstruction for
the largest possible set of single-phase color classes under this
projection, without ruling out fully mixed colorings.
