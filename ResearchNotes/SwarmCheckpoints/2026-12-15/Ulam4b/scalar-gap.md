# A scalar gap bound for the four-delay word

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private note. Use h=2^m≥8, b=h−1, M=b+2, C=2b+2 and

    T=bC−M=(b−1)C+b.

Let f be zero on negative indices, f₀=1, and for i>0 put f_i=1 just when exactly one of f at i−2, i−M, i−C and i−T is 1.

**Lemma.** There are no T−b consecutive zeros in f at nonnegative indices.

This improves the elementary T bound using the exact location of T. It does not require an estimate of the period. In fact the proof works for all odd b≥3 with the indicated delays.

## 1. A local obstruction

There cannot be ones at i,i+2 and zeros at all of

    i+b, i+M, i+2b, i+C, i+C+2.

Indeed, the one at i+2 forces f at i−b to vanish since the input at i is already 1. In the three equations with outputs i+M, i+C, i+C+2 there is exactly one short input equal to 1, from i,i,i+2 respectively. Thus all three long inputs must be 1. The last long input has the first two as its short parents at distances M and 2, by 2M=C+2. This is impossible. Those two parents would be nonnegative, so the output in this contradiction would be strictly positive.

## 2. The upper end of a gap

First, T consecutive zeros are impossible. For a last preceding 1 at j the index j+T would then have only that input and would have to be active. Suppose a gap of at least T−b zeros occurs, and let q be the last 1 before it. Then q≥b. In fact f is 1 at the even indices from zero to b+1 by the initial recurrence, so a gap starting any earlier is impossible. Put p=q−b+1. On [p,p+T) all ones have offsets in [0,b−1]. Set

    A_k(j)=f_{p−kT+j},    a_j=A₀(j) for 0≤j<b.

We have a_{b−1}=1. For 0≤k≤b−1,

    A_k(kC+s)=a_s                       for 0≤s<b,
    A_k(j)=0                            for kC+b≤j<T.             (1)

To prove this inductively, for 1≤k≤b−1 take kC≤j<T. In the recurrence for A_{k−1}(j), the output and the inputs at j−2 and j−M vanish by the preceding step since C−M=b. Hence the input A_k(j) must equal A_{k−1}(j−C). If the output index is negative this still holds as both inputs are zero. It cannot be zero as the output vanishes. This proves (1). In particular the upper endpoint (b−1)C+b−1=T−1 on row b−1 must be active. Thus

    p−(b−2)T ≥ 1.                                                  (2)

## 3. The lower end and the meeting of the two calculations

Let r be the first s with a_s=1. The local obstruction shows A₀(r+2)=0 since every required zero to the right of r is in the gap. Here even r+C+2 is below T, also for b=3.

For 0≤k≤b−3, the C entries just before p−kT vanish, by (1) on row k+1. Indeed (k+1)C+b≤T−C. For 0≤j≤r+2≤b+1<M the two inputs from delays M,C therefore vanish in the equation for A_k(j). The output index is positive by (2). With two remaining inputs the gate is XOR, so

    A_{k+1}(j)=A_k(j) XOR A_k(j−2).

Negative j−2 here refers to one of the zeros just established. It follows that all entries before r in these lower strips remain zero, A_k(r)=1, and A_k(r+2)=k mod 2 for 0≤k≤b−2. At k=b−2 the latter bit is 1 since b is odd. Write x=p−(b−2)T+r. Then

    f_{x+2}=f_x=1,   f_{x−b}=A_{b−1}((b−1)C+r)=1.

The equality of coordinates here is exactly T=(b−1)C+b. The last two ones are distinct parents of x+2 at delays 2 and M. This contradiction proves the lemma.

## Consequences and limits

In §A of four-delay.md an erased block of length T−b already suffices. For a prospective first singleton at n>4T, a run of zeros in g_j=f_{n−j} of that length within [0,n] is likewise impossible. The lemma concerns all scalar indices uniformly. It does not prove that disjointness from the marked positions of f, even with no allowed exception, forces a block of zeros that long.
