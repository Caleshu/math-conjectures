# Asymmetric real lists of sizes five and four

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let X,W be rational multisets of lengths five and four. Suppose
their sum with multiplicities is symmetric and neither list is
symmetric. Up to separate translations, common scaling and a
possible simultaneous reflection, the following list suffices.

    No.   X                  W
    1     0,2,3,9,11         0,5,9,12
    2     0,1,4,8,12         0,5,10,11
    3     0,1,3,4,7          0,3,5,6
    4     0,3,4,7,11         0,5,7,10
    5     0,1,2,4,8          0,5,6,7
    6     0,1,7,9,13         0,3,5,6
    7     0,3,11,12,19       0,5,7,10

## Setup

Scale initially to integers. The polynomial W(x) of the four
terms must have no repeated exponent. Here is the justification.
Write W* for its reciprocal, after moving the minimum to zero.
All roots of the greatest common divisor of W and W* are roots
of unity. Indeed if the exponents are 0,d,e,M, the difference
of the polynomials is a monomial times
(1−x^|d+e−M|)(1+x^(e−d)) up to sign, and d+e≠M by asymmetry.
The polynomial W is primitive since otherwise its two pairs of
equal exponents would make it symmetric. By the symmetry of the
product and Gauss's lemma, W divided by the monic common divisor
divides the reciprocal polynomial of X. Its augmentation divides
both four and five. The common divisor thus has value four at
one. Hence it contains at least two cyclotomic factors of order
a power of two counted with multiplicity, by the values of
cyclotomic polynomials at one.

If W has a repeated exponent, a zero on the unit circle requires
the other two terms both to be its negative. Thus there is no
triple exponent, and any such root of two-power order has the
unique possible order fixed by the 2-adic valuation of the
difference from one of the other exponents. This root is simple
since otherwise those other exponents would sum to twice the
repeated one by differentiation, making W symmetric. This
contradicts the preceding count.

Write the sorted lists now as

    X=(0,a,b,c,L),          q=L−c,
    W=(0,d,e,M),            f=M−e,   h=e−d,   g=M−d=f+h.

Reflect and rescale so d−f=2. Then e=d+h, h>0 and f>0.
The mean of the product is its center, yielding

    L=2(a−q)+2b+5.                                           (1)

Throughout we remove opposite entries whose sum is K=L+M.
For brevity call a comparison on a remaining list the equation
that its minimum plus maximum is K. All listed entries can occur
with multiplicity. A useful form compares the minimum with the
smallest gap K minus an entry. After removing 0,K we have
min(a,d)=min(q,f), so a=min(q,f) since d>f. In fact a>0 unless
also q=0. In that exceptional case the entire argument for a=q
below still applies.

## Matching outer gaps of X

Suppose a=q. Then L=2b+5. Remove the symmetric contributions of
0,a,c,L in X with 0,M in W, starting from the full sum again.
Comparison gives min(b,d)=min(L−b,f), hence f=b. Remove b,L+e.
The next minimum d must equal min(L−b,g,b+a), so a≥2,h≥2
and at least one equals two.

If h=2, remove d,L+d. In this case M=2b+4. The next comparison
of the eight terms

    b+M, b+d, b+e, a+d, c+d, e, a+e, c+e

forces a=4. Indeed the minimum is e=b+4 and the smallest
opposite gap is min(L−b,a+b). Remove e,c+e. The remaining six
have minimum b+6 and maximum 3b+4 since b≥4. Their sum differs
from K=4b+9, impossible.

If a=2 and h>2, remove d,c+e. The comparison of the remaining
eight gives b+4=min(b+5,b+h), so h=4. Remove a+d,L+d.
The remaining six are

    3b+6, 2b+2, 2b+6, 3b+5, b+6, b+8.

Comparison gives min(2b+2,b+6)=b+5, hence b=3. This gives
case 1.

## Unequal outer gaps of X

We have a=f<q, d=a+2, e=a+2+h, M=2a+2+h and g=a+h.
After removing 0,K and a,L+e, the next comparison is

    min(b,d)=min(q,g).

### I. The case b=q≤d,g

We have L=2a+5. Again start by removing the symmetric contributions
of 0,b,c,L with 0,M. Remove a,L+e. The remaining minimum d gives
d=min(L−a,b+a,g), so b,h≥2 with one equal to two.

If b=2, remove d,c+e. The eight entries are

    a+M, a+d, b+d, c+d, L+d, e, a+e, b+e.

As 0<a<2, comparison forces h=a+2 by 2a+2=min(a+h,a+5,3a+3).
Remove a+d,L+d. Now a+4 must have partner 4a+5, the maximum
of 4a+4,3a+5,2a+6. Hence a=1/2, giving case 2.

If h=2, remove d,L+d. The remaining eight are

    a+M, a+d, b+d, c+d, e, a+e, b+e, c+e.

Comparing gives min(a+2,4)=min(5,b). For a≤2 we have b=a+2.
Remove a+d,c+e. The minimum a+4 needs partner 3a+5 and the
maximum is max(3a+4,2a+6). This gives a=1 and case 3.
For a≥2 we have b=4. Remove e,c+e. Now the maximum 3a+4
requires min(2a+2,a+6)=a+5. Thus a=3 and we obtain case 4.

### II. The case b=g<q and b≤d

We have h≤2. In addition to 0,K and a,L+e remove b,L+d.
Comparing the fourteen remaining terms forces q=min(c,d).
If q=c≤d, equation (1) gives q=a+h/2+5/4, hence h≤3/2.
Remove c,c+M. The minimum d now needs opposite gap
min(L−b,q+a,M,L), forcing q=2. Thus a=3/4−h/2,
b=3/4+h/2, L=4 and M=7/2. Remove d,q+e, then 4,7/2 and
4+a,7/2−a. The remaining six relative to 7/2 are
−h,0,0,h,a,b. Their minimum and maximum must sum to 1/2, so
a=1/2, giving case 5.

If q=d<c then L=2b+1 and 3/2<h<2. Remove d,c+M. The minimum
is min(c,2a+2) with opposite gap min(b+1,2a+2).
Here c=b+h−1<b+1, so 2a+2≤c. Remove a+d,c+e. The minimum
is now c with opposite gap b+1, impossible.

### III. The case q=d<b and d≤g

Remove d,c+M after the original four terms. Here L=2b+1.
The two copies of L, from L and c+d, pair with the two copies
of M, from M and a+e. This leaves

    b,c,a+d,b+d,L+d,e,b+e,c+e,a+M,b+M.

The comparison is min(b,2a+2,a+h+2)=min(b+1,2a+2,a+h).
If the minima are both 2a+2, remove a+d,c+e. The next
comparison gives min(b,e)=min(b+1,g), so b=g. Otherwise
the displayed comparison already forces b=g.

Thus b=a+h with h>2. From the list of ten remove b,L+d.
We have c=b+h−1. Comparing gives min(c,2a+2,e)=min(b+1,2a+2).
Since c,e>b+1, remove a+d,c+e. The maximum b+M now requires
a partner b+1, whereas the minimum is greater than b+1.
This is impossible.

### IV. The case d=g<b,q

We have h=2, e=a+4, M=2a+4. Remove d,L+d in addition to
0,K and a,L+e, then L,M. The remaining twelve are

    b,c,2a+2,b+d,c+d,e,M,b+e,c+e,a+M,b+M,c+M.

Their comparison gives q=min(b,2a+2,e). If b=q then starting
again with the symmetric contributions of 0,b,c,L as in I
gives the same comparison min(a+2,4)=min(5,b) there.
In particular b≤d, contrary to this case. So q<b.

If a≤2, q=2a+2, L=2b−2a+1, c=2b−4a−1 and b≥4a+1.
Remove 2a+2,c+M. The comparison becomes

    min(b,a+4)=min(b−2a+1,3a+2).

The remaining possibilities are as follows.

* At a≤1/2 with b=3a+2, remove b,c+e. The minimum c and
  maximum b+M then sum to 7a+9 instead of 6a+9.
* At a=1/2 with 3<b≤7/2, remove b,b+M. The minimum c and
  maximum c+e force b=13/4. After removing these the minimum
  and maximum are 9/2 and 31/4, whose sum is not K.
* At a=1 with b≥6, remove e,c+e. The minimum 6 requires
  max(2b−2,b+6)=2b−1, giving b=7 and case 6.
* At 1<a≤2 with b=3a+3, remove e,b+M. The minimum M and
  maximum c+e force a=2. Removing them leaves minimum nine
  and maximum fifteen instead of a sum of 23.

If a>2, q=a+4, L=2b−3, c=2b−a−7, b≥a+7.
Remove e,c+M. Comparing gives min(b,2a+2)=min(b−3,2a+4),
so b=2a+5. Remove 2a+2,b+M and then M,c+e. The minimum b
requires max(4a+5,3a+9)=4a+6, forcing a=3 and case 7.

The cases above cover the four ways for the two minima to agree.
Ties do not affect the comparisons, since equal numerical entries
are removed as individual copies. This completes the classification.
