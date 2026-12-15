# A collision at the edge of the inverse triangle

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary argument continuing scalar-gap.md. This proves a slightly stronger scalar gap bound and gives a boundary calculation that works independently of later disturbances. The conclusion concerns only a run of consecutive zeros. A way of forcing such a run from the single-pair hypothesis is still missing.

Use h=2^m≥8, b=h−1, P=h/2, H=P−1, M=b+2, C=2b+2, T=(b−1)C+b. Let f be the four-delay word of scalar-gap.md. Write E for the exact-one gate, c(k,t) for binomial(k,t) mod 2 with c(k,t)=0 if k<t, and ⊕ for XOR.

**Claim.** There are no T−h consecutive zero entries in f starting at a nonnegative index.

## 1. A necessary starting pattern

Suppose the gap occurs after an active index p+b. One may choose the last 1 before the gap. Then p≥0 by the initial ones at even indices through b+1. Write A_k(j)=f_{p−kT+j} and a_j=A_0(j). We have

    a_b=1,      a_j=0 for b<j<T.

As in the upper-end calculation of scalar-gap.md, for 0≤k≤b−1 we obtain

    A_k(kC+s)=a_s      (1≤s≤b, kC+s<T),
    A_k(j)=0           (kC+b<j<T).

Indeed for k≥1, at j≥kC+1 below T the output A_{k−1}(j) and the inputs at j−2 and j−M on that row vanish. Thus A_k(j)=A_{k−1}(j−C). The one-sided change to s≥1 is important here. Consequently

    A_{b−3}(−C)=1,   A_{b−3}(j)=0 for −C<j<0,
    A_{b−2}(s−b)=a_s for 1≤s<b.

For k≤b−4 the C entries before offset zero vanish. In particular p−(b−3)T≥C. It follows from the two-input rule at the lower end that

    A_k(0)=a₀ for 0≤k≤b−3,       A_{b−2}(0)=1−a₀,
    A_{k+1}(j)=A_k(j) ⊕ A_k(j−2)     (1≤j≤b+1, 0≤k≤b−3).

In the formula for A_{b−2}(0) the extra 1 at −C is the only short input.

There is no odd r in [1,b) with a_r=1. Otherwise choose the first such r. The local obstruction in §1 of scalar-gap.md forces a_{r+2}=0 since r+b>b. Then A_{b−2}(r)=A_{b−2}(r+2)=1 by the XOR formula and oddness of b−2. But A_{b−2}(r−b)=1 is another parent of the second of these bits. The same reasoning rules out a first positive even r<b when a₀=0. In the remaining case with a₀=0 there is only the 1 at b. The XOR formula extends to j=b+2 through k=b−3, since the short input at zero vanishes on those rows. It gives A_{b−2}(b)=A_{b−2}(b+2)=1, contradicting the second parent A_{b−2}(0)=1.

Thus a₀=a_b=1, every interior 1 has offset 2d with 1≤d≤H, and A_{b−2}(b)=1. In particular

    p≥(b−2)T−b.                                            (1)

## 2. The two-seed case

Suppose there are no interior ones. Here is a useful path test. From any active i<p there is an active i+T−a, a in {0,2,M,C}, by the equation at i+T. Follow such steps until first reaching [p,p+T). Starting at p−kT+j with 0≤j<T requires k+ℓ steps, ℓ≥0. Thus

    j+ℓT = δb + 2t + bz,   δ in {0,1},  0≤t≤k+ℓ, 0≤z≤2t.    (2)

Here t counts nonzero a, and z sums their coefficients of b. For k=0 the same statement holds with zero steps. If (2) has just one possible list of a, it excludes active children in any other direction, since they would give a path starting in that direction.

For k≤b there is no ℓ≥2 by ℓ(T−C)≤b+kC. For j=b,2b,3b the case ℓ=1 requires t=b−1 and z=2b−1+j/b−δ>2t. At ℓ=0 the only path for j=b uses all zero steps a=0. For j=2b,3b there is no path for k<b. At j=2b,k=b the only path uses all a=2. More generally, for j=2v,k=v, 1≤v≤b the path is uniquely all a=2, and for k<v there is no path. Indeed for ℓ=1 we need t=v−1 modulo b, t≤v+1, so t=v−1 and z=2b+1−δ>2t. For ℓ=0 we need t=v modulo b. The alternative t=0 for v=b is impossible.

We now get A_v(2v)=1 for v=0,…,b by induction. At the zero output A_{v−1}(2v) the preceding active bit A_{v−1}(2v−2) is the sole short input by the path test. This forces the long input. Hence p≥bT−2b, and the equations at A_k(b) for k<b have positive output indices. The pure path for b then gives A_k(b)=1 through k=b. In the equations at 3b+2, for k<b the short inputs are 0,0,1 at 3b,2b,b. Thus A_b(3b+2)=1 since a_{3b+2}=0 and b is odd. But A_b(2b)=A_b(b)=1, a contradiction.

## 3. Inversion up to the first disturbance

Now let 2d be the **first** interior 1. Put

    U_k(t,z)=A_k(2t+bz),
    W_t=R^t W₀,    W₀ the indicator of {0,1},
    (R W)(z)=E(W(z),W(z−1),W(z−2)).

The three short parents of U_k(t,z) lie at time t−1 and positions z,z−1,z−2 on level k. The long parent is U_{k+1}(t,z).

For 0≤k,t≤H, 0≤z≤h, the following identities hold.

    U_k(t,z)=c(k,t) W_t(z)        when z>2(t−d),
    U_k(d,0)=1 ⊕ c(k,d).                                    (3)

To check the time-zero condition for the first identity, an active A_k(j) for k≤H, 0≤j<T must have j=x+2s+by for an initial active offset x, with 0≤s≤k and 0≤y≤2s. Indeed A_k(j)=1 implies A_{k−1} active at j or one of the three short parents there. Negative offsets down to −C on the preceding rows vanish by §1. Iterating gives the assertion. For j=bz, an interior seed 2d' would need s≥b−d'≥P. The two initial endpoints can only give s=0. Hence U_k(0,z) vanishes off z=0,1, and those two bits are 1 by §1. At positive t, the initial level U_0(t,z) vanishes in the region of the first identity. All short parents there remain in this region, with negative z giving zeros since 2t≤b−1. Apply the inversion in inverse.md on this cone. The second identity follows by XOR at the lower end from a₀=a_{2d}=1 and all intervening even bits zero.

Write

    r = largest power of 2 dividing d,
    L = largest power of 2 dividing d+r.

Then r<L≤P. Either d+r<P, in which case d+r+L≤P and d+L≤H, or d+r=P, in which case L=P and d+L≤b. We will need only coordinates with t≤d+L, z≤2L≤h. Their offsets are below T. The recurrences used to solve for the next level have k≤b−2. For k≤b−3 all these output indices are positive by §1. At k=b−2 the outputs used below have offset greater than b and are positive by (1).

## 4. The two positions just beyond the disturbance

For 0≤e<L take t=d+e. We need two properties at the positions z=2e+1,2e+2.

* Both U_k(t,z) are zero for k<t.
* At k=t write v_e for their ordinary sum. For e≤r−2 we have v_e=2 if e is even and v_e=1 if e is odd. For r−1≤e≤L−2 we have v_e=0. Finally v_{L−1}≥1.

First suppose t≤H, so (3) applies. The explicit W_t is the time t+1 row from §2 of three-delay.md. In particular for even positive D, W_{D−1} has a 1 at 0 and the next 1 at 2s−1 or 2s, where s is the largest power of 2 dividing D. Indeed the least positive submask of D/2 is s/2. For D=d even and e≤r−2 the two positions lie strictly before the next 1 of W_{d−1}. In e+1 steps the isolated 1 at zero reaches 2e+2, and also 2e+1 exactly for even e, by the single-impulse formula of inverse.md. For e≥r−1 use D=d+r and evolve W_{d+r−1} by e−r+1 steps. The initial 1 at zero cannot reach either position. The next 1 is at 2L−1 or 2L, so cannot affect either until e=L−1. At that time the position of that next 1 still carries a 1, as it is the left edge of the component coming from the right.

Only d+r=P can require t>H. On W_H the only ones are at 0 and b. In the sector z>2(t−d), z≤h, the zero assertion for k<t continues by induction on t. Indeed U_0 there is zero and the three short inputs vanish for k<t−1. On the diagonal k=t the bits in this sector for z<b remain zero and the bit at z=b stays 1, as long as z=b lies in the sector. To see this use the equation on level t−1. The output is zero. There are no active short inputs for z<b and just one at z=b, by the same assertion one time earlier. This proves both properties for t>H, including the lower bound at the last time when 2e+1=b.

## 5. The edge itself

For 0≤e≤L put B_e(k)=U_k(d+e,2e). For k<d+e,

    B_e(k)=c(k,e).                                           (4)

Indeed this is (3) for e=0 up to the indicated level. For e>0 we have B_e(0)=0. Until level k=d+e−2 the two short parents off the edge are zero by §4. Hence B_e(k+1)=B_e(k) ⊕ B_{e−1}(k), which gives (4).

For 0≤e<L put D_e=B_e(d+e). We have D_0=0 by (3). At time d+e+1 and level k=d+e the output is

    B_{e+1}(d+e)=c(d+e,e+1)

and the sum of the short inputs there is D_e+v_e. If this sum is at most one and e<L−1, then

    D_{e+1}=c(d+e,e+1) ⊕ (D_e+v_e).                          (5)

If it is at least two the output must be zero. This last implication is valid even at an index where no equation is assumed, since two positive parents imply a strictly positive output index.

For 1≤j≤L the coefficient c(d+j−1,j) is 1 exactly when j=r or j=L. In fact its parity is the no-carry condition j AND (d−1)=0. Below place L the expansion of d−1 has all bits except r set, and the bit at L is clear.

For odd j<r we have D_j=0. At time d+j, its two off-edge parents at time d+j−1 are both active on level k=d+j. Indeed v_{j−1}=2, the time is within (3) as d+j≤H, and c(d+j,d+j−1)=1. For even positive j<r we have D_j=1 by (5) since D_{j−1}=0 and v_{j−1}=1. In particular D_{r−1}=0, also when r=1. Equation (5) now gives D_r=1 and D_e=1 through e=L−1, because all intervening v_e vanish and only the first toggle at j=r occurs.

At e=L−1 the output in (4) at level d+L−1 is 1, since c(d+L−1,L)=1. It has at least two active short parents, since D_{L−1}=1 and v_{L−1}≥1. This is the final contradiction.

The proof uses no computation. In §A of four-delay.md it permits shortening the target zero interval to T−h. It does not supply the erasure needed for an unrestricted exponent.
