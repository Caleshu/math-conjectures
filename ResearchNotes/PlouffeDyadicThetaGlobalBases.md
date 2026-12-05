# Explicit global integral bases for the theta towers

Let F_k=Q(r_k²) for r_k=θ₃(2^k i)/θ₃(i), and define N_k=F_k E, where E=Q(cos(π/8)). The full multiplier field is F_k for even k and N_k for odd k. The earlier results gave local power bases at 2 and ruled out global power bases at most levels. Here is a recursive global integral basis for every F_k and N_k. It also gives a direct proof of the relative discriminant exponent 4 for N_k/F_k once k≥2. [Published uniformizer result](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/PlouffeDyadicThetaUniformizers.md) · [Published degree theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/PlouffeDyadicThetaDegrees.md) · [Power-basis criterion for Eisenstein polynomials](https://kconrad.math.uconn.edu/blurbs/gradnumthy/totram.pdf)

## Global basis for F_k

Use t₁=4√2 and t_(k+1)=√t_k(1+4/t_k) from the duplication recurrence. Let ρ₁=√2 and, for k≥1, set

ρ_(k+1) = √t_k / ρ_k^((μ_k−1)/2),

where μ₁=5 and μ_k=3 for k≥2. The element t_k has normalized valuation μ_k at the unique prime over 2 in F_k and is a unit away from 2. Thus δ_k=ρ_(k+1)²=t_k/ρ_k^(μ_k−1) has normalized valuation 1 in F_k and is a unit away from 2, inductively. The integral relative basis is {1,ρ_(k+1)}. Its quadratic polynomial is Eisenstein above 2, and 4δ_k is a unit at every odd prime so the relative order is maximal there as well. Starting with the integer ring of Q(√2), a global Z-basis of F_k consists of all products ρ₁^e₁⋯ρ_k^e_k with e_j∈{0,1}.

## A global relative basis for N_k/F_k

Let v=√(1+√2). For k=1, the generator √(2+√2) of E has square 2+√2 and gives the Eisenstein relative basis over F₁. The discriminant exponent is 5.

For k=2, write s=ρ₂=2^(1/4) and take w₂=(v−1−s)/s². This satisfies

w₂²+(s²+s³)w₂+s=0.

The quadratic is Eisenstein. Its discriminant is 2(1+s²), which is a unit away from 2, since 1+√2 is a unit. Therefore {1,w₂} is a global relative integral basis. Its linear coefficient has normalized valuation 2 and its constant term has valuation 1 over F₂.

Now suppose w_k satisfies f_k(X)=X²+a_kX+b_k, with a global relative integral basis {1,w_k}, v(a_k)=2 and v(b_k)=1 in F_k. Let τ=ρ_(k+1), δ=τ². Both b_k and δ have valuation 1, so b_k+δ is divisible by δ² in F_k. Choose η_k in {0,1} so that

b_k+δ+η_k δ² ≡ 0 mod δ³.

This selects the residue of (b_k+δ)/δ² in the two-element residue field 𝔽₂. Reduction of the congruence determines η_k uniquely. Put c=τ+η_k τ² and set

w_(k+1)=(w_k−c)/τ²,
a_(k+1)=(a_k+2c)/τ²,
b_(k+1)=(c²+a_k c+b_k)/τ⁴.

In F_(k+1), the term a_k c has valuation 5. The terms b_k+c² have valuation at least 6 by the congruence, because the remaining mixed term is 2η_k τ³. Therefore b_(k+1) has valuation 1. Likewise a_k has valuation 4 and 2c has valuation 2^(k+1)+1, which is larger, so a_(k+1) has valuation 2. This makes the new quadratic Eisenstein. In particular it proves the extension remains quadratic after each base change. At odd primes, τ is a unit, and the old relative discriminant remains a unit after extension and the shift and scaling. Hence {1,w_(k+1)} is again a global relative integral basis.

The relative discriminant is a_k²−4b_k. Above 2, the first term has normalized valuation 4, and the second has larger valuation 2·2^k+1. This gives exactly 4 at every k≥2, including even k for the auxiliary field N_k. There are no odd discriminant primes in the relative extension. Multiplying the F_k basis products by 1 and by w_k produces a global Z-basis of every N_k and therefore of every odd multiplier field.

## Exact replay

The checker works in the product bases using integer and dyadic rational arithmetic. It checked levels k=2 through 6, representing N_k of degrees 8, 16, 32, 64, and 128. It reconstructs each relative polynomial and tests the exact normalized valuations 2, 1, and 4 of its linear coefficient, constant term, and discriminant in the base field. The first four correction digits η₂,η₃,η₄,η₅ are 0,1,0,0. The bases use several algebraic integers, so they do not settle global monogeneity of the level-8 multiplier field. [Checker](check-plouffe-dyadic-theta-global-bases.cjs). Run `node ResearchNotes/check-plouffe-dyadic-theta-global-bases.cjs`. No priority claim is made for the construction.
