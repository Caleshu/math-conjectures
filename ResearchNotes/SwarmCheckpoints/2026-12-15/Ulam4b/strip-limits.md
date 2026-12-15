# A limitation of the strip method

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private note. This concerns only a relaxation used in the proof through 4T. It is not a counterexample to any Ulam conjecture.

Fix a height H≥1. Write E for the indicator of an argument sum of one. Consider the strip with z any integer, 0≤t≤H and k≥0 an integer. Prescribe any binary array X₀(z,t). For k≥1 the input Xₖ(z,0) is free, and for 1≤t≤H impose

    Xₖ(z,t) = E(Xₖ(z,t−1), Xₖ(z−1,t−1), Xₖ(z−2,t−1), Xₖ₋₁(z,t)).

These are exactly the interior equations on the four-delay array at kT+bz+2t. They omit the wrap and the agreements between indices with more than one coordinate description.

## Erasing all dependence on the prescribed layer

Let p be the least power of two strictly greater than H. Whatever X₀, there is a choice of the free inputs making every layer from k=H+p+1 on identically zero. The choices below are independent of X₀.

Let R take a row to the indicator that its sum on z,z−1,z−2 equals one. Take V₀(z)=[z mod 4 is 0 or 1] and Vₜ=R(Vₜ₋₁). Each Vₜ is a translate of the periodic word 1100. Its triple sums are all 1 or 2. The complement works in the same way and R commutes with complementation on these rows. In particular when Xₖ at time t−1 is Vₜ₋₁, the row Xₖ at time t is

    Vₜ AND (NOT Xₖ₋₁ at time t).

On layers 1 through H+1 use V₀ and its complement alternately at time zero, ending with V₀. For each t and t+1≤k≤H+1, the row at time t is Vₜ or its complement according to the choice at time zero. To see this, induct on t. Both layers k and k−1 have the prescribed opposite phases at t−1 when k≥t+1. The preceding layer at t is therefore supported off the mask required by the new layer, so the new mask is obtained in full.

For p−1 more layers keep V₀ at time zero. At k=H+1+r, 0≤r<p, every row is c(r,t)Vₜ with c(0,t)=c(r,0)=1. With a full mask at t−1 the coefficient at t toggles. With a zero mask it is unchanged. Hence

    c(r,t) = c(r−1,t) XOR c(r,t−1) = binomial(r+t,t) mod 2.

For r=p−1 and 1≤t≤H, the binomial is even, since the low digits of r+t equal t−1 and do not contain all the set bits of t. Thus only time zero is still active on layer H+p. Using the all-zero input from the next layer on keeps the strip identically zero.

## Consequence for two approaching arrays

If a second array obeys the reverse equations, reverse z,t,k for it and make the same choices from the opposite end. With prescribed layers at 0 and K, free time boundaries on the intervening layers and K≥2(H+p)+1, the two potentially nonzero ranges of k can be made disjoint. The same construction with indices translated applies after prescribing several successive layers at either end. It restricts to any smaller rectangle with no extra boundary equations.

In particular, extending the two-free-layer argument by increasing the number of free layers at a fixed time height cannot prove the unbounded tail. The scalar identity at the wrap, other identifications, a height increasing with the range, or additional information would be needed to exclude these strip configurations. This observation says nothing about existence of the configurations in the original scalar word.

## Removing the relation for the long step also admits a singleton

There is a second obstruction even when one keeps the short wrap. Replace the scalar index i+kT by the independent pair (k,i). Use the step set

    (0,2), (0,M), (0,C), (1,0).

Start with one active point at (0,0), zero at any point with a negative coordinate, and apply the exact-one recurrence everywhere else. This determines the word U by induction on k+i. The layer k=0 is the pure three-delay word. All the other layers extend it without changing it. For the reflected target (0,T−b), both summands have to lie in layer zero. By the earlier three-delay proof there is just one unordered distinct pair. With h=b+1 its two second coordinates are

    p=h²−3h,   q=h²−h.

Indeed these give p+q=T−b and q−p=C. One may see their membership directly using §2 of three-delay.md at (z,t)=(h−4,h−2) and (h,0), respectively. The first is the left start with j=h/4−1 at s=h/2−1. The second belongs to the low spatial part of the initial row.

Consequently the two opposite recurrence systems on independent layers can have exactly two hit locations, adjacent along C, even at arbitrarily large short-coordinate distance from the origins. This remains true locally with the root equations removed. In detail, for each fixed R take h large enough that p>R C, and restrict to displacements from (0,p) made by at most R signed steps. Neither origin lies there. Reflection in the target is a second solution of the opposite equations, and no additional hits occur in the restriction. A bound on the radius alone cannot exclude this local configuration. The long step in the scalar problem instead gives (k,i+T)=(k+1,i). Also a target with index greater than 4T has earlier sums available in the long direction. These features are absent from this example.

## A direct constraint on a proposed later singleton

For n>4T, write g_j=f_{n−j}. One has f₀=f₂=f_M=f_T=1 and f_C=0. In particular C must be treated separately among the delays. If at most one unordered distinct pair exists, at most one of g₀,g₂,g_M,g_T is 1, because their indices are all different and below n/2. The reverse equation g₀=E(g₂,g_M,g_C,g_T) now implies

    g_C = g₀+g₂+g_M+g_T.

If g₀ is 1 its sole positive input must be g_C. If g₀ is zero, zero or one of the other three marked inputs can be positive. In these cases g_C has to equal the number of those positives. Equivalently, a singleton with smaller summand outside {0,2,M,T} forces zero on the full root star {0,2,M,C,T}. This identity by itself gives no zero interval of length T.
