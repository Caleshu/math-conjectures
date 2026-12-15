# A period condition with T congruent to minus M

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary result for h=2^m≥512, b=h−1, M=h+1, C=2h, T=bC−M. The word f is the four-delay candidate, with support starting at zero. Write P=bC=T+M and assume n>4T.

**Claim.** If d divides P and f has period d on the T+d consecutive sites ending at n, there are at least two unordered pairs of distinct active sites summing to n. In particular d can be P itself. This is independent of the period classes in axes-period.md.

Suppose there is at most one pair. Extend g_i=f_{n−i} on 0≤i<T+d periodically to a two-sided word y of period d. It satisfies the reverse recurrence everywhere by using the original gates at i=0,…,d−1. It is nonzero by the bound on gaps. There is at most one index i in [0,T) where y_i=f_i=1 since i<n/2 there.

Write Y(q,r)=y_{br−Mq}. On this array

    Y(q,r)=E(Y(q−1,r−1),Y(q−1,r),Y(q−1,r+1),Y(q+1,r)).          (1)

Indeed the short steps are M−b,M,M+b and the long step is congruent to −M modulo P. The array is periodic of period C in r. If rows q=0 and 1 vanish identically then every larger row vanishes by (1). Every scalar site has a coordinate with q≥0, since gcd(b,M)=1 and one can increase q by b while increasing r by M. Thus zero on those two rows is impossible.

## A fixed Boolean implication

Choose a center R among the multiples of 16 in [0,C). Use the box

    −4≤q≤5,  −16≤j≤16,     r=R+j.

For every box cell form the least nonnegative residue i of b(R+j)−Mq modulo P. Mark it when i<T and f_i=1. Distinct cells have distinct residues. In fact reducing modulo b first gives equality of the q coordinates, and then equality of j modulo C suffices. At most one marked cell can have value one. The following finite test shows that these conditions imply

    Y(q,R+j)=0       for q=0,1 and −8≤j≤8.                         (2)

In the test take Boolean variables for the cells. For every pair of marked cells forbid both ones. Impose (1) on each complete gate. On any incomplete gate forbid a one output with two known inputs equal to one. Require at least one nonzero site in (2). For each of the following eight masks this is impossible. The masks are specified by h=512 and

    R = 0, 16, 48, 496, 512, 528, 560, 1008.

The script period_bc.py uses assertions, Python's standard library and CaDiCaL on the path. It computes f through T−1 directly and uses the positive-hint trace verifier in axes_robust.py. This verifier checks each learned clause by propagation using prior clauses, finishing at the empty clause. With CaDiCaL 3.1.0 the eight traces required respectively 352, 692, 983, 983, 636, 677, 677 and 620 checked steps. The particular lengths are not needed.

## Lifting the mask

For R=0,16 retain R. For 32≤R≤h−32 use 48. For |R−h|<32 retain the displacement from h. For h+32≤R≤2h−32 use 560. For R=2h−16 retain the displacement from 2h.

To verify this reduction, first reduce R+j−q modulo C to a value u in [0,C). The scalar residue before the final adjustment is bu−2q. A negative value requires adding P. The two comparisons with zero and T depend only on the corner offsets near u=0 and u=C−1. For example if u=C−1 then bu−2q−T=2−2q. All these cases are retained exactly. Discard the unmarked indices i≥T. For the rest use §2 of three-delay.md with canonical coordinates i=bz+2t.

* For q≤0 one has t=−q and z=u. At q=0 only the residue of z modulo four and the comparison with h matter. For the positive times through four all possible active z are at most eight.
* For q>0 one has t=b−q and z=u−2, with C added to z if bu−2q was negative. Negative z is inactive. Write s=floor(t/2)=h/2−1−floor(q/2) and l=floor((z+1)/4). The tests for active z use its residue modulo four, whether l is a submask of s, and the sign of 2l−s. For 0≤z≤C−1 the submask condition is just l AND floor(q/2)=0, depending only on z modulo 16. The sign is fixed in each of the two bulk ranges of R. In fact in the first range z≤h−19, and in the second z≥h+9. In the middle range |R−h|<32 the displacement from h is retained. At the outer edges z is within a fixed distance at most 40 from 0 or C, so the sign is fixed there too.

This proves that every marked set occurs among the eight listed masks. Running the script also checks the reductions on the full h=512 and h=1024 arrays separately. The centers cover all r modulo C by (2), giving the contradiction.

## Local use without periodicity

Write y_i=g_{i mod P} using residues in [0,P), without now assuming any period. Take the same box at a fixed R. If either target row has a one in (2), there must be a cell of the box with residue i and some a in {2,M,C,T} such that

    g_{i+a} ≠ g_{(i+a) mod P}.

Otherwise every folded gate in this box, including the implications on incomplete gates, follows from a true gate for g. All needed indices are below n. Thus (2) follows again, a contradiction. Necessarily i+a≥P for such a mismatch. This gives a constraint in the general case, but does not exclude all mismatches or resolve the remaining fifth-term question.
