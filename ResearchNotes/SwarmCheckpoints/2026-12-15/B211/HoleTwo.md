# Two projected offsets for a 212-phase missing-color rule

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Suppose all missing colors H_+ have a common period quotient of order
212. Rename colors so H_+(x)=h(x) on G=C53 × K, where K is cyclic
of order four or a Klein group. Use the notation of Hole53.md for
the projection onto C53. The case c=3,d=2 there is impossible.

## The four-point equations

Let A be the full label histogram on G. For the indicator of the
ordinary color zero let u_z be its conditional frequency on the
phase h(x)=−z, by averaging on boxes. We have

    A*u=J−δ_0,      Σ_z u_z=1.

This makes convolution by A invertible on G since all transforms
on the right are nonzero. For every phase h(x) the conditional
frequencies for an ordinary color h(x)+z are therefore u_z.
The sums over K of A and u are precisely a and M/d from Hole53.md.

Write M={r,s} and set e=s−r≠0. Use indices j=0,...,52, with
z_j=−r+j e. Define A_j(v)=A(z_j,v) for v∈K. A row A_j has size
3 for even j and 5 for odd j. Indeed a_(z_j)+a_(z_(j−1)) is 8
except at j=0, where it is 6. The path of 52 ordinary edges has
equal endpoint counts, necessarily both 3.

Let p and q be the character sums of a nontrivial character η of K
against the two probability vectors 2u_(r,v),2u_(s,v) respectively.
Write b_j=Σ_v A_j(v)η(v). Evaluating the equation for the convolution
on each row at η gives

    p b_j + q b_(j−1) = −2 [j=0].

All b_j are nonzero since they are sums of an odd number of
fourth roots of unity. Thus both p,q are nonzero and b_j=ρ^j b_0
for 0≤j≤52 with ρ=−q/p. This is a Gaussian unit. In fact writing
ρ as a reduced Gaussian fraction, the 52nd powers of the denominator
and numerator divide b_0 and b_52 respectively. These two values have
absolute value at most three. Thus ρ^52=1 and

    ρ≠1,     p=−2/((1−ρ)b_0),     q=−ρ p.                       (1)

Every sign character consequently has ρ=−1 and p=q=−1/b_0.

## The Klein group

All three nontrivial characters are signs, so A_0+A_1 is two
everywhere by Fourier inversion. The three entries of the multiset
A_0 are either distinct or use multiplicities two and one.
At least two of the sign sums b_0 have absolute value one. For
three distinct entries this holds for all signs. For multiplicities
two and one it holds for both signs separating the occupied positions.
By (1) both probability vectors have character sums of absolute
value one at those two independent signs. Each is therefore a point.

## The cyclic group

Use the sign and the character with generator value i. The size-three
row A_0 has sign sum of absolute value one or three.

If the absolute value is one, the two probability vectors are
supported on the same parity by (1). Thus p,q for the order-four
character are on the same real or imaginary axis. This gives ρ=−1.
If instead the absolute value is three, A_0 is on one parity.
Its order-four sum is nonzero on the corresponding axis. The
sign sum at A_1 is opposite to that of A_0 and the row has size
five, so exactly one entry of A_1 has the original parity. Its
order-four sum has nonzero component on the original axis. Hence
ρ cannot be i or −i, and again ρ=−1.

We obtain A_0+A_1 equal to two everywhere as before. Three distinct
members of A_0 give order-four sum of absolute value one. With
multiplicities two and one on the same parity the absolute value
is also one. With two and one on opposite parities the order-four
sum has nonzero real and imaginary parts, impossible since the
sign has absolute value one and p=−1/b_0 must be on a single axis.
In every remaining case (1) forces both probabilities to have
absolute character sum one at order four, so each is a point.

## Conclusion

In both cases the ordinary color differs from h(x) by at most two
fixed group elements on a translation limit. As in Hole53.md,
this follows from the conditional frequencies and a simultaneous
avoidance of all zero-frequency events in each finite box, with
translations in ker h. This contradicts BinaryShift.md. Thus the
two-offset case is excluded, without assuming a period for C.
