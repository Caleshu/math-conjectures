# Orbits for a palette action over a 210-residue phase

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let h:L→H=C210 place T at every residue once with one extra label.
Suppose translations in ker h permute the colors, independently of
the starting point. For the transitive case see Transitive210.md.
Here are exact restrictions on the remaining case.

Every phase is assigned to a single color orbit, since translations
by ker h act transitively on the sites of that phase. For an orbit
O let S⊂H be its phase set and s its size in colors. Translating the
label set T by one lattice vector to put its repeated phase at zero,
the number of labels from this orbit in the clique based at phase t is

    |S| + 1_(t∈S).

Thus s≥|S|+1. All colors are used, by the known lower bound 212.
The total surplus over the 210 phases is two. Consequently in the
nontransitive case there are exactly two orbits, with complementary
phase sets, and each uses exactly one more color than phases.

The action on each orbit is regular after dividing by its kernel,
since it is abelian and transitive. For an individual orbit, quotient
L by the subgroup of ker h acting trivially on that orbit. The
result is a finite abelian extension G of H by a group K of order s.
A single color of the orbit becomes a section U={u_t:t∈S} over S.
Let A be the image of the translated labels. All 211 labels must have
distinct images since a repeated image would give an edge between
sites of this color. Both A+U and −A+U have unique sums. Each has
one hole in each fiber over H outside S, and none over S. These facts
apply to the two orbits separately, without assuming common extensions.

## A complete exclusion when the orbits are the two parities

In fact it suffices that one orbit occupies a parity class and has
106 colors. By translating U we may assume its phases are H0=2H,
the even subgroup of order 105. Let G0 be the preimage of H0 in G.
Use the direct product G0=K × H0, with the second factor embedded
by the canonical splitting since 106 and 105 are coprime.
Let A0 be the 106 labels over H0. They consist of all phases in H0
once plus one extra zero. Then A0+U tiles G0 by unique sums.

Let η be any character of K of order 2 or 53. The sum U(η,1) is
nonzero, since a zero sum of roots of prime order would have length
divisible by that prime and |U|=105. Thus A0(η,1)=0, and the η values
on A0 are balanced. For any nontrivial character χ of H0 we have

    A0(η,χ) ≠ 0.

For order 2, if this sum vanished then the total of χ over A0, which
is one, would be twice an algebraic integer. For order 53, each of
the 53 buckets has two labels. A zero would force all bucket χ-sums
identical by cyclotomic irreducibility over the field of 105th roots.
Each such sum would have to be 1/53 since the total is one, again
impossible for an algebraic integer. In fact this latter argument
works at either prime, without specifying the bucket sizes.

Tiling now gives U(η,χ)=0 for all nontrivial χ. Since U is a section,
Fourier inversion on H0 says η(u_t) is constant on the 105 phases.
The characters of orders 2 and 53 separate K, so the K component of
u_t is constant. Therefore U is a coset of the embedded subgroup H0.
By uniqueness of A+U, projection to G/H0 is an additive injection
on the original 211 labels into a group of order 212. This contradicts
the direct finite check in SixAxes.md.

The same argument applies whenever the phases for one orbit are a
coset of a subgroup of size n, the orbit has n+1 colors and n+1 is
squarefree. In that case the conclusion is an additive injection
into a group of order 210(n+1)/n. More generally, use a character η
of prime-power order dividing n+1. Its sum on U is nonzero by
Φ_(q^b)(1)=q, and its sum on A0 at a nontrivial χ cannot vanish by
reduction modulo a prime above q, since η reduces to one and the
χ sum on A0 is one. Thus squarefreeness is unnecessary.

The argument does not force S to be a parity class. For general
complementary phase sets the associated sections need not tile a
subgroup. No conclusion about unrestricted colorings follows.
