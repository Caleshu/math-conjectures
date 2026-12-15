# Long reflected windows can have one pair

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This private note gives a limitation of a possible proof strategy. It is not a counterexample to Cassaigne–Finch. The initial block is deliberately different from the Ulam initial block.

Let J=2^r with r≥2, h=2^m≥4J, b=h−1, C=2h, M=h+1 and T=bC−M. Put

    L=3J/2−1,   n=LT+2(J−1)+3b.

There is a binary word x on [0,n] satisfying the four-delay rule

    x_i = [x_{i−2}+x_{i−M}+x_{i−C}+x_{i−T}=1]       (T≤i≤n)

for which the only pair of active indices summing to n, up to order, is

    p=(J/2)T+2(J−1),   q=(J−1)T+3b.

In particular n>4T and q−p>(J/2−1)T. The distance of each summand from the nearer end is p>(J/2)T. In every T consecutive positions there are at least three ones, and every 2T consecutive positions contain ones of both parities. There is no run of T−h zeros. Thus the issue with a test based on the middle of a reflected word persists even with these spacing and parity constraints imposed everywhere inside the window.

## Construction

Work on 0≤i<(L+1)T, then restrict to [0,n]. Start the short rule R with W supported on {0,1,3}, where

    (R W)(z) = [W(z)+W(z−1)+W(z−2)=1].

For k=L,L−1,…,0 put ones in block L−k at exactly the sites

    (L−k)T + 2t + bz,       0≤t≤k,  0≤z≤2t+3,
    binomial(k,t) odd,      (R^t W)(z)=1.

All other sites are zero. Write U=LC+3b. The bounds 2U<T and U+C<T follow from h≥4J. All offsets lie in [0,U], so even a sum of two offsets cannot carry into another block. The coordinate map (t,z)↦2t+bz is injective for 0≤t≤L+1 since b is odd and L+1<b.

On block L−k with k<L, a long input comes from the same offset on block L−k−1. Every active short input on the same block points to time t one higher, with z increment 0, 1 or 2. No active short input crosses a block boundary. It suffices therefore to check the gate on coordinates t=0,…,k+1, using zero outside the support range of each row. At t=0 the identical long input supplies W. For t≥1 write c=[binomial(k,t−1) odd], d=[binomial(k+1,t) odd] and let s be the sum of the three preceding bits of R^(t−1) W at the site. The short sum is c s and the long input is d [s=1]. If s≠1 the output is zero as required. For s=1 the exact-one gate gives c XOR d, which equals [binomial(k,t) odd] by Pascal's identity. This also handles t=k+1. All sites outside these coordinates have only zero inputs and output.

The fixed offsets 0,b,3b occur in every block. They give the three-per-T and parity bounds, and their gaps are b,2b,T−3b. On the other hand x_b=1 whereas the Ulam index word has f_b=0. The latter follows because the only available delay through b is 2.

## Uniqueness of the pair

Let k,k' be the two reverse block numbers. The no-carry bound implies k+k'=L. Then t+t'≤L<b and comparison modulo b gives t+t'=J−1. Thus z+z'=3. At z=0,1,2,3 the four bits of R^t W, in order, are

    1101  for t=0,
    1000  for odd t,
    1110  for even t≥2.

The three cases follow by direct application of R, since negative z stay zero. One time must be odd, so its z is 0. The even time must have z=3 and must therefore be zero. The odd time is J−1. For that bit to be active, the corresponding k must have all the low r bits set, by expanding (1+x)^k over the two-element field. In [0,L] this singles out k=J−1. The other reverse block number is J/2. Both indicated bits are indeed active, giving p and q.

## Scope

For every fixed radius measured in units of T one can take r large and obtain a self-reflected singleton with both summands and the midpoint away from either boundary by more than that radius. As m grows this example can also take J=h/4. Any uniform proof based only on applying the scalar rule inside a window of that kind needs added hypotheses distinguishing a window of the actual orbit. The construction does not say that any of these initial blocks are reachable from the Ulam seed.

The optional check window_check.py builds the first block with the short rule, propagates the other blocks by the scalar equation, and tests all potential summands at the displayed target. It uses only standard Python and does not enter the proof.
