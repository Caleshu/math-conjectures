# Modular hyperplane queens formed by additive digit blocks

Let n=p^k for a prime p and k≥1, and let d≥2. Consider placements of the form

S=A₁+⋯+A_k ⊂ (Z/nZ)^d, with |A_i|=p and |S|=p^k.

Here the size condition makes the sum map from the product of the A_i injective. The blocks can be arbitrary sets. There is no linearity or symmetry assumption on an individual block.

**A full non-attacking placement of this form exists exactly when p>2^d.** In particular, a full set of 49 hyperplane queens in dimension three cannot be a direct sum of two arbitrary seven-point sets. This includes arbitrary separable seven-by-seven digit maps.

## Necessity

If p=2, n is even and a full placement is impossible by the following direct check. The sums of the e₁, e₂ and e₁+e₂ projections must each equal n(n−1)/2≠0 modulo n, while the third sum also equals the sum of the first two, which is 0 modulo n.

Now let p be odd. Fix one signed normal v. All n sums of the projected blocks must be the distinct elements of Z/nZ. For every j=1,…,k and every primitive p^j-th root ζ,

0 = ∑_(t mod n) ζ^t = ∏_i (∑_(a in A_i) ζ^(v·a)).

A size-p block whose factor vanishes has projections modulo p^j precisely of the form c, c+p^(j−1), …, c+(p−1)p^(j−1), each with multiplicity one. To see this, represent the factor by a polynomial P of degree less than p^j, with nonnegative integer coefficients counting projected residues. The polynomial Φ_(p^j)(X)=1+X^(p^(j−1))+⋯+X^((p−1)p^(j−1)) divides P. The quotient has degree below p^(j−1) and its coefficients coincide with the first block of coefficients of P. They are nonnegative integers with sum 1 because P(1)=p. So the quotient is a single monomial.

In such a block every pair of projections differs by a quantity with p-adic valuation exactly j−1. The same block therefore cannot account for two different j for this v. There are k required roots' orders and k blocks. Exactly one block accounts for j=1, where its projections are all distinct modulo p. Every other block is constant modulo p in direction v.

If a block contains two points with different reductions modulo p, write w for their nonzero difference. Any signed direction in which this block is constant must satisfy v·w=0 modulo p. Choose a nonzero coordinate of w. For each of the 3^(d−1) choices of the other coordinates of v, there is at most one choice for this coordinate because p is odd. After removing the zero vector and counting v and −v together, at most (3^(d−1)−1)/2 of the (3^d−1)/2 signed directions can be constant. Thus every block nonconstant modulo p is nonconstant in more than half the directions. Two such blocks would be nonconstant on a shared direction, contradicting uniqueness of the j=1 block. There is therefore one block whose reduction gives p points with every signed projection bijective modulo p. For p<2^d this cannot hold, since a difference of any two points would need 2^d distinct Boolean subset sums modulo p. The prime p cannot equal 2^d.

## Sufficiency

For p>2^d, take the full line t(1,2,4,…,2^(d−1)) for t modulo p^k. Every signed dot product with the binary vector is nonzero and has absolute value at most 2^d−1, hence it is a unit. Taking A_i to be the p scalar multiples with scalar p^(i−1)t and 0≤t<p decomposes the line into the specified direct sum.

This theorem decides the additive digit-block class in all dimensions and prime-power orders. It leaves arbitrary size-49 placements and the general hyperplane classification open. The signed-normal counting argument uses the hyperplane rule rather than line-attacking queens. Priority is unverified. [Source question](https://arxiv.org/pdf/2611.14754#page=6) · [Lab’s active search](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/ClassifyingBoardSizesAdmit)

## A 33-point placement at order 49

The [independent checker](check-hyperplane-queens-49-witness.cjs) gives 33 explicit zero-based points and checks all 13 signed projections up to sign. This is a certified lower bound, not an exact maximum. The direct-sum obstruction above does not exclude a full placement of a different form.
