# Four-delay arguments

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft in progress. Use the definitions and the three-delay theorem in three-delay.md. Throughout this file b=h−1, h=2^m≥8. Set

    D0={2,M,C}, M=b+2, C=2b+2, T=2b²+b−2=(2b+1)b−2,
    D=D0∪{T}, n*=T−b.

Now use the four-delay word f, with f_0=1, negative entries zero and f_i=E((f_{i−a})_{a in D}) for i>0. Through i<T this is the word of the three-delay theorem. That theorem gives the fourth even 2T and therefore the recurrence just stated generates the odd terms until any further even. It is legitimate to assume the occurrence of the fourth even in verifying the next part of the sequence. Its new even-even sums have indices n=T+2−b, T+2, T+b+2 in the convention x=2b+2n. All are covered below.

## A. The phase-independent criterion

For an interval I of indices, start a set Z with all i in I where f_i=1. As long as possible, adjoin the missing member of any five-element set

    {j,j+2,j+M,j+C,j+T} ⊆ I

having four members in Z. If Z contains T consecutive indices, call I successful. For n>max I, the absence of a representation using an index in I would force g_i=f_{n−i}=0 on Z. Indeed g_j=E((g_{j+a})_{a in D}), and four zeros among an output and its four inputs force the fifth to vanish. A block of T zeros in f at nonnegative indices is impossible. Otherwise take the last 1 preceding the block and note that it must produce another 1 exactly T steps later. This proves the criterion if the indices in I are below n/2 so that each coincidence gives a pair with distinct summands.

Use I=[0,L) and [L,2L), with L=13T for b=7 and 12T otherwise. If both intervals succeed, every n≥4L has two distinct unordered odd-index representations, one with a smaller index in each interval. No information on the transient or period of f is needed.

For m=3 through 8 this is verified in four_base.py. The code stores Z in binary, one bit per index. In blocks the variables full and near mark prospective star starts with all, or all but at most one, of the visited positions marked. The update tests these two conditions by intersection and union. Success is checked on the relative subinterval [4T,5T). The numbers of simultaneous rounds on the two intervals are respectively (17,26), (25,32), (28,33), (37,33), (47,42), (51,41). For every n*<n<4L, direct verifies two representations by shifts, keeping each pair exactly once by requiring q>p before shifting the q-mask by p. This covers all n>n* at these exponents. The two runs are finite parameter base cases. They do not prove persistence of the criterion at larger exponents.

## B. Transport of representations

Call q strong if f is 1 at q and at q+a for all a in D0. For each p with f_p=1, at least one of p+T and p+T−a for a in D0 belongs to f. This follows immediately by evaluating the recurrence at p+T. Thus, given p≥T and a strong q with q+C<T, a representation of n=p+q can be carried to n+T by the pair p+T−a, q+a for some a in {0}∪D0.

The sets q+({0}∪D0) for distinct strong q are disjoint. Two of their children cannot coincide because the common child would have two parents. A child of a strong q cannot itself be strong. If q+a were strong, choosing any other c in D0 would give f_{q+a+c}=1 even though both q+a and q+c are parents. Therefore two different strong q's carry over to two different unordered pairs. The smaller summand stays below T and the larger stays above T.

## C. An all-exponent starting interval

We prove two distinct unordered representations at every n*<n≤3T. For h≤256 use A. For h≥512 write n=KT+bw+2r with K=1 or 2 and 0≤r<b. Take K=1 through n=2T, and K=2 thereafter. In either range −2≤w≤2b+1. The lower bound for K=1 requires r≥h/2 at w=−2 and r>0 at w=−1. The calculation for K=2 includes the slightly larger set beginning at w=−2 with all r.

Use the rows

    A_z(t)=f_{bz+2t}          for 0≤z≤127,
    B_z(t)=f_{T+bz+2t}        for −32≤z≤127,

with 0≤t≤b. Canonical coordinates use 0≤t<b. Every row at h>1024 is obtained from h=1024 by repeating offsets 512 through 575 in the representative a total of 1+(h−1024)/64 times.

Here is the proof. For A use the common three-delay formula. In the range of z used here, once t≥448 the submask and inequality tests have stabilized to a function of t modulo 64. Indeed j≤31 except for z=127, which can only be on the right with j=32 and is absent for these times. For B with negative z and t≥1 use the three-delay formula at y=2b+1+z, u=t−1. At t=0 use y=2b−1+z, u=b−1. The index T+bz+2t lies below T except at z=−2,t=b and in part of the row z=−1. At z=−2,t=b it is T. Its three short-delay predecessors vanish by the formula, so f_T=1 from the extra input f_0. For z=−1 all indices are even. Those above T range up to T+b. They retain their three-delay values by induction, since the short odd delay M>b refers below T and the extra input has odd index at most b or negative index. The same three-delay formula therefore applies to this entire row. For y within a fixed distance of 2b these rows are zero except at t=0,1 and within 40 of the far end. This follows from the right-side submask test with j within 10 of h/2. At the far end the test is between two numbers within 40 of h/2, so the submask test is fixed by their low six bits and their distances from h/2. These rows obey the stated insertion rule.

For B at z≥0 use B_z(0)=B_{z−2}(b) and

    B_z(t)=E(B_z(t−1),B_{z−1}(t−1),B_{z−2}(t−1),A_z(t))  for 1≤t≤b.

The code four_start.py verifies 64-periodicity on offsets 448 through 943 of every representative row. The insertion preserves the end values and uses only pairs of adjacent columns already present. Thus the recurrence and the wrap are preserved, proving the claim by uniqueness.

For −2≤w≤129 use short. For K=1 choose one B row and one A row. For K=2 choose two B rows subject to the first spatial label being strictly greater than the second. In either case the coordinates give distinct summands and fix their order unambiguously. The B and A ranges at K=1 are disjoint. If one time is u, the other is t=r−u+kb, k=[u>r], and the row labels must sum to w−2k. Require at least one time within 16 of 0 or b. Try the second time as the anchored time first. Then try anchoring the first, excluding all anchored times from the other. Each pair is tested only once. The masks are shifted by u or u−b to get the r values. The code verifies double coverage.

For 130≤w≤2b+1 use middle. Take p=T+bz+2t on B with 0≤z≤127 and q=by+2u, where u=b−j, j odd in [1,15], k=[u>r], t=r−u+kb and y=w−z−2k. Require q+C<T and f_q=1. The even time u and the separation of the points in the common formula ensure that every such q is strong. The three successor positions are the triple in the following column, with the wrap applied if necessary. The code checks this as well. For each w the masks of these candidates cover every r at least twice, giving two distinct q's. This proves the K=1 case by the witnesses themselves, and K=2 by B.

For completeness, here is the justification for the finite masks. Use h=512 and 1024. For any larger h, map r to the representative at 1024 by retaining r if r<512, retaining b−r if b−r≤128, and otherwise using 512+(r mod 64). This preserves the comparison to each anchored time and whether the other time is anchored. After the time shift by at most 16 the lifted and representative positions are equal, at equal distance from the far end, or in the repeating part with equal residue modulo 64. A crossing of a boundary is preserved. The special test r≥h/2 at w=−2 only needs the forward direction, and every r meeting the test maps to one meeting it.

In middle also retain w when w≤200, retain w−h when |w−h|≤200, and retain 2h−w when w≥2h−200. Else use 256+(w mod 32) below h, or 1280+(w mod 32) above h. For y=w−z−2k the upper cutoff q+C<T means y≤2b−4 or y=2b−3 and j>2. The active-position test of the three-delay formula at u=b−j uses s=h/2−(j+1)/2. The prospective submask index is floor((y+1)/4). With the cutoff it is below h/2. Its submask test is fixed by y modulo 32 because (j+1)/2≤8. Its side of the center is fixed by the retained comparison near h. These facts verify preservation of all tests, so every double cover lifts.

## D. Unresolved part

The remaining issue is n>3T at h≥512. Part A gives an explicit sufficient test at any one such parameter. Part B transports a collection of strong witnesses once. Every child of a strong witness is weak, so repeating that step requires a new argument.
