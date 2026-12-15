# A boundary calculation in the fourth-delay case

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Here b is odd, at least 7. Use C=2b+2, M=b+2, T=bC−M and B=T−C. Write f for the four-delay word with f₀=1, negative indices zero. Fix n nonnegative, let g_i=f_{n−i} and let s be the first i≥0 with g_i=1. Equivalently n−s is the last active position up to n. There is no assumption on the count at n.

For integers k≥0 put

    a_k(j) = g_{s+kB+j},    H_k=s−kC,   r=floor(s/C).

For 0≤k≤r,

    a_k(j)=0      for −H_k≤j<0,
    a_k(j)=a₀(j)  for 0≤j<b.

In particular a_k(0)=1, so

    s+rB≤n,    rT+(s mod C)≤n.

This bounds the gap after the last active position by (floor(n/T)+1)C−1 even without using the stronger bound from one-more.md at large n.

Indeed the assertions at k=0 are the definition. If k<r and −H_k+C≤j<b, the equation at g_{s+kB+j−C} has output zero and the four inputs

    a_k(j−2b), a_k(j−b), a_k(j), a_{k+1}(j).

The first two are zero, so the last two are equal. The indices in g are nonnegative. If the corresponding output index in f would be negative then all the inputs are zero anyway. It cannot be zero since the output vanishes. This proves the induction.

For k<r the following additional constraints hold.

* a_k(2)=0. If this were 1, apply the local obstruction of scalar-gap.md at i=n−s−kB−2. The five prohibited zeros are guaranteed by H_k≥C.
* a_k(b) and a_{k+1}(b) are not both zero. Use j=b in the same displayed gate, which now has one known input a_k(0)=1.
* a_k(M)=a_{k+1}(M). Use j=M, with a_k(2)=0 and a_k(2−b)=0.
* a_k(C)+a_{k+1}(C)=1−a_k(M). This is the equation with output a_k(0)=1. Here n−s−kB≥B>0 from the bound already proved.

Thus a proposed disjointness between f and g on this part of the interval forces a zero of f on every one of the repeated sites s+kB. At most one unordered distinct representation allows these sites to include a smaller index of that representation, its reflection, or an equal-index overlap. The length r depends on s and may be zero. The calculation does not force an overlap or rule out a singleton for all s.
