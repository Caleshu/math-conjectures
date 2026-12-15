# Lifting the four mixed profiles and excluding them

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiveMixed.md and FiveMixedField.md, so in H × C5

    P=(a,b,∅,D,c),    Q=(0,B,C,∅,∅)

and P*Q is symmetric about zero. Use (1),(2) of
FiveMixedField.md with the actual H entries. Write
X,Y,Z for the sums of the pairs B,C,D respectively.
The sums of the two equations (1) are unchanged, while
(2) gives twice its sum zero. Consequently
t=c−(a+3b+Y) satisfies 2t=0. Translating P alone by t
preserves the symmetry and sets the corresponding t to
zero. This can be done by translating the class or A as
appropriate, keeping the packing and the orientation of
the lists. We now have

    c=a+3b+Y,       X=−2b−a,       Z=−2b−a−2Y.                (1)

The allowed orientations are U=bar(P), V=Q or U=bar(Q), V=P
up to a common negation of coordinates. We first show
the four field shapes in the table lift exactly, replacing
their unit by a single element of H. In the calculations,
a position called unique refers to its projection in F53 in
the indicated multiset equality.

## Lifts of rows one and two

Use B={p,q}, C={u,v}, in their displayed order in the table
of FiveMixedField.md. For rows 1,2 the unique comparison at
field value 1,3 respectively in the second equation of (1)
of that note gives a+u=−b−v. Thus Y=−a−b and c=2b.
The two C terms now cancel, so D=−b−B. Use the first
equation there, which becomes

    {b,a+p,a+q,2b+u,2b+v} =
       {−2b,b,b,b+p−q,b+q−p}.                                 (2)

In row 1 the comparisons at 1 and −1 in (2) give
a+p=b+p−q, 2b+v=b+q−p. It follows that

    q=b−a,   p=−3b,   v=3b−a,   u=−4b,
    D={2b,a−2b}.

The phase-zero list (2) in FiveMixedField.md is now

    a, −b, 3b−a, −2b, 5b−a, a−6b, b.

After canceling ±b, the two positions at projected value
one must match the two at minus one. Thus
{0,−6b}={−3b,−5b} and b=0, since three and five are units.
This proves the lift of row 1.

In row 2 the comparisons at −2 and zero in (2) give
v=−4b and a+q=b+q−p. Hence

    p=b−a,   q=−3b,   u=3b−a,
    D={a−2b,2b}.

Again the phase-zero list has the seven entries above as
a multiset. The unique positions at 2 and −2 must now be
opposite, so 5b−a=2b. Thus a=3b as required.

## Lifts of rows three and four

In row 3 the two pairs a+C and −b−C are disjoint even
in projection, so B=−2b−C and D=−a−C. Thus a=2b+Y and
c=2a+b. Write C={u,v} with projected entries 1,2.
The first equation of (1) of FiveMixedField.md compares
{b} ∪ (a−2b−C) ∪ (c+C) with {−c} ∪ (a+2b+C+C).
At 1 and 3 this gives

    a−2b−v=a+2b+2u,      c+v=a+2b+2v.

Thus u=−a−2b and v=a−b. Since u+v=a−2b we have a=−b,
proving the third lift.

In row 4 put B={p,q}, C={u,v} in the order of the table.
The second equation compares four distinct projections,
giving

    b+p=−b−v,   a+u=−b−u,   D={−a−v,−b−q}.

So q=−a+v. The first equation has five distinct projections
on each side. At 4,1,−2,0 it gives respectively

    v=−c,     2p=v,     c+u=2a,     c+v=b+q−p.

Thus b=a−p, u=2a+v and a=−b−2u. Hence 6a=−3p so
p=−2a, b=3a, v=−4a, u=−2a and q=−5a. This is row 4.

## Projection to H

The common unit of a lifted row generates H, since the
differences of the class must generate G by FiveOther.md.
In particular H is cyclic of order 212. Row 1 is impossible.
The class in either orientation has an H column with three
entries. Their differences fill all five vertical shifts,
forcing an additive injection into H.

For the other rows use a generating coordinate w in the
group ring of H, choosing the sign to give the following
projections L of bar(P), M of Q. Write R=w+w^(−1)−1.

    row     L                       M
    2       w³+2w+2w²               2+w²+w³+w⁴
    3       2w^(−1)+w+w²+w³         2+2w+w²
    4       w+2w³+w²+w⁴             1+2w²+w⁴+w⁵

In rows 2 and 4 we have M=RL. In row 3 we have L=RM.
Reflect the whole packing if necessary so either the class
projects to L and holes to M, or vice versa. The class
must project to the factor without R. Otherwise at the sign
character, where R=−3, cancellation in the packing equation
would require an integral inverse to three. Neither factor
vanishes there by odd size.

Write J for the constant one. The projected multiplicities
of A are therefore J−R, since the class mask times J is 5J
and no Fourier coefficient vanishes by FiveOther.md. In
coordinates modulo 212 this gives a double at zero, empty
positions ±1, and singles at all remaining positions.
For row 2 the class is bar(P). Above coordinate 1 it has
phases 2 and 4 and above coordinate 2 it has phases 1 and 2.
These two differences forbid every phase separation in
the double of A, impossible.

## The two forced intervals

In row 3 the class Q has (coordinate,phase) pairs

    (0,0),(0,1),(1,1),(1,2),(2,2).

The holes bar(P) are (−1,0),(1,4),(2,2),(3,2),(−1,1).
The double of A has spacing two by the class at coordinate
zero. Its phases must be 4,1, since shifting them by 1,2
at coordinate one leaves only phase 4 there. Let p_j be
the singleton A phase at j, 2≤j≤210. At column two the
two phases p_2,p_2+1 must be 4,0 by the double and the
hole, so p_2=4. At column three we get p_3=3. For columns
j=4 through 210 the occupied phases are

    p_j, p_j+1, p_(j−1)+1, p_(j−1)+2, p_(j−2)+2.

Thus p_j=1−j by induction, as two consecutive phases
forming a given pair have unique initial phase.

In row 4 the class bar(P) has pairs

    (1,0),(3,4),(3,2),(2,2),(4,1),

and holes Q are (0,0),(2,1),(5,1),(2,2),(4,2).
The double of A has spacing one by the pair at coordinate
three. At column two the double shifted by two avoids
the holes 1,2. At column four it shifts by one and avoids
2. Thus the double must be 2,3. At column three all
positions except phase 3 come from the double, so p_2=3.
At columns four and five we get p_3=1 and p_4=4. For
j=5 through 210 the phases at column j+1 are

    p_j, p_(j−2)+4, p_(j−2)+2, p_(j−1)+2, p_(j−3)+1.

Thus p_j=2−2j by induction.

In either row the class of label positions A has the form
of a translate of

    {0,2,3,...,210,212}

in units of a generator of G. In fact in row 3 use (1,−1)
with phase offset one, and in row 4 use (1,−2) with phase
offset two. At positions zero and 212 these give just the
two phases above the double.

Return to the original additive map before any translations
of A, and subtract the position of the label 1 from these
integer representatives. Every label position is now in
[−212,212]. Every product relation with product at most
211 lifts to integer addition since its discrepancy is at
most 636, less than the group order 1060. No two representatives
differ by 211, because positions 1 and 211 of the original
interval were omitted. Thus reduction modulo 211 gives an
additive injection on the 211 labels, impossible by the
source lower bound. This finishes the mixed cases.
