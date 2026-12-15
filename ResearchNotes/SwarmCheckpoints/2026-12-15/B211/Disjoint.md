# Disjoint negative sets in a binary fixed completion

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the setting, notation and conclusions of BinaryCompletion.md. In
particular p=53, the tile has size 4p, the 2-group D is elementary
abelian and P is an arbitrary abelian 53-group. All characters of D
are viewed as signs. The support Q of the nonempty slices is a
transversal for every progression of length p along a_2.

Write c_η(y) for the normalized Fourier coefficient of C_y on D.
Call a nontrivial sign character active when c_η is not identically
zero. Active characters belong to Z or E, according as the sum of
their values over the labels is 0 or 2p. Each η∈E has a set N_η
of p negative labels. There are no repeated labels as indices in
these counts, even if some projected positions coincide.

### Neighbors

For distinct η,θ in E the mask multiplier of ηθ on M is

    M̂(ηθ) = 4 |N_η ∩ N_θ|.

Consequently ηθ is balanced precisely when their negative sets are
disjoint. At a given y in Q, the identity C_y²=C_y in the η Fourier
coefficient gives

    c_η(y) = 4 Σ_θ c_θ(y) c_(ηθ)(y),

where θ ranges over the active E with disjoint negative set. Indeed
the two constant terms give c_η(y)/2, and η(w)=−1 implies every
other product has one factor in E and one in Z. In particular every
active η in E must have such a neighbor at every y with c_η(y)≠0.

All active η in E are positive on b_2 by the earlier sign bound and
also on b_3. Otherwise a neighbor θ cannot mark 3 or any prime q
with 3q≤211, since in the latter case 3q would be negative for both.
Only 36 integers through 211 have a prime factor above 211/3, and the
extra point would raise this count to at most 37 instead of 53.

There is no triangle of three disjoint negative sets. Three such
sets use 159 indices. Only 111 arithmetic indices have a prime above
13, so even with the extra point at least 47 negatives occur among
the 100 smooth indices. If none of the characters marks any prime
through 11, all negative smooth indices must be multiples of 13,
of which there are at most 16. Thus some character marks a prime r≤11.
For each of the other two, negative prime labels can then occur only
above 211/r. Only 88 integers through 211 have a prime above 211/11.
They cannot supply the required 106 negatives even with the extra point.

### An orthogonality identity

For any active η,θ in E with disjoint negative sets,

    Σ_y c_η(y) c_θ(y) = 0.                                   (1)

For a character χ of P common to the Fourier supports of the two
functions, the tiling implies Â(η,χ)=Â(θ,χ)=0. The trivial χ cannot
occur. Adding the equations and dividing by two shows that χ
annihilates the ordinary mask of the 106 indices where both signs are
positive. In the cyclic image of χ, the p high digits have equal
counts over each lower remainder, with the sum of these counts over
lower remainders equal to two per digit. All eight powers of 2 belong
to this positive mask. Thus χ(a_2) has exact order p. A higher order
would give eight different lower remainders, and order one would
give at least eight copies of a single full phase.

Take the inner product of c_η with the sum of the p shifts of c_θ
by j a_2 for j from 0 to p−1. The Fourier calculation makes the
inner product zero. Both functions are supported on Q and all the
nonzero shifts in this sum are disjoint from Q. This proves (1)
without an exponent restriction on P. The same proof works with
a_3, a_3−a_2 using the five-term progressions of BinaryCompletion.md.

### Paired points must occur

Let H(x)=Σ_y g(x,y)², s(x)=Σ_y C(x,y) and let
J(x)=Σ_y C(x,y) C(x+w,y). The spectrum of s is contained in the
trivial character and Z, by the tiling at the trivial P character.
In particular s(x+w)=s(x). The projection of H to Z vanishes. Indeed
g has only E frequencies on D. Every product contributing to a
Z frequency must use two distinct disjoint E characters, and its
sum over y vanishes by (1).

The pointwise relation H=2(s−J) now forces J nonzero. If it vanished,
s would be constant of mean |Q|/4, impossible since |Q|=|P|/53 is odd.
In fact in the inner product normalized over D we have

    ⟨J,s−|Q|/4⟩ = ‖s−|Q|/4‖² > 0.

Thus any completion in this case must have some paired points and
also unpaired points by BinaryCompletion.md. The argument does not
prove that they occur in the same slice. It gives a necessary condition
on a fixed completion and does not by itself decide the coloring problem.
