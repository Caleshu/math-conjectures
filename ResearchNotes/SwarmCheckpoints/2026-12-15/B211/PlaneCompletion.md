# The first noncyclic 53-part

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This continues Sylow.md under the **same fixed-completion hypothesis**.
No completion of that kind can have all 53-part fibers of size four.
The reduction below describes what remains in the elementary rank-two
case. It is not an exclusion of arbitrary proper 212-colorings.

Consider G=D × P where P=Fp², p=53 and p does not divide |D|. Suppose
A and U tile G with unique sums, |A|=4p. The arguments below do not
require D to be a 2-group. Index the fibers of A by a in P as A_a⊂D,
and those of U by d in D as U_d⊂P. Put s(d)=|U_d|. Let M=Σ_a A_a
on D, counting multiplicity, and write U^y(d)=1 if y∈U_d.

## Two congruences

First, (M * U^y)(x) is a multiple of p, by the Frobenius argument
in part 3 of Sylow.md. In detail work modulo p, where A^p U=0
follows from AU=J, the constant one. Now A^p has P-coordinate zero
and equals M^p in D. Multiply M^p U^y=0 by (U^y)^(p−1) to conclude
M U^y=0 since the pth power permutes positions in D.
Here powers of functions denote convolution powers. This argument
also works for elementary P of any positive rank.

Second, for **each a individually**, (A_a * s)(x) is divisible by p.
To prove this take a character η of D. Its sums lie in the ring O
generated over Z by the roots of unity of order |D|. If any nontrivial
P-character χ has Û(η,χ)=0, the η-sums of U on the p level sets of χ
are all equal, by irreducibility of Φ_p over the fraction field of O.
Consequently ŝ(η) lies in pO. Otherwise the tiling makes Â(η,χ)=0
for every such χ. Hence Â_a(η) is constant across a by Fourier
inversion on P. At least one fiber is empty because p²>4p, so the
constant is zero. In either case Â_a(η) ŝ(η) belongs to pO for every η.
Inversion on D requires division only by |D|. Ordinary integer values
in pO are divisible by p, since rational algebraic integers are integers.
This proves the assertion. The same proof works for elementary P of any
rank at least two with |P|>|A|.

## Exact factorizations at each point

For fixed x∈D use the zero-one matrix
    N_x(a,y) = (A_a * U^y)(x).
A repeated representation here would give a repeated sum at (x,a+y).
Its column sums are multiples of p by the first congruence, and row
sums by the second. Its total number of ones is p² by tiling.
Thus there are at most p nonempty rows and at most p nonempty columns,
so N_x is the full product S_x × B_x for p-sets S_x,B_x in P.
In particular S_x+B_x tiles P uniquely. Also

    (A_a * s)(x) = p · 1_{a∈S_x},
    U_d ⊂ B_(d+b) for all (b,a) in A.

Thus 0≤s≤p. The number of x with a∈S_x is |D|·|A_a|/4, since
Σ_d s(d)=|D|p/4. In particular all fibers have size at most four.
This matrix argument is specific to second rank.

At least one nonzero functional λ:P→Fp is uniform on A with four
labels at each value. Indeed U projected to P has a nonconstant
multiplicity function since p² does not divide |U|. Use a nontrivial
character in its Fourier support, tiling, and irreducibility of Φ_p.
If any fiber A_a is a singleton, s must take only 0 and p by the
second congruence. If s has an intermediate value, every nonempty
fiber must therefore have size two or four, using the four labels
in each level of λ.

## Rounding to a subset of D

Assume first that some fiber A_a has two elements b and b+v.
For each d, s(d)+s(d+v) is 0 or p by the preceding equations.
In particular an intermediate s(d) forces s(d+v)=p−s(d).
For any fiber A_c, if some intermediate values occur in the list
s(x−u), u∈A_c, then these values sum to p. There must be at least
two such entries. Translating x by v, their new sum is (k−1)p if
there were k such entries, hence k=2. Replacing s by
V=1_{s>p/2} thus gives for every fiber and every x

    (A_c * V)(x) = 1_{c∈S_x},     M * V = p.

The same conclusion is immediate if all values of s are 0 or p.
In either case V is a subset of density 1/4 on D.

The only other case has all nonempty fibers of size four. Then
S_x is the same p-set S for all x. Choose a nonzero linear functional
θ on P taking identical values at two distinct elements of S.
The corresponding character sum of S is nonzero, so that of B_x
is zero, i.e. θ is injective on every B_x. Sum U^y over all y in
ker θ. This gives a common tiling complement V for every nonempty
A_a because the row of N_x indexed by a meets this line once.
Nonnegativity ensures V is zero-one. In this case λ as above is
injective on S.

## What would finish this case

If there is one nonzero λ injective on **all** the S_x, then the
four-member D lists of A at each λ value have common tiling
complement V by the equations above. Their multiplicities must be
one. This is impossible for an arithmetic completion by SpectralComplete.md.
In particular this rules out the all-four case. For a fixed x at
least one suitable λ exists by the Fourier support of B_x and the
tiling S_x+B_x. The proof does not yet force the same λ for all x.

When all s are 0 or p, there is a further restriction. On the support
of V join d,d' if d+supp M and d'+supp M meet. Then U_d=U_d'
along each edge since both are contained in the same p-set B_x.
For a component C write R_C=C+supp M. The regions R_C partition D,
B_x is fixed on each, and M*C=p·1_{R_C}. Choosing a functional λ
from the nontrivial Fourier support of the fixed B_x gives
A_j^λ * C=1_{R_C} for each of the p D lists of A at that λ.
Each list has size four by summation. Thus the case of a connected
graph is impossible as well. Different regions may still have
different choices of λ.
