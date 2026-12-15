# Periods on just six axes

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Restricted theorem.** If T is the set of prime exponent vectors for the
211 labels, no proper 212-coloring of L = Z^47 can have a subgroup of
periods of index at most 212 in the first six prime directions. The subgroup
is required to work on all layers. No assumption is made about how colors
on different layers are related, or about periods in the other directions.

Write L=L0 ⊕ L1 where L0 is on 2,3,5,7,11,13. Suppose a subgroup K≤L0
as above exists, and put H=L0/K of order m, h:L0→H. Write t(n) for the
exponent vector of n. The 13-smooth labels n≤211 give a subset B⊂L0 of
size 100. For each of the 41 remaining primes p there is one more block
e_p+B_p where B_p consists of the exponent vectors for 1≤n≤floor(211/p).
Indeed 17²>211 and all such cofactors are 13-smooth. Put b_p=|B_p|, so
Σ b_p=111, with b_17=12.

The set A=h(B) must have 100 distinct elements. Thus m≥100. Also A−A=H.
For m<200 this follows from intersection of any two translates of A.
For 200≤m≤212 a small finite verification is given below. Consequently
at every y in L1 the m colors on the H layer are all distinct. For
any two H points choose two members of A giving their difference and
translate the 100-point clique to contain that pair. Write S_y for
this m-element palette.

For each color c, at any base layer y, the occurrence counts over all m
base points in H give

    100 · [c in S_y] + Σ_p b_p · [c in S_{y+e_p}] ≤ m.                (1)

Indeed each translated T has at most one occurrence of c. More precisely,
if z_y(c) denotes the location of c when present, the contributing sets
z_y(c)−A and z_{y+e_p}(c)−h(B_p) of base points are disjoint.

* Suppose 100≤m≤111. For every y the palettes at y and y+e_17 are disjoint
  by (1) since 100+12>m. This rules out m≥107. Put r=212−2m. For a color
  in the union of these two palettes, sum (1) at the two bases. The
  weight of p for which the color is absent from both corresponding
  shifted palettes is at least 100+111−2m=r−1, since the shifted palettes
  are disjoint. Summing over the 2m colors gives 2m(r−1)≤111r. This fails
  for 100≤m≤104. At m=105 all 210 colors would have to be omitted by
  at least one of the 41 shifted pairs, which omit only 2 each.
  At m=106 every such pair partitions all colors. Fix c. Define
  ε_p∈{0,1} by c∈S_{y+e_p+ε_p e_17}, and similarly ε_0 for y.
  Use the disjointness of base-point sets in (1) separately on the
  two layers y and y+e_17. Negate their H coordinates and add z_{y+ε_0 e_17}(c).
  In H × C2 this gives an additive injection on T by assigning the first
  six weights (h(e_i),0) and other prime weights
  (z_{y+ε_0 e_17}(c)−z_{y+e_p+ε_p e_17}(c), ε_p−ε_0).
  The abelian injection check below excludes this.

* Suppose m=112. Every intersection I_p(y)=S_y∩S_{y+e_p} has size
  at least 12. Sum (1) over c in S_y. Then
  Σ b_p(|I_p(y)|−12)≤112·12−111·12=12. In particular I_17 has size
  12 or 13 and at most one color is absent from the union of a pair
  of layers separated by e_17. Take J=I_17(y). By (1) no c in J occurs
  at y+e_q for q≠17. Hence at least 11 of J occur at y+e_q+e_17 for
  each such q. But summing (1) at y+e_17 over J requires
  11(111−12)≤12|J|≤156, a contradiction.

* Suppose 113≤m≤209. Set d=212−m. Each c in S_y must be absent from
  neighboring palettes of total weight at least d−1, by (1).
  Summing yields (212−d)(d−1)≤111d, false throughout 3≤d≤99.
  At m=210 each of 210 colors in S_y must be omitted from at least
  one of 41 neighbors with two omissions each, again impossible.

* At m=211 or 212 there is a color c present on all 42 layers in (1).
  The same disjointness construction now in H alone gives an additive
  injection into H using weights h(e_i) and z_y(c)−z_{y+e_p}(c).
  For m=211 this contradicts the cited prime logarithm obstruction,
  also directly checkable. For m=212 it contradicts the finite check.

## Reproduction

Compile coreindex.cpp using clang++ -std=c++17 -O3 coreindex.cpp -o coreindex.
Run ./coreindex 200 210 300 and ./coreindex 211 212 60. The last argument
is a CPU limit. Require DONE and zero survivors, never LIMIT. The logs are
middles.log and high.log. The program enumerates invariant factors
s_1 | ... | s_k with product m. Each coordinate of h(t(2)) may independently
be multiplied by a unit, so choose either zero or the gcd with s_i, sorting
within equal factors. Its order must be at least eight. All subsequent
weights are tried directly, inserting smooth labels with each largest
prime in increasing order. From the fourth prime on, keep only shifts d
up to sign for which A and A+d do not meet yet. When adding a point x,
both x+d and x−d must be absent. Empty lists can never revive.
The run for 211 and 212 used a smaller temporary array of length 106.
It suffices since there are at most 144 unused points after four primes
and at most three nonzero involutions, so at most 74 shifts up to sign.

For the additive check compile ../direct.cpp with the same flags.
Run ./direct 211 212 C w at w=1,2,4, and ./direct 211 212 V w at w=2,4.
The V case encodes twice the residue modulo 106 plus the bit modulo two.
These are the automorphism classes possible for the weight of 2 given
its order is at least eight. The program inserts all labels with each
new largest prime, sorting interchangeable large-prime blocks with equal
cofactor ranges. Singleton primes complete freely. For order 211 use
./direct 211 211 C 1. A positive control is ./direct 213 213 C 1.

This argument does not show that an arbitrary coloring has a period
subgroup of the required index. Even a periodic coloring of large period
can lie outside the theorem.
