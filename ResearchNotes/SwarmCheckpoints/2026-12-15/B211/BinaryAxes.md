# Two small prime directions in the binary completion problem

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use BinaryCompletion.md and Disjoint.md. In particular the 212 labels
including an added point have coordinates b_i in an elementary
abelian 2-group D and a_i in a finite abelian 53-group P. They tile
D × P with a complement U, whose slice C_y on D is supported over
the set Q⊂P of density 1/53. Write p=53. For a sign η of D let
c_η(y) be the Fourier coefficient of C_y. The characters η in E have
exactly p negative labels and satisfy η(b_2)=η(b_3)=1.

**Theorem.** Put W=⟨a_2,a_3⟩⊂P. For every active η∈E the function
c_η is invariant under pW and has zero sum on every coset of W.
Moreover Q is a transversal to length-p progressions along each of

    a_2,   a_3,   a_3−a_2,   a_3−2a_2.

In particular W/pW has dimension two. On each W-coset modulo pW,
Q has p points, and c_η is supported on these points with zero sum.
The theorem allows arbitrary exponents and rank of P.

## The additional transversal

The first three follow from BinaryCompletion.md, as does invariance of
Q under pW. For d=a_3−2a_2 consider any nontrivial character χ with
Q̂(χ) not divisible by 2 in the cyclotomic integers. By the
balanced-character check in BinaryCompletion.md there must be an η∈E
active at χ. In the 53 lists of four labels obtained there, each has
three positive η signs and one negative. But if χ(d)=1 the four
labels 27,36,48,64 have identical χ phase and must be in the same
list. All four signs are positive, a contradiction.

Since Q is invariant under pW, the Fourier transform of the integer
function Σ_(j=0..p−1) Q(y+jd) is divisible by 2 at every nontrivial
frequency. Its constant term corresponds to mean one. Fourier inversion,
using that |P| is odd, shows the function is everywhere odd. Its
values are nonnegative of mean one, hence identically one, as claimed.

## A block bound for the signed mask

Let χ have nonzero Fourier coefficient in c_η. It is nontrivial and
the tiling implies

    Σ_i η(b_i) χ(a_i)=0.

Group the labels by the exponents of χ, of order p^k, using a primitive
p^k-th root. At each lower remainder r modulo p^(k−1), the signed
counts on the p high digits are identical, say t_r. The signed total
on all labels is 2p, so Σ t_r=2. The counts need not all be positive.
If the sum of their positive parts is more than two, the following
point requires care. The mass of all positive labels is 3p, so the
only possible higher value is three. We address it explicitly below.

Partition the 211 arithmetic labels by their part m prime to 6. Each
block consists of m times the numbers 2^i 3^j at most 211/m, and
all signs in the block agree. Its length is denoted by ℓ_m.

If the positive mass of the t_r is three, no signs cancel at any
position. The p negative labels occupy the p digits of a single
lower remainder once each. Some negative m is at most 70, since
there are only 48 numbers prime to 6 in (70,211], and one extra label.
Thus m,2m,3m are all negative. Both χ(a_2) and χ(a_3) have exact order
p, which already gives the asserted frequency restrictions.

From now on Σ max(t_r,0)=2 and every t_r is nonnegative. Select 2p
positive indices by canceling opposite signs within each phase
position. They occupy either one lower remainder, two per digit, or
two different lower remainders, one per digit on each.

Suppose that within every smooth block any two labels of the same
lower remainder have the same entire phase. Then at most two
selected labels come from each block. The capacity sum is

    Σ_m min(2,ℓ_m) = 71 + 35 = 106,

counting m≤211 and m≤105 prime to 6. There is at most one further
point. The negative blocks lose at least two units of this capacity,
since some negative m≤70. This is impossible. Consequently there
are two labels in some block with the same lower remainder but
different full phases. In particular χ cannot be trivial on W.

## Bounding the slope of a high-order restriction

Suppose χ^p is nontrivial on W. The integer vectors (u,v) arising as
differences of smooth exponents in one block and satisfying

    χ^p(u a_2+v a_3)=1

all lie on one rational line. Indeed |u|≤7, |v|≤4, and any two such
vectors have determinant divisible by p, by multiplying the two
relations by the adjugate matrix. Its absolute value is at most 56,
and cannot be 53 since it would need to be 28+25 while 25 is not a
product of integers bounded by 7 and 4. Thus it vanishes.

Let (u,v) be a primitive vector on the line, and let d=u a_2+v a_3.
Its coefficient in any nonzero exponent difference above has
absolute value at most seven. Hence χ^p(d)=1 and χ(d)≠1 by the
previous capacity argument. Write 2^u 3^v=A/B in lowest terms and
put L=max(A,B).

We claim L<6. Within a smooth block the labels over one lower
remainder lie on a line with this primitive step. If j members
are present, the first smooth multiplier is divisible by B^(j−1)
and the bound 211/m is at least L^(j−1). If two different such
parallel lines both have j members, the bound is at least 2 L^(j−1).
Indeed for each line its first member has the form h B^(j−1) and
its largest numerator along the first j steps reaches h A^(j−1).
The h are distinct for different lines. Gaps on a line do not matter,
since the intervening smooth points lie within the same bounds.
If there is one target lower remainder with multiplicity two,
the number selected is still bounded by the number of actual labels
in it.

Thus for L≥6 the selected positive labels from block m are bounded by

    d_m = [m≤211]+[m≤105]+[m≤35]+[m≤17]+[m≤5]+[m≤2].

These sum to 71+35+12+6+2+1=127. Give the extra label cost d=1
and length one. For the negative blocks, including the extra label
if negative, the total cost must be at most 128−106=22. Their total
length is 53, so they must contribute at least 9 in total excess
ℓ−2d. The only positive excesses are as follows.

| m | 5 | 7 | 11 | 13 | 19 | 23 |
|---|---|---|---|---|---|---|
| ℓ_m | 14 | 12 | 10 | 9 | 7 | 7 |
| d_m | 5 | 4 | 4 | 4 | 3 | 3 |
| excess | 4 | 4 | 2 | 1 | 1 | 1 |

Here m=1 is necessarily positive in sign. The row for m=17 has
length eight and cost four, m=25 has length six and cost three,
and the other blocks with m≥29 have nonpositive excess by the same
short list of smooth multipliers.

The blocks 5 and 7 must both carry negative signs. Omitting either
would leave at most 9 in the table, and omitting just one forces
the block 35 to be negative with excess −1. This forces 125 and
175 negative too, each with excess −1. Both 11 and 13 must now be
negative. A positive 11 forces the negative blocks 55 and 77 of
excess −1 and −2, respectively. A positive 13 similarly forces
65 and 91. Either possibility loses more than the remaining margin
of two. The six forced blocks 5,7,11,13,125,175 have length 47 and
cost 19. There remain six in length and at most three in cost.
The only block with length six and cost at most three is 25, a
square and therefore positive. Any block of cost two has length at
most four and any block of cost one has length one. Thus there is
no possibility, proving the claim.

## Eliminating high order

The only primitive directions with L<6, up to sign, are the four
directions of the first part of this note. Keep the restriction of
χ to pW fixed and nontrivial. For every frequency of c_η having
this restriction the low relation line is the same, and the
character has exact order p on its direction d as shown above.
Project c_η to this frequency class by averaging its translates
under pW with the appropriate character weights. This projection
is still supported on Q, by invariance of Q. Its sum over each
length-p progression of step d vanishes, by the exact order on d.
Since Q meets each such progression just once, the projection
vanishes identically. This contradicts the choice of χ.

Thus c_η has only frequencies trivial on pW but nontrivial on W.
This proves both invariance under pW and zero sums along W. If
W/pW had dimension one, the transversal property would give only
one point of Q per W-coset modulo pW, forcing c_η zero everywhere.
Dimension zero is already impossible by the same transversal
property. Some active η∈E is required by BinaryCompletion.md,
so the dimension is two.

The result is restricted to a fixed completion and elementary
abelian 2-part. It leaves the possibility of nonconstant zero-sum
functions on the p-point sets of the W-planes.
