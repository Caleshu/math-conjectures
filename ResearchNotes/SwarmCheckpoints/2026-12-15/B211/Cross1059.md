# A symmetric five-point class at order 1059 is impossible

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G be cyclic of order 1059=3·353 and suppose A is the injective
image of the 211 labels, with A+U a packing, |U|=5. There are
four holes. The differences of U generate G since each coset of
a proper subgroup containing a translate of U needs a hole, and
at index three each needs at least three by 353 mod 5.

Assume U centrally symmetric. Translate to U={0,±a,±b} since
the order is odd. The progression cases are excluded by Period.md.
As in Period1056.md at most eight centers are bad, having a
diagonal that is a hole. The good centers of the more frequent
orientation form a set X with |X|≥102 and after a possible sign
change of b satisfy

    X+B ⊂ A,     B={0,±u,±v},    u=2a+b,    v=a−2b.

The two steps generate and do not vanish. The boundary (X+B)∖X
contains only bad centers.

## Short relations

The proof of GridCut.md gives a nonzero relation i u+j v=0
with |i|,|j|≤4. Here are the changed constants. Use squares of
side 1.01 about at most eight boundary points, total perimeter
at most 32.32. Every remaining center has a free square of side
0.99 up to boundaries. The number in components without essential
loops is at most

    8+32.32/2+(32.32/4)² < 102.

There are again two distinct components of the removed squares
with essential loops, one having at most four squares, which
gives the claimed relation. We assume no relation of this size
for the geometric construction, so nonzero lattice vectors have
maximum norm at least five and all lift arguments work unchanged.

Divide out factors prime to the group order. A remaining
nonprimitive relation must have u, v or u±v of order three,
treated below. In the primitive case take u=m t, v=n t for a
generator t and coprime nonzero integers m,n of magnitude at most
four. With g=t/5 the possible unordered magnitudes of a,b in
units of g follow from a=(2m+n)g, b=(m−2n)g.

    |m|,|n|    |a/g|,|b/g|
    1,1        1,3
    1,2        3,4
    1,3        1,7
    2,3        4,7 or 1,8
    1,4        6,7 or 2,9
    3,4        2,11 or a progression

Zero or repeated elements have been omitted.

## Two smallest step pairs

For {1,3} the forbidden distances include 1 through 4. Thus A
also packs with a 5-term progression with generating step, excluded
by Period.md. For {3,4} the total gap excess over 5·211 is four.
As in Cross1058.md any gap two makes it at least five, and in
the absence of gaps two the smallest possible positive excess
is four. Thus one gap nine and all others five are necessary.
The resulting A is a progression with generating step, excluded
by interval representatives as in Period1057.md.

## A step of magnitude four

Use units of t=5g. At most eight points are lost by translating
X by either step in either direction. At step one the loss
is at most sixteen since 4−3=1. Thus some gap is at least 53
positions long, and we cut the cyclic order in the middle of
this gap, with no wrapping in X+B. In integer coordinates
each residue modulo four occurs since counts differ by at most
eight at neighboring residues in the other step, which is ±1
or ±3. The two positions just outside each residue run range
at step four give eight boundary positions. Hence each residue
is a single run and all eight outside endpoints are bad.
Left endpoints lie within seven of each other, and so do the
right endpoints by shifting the extreme points by the other
step as in Cross1058.md.

Every hole has to supply two bad centers. Such a pair differs by
2(a+b) or 2(a−b) up to sign. Both distances are nonmultiples of
five of magnitude at most 26 in g units, so they must pair a
left endpoint with a right one. The four right-left differences D
in t units have mean |X|+4, at most 207 and at least 106, by
summing the four enlarged run spans. Each differs from the mean
by at most fourteen. Consequently 5D must equal 1059±h where
h is one of the two indicated distances. For {6,7} the choices
h=2,26 give only D=217 by divisibility. For {2,9} the choices
14,22 give only 209, and for {2,11} the choices 18,26 give
only 217. All contradict the upper bound on the mean.

## A step of magnitude three

In units of t the steps are now three and d=1 or 2. Cut as
before at a long gap. All three residue classes modulo three
occur, by count variation at most eight under the step d.
For class i let l_i and r_i be the extreme points of X there
extended outwards by three on either side. All six are different
and are boundary points, hence bad. There are at most two more
boundary points.

We give details of the endpoint bounds with these two extras.
In a class, an internal gap of length j in its step-three order
uses at least min(2,j) extra boundary points. If any gap has
length at least two, all extras are used, and the left endpoints
lie within five of one another by translating each first point
of X to both other residues using ±d. Some other residue has a
complete run. Otherwise there are at most two internal missing
points in all the classes together. Then any two left endpoints
are within eleven of one another. In fact if l_j−l_i>11, take
the first three potential X positions l_i+3,l_i+6,l_i+9.
Each either consumes an internal missing point in i, or shifts
by one of ±d to a position in class j strictly before l_j,
also an extra boundary point. Each class has at least three X
points since their counts differ by at most eight. This would
require three extras. The bounds on the right are identical.

It follows that every right-left difference lies between 50
and 300. Indeed each class has between 28 and 76 points of X
by the variation bound and 102≤|X|≤211. Each run span is at
least 3·29. Some class has at most two internal missing points,
so its span is at most 3·79. The two endpoint spreads are
at most eleven.

Among the six bad endpoints, at least two disjoint pairs
come from common holes, since there are only four holes and
at most two bad centers per hole. Again no two endpoints at
the same end can pair. The right-left differences D within
these pairs satisfy 5D=1059±h. The possibilities are

    a,b in units of g    h          D
    1,7                  12,16      215
    4,7                   6,22      213
    1,8                  14,18      209

Here each D listed is the unique one from divisibility.
For any left endpoint l, X+B contains l and l+3 as well as
l+3±d and l+6. The reverse holds at any right endpoint r.
For {4,7} the paired endpoints therefore give two members of A
at distance D−2=211 in t units (use 3−d=1 at both). This is
−4g modulo the order, impossible. For {1,8} compare two matched
pairs with left endpoints at positive distance k≤11. The larger
right endpoint and smaller left endpoint are separated by 209+k.
We can reduce this distance by k−1, since all integers from zero
through ten are in {0,1,3,5,6}+{0,1,3,5,6}. This gives a distance
210t=−9g, forbidden as well.

For {1,7} the possibilities 5D=1059±12 or 1059±16 yield only
D=215. Two matched pairs as above now give separation 215+k
with k≤11. The allowed endpoint reductions come from
{0,2,3,4,6}+{0,2,3,4,6}, which contains all integers from two
through ten and also twelve. We give instead the following
gap argument for this case to cover all k without an endpoint
reduction. In units of g the forbidden distances are 1,2,6,7,8,14.
Allowed gaps are 3,4,5 and large ones at least nine. A gap three
requires both neighbors large. A gap four must have a large
neighbor since 4+4=8 and 5+4+5=14. If there are N large gaps,
the total shortage of the small gaps below five is thus at most
2N and the excess four is at least 2N. We have 1≤N≤2.
Between successive large gaps there can be no run longer than
three involving a gap three or four. Indeed 4+5+5 is also
forbidden, as is its reversal, so a four is at one end and
the run cannot extend past 4,5,4. Hence at least one run consists
solely of fives. Every other run has shortage at most two. The
excess four is therefore at least 4N−2(N−1), forcing N=1 with
a single nine among fives. This is the excluded progression of A.

## Relations of order three

Write τ for a suitable nonzero element of order three. The cases
where u, v or u±v has order three give after changes of signs
and names

    U={0,±a,±(k a+τ)},       k=2 or 3.

The quotient by ⟨τ⟩ has order 353, generated by the image of a.
Let m_j be the number of centers at projected coordinate j.
Put P=1+x+x²+x³+x⁴ and Q=1+x+x^−1+x^k+x^−k, acting on
cyclic sequences by translation. Then Qm=3−h where h≥0 has
sum four. For k=2 we have Q=x^−2 P. For k=3 we have
Q=x^−2 P (x+x^−1−1).

There is a long interval with period five for m. Indeed h
vanishes on an interval of at least 88 consecutive coordinates,
since at most four are nonzero and 353−4=349. For k=2 take
first differences there. For k=3 put w_j=m_(j−1)−m_j+m_(j+1).
First differences make w periodic at step five within this
interval apart from at most three positions at either end.
On its interior the identity

    m_(j+3)+m_j=w_(j+1)+w_(j+2)

implies m_(j+30)=m_j by ten successive applications, since
the right sides repeat every five such applications. Thus
the central 60 values, for instance, follow a period-30
sequence satisfying Qm=3 identically. Such a sequence is
five-periodic. To see this, write its w as a periodic sequence
of period five and average m over each residue modulo five.
The resulting 5-periodic function m' gives this same w.
Then b=m−m' satisfies b_(j+1)+b_(j−1)=b_j, hence has period
six and b_(j+3)=−b_j. Its entries all agree modulo one by
comparing m at positions congruent modulo five. Thus they
are integers by the recurrence. If nonzero, some b≤−1 forces
every value of m' at least one by the coprime periods five
and six. This contradicts its mean 3/5. This proves the claim.

On a central part with many periods the total of m per period
is three. Choose a good center there, possible by the bound
of eight bad centers, for instance on the middle 30 coordinates.
One orientation of its neighbors projects to all four other
residues modulo five, which is impossible with total three.
The other forces a triple in some column. For k=2 one step
is ±τ so this is immediate. For k=3 two required neighbors
project to the same position five steps away, and they are
distinct since their difference is ±τ. The chosen column
therefore has at least two centers by periodicity. If not a
triple, some column of the other occupied residue is a singleton.
Choose a good center of that singleton residue to get the same
contradiction. More explicitly every center at a singleton
residue of the middle 46 positions must be bad by the same
argument, and there are at least nine such positions if that
residue exists.

A triple forbids centers at distances 1 through 4 since these
occur among projected differences. For k=2 any five consecutive
columns carry at most three centers by Qm≤3. Four consecutive
empty columns thus leave at most 3 ceil(349/5)=210, impossible.
For k=3 the triple gives w_j=−3 and w_(j+1)=3. But the total
positive variation of w at step five is at most four from the
first differences of Qm=3−h. The step generates the quotient,
so the range is at most four, a contradiction.
