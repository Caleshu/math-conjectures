# A restriction on each individual layer, with no periodicity assumption

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the notation of Gram.md. Fix the exponent of prime 211 and work
on the lattice of the other 46 axes. Let h to G=C210 × C213 be the pair
of ordinary residue maps there, using either 213 variant. The 210 input
exponent vectors apart from 211 form S with image A. Put N=44730.

**Theorem.** In any proper 212-coloring, on each fixed layer, the upper
fraction of agreement with any prediction of the color from h alone is
at most 1−189/89460 along boxes of increasing minimum side length.
This includes arbitrary nonlinear predictions. In particular even
a single layer cannot be determined by the two residues. The proof
allows all other layers to be arbitrary.

## Finite concentration lemma

If U in G has q elements and A+U has unique representations then q≤213.
Let r_i and s_j be its counts over first and second coordinate residues.
For q=211,212,213 respectively we claim max r_i ≥11,54,97. This implies
the weaker uniform statement

    max r_i ≥ 1 + 10(q−210)                                       (1)

for every q, with the right side nonpositive below 210.

First, the second projection of A omits the three labels
H={101,202,210} or {101,30,210}. Hence at q≥211

    Σ_{h in H} s_(v−h) ≥ q−210 ≥ 1

for every v. At least 71 s_j are nonzero. We also have s_j≤59 for
each j by a small mask calculation. Translate U so the fiber under
consideration has second coordinate zero. Fix three values of v,
respectively (162,180,37) or (71,169,9). For each such v, a point
(u,d) in U has d=v−h for some h in H. None of these differences is zero.
A point (x,0) in U must avoid (u−x,d) in A−A. Normalize u at the first
of the three witnesses to zero by a horizontal translation. Taking the
maximum size of the intersection of the three allowed masks over
3·630² choices gives 56 or 59. Thus

    Σ s_j² ≤ q + 59(q−71).                                        (2)

For characters k of G write b_k=q^(-1)Σ_{x in U} k(x) and
S_k=|Σ_{a in A} k(a)|² as before, now with |A|=210. Write
w_k=max(0,1−S_k/5), and define R_d=Σ w_k w_(k+d) over pairs of mixed
characters. By the same Parseval and Gram arguments as in Gram.md,

    Σ_{k≠0}|b_k|² = N/q−1,    Σ_{k≠0} S_k |b_k|² = E = 210N/q−44100,
    Σ_{k≠0} w_k |b_k|² ≥ N/q−1−E/5,
    Σ_{mixed k} w_k |b_k|² ≤ 1 + √(Σ_{d≠0} R_d |b_d|²).

The finite check gives Σ_{d≠0} max(0,R_d−32−S_d)<903. Hence since
|b_d|≤1, the final radicand is at most 32(N/q−1)+E+903.

The first axis contributes at most 210(max r_i)/q−1 by Parseval.
On the nontrivial second-axis characters S_k equals the squared
magnitude of the three-hole sum. Thus w_k≤1−|Σ_{h in H} k(h)|²/9.
At the trivial character this latter expression is zero. Summing it
against |b_k|² over that axis gives at most (2/3)·213·Σs_j²/q².
Indeed the three diagonal terms in the square account for one third
of the full unweighted sum, and the off-diagonal sums are nonnegative
by the nonnegative correlations of the s_j. Substituting (2), the
resulting inequalities give the three asserted bounds on max r_i.
The strict rational comparisons after squaring are in gramlayers.py.

## From the finite lemma to arbitrary colorings

For the given layer and its next neighbor take a common subsequence
of growing translated boxes with limiting frequencies for all colors
and h-residues. Each residue has frequency 1/N. Write p_c(g), p'_c(g)
for the conditional proportions of color c at g on the two layers,
and m'_c=Σ_g p'_c(g).

At every point x on the given layer, x itself together with x−S on
the next layer is a clique of size 211, using the reflected translate
of T. Average this inequality over each h-residue. The boundary error
tends to zero. Summing over all g with first coordinate i gives

    Σ_{g with first coordinate i} p_c(g) + m'_c ≤ 213,              (3)

since the first projection of A uses every residue exactly once.
Consequently d_c=213−m'_c is nonnegative and Σ_c d_c=426.

For each color c set U_c={g:p_c(g)>1/2}. This set satisfies the finite
lemma's hypothesis. Indeed any difference in A−A other than zero is
the image of a forbidden displacement within the layer. Translating by
that displacement shows the two corresponding conditional probabilities
sum to at most one. The U_c are mutually disjoint. Put q_c=|U_c| and
e_c=Σ_{g in U_c}(1−p_c(g)). Apply (3) at a largest first-coordinate
fiber of U_c and use (1). This gives

    d_c ≥ 1+10(q_c−210)−e_c.

Let Q=Σ q_c. The total conditional error over all residues of a best
predictor is at least Σe_c+(N−Q)/2, so it is at least

    (44730−Q)/2 + max(0, 10(Q−44520)−214) ≥ 189/2,

the last inequality using integrality of Q. Divide by N for the claim.
The estimate holds on every convergent subsequence, and the predictor
itself may vary from box to box. No periodic replacement is assumed.

## Verification

Run python3 vector.py, python3 gramroot.py, python3 gramlayers.py, then
compile gLayers.cpp with clang++ -std=c++17 -O3 and run ./gLayers.
Require DONE and keep assertions enabled. See gLayers.log. The numerical
enclosures are those proved in Gram.md. The program rounds w upward
in units of 1/256 and S downward in units of 1/65536 to majorize the
positive parts. It sums ordered pairs, subtracts the two coordinates
separately, and checks both choices of the 213 map. Each fixed difference
has fewer than 5000 contributing terms of size at most 65536 in scaled
units, within the signed 32-bit counter range.

The theorem gives no reason an unrestricted coloring would agree more
often than this with a predictor from the two residues.
