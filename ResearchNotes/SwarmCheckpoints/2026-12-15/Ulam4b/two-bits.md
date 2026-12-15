# Two active bits in each full state

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary note. Use any odd b≥7, M=b+2, C=2b+2 and T=(b−1)C+b=2b²+b−2. The four-delay word f has f_i=0 for i<0, f_0=1 and at i>0 it is 1 exactly when a single one of its entries at offsets −2,−M,−C,−T is 1.

**Theorem.** Every T consecutive entries of f at nonnegative indices contain at least two ones. Equivalently, for three consecutive active indices x<y<z one has z−x≤T. In particular no solitary impulse in a whole state is reachable along this orbit.

## Proof

The elementary long-step argument guarantees another one within distance T after any 1. Use also the bound from scalar-gap.md that every spacing is at most T−b. The first two ones are at 0 and 2, so the statement about three consecutive indices is equivalent to the interval formulation.

Suppose y−x=L and z−y=R with L+R>T.

1. If R>C then the short parents of z are all zero. Therefore z−T is active, even though it is strictly between x and y. Hence R≤C and L>T−C>C. At y all short parents vanish too. Write p=y−T, so f_p=1. Put a=T−L, so x=p+a with b≤a<R≤C.
2. For 1≤j≤a the output at y+j vanishes. Among the three short inputs there is exactly one 1 if j is 2 or M and none otherwise. Indeed each candidate is strictly greater than x, and only y itself can be active. Hence f_{p+j} is 1 precisely for j in {2,M}. As f_{p+a}=1, we must have a=M. The interval [p,p+T) now has exactly the three active offsets 0, 2 and M.
3. Set A_k(j)=f_{p−kT+j}. For k=0,…,b−2 the top of this block propagates as follows.

       A_k(kC+M)=1,        A_k(j)=0 for kC+M<j<T.

   For k≥1 apply the equation on level k−1 at j≥kC+M, j<T. The output and both inputs at j−2 and j−M are zero by the preceding step. The long input must equal the input at j−C. This applies also if the output index is negative, since then both inputs are zero. An output at index zero cannot be zero. This proves the displayed statement.
4. Since (b−2)C+M=T−C+2, the last of the top ones gives

       A_{b−3}(2−C)=1,      p−(b−3)T ≥ C−2.

   For k≤b−4 all C positions just before p−kT vanish by step 3 on level k+1. All the equations on these levels at offsets 0 and 2 have positive output indices. At 0 the bit thus stays 1. At 2 only the short parent at 0 contributes, so this bit toggles. As b−3 is even, on level b−3 both offsets 0 and 2 are active. But the gate at 2 also has the parent at 2−C, contradicting its active output.

This proves the theorem. It is valid without the power-of-two assumption on b+1 and does not use one-more.md.

## Use in a reflected test

For any n the word g_i=f_{n−i} must have two ones in each T-position interval ending at or before n. In a disjointness test such as §A of four-delay.md, a marked interval of length T with at most one unmarked site therefore suffices. The same holds if extending the unmarked possibilities by the exact reverse rule into negative indices would produce such an interval. Reflection at negative i refers to entries of the candidate four-delay word after n, which is defined everywhere irrespective of the first-failure reduction.

These criteria exclude some sparse solutions of the finite constraint tests where arbitrary outer bits were allowed. They do not prove that enough positions become marked for every h.
