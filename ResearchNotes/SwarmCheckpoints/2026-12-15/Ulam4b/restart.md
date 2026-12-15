# A drop and the holes in the initial sumset

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary result for the exact four-delay word f. Put h=2^m≥512, b=h−1, M=b+2, C=2h, T=bC−M and n*=T−b. Use the three-delay prefix result and four-delay.md, and the restrictions in two-bits.md, drops.md and drop-b.md. A pair is counted only once, with its smaller index strictly below its larger index.

## 1. Exact holes in the initial interval

For M≤u≤n*, there is a pair of active indices with sum u except exactly at

    u=4(lb+s),    l=h/4+D,    s=P+e,
    1≤D<P≤h/4,    P a power of two,     0≤e<D.                   (1)

At the exceptions there is no ordered representation even allowing a repeated summand. In particular the first exception is h²+3h+4. The positions below M use the elementary starting terms.

Here are details using §2 of three-delay.md. Set H=h/2. Write u=bw+2r canonically with 0≤r<b. For two summands bz+2t and by+2v we have

    z+y=w−2k,   t+v=r+kb,   k=0 or 1

in canonical coordinates. In the constructions we sometimes permit time b, using the wrap at that endpoint. We have 0≤w≤2h−3. If w=0 use index zero and the bit at 2r. If w=1 then r≥1 and we can use M and 2r−2. For w≥2 with the time-zero bit at w active, use bw and 2r. These choices are distinct within each pair.

If w=4l+1≤h with l≥1, an odd r allows z=1,t=r and y=4l,v=0. For r=2s with s≤l take

    z=4l−1,   t=2l,    y=0,    v=b+2s−2l.

The point at 4l−1 is the rightmost start of that even-time row. For s>l take z=4l,t=2l+1 and y=1,v=2(s−l)−1. This uses the triple following that same start.

The remaining w have the form 4l>h. Write l=h/4+D. For r odd use z=1,t=r and y=w−1,v=0. For r=0 use z=2 and y=w−2 at time zero. Now write r=2s>0 and s=P+e where P is the highest power of two at most s. In particular P≤h/4. Try t=2(H−1) and v=2s+1, so k=1. Write j,j' for the two start indices of the prefix formula, meaning that a left start has coordinate 4j and a right start 4j−1.

* If P≤D take j=h/4+D−P, j'=P. Both starts are on the right. Take z=4j−1, y=4j'−1.
* If P>D and e≥D take j=h/4−1+D−e and j'=e. Both starts are on the left. Take z=4j, y=4j'+2.

In each case j is a submask of H−1 and j' is a submask of s, and the required sum of coordinates is 4l−2. The times differ modulo b. All indices are nonnegative and at most u.

It remains to show impossibility when P>D and e<D, so s<l. For k=0 with one time zero, the other start at 2s must be on the right, since a left start would require a time-zero coordinate 4(l−j)>h to be active. Indeed a left j is at most e<D. For a right start, j≥P>D and the other coordinate 4(l−j)+1 lies below h and is absent too. With two positive even times their starts must both be on the left by reduction modulo four. Their start indices would have to sum to l even though the half-times sum only to s. With two odd times the half-times sum to s−1 and the sum of coordinates is at most 4(s−1)+4<4l. This estimate includes time 1.

For k=1 one time is even and the other odd. Their half-times x,x' sum to H−1+s. Each lies between s and H−1. Thus at least one has highest power of two H/2 and the other has highest power at least P. The even-time point is a single start, while the odd-time one belongs to a triple. For coordinate sum 4l−2 they must be either two right starts with j+j'=l or two left starts with j+j'=l−1, the latter using the last bit in the triple. In the right case the sum of start indices is at least H/2+P>l. In the left case the sum is at most

    H−1+s−H/2−P = h/4−1+e < l−1.

This proves (1). The smallest choice is D=1,P=2,e=0. All the described exceptions meet the upper cutoff because w≤2h−4 and r≤h−2.

## 2. Consequences of a drop to two sites

Call a shift ending at a a drop if [a−T+1,a] has two active sites and the preceding T-bit state had three. Here a≥T. Assume n>4T, and let s=n−a≥0. We prove that at least two pairs occur at n whenever

    0≤s<b+2(T−4b−2)       and       s−b is not in (1).             (2)

In particular a putative singleton has at least three active sites in its final T entries. No drop could have occurred in the preceding b+h²+3h+3 shifts, including the shift ending at n. The possible occurrence of the drop itself is left open.

By drops.md and drop-b.md, put p=a−T. We know f_p=1 and the only two active sites in (p,a] are

    x=a−3b−2,     y=a−M.

The gates at x and y have no short parent active. The zero at x+M=a−2b has just x as an active short parent. Hence f_{a−j}=1 for

    j=M, 3b+2, T, T+M, T+2b, T+3b+2.                            (3)

The first active site after a is a+b=y+C. In fact all the other short children of x,y lie at or below a. The first new possible long input from (p,a] is x+T. Consequently we have an exact copy

    f_{a+b+i}=f_i       for 0≤i<L,         L=T−4b−2.              (4)

After the initial bit, all short inputs from before a+b vanish, and i<L prevents any further long input. This proves (4) by induction.

To use (3) at sum n it suffices to find two indicated j with f_{j+s}=1. For 0≤s<b the following choices work.

    condition on s          first j       second j
    0                       M             T
    1 mod 4                 M             3b+2
    3 mod 4                 M             T+3b+2
    4                       M             3b+2
    0 mod 4, s≥8            M             T+2b
    2                       3b+2          T+M
    2 mod 4, s≥6            T             T+M

For clarity, use the prefix formula and the rows H_z(t)=f_{T+bz+2t} of square.md. On [0,b], H_0 has support 0 and odd times at least 3, H_1 even times at least 2, H_2 time 0 and even times at least 4. For s equal to 1 modulo 4 the entry 3b+2+s is C+2v with v=(b+s)/2 even and 2≤v≤b−1, active by the paired square. For s equal to 3 modulo 4 use H_2((M+s)/2). For s=2,4 the short entry 3b+2+s uses row 3 at times 2,3 respectively.

For s=b use (4) with i=0 and smaller summand zero, and use j=T+3b+2 in (3), since H_4(1)=1. For s=b+u with 1≤u<M odd, take j=M,T+2b if u≡1 modulo 4 and j=T,T+M if u≡3 modulo 4. The former choices use row 1 of the prefix at odd time (M+u)/2 and H_2((b+u)/2). The latter use H_0(s/2) and H_1(1+s/2), including H_1(b+1)=H_3(1)=1. To check the two further entries, H_3(0)=H_4(0)=0 by the wrap and both H_3(1),H_4(1) have exactly one input, H_2(0). In all these cases the indicated smaller summands are below n/2 since n>4T.

For even 2≤u<M, or for M≤u<L outside (1), use any pair i<i' with i+i'=u from the initial segment. By (4), both

    (i, a+b+i')    and    (i', a+b+i)

are pairs at n. Finally take L≤u<2L outside (1). There are at least two distinct unordered pairs at u by §1, the three-delay prefix count and four-delay.md §C, except at u=n*. For each use its smaller index i<L in (4) and leave the larger one unchanged. At n* use both orders of its two distinct indices h²−3h and h²−h, which are both below L. All unchanged indices are below n/2, so every pair counted here has distinct summands and different choices yield different unordered pairs.

Every state has weight at least two by two-bits.md. If the state at n had weight two, consider the most recent drop, which exists since the initial state contains more than two ones. The shift at a+b increases the weight to three, as x,y are then still present, so s<b would have to hold. This contradicts (2).

## Scope

The proof through a+b+h²+3h+3 uses no conjectural information on the orbit. The further range in (2) leaves precisely specified offsets out of the argument. A hole at u in the initial sumset does not imply a hole at n. Other parts of the word can still supply pairs. None of the conclusions gives a general exclusion for a trajectory with no drops.
