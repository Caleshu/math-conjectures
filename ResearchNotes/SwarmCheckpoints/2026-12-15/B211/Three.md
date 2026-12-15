# Excluding a lone nonlinear contribution at prime 3

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This continues Separable.md and SinglePrime.md. We first force a
short repeated pattern or one explicit alternative by finite-field
calculations. The reductions involving the residual colors use only
the isometry and collapse arguments of SinglePrime.md.

## Window equations

Write p=3 and use the same notation for the steps and the four
cofactor masks B_j, 1≤j≤4. Their sizes are m=(47,16,5,2). The label
weights within each mask come from the additive coordinates at the
other primes. Each window of four successive steps r₁,...,r₄ gives
the same multiset of 71 available positions
    Σ_(j=1..4) X^(r₁+...+r_j) B_j + X^(h−70r₁−23r₂−7r₃−2r₄).
Here h is fixed. This follows by removing the common p-free layer and
using the missing-index formula of Separable.md.

Choose a window of eight steps starting with a change. Subtract the
first step and scale so that the beginning becomes 0,1. In the scaled
units write a for the original first step. The constant in the hole
is now h−102a. Translate the multiset by −h+102a. Thus the five
four-step windows beginning at positions 0 through 4 have identical
multisets
    Σ_j X^(r₁+...+r_j) B'_j + X^(−70r₁−23r₂−7r₃−2r₄),
where the B'_j are the cofactor masks in scaled units translated
by c_j=(102+j)a−h. The primed masks retain their sizes. In particular
each c_j is in its mask, by the cofactor 1.

**Finite conclusion.** Every eight-step window beginning with 0,1
in this normalization either contains two identical four-step
subwords, or has the form
    0,1,d,1−d,2d,1−2d,3d,1−3d    with d nonzero.

### First filter

The file d3fixed.cpp uses q=64661, prime, and z=36481, of order 53
modulo q. The program checks primality, order, and uniqueness of the
1431 unordered sums z^u+z^v, allowing u=v. At a root X=z^k a necessary
linear system has five rows and columns
    1, X^r₁, X^(r₁+r₂), X^(r₁+r₂+r₃), X^(r₁+r₂+r₃+r₄),
with right side −X^(−70r₁−23r₂−7r₃−2r₄). The first unknown is minus
the common multiset evaluation. Eliminate the first two columns
using rows zero and one, whose first steps are 0 and 1. From each
remaining row subtract the affine combination of those rows with
coefficient (X^r₁−1)/(X−1) on row one. In the resulting three rows,
take determinants of the first two remaining columns together with
the last column or the right side. Calling them D and N, respectively,
the equation D B'_4(X)=N is necessary, even when D=0.

The code loops over the six remaining steps. For a fixed first seven
the last step t enters the determinants only through
    D=D₀+d X^t,        N=N₀+n X^(−2t).
When d,n are nonzero, lookup of N/D is accelerated by logarithms in
the full multiplicative group modulo q. The checked generator and
logarithms, two identical consecutive copies of the pair lookup table,
and the separate treatment of zeros implement ordinary field division.
When d=n=0 the same ratio applies to all t. If D=N=0 at a root, that
root imposes no condition. The first root among k=1,2,3,4 giving D≠0
must give a pair of exponents for the highest mask, and all remaining
roots must agree on it. If this first resolving root has k>1 its pair
is converted back from exponents at z by dividing by k modulo 53.
Earlier pilot d3.cpp lacked that conversion and is not used.

The completed log covers 53^5=418195493 prefixes and all 53 last
steps at each. It kept 1324632 windows in d3fixed.bin, eight bytes
each with the six free steps and the two inferred exponents (both
255 if unresolved). Only the first six bytes of each record are
used by the next check.

### Independent elimination on all roots

The program d3core.cpp performs ordinary Gaussian elimination from
the five original rows at each of the 52 nontrivial powers of z.
An inconsistency excludes the window. Any rank deficiency at even
one root is otherwise allowed. With full rank at all roots, recover
the mask multiplicities by inverse Fourier transform over the field
using the known totals at X=1. Each coefficient must equal its least
residue, since its true value is at most 47, and the totals must agree.

Next pick c₄ from B'_4, leaving its other member at c₄+w where w is
the scaled weight at 2. It is nonzero by the eight powers of two.
Pick c₃ in B'_3. This list must contain c₃,c₃+w,c₃+2w for cofactors
1,2,4. Try both orders of the other two entries for cofactors 5 and 7.
Now c_j=c₄+(4−j)(c₃−c₄). For B'_1 and B'_2 require all cofactors
through 70 and 23 respectively built from 2,5,7 with their predicted
multiplicities. This excludes every remaining full rank window.
The logged output has 24951 records, all singular. The first half
of d3rules.py verifies the finite conclusion on each, with 24899
repetition cases and 52 exceptional cases.

## Using the conclusion

We may choose an eight-step window beginning with a change because a
constant step would give the forbidden additive index.

First consider the exceptional form. Compare the rows beginning at
0 and 2, then those beginning at 1 and 3. In each comparison the
even-exponent blocks stay in place while the odd-exponent blocks
translate together by ±d. The combined odd block has size 52. Including
the hole gives 53 positions, so each combined odd block must occupy
52 different points, by the jump argument in SinglePrime.md.
The separation between B'_1 and B'_3 is 1+d at start 0 and 1 at start 1.
Consequently the two translates of B'_3 of size five lie inside the
same six points omitted by B'_1. They differ by d and therefore form
a progression of step d. The 20 cofactors through 70 generated by
2,5,7 are each a product of at most three members of {1,2,4,5,7},
as checked in d3rules.py. All their weights thus fit in at most 13
residues by summing three signed indices of the five-term progression
relative to cofactor 1. This contradicts injectivity in B'_1.

A repeated four-step block at distance n≤4 gives a local cycle of
length n whose n four-step windows all occur. It does not require
periodicity of the entire step sequence. If the repeated block has
constant steps, or there is any run of four identical steps b,
one can find a change a→b followed by at least three more b's,
since unbounded constant runs would already suffice for exclusion.
Compare (a,b,b,b) with (b,b,b,b). The 70 positive-exponent labels
translate as a whole. The cyclic multiplicity jump bound now puts
one copy everywhere and one extra copy on an interval of 17 positions.
Thus the fixed available multiset of 71 positions has multiplicities
one or two, with 18 double positions. Of the 47 B_1 occurrences for
any step at most 36 can use those doubles. There is a singleton
transfer for every step and specifically a fixed F_b. The actual
(b,b,b,b) window gives a coloring with constant step b by iterating
the unitary F_b just as in the large-prime proof of SinglePrime.md.
Indeed each of the four actual consecutive transitions can use the
same transfer and all within-window equalities and separations persist
by its isometry. This is impossible.

A two-cycle is treated by the alternation argument of SinglePrime.md.
It only needs the two consecutive four-step windows, since the
available multiset on all other steps is the same. In detail, its
53 positions after subtracting the fixed even blocks are singletons.
The only additional possible duplications in the full available set
come from the 18 even members beyond B_0. At most 36 occurrences
of any B_1 shift can be at nonsingleton positions (each column already
had one available position and there are 18 extras). Hence transfers
exist throughout, allowing comparison of the two windows.

For a nonconstant cycle of length 3 or 4 take a rotation beginning
with a change and normalize its first two entries as 0,1. The
equations for the n cyclic windows can be shortened. For n=3, B_3
is constant and B_4 moves with B_1, giving two moving masks of sizes
49 and 16. For n=4, B_4 is constant, giving three moving masks of sizes
47,16,5. A common translation is absorbed as before, so the exponent
of the hole in each row can be taken as minus the sum of the shift
exponents of these masks weighted by their sizes. The code
d3cyclerows.cpp solves these n by n systems by ordinary elimination
on the same 52 roots, retaining singular systems and imposing the
totals on inverse transforms whenever nonsingular. Its short output
lists the following possibilities.

* Length three has only (0,1,0) and (0,1,1). This is a single
  exceptional step among three. Compare the rotations (a,b,a)
  and (b,a,a), with a the repeated step. B_1 and B_4 move as a
  49-member block. The other masks have 21 members, so the available
  multiset has a core of 50 successive singletons and 21 extra
  positions. At most 42 occurrences of any B_1 shift can be in
  nonsingleton positions. All transfers therefore exist. The
  49-member block has a common operator after removing the initial
  transfer on its B_4 part because the next three steps have the
  same multiset. Collapse from SinglePrime.md applies.
* Length four leaves the alternating case or one exceptional step
  among four, or the four patterns (0,1,0,33), (0,1,0,45),
  (0,1,9,1), (0,1,21,1). For one exceptional step compare
  (a,b,a,a) with (b,a,a,a). Just the 47 B_1 entries move. They
  form a progression, and the other 23 entries give nonsingleton
  capacity at most 46. Collapse applies once again.
* The last two listed four-cycles normalize by rotation to the
  first two in reverse order, with the correspondence checked by
  x↦1−x on the rotating entries. For (0,1,0,e), e=33 or 45,
  d3cyclerows.log gives the first list with 47 distinct positions
  and the third list with entries {6,17,27,38,48} or {5,14,23,40,49}.
  The second half of d3rules.py tries every choice of the progression
  for 1,2,4 within that third list, and both orders for 5,7.
  At most 12 different positions can occur among the same 20
  cofactors through 70, impossible.

Thus no lone nonlinear prime 3 remains. The assumption that the index
is separable is still essential.

## Reproduction

Build each of d3fixed.cpp, d3core.cpp, d3cyclerows.cpp with
clang++ -std=c++17 -O3. Keep assertions enabled and d3fixed.cpp in
the same directory for the included field helpers. Run
    ./d3fixed 0 53 130 0 d3fixed.bin
    ./d3core d3fixed.bin d3core.bin
    ./d3cyclerows
    python3 d3rules.py
The third argument of d3fixed is a CPU time cap, adjustable if needed.
Require DONE and the indicated counts on both main passes. Review
the small cycle output before using the explicit lists in d3rules.py.
Logs have the program names with .log extensions. The auxiliary files
d3check.cpp, d3all.cpp, d3ar.cpp and their runs are not needed.
