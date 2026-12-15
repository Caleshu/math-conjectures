# A large-high-degree reduction for Graffiti.pc #384b

**Partial result.** [Graffiti.pc #384b](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) holds for every connected simple graph with at least 43 vertices of degree at least three. The unrestricted conjecture remains open. The alteration argument originated in a GPT-6.3 Astra attempt; the exceptional degree profile and rational threshold were refined and checked separately.

Write h for the number of high vertices (degree at least three), k for the number of distinct triangle counts, and H for the high-vertex set. A feasible set is a set every member of which has two neighbors outside it. The aim is a feasible set of size at least ⌈k/2⌉, whose complement is a 2-dominating set.

A maximum cut of the induced graph on H makes both sides feasible, since every high vertex has at least half its induced neighbors across the cut and every neighbor outside H is available. This gives ⌈h/2⌉ vertices. Only counts 0 and 1 can be realized exclusively outside H. Thus the remaining cases are k=h+2, or k=h+1 with h even.

## Random selection and a degree bound

Choose a uniform s-subset of H, then delete every selected vertex without two outside neighbors. Conditional on a vertex being selected, put N=h−1, K=s−1, L=h−s. Its probability of deletion is at most P_d=(C(K,d)+L C(K,d−1))/C(N,d) if its degree d is at most N (zero if d>N). This is the probability of finding at most one failure in d draws without replacement among K successes and L failures, the worst case in which every neighbor lies in H. It decreases with d.

When k=h+2 all high-vertex counts are distinct and at least two. When k=h+1, the high vertices consist of distinct counts at least two after discarding at most one vertex: if both 0 and 1 are exclusive to low vertices, there is at most one repeated high count; otherwise there is at most one high vertex whose count is below two, with no repeats. Set e=0 in the former case k=h+2 and e=1 in the latter case k=h+1. After charging e vertices to P_3, the remaining h−e vertices have distinct counts at least two. Order them by triangle count. The i-th such count is at least i+1, and a vertex of degree d lies on at most C(d,2) triangles. Therefore the profile with d−1 slots of each degree d=3,4,…, truncated at h−e entries, bounds the deletion sum from above.

If k=h+2, there is a degree-two triangle vertex w outside H. When neither of its neighbors lies in the initial s-subset, it can be added to the resulting feasible set without spoiling feasibility, because it has no selected neighbor. This happens with probability at least L(L−1)/(h(h−1)). Write B for this bonus when e=0 and zero when e=1. The lower bound on expected size is

s − (s/h)(e P_3 + sum of P_d over the truncated profile) + B.

The following triples (h,e,s) make this strictly greater than ⌈k/2⌉−1. The comparisons are exact rational arithmetic; the verification is a direct substitution in the displayed expressions.

```
43,0,27  44,0,25  44,1,27  45,0,27  46,0,26  46,1,28  47,0,28  48,0,27  48,1,28  50,0,28  50,1,29  52,0,29  52,1,30  54,0,30  54,1,31  56,0,31  56,1,32  58,0,32  58,1,33  60,0,33  60,1,34  62,0,34  62,1,35
```

## Uniform tail

For the tail one can ignore the truncation and the bonus. Let T denote the position of the second failure in a uniformly shuffled string of K successes and L failures, where L≥2. Then P_d = Pr(T>d) and the sum of (d−1)P_d for d≥2 is E[C(T−1,2)]. To evaluate it, let Z=T−2, the successes in the first two gaps of the string. The L+1 gap lengths are a uniform weak composition of K. Their generating function, singling out the first two gaps by y, is (1−xy)^(−2)(1−x)^(−(L−1)). Differentiating with respect to y once and twice at y=1 and taking the x^K coefficient gives E[Z]=2K/(L+1) and E[Z(Z−1)]=6K(K−1)/((L+1)(L+2)). Subtracting P_2 yields

sum for d≥3 of (d−1)P_d = 3K(K−1)/((L+1)(L+2)) + 2K/(L+1) − 1 + L(L−1)/(N(N−1)).

For h=2b+1≥49, choose s=b+6; then K=b+5 and L=b−5. The upper bound on expected deletions is less than (30/49)(159/20)<5: the ratios K/(L+1), (K−1)/(L+2) and s/h decrease with b, and L(L−1)/(N(N−1))<1/4. Evaluate the decreasing ratios at b=24. This gives a feasible set of size at least s−4=b+2.

For even h=2b≥64, again choose s=b+6, so K=b+5 and L=b−6. Use e P_3≤1. The same monotonicity bounds the mean deletions above by (38/64)(1+3·37·36/(27·28)+74/27−3/4)<6, by evaluating at b=32. This ensures a feasible set of size at least s−5=b+1. Combining the two tails and the rational comparisons covers every h≥43.

Separately, exact enumeration of all 1,893,730 connected labeled graphs of orders 3 through 7 found no counterexample. The enumeration uses the maximum-cut bound when it already applies, and otherwise searches for a feasible set of the required size directly. Neither the enumeration nor the large-h bound settles the unrestricted small-h configurations.
