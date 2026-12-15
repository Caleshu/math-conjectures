# The remaining vertical relation at order 1060

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiveOther.md. Here 2a−b=τ has order five and generates
the vertical phase group. Put t=a+τ. Then

    p=2a+b=4t,    q=a−2b=−3t,    v=a+2b=5t−2τ.

The element t=p+q generates the group G of order 1060.
Use t as unit throughout and write τ=212l with l=1,−1,2,−2.
Then a=1−τ and b=2−3τ. The positive forbidden distances
between centers, reduced to magnitudes at most 530, are

    l       a,b,2a,2b,a+b,a−b up to signs and ordering
     1      208 211 215 422 423 426
    −1      209 213 216 420 425 426
     2      210 213 214 420 423 427
    −2      210 211 214 421 425 428.                         (1)

The H coordinate is reduction modulo 212. No H column is
full by the interval argument in FiveColumns.md since the
projected U is [−2,2].

Let X be the good centers with steps ±τ,±v, while Y are those
with steps ±3,±4. Recall that |Y|≥101, and at most ten centers
are bad. Put

    B=Y+{0,±3,±4},   b0=|B∖Y|,    c=|A∖(B ∪ X)|.

Then B⊂A, the b0 points added are bad, and c counts bad centers
outside B. Hence b0+c≤10. No X center can have a center in A
at distance three or four, since this would give the competing
choice at a diagonal in the local orientation argument.

## Short interval containing B

Translation of Y by one loses at most twenty points since
4−3=1. Thus Y has at most twenty cyclic runs and a gap of
more than forty positions. Cut in the middle of this gap so
all shifts defining B are ordinary integer shifts. Each residue
class modulo four contains at least fifteen points of Y. In fact
counts differ by at most ten between neighboring residues by
the step three, so if the minimum is m their sum is at most
4m+40.

In each residue i let L_i,R_i be the first and last Y positions
extended out by four on either side. These eight distinct points
belong to B∖Y. Put e=b0−8, so 0≤e≤2. The span

    W=max R_i−min L_i

is the span of B. We claim

    e=0: W=|Y|+7 and B is an interval,
    e=1: W≤|Y|+10,
    e=2: W≤|Y|+15.

Here are details. Within a row of step four any internal gap
consumes at least two extra boundary positions unless it has
length one, costing one. If there is a gap of length at least
two, all extras are used there. In that case L_(i+1)≤L_i+1
by shifting the first Y in row i by −3. Otherwise this shift
would use an extra before L_(i+1). Similarly the right endpoints
satisfy R_(i−1)≥R_i−1. The left endpoints are thus four
consecutive integers, and likewise the right ones. Every point
of the gap has a neighbor at step three in a different full
row. Indeed it lies at least eight in from the two extended
endpoints of its row, and the other row endpoints differ by
at most three. Use the positive step near the start and the
negative one near the end. Thus the gap length is at most two.
In every case the total number k of missing Y positions strictly
between the first and last Y in each row is at most e.

Set
    d_i=max(0,(L_(i+1)−L_i−1)/4),
    d'_i=max(0,(R_i−1−R_(i−1))/4).

These integers have total at most e. For instance if d_i>0,
the first d_i potential positions L_i+4s, 1≤s≤d_i, either
are internal misses or shift by −3 to distinct extras strictly
before L_(i+1). This argument first applied to the initial
three positions shows d_i≤2. No long internal gap is possible
when any d_i or d'_i is positive, by the preceding paragraph.
All charges are distinct for different rows and the two ends
because the first and last positions are far apart. If e=1
and k=1 then all d_i,d'_i vanish as the first actual position
alone would cost another extra.

Starting from the least left endpoint and using successive
bounds L_(i+1)≤L_i+1+4d_i shows that the mean of the L_i
exceeds their minimum by at most 1.5+3Σ d_i. The analogous
right bound uses d'_i. The mean of the four differences
R_i−L_i equals |Y|+4+k. Thus

    W≤|Y|+7+k+3Σ(d_i+d'_i).

This proves all three claims, since in the first case |B|=|Y|+8.

Move the leftmost point to zero. As |Y|≤211−8−e−c, the bounds
give W≤216, and at e=0,1 respectively W≤210−c,212−c.
Furthermore both 0 and W are endpoints coming from the first
and last Y points by an extension of four. Thus B contains

    0,1,4,7,8      and      W,W−1,W−4,W−7,W−8.

By (1), a listed forbidden distance cannot equal W minus any
sum of two members of {0,1,4,7,8}. In the range W≤216 this
leaves only the following upper possibilities.

    l=1        W≤207 or W=214
    l=−1       W≤208 or W=212
    l=2,−2     W≤209.                                        (2)

## If both extra bad centers lie outside B

First derive a restriction on X for general c. In any column
modulo 212 containing X the vertical five-cycle is not full,
so at most two positions are in X, consecutive at step τ if
two. There are bad neighbors at both ends of this run of X.
Indeed each X requires both vertical neighbors, and a good
neighbor is again X. The distance between these two bad
neighbors is 424 if |l|=1 and 212 if |l|=2. This exceeds W
in either case by (2). Consequently at least one of them
lies outside B and the number of columns meeting X is at most c.

If c=1 and X is nonempty there is just one X column.
For a singleton x of X both x±v are bad. At least two of the four required neighbors
of x must lie outside B. The four points ±τ,±v have cyclic
gaps, in some order,

    l=1      207,222,207,424
    l=−1     217,202,217,424
    l=2      207,212,207,434
    l=−2     217,212,217,414.

No three fit a span of 216. This rules out a singleton.
For two X points, both ±v neighbors of both X must belong to B
since the vertical ends already cost an outside bad center.
For |l|=2 even one ±v pair has distance over 216. For l=1
this distance is 222. For l=−1 it is 202, but shifting that
pair by τ to the other X cannot leave both points in B.
For example a pair in [0,216] at distance 202 starts in
[0,14] and ends in [202,216]. Shifting both by ±212 makes
at least one leave. Thus for any c≤1 there are no X.

Now let c=2. Then e=0 and B is an interval of length
L=209−|X|, with 205≤L≤209 since |X|≤4. No further center
can be within four positions of this interval if it belongs
to X, since X forbids step three or four to A.

For clarity, all allowable locations of any extra centers are
bounded by the gaps between the translates of [0,L−1] by
zero and all the signed forbidden distances in (1).
For two consecutive translate starts f,g the only free
positions between them are [f+L,g−1] if nonempty. This gives
the following table at the smallest possible L=205, showing
only those positions which are far enough away to be X.
Larger L only deletes possibilities. All entries use ordinary
representatives 0,...,1059.

    l=1        420,421, 631,...,633, 843,844
    l=−1       631,...,633
    l=2        209,419,632,845,1055
    l=−2       209,419,420,844,845,1055.

In particular in each row all these positions project modulo
212 into an interval of length at most four in coordinate
difference, so no two differ by five modulo 212. Every X
therefore has its two ±v neighbors bad, also in the case
of two X columns. If two columns exist, both bad positions
outside B are already used by the respective vertical ends.
Hence both ±v neighbors of any X lie in B. This is impossible
for l=1 or |l|=2 by the preceding distances, and for l=−1
the table places all X in one interval of length three
with their ±v neighbors at distance 429. More directly for
l=−1, only 631 through 633 can occur, giving at most two
X columns since c=2. Two such positions would differ by
one or two, each requiring the adjacent vertical endpoints
x−212,x+212, both outside B. Even one already requires both.

There is thus at most one X column. With two X positions
we have L=207. For |l|=2 there are now no positions far enough
for X, by the interval rule. For l=−1 the possible X lie
at a single position. For l=1 at L=207 there are
only three possible extra positions in total, one in each
of the three gaps of length 208. Four are required.
With just one X we have L=208. For |l|=2 or l=1 there is
no possible X position, and for l=−1 there are only two
possible extra positions in total, short of three.
With no X, L=209, and the only possible extras occur at
l=±2 with one immediately before and one after the interval.
Their distance is 210, forbidden. This rules out c=2.

## The last spans

When c=1 we now know X is empty and |B|=210, so W≥209.
Here e≤1 and W≤211. By (2) only W=209 and |l|=2 remain.
Thus B is the entire interval of length 210. All gaps between
the forbidden translates have length at most 210 by (1),
so no extra center is possible.

When c=0, B=A and W≥210. By (2) only W=214 at l=1 or
W=212 at l=−1 remain. We have e≥1 since at e=0 the span
would be 210. Thus at least nine bad positions occur.
Every bad position has an incident hole, and each hole is
incident to at most two. At least four disjoint pairs of bad
centers must therefore come from the same hole. The two
centers differ by 2(a+b) or 2(a−b) up to sign by the diagonal
rule. In the two cases the only available distances within
the span are 214 and 210 respectively. There are at most
one or three such pairs respectively. This is the final
contradiction.
