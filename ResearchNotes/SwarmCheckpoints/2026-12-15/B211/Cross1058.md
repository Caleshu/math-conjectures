# Centrally symmetric five-point classes at order 1058

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G have order 1058=2·23² and suppose A is the injective image
of the 211 labels. A packing A+U with |U|=5 has three holes.
The differences of U generate G. Indeed each coset of a proper
subgroup containing a translate of U would have at least one
hole, and at index two each needs at least four by 529 mod 5.

Assume U centrally symmetric. Since |U| is odd we may center
at a fixed element. There is only one nonzero involution in G,
so U={0,±a,±b}. If b=±2a or a=±2b then U is a progression
with generating step, impossible by Period.md. We exclude
the other cases below.

## A short relation

As in Period1056.md call a center in A bad if a diagonal
position is a hole, and take X to be the good centers of the
more frequent orientation. With at most six bad centers we
have |X|≥103. After possibly changing the sign of b, put

    u=2a+b,    v=a−2b,    B={0,±u,±v}.

These steps generate G since 5 is invertible. Neither is zero.
We have X+B⊂A and (X+B)∖X consists only of bad centers. Thus
GridCut.md gives a relation i u+j v=0 with |i|,|j|≤3,
not both zero.

For a primitive relation write u=m t, v=n t, with t generating G
and m,n coprime nonzero signed integers of magnitude at most three.
This follows by a unimodular basis change on Z². Then g=t/5
is also a generator, and

    a=(2m+n)g,    b=(m−2n)g.

If the relation has common divisor three, divide it out first.
With common divisor two it either reduces to a primitive one or
gives an involution relation treated at the end.

For the primitive case the unordered absolute pairs of m,n are
(1,1), (1,2), (1,3), (2,3). Ignoring zero or repeated elements
of U, substitution gives the following possibilities up to signs
and interchange of a,b, in units of g.

    (1,1)    {1,3}
    (1,2)    {3,4}
    (1,3)    {1,7}
    (2,3)    {4,7} or {1,8}

## Two cases by gaps

For {1,3} the cyclic gaps of A exclude 1 through 4 and 6.
The total excess over five per gap is three, so the gaps are
all five except for one eight. A is a progression in a generating
step. Its interval representatives give the forbidden additive
injection modulo 211 just as in Period1057.md.

For {3,4} the gaps are 2,5 or at least 9, and a gap 2 needs
both neighbors at least 9. With l>0 gaps of two this requires
at least l+1 such neighbors since 211 is odd. The excess is at
least 4(l+1)−3l>3. Without them excess three is impossible too.

## The cases with a step of magnitude three

In units of t=5g the neighbor steps are ±d,±3 with d=1 or 2.
The set X loses at most six points at each of these shifts, so
at most twelve at unit shift, using 1=3−2 if necessary. Thus it
has at most twelve runs in this cyclic order. There is a gap
of at least 70 missing positions since |X|≤211. Cut the cycle
in the middle of such a gap, using integer coordinates from now
on for X and X+B. These shifts do not wrap around the cut.

Each of the three residue classes modulo three contains points
of X. Indeed their counts differ by at most six by using ±d.
In each class the two points just outside its first and last
element of X at step three are outside X and in X+B. Thus all
six possible bad centers are used, and every class is a single
run at step three, as any gap would give another boundary point.
Write l_i,r_i for the endpoints of the enlarged run for class i,
so X+B consists of the three closed runs from l_i to r_i.
The three left endpoints lie within distance 3+d≤5 of each
other, and likewise on the right. This follows by shifting the
first and last X elements by ±d, which has to land in these
enlarged runs in the two other classes. Also

    Σ_i (r_i−l_i) = 3(|X|+3).

All six endpoints are bad and every hole accounts for two of
them. The two for a given hole differ by 2(a+b) or 2(a−b) up to
sign, since two bad centers sharing one signed axis relative to
the hole are impossible. No two endpoints on the same side can be
paired. Their displacement in units of g would be a multiple of
five of magnitude at most 25, and none of the required distances
below is a multiple of five. Every right endpoint exceeds every
left one, and each right-left difference is between 90 and 220.
Indeed the mean run span is |X|+3 between 106 and 208 and the
variations in either endpoint are at most five.

A positive right-left difference D in units of t must have
5D=1058±h, with h from the middle column below. Divisibility by
five gives the last column.

    a,b in units of g      h            D
    1,7                   12,16        214
    4,7                    6,22        216
    1,8                   14,18        208

The three matched differences have mean |X|+3, at most 208
since there are six bad centers. Only the last line remains.
Some run then has span at least 208, hence at least 210 since
the span is a multiple of three. It contains two members of A
separated by 210t=1050g=−8g, impossible since 8g belongs to
the forbidden differences of U.

## Involution relations

Write τ for the nonzero involution. The remaining possibilities
have u or v equal to τ or u=±v+τ. Substitution gives U of the form

    {0,±a,τ±k a},    k=2 or 3,

after interchanges and sign changes. The group generated by
a and τ is G. Therefore G/⟨τ⟩ is cyclic of order 529, generated
by the image of a. Count A along this last circle, with sites
carrying zero, one or two points. The second coordinate in C2
will be called parity. Write p for the parity of a.

For k=2, differences in U at steps one and two occur with
both parities. At step one use a and (τ+2a)−a, and at step
two use 2a and τ+2a. Thus occupied sites are at least three
apart. A double site requires distances at least five to any
other occupied site since steps three and four are also forbidden
in at least one parity. If there are l doubles and s singles then
2l+s=211, so s≥1. With no doubles the distance bound is impossible.
Otherwise the gap total is at least 5l+3s+2, counting an extra
two for a single immediately before a double. This exceeds 529.

For k=3, step two is forbidden with both parities. Steps one,
three, four and six are respectively forbidden with parities
p,1+p,1,0. Group a pair of adjacent occupied sites together
as a unit of weight two. Each consists of two singles and
there is no run of three. Also treat doubles as weight two,
and separate singles as weight one. A pair at x,x+1 cannot
have a next site at x+3 by step two or at x+4 because of the
parities. Indeed the parities at x and x+1 differ by 1+p.
At x+4 the parity must equal that at x by step four and differ
by p from that at x+1 by step three. This is inconsistent.
These arguments also apply on reflection.

Consequently every gap between unit starts is at least five
after a unit of weight two and at least three after a single.
A gap before a unit of weight two from a single is at least
four, by reflection. The excess of twice the gap sum over five
times the total weight is 2·529−5·211=3. There is at least
one single since the total weight is odd. There must be a
weight-two unit as well by the length bound. Thus a single
before a weight-two unit costs all three units of excess, and
is the only single. Its gap four must lead to a pair, since
a double forbids distance four.

But a pair cannot precede another weight-two unit at gap five.
A double would create a forbidden distance four. If there are
pairs at x,x+1 and x+5,x+6 the parity at x+5 equals that at
x+1 by step four, so x+6 has the same parity as x, excluded by
step six. Consequently the pair after the single must immediately
precede that same single, impossible with total weight 211.
This completes all centrally symmetric cases.
