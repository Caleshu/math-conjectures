# Exact inversion on a triangle

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary note. The long delay can be treated as a direction in which one reads the recurrence backwards. This works without division or an invertibility assumption on the exact-one rule. The starting data in this note are special. Whether they or a suitable substitute must occur at a singleton is open.

Write E for the indicator of argument sum one. For a binary function W on the integers set

    (R W)(z) = E(W(z), W(z−1), W(z−2)).

Let H=2^a−1 for an integer a≥1. Consider binary A_k(t,z), for 0≤k≤H, t≥0. Set s_k(t,z)=∑_{j=0,1,2} A_k(t−1,z−j) at positive t. Use the equations

    A_k(t,z) = E(A_{k+1}(t,z), s_k(t,z))       (0≤k<H, t≥1).

On row k=H require only that s_H≥2 implies A_H=0 when t≥1. Suppose

    A_k(0,z)=W(z) for all k,    A_0(t,z)=0 for t≥1.

Then necessarily

    A_k(t,z) = [binomial(k,t) odd] (R^t W)(z).                 (1)

It suffices to have the hypotheses through the time in question and on its backwards cone of z coordinates.

Induct on t. Put c_k=[binomial(k,t−1) odd]. By induction s_k=c_k s, where s is the ordinary three-bit sum of R^{t−1} W. When s≤1 the k equations become A_{k+1}=A_k XOR (c_k s), with A₀=0. This gives (1) by Pascal's identity. For s≥2 and 1≤t≤H+1 we have c_H=1, since over the binary field (1+x)^H has all coefficients 1. This forces A_H=0. At decreasing k, either c_k=1 and A_k=0 is forced, or c_k=0 and A_k=A_{k+1}. All bits are zero as required. At t>H+1 every c_k vanishes and the conclusion follows from A₀=0. The formula also satisfies the equations by these same alternatives.

## A scalar consequence

Use the word of scalar-gap.md, and let p>H T, H<b. Suppose f_p=1 with zero entries for H C positions just before p and for L≥0 positions just after p. Write

    U_k(j)=f_{p−kT+j},    0≤k≤H.

Then for 0≤j≤L the support of U_k consists of

    j=bz+2t, 0≤t≤k, 0≤z≤2t,
    binomial(k,t) odd and (R^t δ)(z)=1,                       (2)

where δ is 1 at zero only. Only the listed j≤L are included.

First, on −(H−k)C≤j≤L, an active U_k(j) requires j to be a sum of at most k short steps from {2,M,C}. This follows by induction from U₀. Indeed U_{k+1}(j)=1 forces either U_k(j)=1 or a short parent of that site on row k to be active. All their offsets lie in the range of the preceding step. If the site itself is nonpositive the long parent cannot be active. The possible sums have the given coordinate form, uniquely for 0≤t≤H because b is odd and H<b.

Now U_k(0)=1 on all rows. For k<H the short parents there vanish by the support restriction. For a site j=bz+2t as in (2) with 1≤t≤H, its short parents have coordinates (t−1,z−d) for d=0,1,2. At k<H any such coordinate outside the triangle has zero bit, including negative j down to −C. At k=H only the condition that two known positive parents force zero is required. Thus the proof of (1) applies for these sites, giving (2). At the last row one can take the three-bit sum using only parents within the triangle. Extra active parents outside it can only strengthen the implication when this sum is at least two.

For t=2s the support of R^t δ is {4l : binomial(s,l) odd}. At 2s+1 each such point expands to the three points starting there. The triples are disjoint and separated by at least one zero. Applying R once more cancels the common endpoints where the copies would meet and gives the next Pascal row at spacing four.

The restriction to a sufficiently long preceding gap matters. It guarantees zero input at the lower edge on all rows where the equality is used. In particular this argument alone does not constrain an arbitrary reflected word merely because it has few hits in the prescribed prefix.
