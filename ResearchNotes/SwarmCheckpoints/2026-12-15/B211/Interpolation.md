# A finite-field interpolation obstruction for the four-group split

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This is a structural reduction for the hypothesis of Cylinders.md.
It uses the strong cylinder theorem in three dimensions, proved in the
November 2026 preprints https://arxiv.org/abs/2611.11414 and
https://arxiv.org/abs/2611.12153. The following argument only needs that
a set of p² points in Fp³ meeting each affine plane in a multiple of p
points is a union of p parallel lines. Here p=53.

Let V=R/pR be as in Cylinders.md and choose the common direction d
there. Choose coordinates V=Fp^n × Fp so d is vertical of height 1.
Every color set D on a coset of R meets each line parallel to d once.
Indeed each nontrivial Fourier character in its support is injective on
each full S_i since its sum on each S_i vanishes. Thus that character
does not vanish on d in additive phase notation. Summing on the line
therefore eliminates all nonconstant terms. The same applies to every
direction coming from a pair in a full S_i.

Let Ω be the set of slopes h in Fp^n for which the functional
(x,z) ↦ z−h·x is injective on each full S_i. As S_i are originally
in L, take their differences from an arbitrary origin within each set.
Changing the origins does not change Ω.

**Necessary condition.** The restrictions of polynomials of total degree
at most p−1 to Ω must fail to span the space of all Fp-valued functions
on Ω. This conclusion does not require an upper bound on n.

Indeed write D as the graph of g:Fp^n→Fp. Let ζ be a primitive pth root
and put

    W(h)=p^(−n) Σ_x ζ^(g(x)−h·x).

The support of W is contained in Ω by the Fourier argument. Use the
valuation at π=ζ−1 with ν(π)=1, so ν(p)=p−1. These standard facts also
follow from the residue ring modulo π being Fp and the factorization of
p into ∏_{j=1}^{p−1}(1−ζ^j), each factor π times a unit at π.

Assume all functions on Ω can be interpolated in degree ≤p−1. Then
ν(W(h))≥−(p−2) for every h. Otherwise take k=−min ν(W(h))≥p−1.
The coefficients u_h obtained by reducing π^k W(h) modulo π are not all
zero. They annihilate every monomial h^a of total degree ≤p−1.
To see this, before reducing, consider

    Σ_h π^k W(h) ∏_j ((ζ^(h_j)−1)/π)^(a_j).

By Fourier inversion it equals π^(k−|a|) times the corresponding
iterated forward difference of ζ^g at zero. For |a|>0 that difference
vanishes modulo π since ζ^g reduces to the constant one. For |a|=0
the outside factor suffices. Reduction proves the claim and contradicts
the interpolation hypothesis.

On any affine two-plane in the domain, the normalized Fourier coefficients
of the restricted phase function are sums of W(h) multiplied by roots of
unity, hence have the same valuation lower bound. Its unnormalized sums
therefore have valuation ≥2(p−1)−(p−2)=p. Write a sum as Σ_j N_j ζ^j,
where N_j count the intersections of the restricted graph with the p
parallel planes of a fixed nonvertical normal. All N_j are equal modulo
p, since the sum vanishes modulo p and Φ_p is the only degree ≤p−1
relation on ζ, equivalently the residue ring modulo p has relation
1+X+...+X^(p−1)=0. If the common residue is c, write N_j=c+p m_j.
The sum equals p Σ m_j ζ^j. Dividing by p leaves valuation at least one,
so Σ m_j=0 modulo p. As Σ N_j=p² this forces c=0. Vertical planes
meet the graph in p points. Thus every such three-dimensional slice is
a cylinder by the stated theorem.

Here is why this local conclusion suffices globally. If g is affine there
is nothing to prove. Otherwise some line restriction g0(t) is nonaffine,
since affinity on all lines implies the midpoint identity and then
affinity for an odd prime field. Write the variables as (t,y) with that
line at y=0. On each plane formed by that line and one other direction,
the cylinder axis cannot be vertical and cannot project parallel to t.
It follows that every parallel restriction has the form

    g(t,y)=g0(t+a(y))+b(y).

The shift and added constant are unique, since a constant difference of
g0 under a nonzero shift would imply affinity over the prime field.
Every such parallel restriction is nonaffine. Applying the same plane
argument over any affine line in y shows that a and b are affine on the
line, hence globally affine. The graph is a union of cosets of a subspace
of codimension at most two. The argument is immediate in dimensions
n≤1. It works for each R-coset and every color, contradicting Cylinders.md.

In particular the presence of even one coset with a noncylindrical graph
produces a nonzero dependency on the degree-52 evaluation matrix. The
reduction does not show that Ω always admits the required interpolation.
Independent permutations of singleton labels in full rows can give
large sets Ω, and using only a projection of Ω would need a further argument.
