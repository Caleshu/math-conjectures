# Cyclic 2-part and a 53-part of order 53²

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Restricted theorem.** An additive image of the 211 labels cannot
be completed by one point to a translational tile of any finite abelian
group whose 2-part is cyclic and whose 53-part has order 53².
The cyclic 53-part case was handled in Sylow.md. Here we cover the
noncyclic case P=Fp² with p=53.

We can remove any factors of order prime to 2p. Indeed if AU=J is a
unique tiling and ℓ is a prime not dividing |A|, then modulo ℓ the
dilated A at positions ℓa, convolved with U, equals A^ℓ U=J by
Frobenius and Fermat. All the integer counts are nonnegative and
congruent to 1, and their average is 1. Thus it is still a unique tiling.
Iterate over the unwanted factor's order. The remaining coordinates
change by an automorphism, the unwanted factor of A becomes zero,
and any slice of U there gives a tiling of the remaining group.

Use the notation of PlaneCompletion.md with D=C_(2^k). Recall
s(d)=|U_d|, 0≤s≤p, M*s=p² everywhere and mean s=p/4. On D the mask
M vanishes at exactly two primitive levels a<b, meaning orders 2^a
and 2^b. Indeed at every level M or s must vanish, and each vanishing
level gives a factor 2 in the respective value at 1 by divisibility
by Φ_(2^i). The 2-adic valuations of |A| and |U| are 2 and k−2.
Consequently the nonconstant Fourier support of s consists of exactly
these levels a,b.

Pick a nontrivial character χ of P with Σ_d Û_d(χ) nonzero, which
exists since |U|=2^(k−2)p. Its associated nonzero functional λ:P→Fp
takes each value on precisely four points of A. Let A_j^λ be the
corresponding four-element D lists. We shall show that *each list*
vanishes at both dyadic levels a and b.

At a level i of the two, this follows if d↦Û_d(χ) has any nonzero
Fourier coefficient there. For a corresponding character η the
tiling gives Â(η,χ)=0, making the η-sums of all A_j^λ equal by
cyclotomic irreducibility. Their sum is zero because M vanishes at
that level. Since the lists have integer multiplicities, vanishing
at one primitive 2^i-th root suffices for the entire level.

Here is a useful sufficient condition. In the projection of the
support of s modulo 2^i suppose no two residues differ by 2^(i−1).
The same support property holds for d↦Û_d(χ). If its Fourier
coefficients at level i were zero, the projected sums on opposite
digits would be identical by divisibility by 1+X^(2^(i−1)).
Thus all projected sums would vanish, contrary to the choice of χ.

## Digit argument

As s has only levels a,b in addition to the constant, it depends
on d modulo 2^b. The integer
    r(t)=s(t)+s(t+2^(b−1))
depends on t modulo 2^a. The two opposite values of r modulo 2^a
sum to p. This follows from their mean p/2 and the single remaining
nonconstant level a.

When s is always 0 or p, nonnegativity shows r is 0 or p and opposite
r values are complementary. Thus neither of the two levels can have
occupied opposite digits. The sufficient condition proves the claim.

When s has an intermediate value, PlaneCompletion.md shows that all
nonempty P fibers have size two or four. The all-four case is already
excluded there. Use any two-element fiber with difference v to obtain
    s(d+v) ≡ −s(d) modulo p.
Define the real function h(d) to be s(d)−p/2 for intermediate
values 0<s(d)<p and zero otherwise. It is nonzero since p is odd,
and h(d+v)=−h(d). Consequently its spectrum consists of frequencies
of order 2^c with c=1+ν₂(v). In particular h is constant modulo 2^c
and negated by a step 2^(c−1). Moreover 2h is integer-valued and
equals 2s modulo p. If c>b, a step 2^(c−1) would preserve s, impossible.
If c<b, the two terms defining r are identical modulo p, so r reduces
to 2h modulo p. As r has only level a besides its mean p/2, c must
equal a. Explicitly c>a would contradict the period 2^a of r, and
c<a would contradict the negation of r modulo p at step 2^(a−1).
The function 2h has a nonzero residue modulo p wherever h≠0.

If c=a, choose t where h is nonzero. Both terms of r(t) equal s(t),
and at the opposite digit modulo 2^a both terms equal p−s(t).
This would make the two r values sum to 2p. Hence c=b. Now r is zero
modulo p and is again 0 or p. The sufficient condition applies at a.

At b, for each P fiber A_u, the function A_u*h is identically zero.
Indeed the intermediate values in each list s(x−z), z∈A_u, either
do not occur or consist of two entries summing to p, by the rounding
argument of PlaneCompletion.md. As h has a nonzero Fourier coefficient
at level b, every A_u vanishes there. This proves the claim for A_j^λ
as well.

## Obtaining the contradiction

Any four-element list on D vanishing at both levels has a common
standard tiling complement with every other such list. Use the set W
of all sums Σ ε_i 2^(i−1) with i in {1,...,k} except a,b and each
ε_i in {0,1}. Its mask vanishes at every other level. Thus the product
of the two masks has only its constant Fourier coefficient, and the
cardinalities give convolution identically one. This also rules out
any repeated element. The four translates of W by the points of one
list partition D and separate all translates of every list. Together
with λ this would give a proper 212-coloring with additive index 53,
contradicting SpectralComplete.md.

This proof does not require that the noncyclic 53-group admit any
cyclic quotient retaining a fixed tiling. It uses the rank-two matrix
argument and does not extend that argument to rank three.
