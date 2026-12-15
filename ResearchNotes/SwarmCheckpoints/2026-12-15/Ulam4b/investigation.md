# Investigation of U(4,b), b = 3 mod 4, b > 4

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working notes, December 2026. This is an unfinished proof investigation.

## Sources and exact target

Steven R. Finch, Patterns in 1-additive sequences, Experimental Mathematics 1 (1992), pp. 57–63, §4 Conjecture 3 (text at https://paperzz.com/doc/9002694/as-a-pdf). Julien Cassaigne and Steven R. Finch, A Class of 1-Additive Sequences and Quadratic Recurrences, Experimental Mathematics 4 (1995), pp. 49–60 (https://emis.de/ft/51998), p. 50 Conjecture 1.1 and pp. 59–60 Conjecture 6.1. The full conjecture is that the even terms are exactly 4, 2b+4, 4b+4, together with 4b²+2b−4 if b+1 is a power of 2. Their theorem covers 1 mod 4. Here the domain is b=7,11,15,… . The occurrence of the exceptional term corresponds to §6's shorter pre-exception question. The exact set statement includes exclusion of every fifth term.

Fabian Arevalo's 2026 note (https://fabianarevalo.com/finch-regularity) §3 gives computer certificates for b=7,11,19,23,27,35,39,43 in this class. §4's scan through b=513 stops at 6b²+4000. The literal wording of Conjecture A specifies the fourth term, and §7 discusses the full even set conjecture. The 1995 paper already states the full prediction. A public literature search including arXiv and recent research pages did not turn up a resolution. This is distinct from modified sequences allowing equal summands.

## Normalization

Put d=b+1=hq, h the exact power of two dividing d (h≥4), q odd. Let f_i be the candidate indicator for b+2i, f_i=0 for i<0, f_0=1, and for i>0

    f_i = [sum_{a in D} f_{i-a} = 1],
    D = {2, b+2, 2d}, augmented for q=1 by T=2b²+b−2.

At even value 2b+2n count unordered pairs of distinct support indices summing to n, plus the separate contribution from distinct elements of 2D. Odd sums are controlled by the recurrence exactly, so verifying every even value suffices by induction. The exceptional n*=2b²−2 is less than T. In the source y_{2d+i}=f_i in the three-delay regime, so §6's n_0 corresponds to n_*+4d.

## Three-delay array

Let F_z(t)=f_{bz+2t}. For 0≤t<b, indices have unique coordinates z,t and z<0 carries no ones. The extension F_z(t+b)=F_{z+2}(t) holds. For 1≤t≤b, z≥0, the three-delay rule is

    F_z(t) = [F_z(t−1)+F_{z−1}(t−1)+F_{z−2}(t−1)=1].

For q≥3 use 0≤z≤2h+1. For q=1 use 0≤z≤2h−1. At t=0 start with F_0=1,F_1=0 and F_{z+2}(0)=F_z(b) computed from the formula below. This gives ones except 1 mod 4 for q≥3. For q=1, z≤h uses this same rule, followed by ones except 0 mod 4 for z>h. Thus every triple entirely within the initial array contains at least two ones. At t=1 support is 0,1 and at t=2 it is 0,3.

For t=2s with s≥1, positions are 4j when 2j<s and j a binary submask of s, or 4j−1 when 2j>s and j a submask of s. For t=2s+1 replace each point by itself and the next two positions. Restrict to the stated z interval. Proof by Pascal addition mod 2. Each isolated triple produces its two outer endpoints shifted by 0 and 4 from its start. Starts at distance four cancel their common endpoint. The only possible closer pair is across the center with starts at distance three. The two inner endpoints vanish together, consistent with the vanishing of a positive even central binomial coefficient modulo two. Use the formula at t=b to check the wrap, then uniqueness of the original recurrence in i.

## Plan to exclude large sums, q≥3

Let K=(2h+9)d. For n>2K and at most one unordered pair write G_z(t)=f_{n−bz−2t}. It satisfies the reversed recurrence with successors (z,t+1), (z+1,t+1), (z+2,t+1). In indices 0 through K there is at most one coincidence F=G=1. Any such index is less than half the sum. The following checks are under development.

1. A width-ten finite calculation on z=2h−1,...,2h+8 and 0≤t<2h should force G=0 on the first two of these rows for 1≤t<2h. Keep the ten-bit G column, charge the number of coincidences truncated at two, mark whether a forbidden bit has appeared, and work backwards from t=2h−1. The last two coordinates may be free. F in this strip is regular in the parameters and repeated blocks can be pumped.
2. Descend through z from 2h−2 to 0. If the next two rows of G are zero at times 1 through 2h−1, the current row is constant at 0 through 2h−1. At least two F hits in that interval force the constant zero. These hits follow from the submask description.
3. Take the largest t=r in [2h,b) having G_z(r)=1 for z=0 or 1. Take the smaller such z=z0. At times r+j, 1≤j≤h+4, rows 0 and 1 vanish, by maximality and then by wrapping to rows 2 and 3 in step 2. The first G one is at z0+2j by induction. In a moving frame write its following bits as B_j,C_j. The reverse rule implies B_{j−1}=1−B_j and C_{j−1}=[1+B_j+C_j=1]. Hence C_j=B_j for j≤h+2. The leading point and its next two neighbors when B_j=1 give at least two F coincidences at j among 0,1,h−1,h,h+1,h+2,h+3 (use just the leading point for h+3). This check is to be verified for all parameters.
4. Now G_z(t)=0 for z=0,1 through the whole period of coordinates t=0,...,b−1. These include all even indices from 0 to 2b−2 and all odd indices from b to 3b−2. By wrap, the same rule forces rows 2 and 3 zero for t=1,...,b−1, as well as at t=0 from step 2. Thus there is a block of 2d consecutive zeros. This is impossible for a nonzero sequence with maximal delay 2d and a single initial 1. The last one preceding a putative block generates a one exactly 2d later.

The finite prefix through 2K and the exceptional family require further work. The pre-exception formula is automatic in the binary coordinates, so unordered-pair counts can in principle be checked symbolically. Excluding all later fifth terms is a separate issue. No numerical cutoff is a proof of that assertion.
