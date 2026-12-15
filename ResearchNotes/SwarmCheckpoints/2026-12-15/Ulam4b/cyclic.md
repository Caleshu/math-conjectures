# Boundary of the exceptional three-delay word

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary note. Write h=2^m≥8, b=h−1, C=2h, M=h+1, T=bC−M. Let u be the auxiliary word with just the short delays 2,M,C continued forever, even after the exceptional even term would change the odd membership rule.

Then Q=T+2M=bC+M is a period of u from index zero. In particular

    u_{Q−C}=1,   u_j=0 for Q−C<j<Q,   u_Q=1.

Indeed Q−C=T+2=b(2h−1). In the coordinates (z,t) of §2 of three-delay.md, this gives 1 at (2h−1,0). Both z=2h−2 and z=2h−1 vanish for 1≤t≤b since the rightmost possible positive-time position is 2h−3. The additional row z=2h starts with 0 by the wrap and stays zero for 1≤t≤b since both preceding rows vanish at positive times. For t=1 one must also include the preceding entries at time zero, both equal to 1, which force zero there.

The odd indices strictly between Q−C and Q correspond to z=2h−1, 1≤t≤b. The even ones use either z=2h−2 with t≥h/2 or z=2h after wrapping. This gives the claimed gap of length C−1. At Q the sole parent is Q−C, so the C-bit state ending at Q repeats that ending at 0, including the negative-index zero convention. The deterministic update gives the period. The cycle of parents through 0 on the quotient by Q goes through all the M+jC, 0≤j≤b−1, by the vertical axis in square.md or §2 of three-delay.md.

The four-delay word f agrees with u below T. At T the extra parent is 0 and all short parents vanish, so f_T=1. At T+2 the new input f_2 and the short parent f_T already preclude a 1. Thus the periodic extension of u is unavailable after the fourth even term. The relation T=Q−2M is still exact. In centered short coordinates i=kQ+Mt+bz, the long parent has coordinates (k−1,t+2,z), and the three short parents have coordinates (k,t−1,z+a) for a=−1,0,1.
