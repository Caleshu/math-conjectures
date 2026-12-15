# Excluding configuration B

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Supplement to drops.md. Let h=2^m≥32, b=h−1, M=b+2, C=2b+2 and T=bC−M=(b−1)C+b. Write E for the indicator that the sum of the arguments is one. Use f_i=0 at negative i, f_0=1 and

    f_i = E(f_{i−2}, f_{i−M}, f_{i−C}, f_{i−T})    (i>0).

This proof rules out the following configuration at any p≥0.

    f_p=1,    the only ones in (p,p+T] are at p+b and p+T−C.       (B)

The proof uses one small enumeration independent of h in §4. The exact computation is in drop_b.py. No information about other possible configurations of weight two is assumed.

## 1. Coordinates and support

Suppose (B) holds. Set O=p−C. The active offsets on [O,O+T) are exactly

    0, 2, M, C, C+b.                                             (1)

Indeed the gates at p+T+j for −C≤j<0 are known. The one at j=−C has no short input. A single short input occurs at j=−2b,−b from that one. This fixes all their long parents, proving (1) and O≥0. We also have f_{O+T}=1.

Use

    V(k,z,t)=f_{O−kT+2t+bz},    L_a(k,t)=V(k,2t+a,t).

The three short parents of V(k,z,t) have the same k, time t−1, and spatial coordinates z,z−1,z−2. The long parent is V(k+1,z,t). Similarly the three short parents of L_a(k,t) use subscripts a,a+1,a+2. A gate with output zero is valid even at nonpositive positions. For an active output we check positivity whenever using the gate. Two active parents always force a zero.

Here are the support estimates used below, for k≥0. For an active V(k,z,t) with 2t+bz<T one must have integers ℓ≥0 and m' with

    u=t−ℓ+m'b,    v=z+ℓ(2b+1)−2m',
    0≤u≤k+ℓ+1,    0≤v≤2u+1,     u=0 implies v=0.                (2)

Indeed follow active successors by steps T−e with e in {0,2,M,C} up to the first site in [O,O+T). The gate at the current site plus T guarantees an active successor. At least k steps are needed. In k+ℓ steps the sum of the e values plus the final offset in (1) is 2t+bz+ℓT. Each nonzero choice contributes 2+bj with 0≤j≤2. The final offset contributes either zero or 2+bj with 0≤j≤3. Equating this to 2u+bv gives (2) since b is odd. In particular

    2u+1−v=2t+1−z−ℓ+C(m'−ℓ),      k≥t+m'b−2ℓ−1.                 (3)

Consequences used below are as follows.

* At z=−1 or −2 for 0≤t≤b−1 the bit is zero if k≤t+b−4. Indeed m'≥ℓ by (3) and ℓ=0 is impossible by the lower bounds on u,v.
* At z=0, 1≤t≤b the bit is zero for k<t−1. Again m'≥ℓ, except potentially ℓ=0,m'=−1,t=b, which gives u=0,v=2.
* For a=2,3 and 0≤t≤b−2 the bit L_a(k,t) is zero for k≤t+b−2. Here m'≥ℓ+1. Also L_1(k,0)=0 through k=2b−4. For this last assertion ℓ=0 would force u=0,v=1 or v<0, and ℓ≥1 requires m'≥ℓ+1.
* For a=0,−1 and 1≤t≤b−1 we have L_a(k,t)=0 when k<t−1, since m'≥ℓ.

## 2. The two outer columns

Write α(k,t)=V(k,0,t), β(k,t)=V(k,1,t), and λ_t(k) for binomial(k,t) modulo two. Then

    α(t−1,t)=1      (1≤t≤b).

Start with (1). To advance, for 2≤t≤b use the zero output α(t−2,t) from §1. Its only active short input is α(t−2,t−1) by induction and the negative-z bound. This forces the active long parent. In particular O≥(b−1)T−2b. Thus on k≤b−2 all the gates with nonnegative offset used below have positive indices. On k=b−1 this is true for offsets larger than 2b.

We next obtain

    L_1(k,1)=1                        (0≤k≤b−1),
    L_1(k,t)=λ_{t−1}(k)               (2≤t≤b−2, 0≤k≤b),
    L_1(k,b−1)=1 ⊕ λ_{b−2}(k)         (0≤k≤b+1).                 (4)

Here ⊕ means addition modulo two. For the first equality, the short parents at time zero all vanish on k≤b−2, so invert from (1). For the second equality, the short parents with subscripts 2 and 3 vanish on k≤b−1 by §1. Thus inversion is Pascal's rule in k, starting with zero at k=0, since a single possible short input simply toggles the long parent. At t=b−1 the initial bit is f_{O+T}=1, and the same argument works through the gate at k=b−1. In particular L_1(b,b−1)=0 as b is all ones in binary. The zero output there and L_1(b,b−2)=1 give L_1(b+1,b−1)=1 too. This last bit is f_{O−bT}. Hence O≥bT.

We have L_1(k+1,b−1)=α(k,0), giving α(k,0)=1 through k=b−4, then 0,1,0,1 at k=b−3,…,b. Consequently

    α(k,t)=λ_t(k+1)          (1≤t≤b, 0≤k≤min(b−1,b−4+t)).        (5)

For the step from k−1 to k, the two negative-z short parents vanish by §1 and the other one has the formula at t−1. The initial values follow from (1). Similarly

    β(k,1)=λ_1(k+1)           (0≤k≤b−3).                         (6)

Here the other short inputs are V(k−1,−1,0) and V(k−1,1,0), both zero. Finally L_0(b−2,1)=1. In fact L_0(0,1)=1 and it toggles by α(k,0) for k=0,…,b−3 since V(k,1,0) and V(k,2,0) vanish there. The number of toggles is b−3, even.

We will also need

    β(b−2,b−1)=1.                                                (7)

The gate L_1(b−1,1)=1 has the active parent V(b−1,2,0)=α(b−1,b), so V(b−1,3,0)=0. Now use the zero gate V(b−2,3,0) with that zero long parent. Its three short parents are β(b−2,b−1), α(b−2,b−1)=1 and V(b−2,−1,b−1)=0. This proves (7).

## 3. A forced bit

Put

    x=α(b−2,1),   y=β(b−2,1),   s=V(b−3,−1,0),   z=V(b−3,−2,0).

Both α(b−3,1) and β(b−3,1) are one by (5),(6). Their gates give

    x+s+z=1,      y+s=1.                                         (8)

We claim x=0. Suppose x=1, so y=1 as well. We show inductively that for 2≤t≤b−1,

    β(k,t)=0                 for t even, 0≤k≤b−2,
    β(k,t)=λ_t(k+1)          for t odd,  0≤k≤b−1.

At t=2 the two short inputs α(k,1), β(k,1) coincide for k≤b−2. At k=b−2 they are both one. Hence that output vanishes and by descent the others do too, since when both inputs vanish the remaining short input V(k,−1,1) is zero for k≤b−3. At odd t≥3 the short inputs on k≤b−2 are zero except possibly α(k,t−1) by induction and §1. Invert from β(0,t)=0 by Pascal's rule using (5). At even t≥4 the two short inputs α and β at t−1 again coincide through k=b−1, where both are one. Descend as before, using the negative-z estimate when the two coincide at zero. This contradicts (7).

## 4. A fixed triangle at the wrap

Set H=h−2 and use coordinates

    R(j,q)=L_1(b−j,h−q),    S(j,q)=L_0(b−j,h−q),
    Z(j,q)=L_{−1}(b−j,h−q).

For 3≤q≤H, 0≤j≤q,

    R(j,q)=[j is a binary submask of q]                           (9)

by (4), since k=b−j and t−1=b−q are binary complements of j and q within m places. The bit L_2 vanishes here by §1. We therefore have

    S(j,q−1)=E(S(j−1,q−1), R(j,q), S(j,q)),
    Z(j,q−1)=E(Z(j−1,q−1), R(j,q), S(j,q), Z(j,q)).             (10)

At j=q both outputs are zero by §1 since the new time is k+2. For q=2 we have R(2,2), R(1,2), R(0,2) equal to 0,1,0 by (4), and L_2(b−j,b−1)=V(b−j−1,1,0)=0 for 0≤j≤2. Thus (10) also holds at q=2 for those j.

We know S(2,2)=s and Z(2,2)=z. Moreover S(1,1)=y because bC=T+M. From (8) and x=0 we get

    S(2,2)+Z(2,2)=1,      S(2,2)=1 or S(1,2)=0,

since if s=0 then y=1 and the gate for S(1,1) already has R(1,2)=1. These conditions and (10) imply

    S(0,2), S(1,2), S(2,2) = 1,0,1.                              (11)

Here is the full finite check. Start with every pair of binary strings of length eight as the two rows S,Z for q=7, in increasing j order. At each q=7,6,5,4,3 choose the two new boundary bits S(−1,q−1), Z(−1,q−1) in all four ways. Generate both new strings at j=0,…,q in order using (9),(10). Require both last bits zero, remove them and forget duplicates. The counts including the initial count are

    65536, 479, 105, 72, 33, 17.

Of the final 17 pairs just (101,000), (101,010), (101,100) meet the two conditions. This gives (11). The standard-library script drop_b.py implements exactly this enumeration.

Now y=0 by (8), so (10) at j=1,q=2 forces S(0,1)=1. At j=0,q=2 it gives S(−1,1)=0.

## 5. Beyond the wrap

Write v_q=S(−1,q) for 2≤q≤H−1. For l≥1 and 3≤q≤H−l we have

    R(−l,q)=0,   L_a(b+l,h−q)=0 for a=2,3.                      (12)

Indeed t=h−q≥l+2 gives the last two zeros by §1. For l=1 both L_1(b,t) and L_1(b,t−1) equal one by (4). Inversion forces zero on the next level. For l≥2 the analogous pair are both zero by induction and the other short inputs vanish by §1, proving (12) even if a zero gate has nonpositive index.

Using (10) at j=0 gives

    S(0,q)=[v_q+S(0,q+1)=0]           (2≤q≤H−1).                 (13)

Suppose the first 1 in v occurs at q=L. By (11),(13) we have S(0,q)=1 precisely at even q through L, so L is odd. For l≥1 and q≥2 with l+q+1≤H, (12) gives

    S(−l−1,q)=S(−l,q) ⊕ S(−l,q+1)

whenever S(−l,q)=0. That condition suffices. Induction from v gives zeros at l+q≤L and ones at l+q=L+1. In particular S(−(L−1),2)=1. Its scalar index is O−(b+L−2)T−b, necessarily nonnegative.

It follows that the positions for R(−l,2) and S(−l,1) have positive indices for 1≤l≤L−1. All those R bits equal one. Indeed R(0,2)=0 and R(0,3)=1 force R(−1,2)=1. Thereafter the short inputs at q=3 vanish by (12). Also L_2(b+l,b−1)=V(b+l−1,1,0)=0 in this range by §1. Consequently

    S(−l,1)=[S(−l−1,1)+S(−l,2)=0]        (1≤l≤L−1).

Starting with S(−1,1)=0 and the zeros S(−l,2) for l≤L−2 this gives S(−l,1)=1 exactly at even l through L−1. But L−1 is even and its input S(−(L−1),2) is one, a contradiction.

Thus all v vanish. By (13) S(0,q)=1 exactly at even q through H. At t=2 we have S(1,H)=0 because S(0,H)=L_1(b−1,1)=1. Also S(2,H)=0 because L_1(b−2,1)=L_0(b−2,1)=1. In (10) with j=1 the first two inputs coincide since R(1,q) equals the parity of q. By descending induction S(1,q)=0 throughout 2≤q≤H. Therefore

    S(2,q−1)=S(2,q) ⊕ [q has its twos bit set]     (3≤q≤H).

The number of toggles is h/2−2, even. Hence S(2,2)=0, contradicting (11) and ruling out (B).

## Scope

For a drop to two active sites as in drops.md only case A remains after this proof. The argument uses the full scalar wrap at both T and b. It supplies no direct lower bound for the number of representations of a large sum.
