# Many singleton letters among doubled letters: an explicit cutoff

**Theorem:** Let s≥2 and r≥64s². In every tournament on r+s letters, the tournamented major-index polynomial is unimodal if r letters occur twice and s occur once. Thus two singletons are allowed from r=256, three from r=576, and the number of singletons can grow as floor(√r/8). This uses the [one-singleton proof method](OneSingletonCutoff.md) and does not improve its bound of 50 or address the remaining small one-singleton cases. The [external eventual theorem](https://github.com/1337isnot1337/solved-conjectures/blob/8360bb8f976c56f9083ef4798b5fa5d17529650c/research/bressoud-goulden/eventual.md) does not give a cutoff. Their [different effective criterion](https://github.com/1337isnot1337/solved-conjectures/blob/4918b328bfa7b95455cf468243917fb0346d79b6/research/bressoud-goulden/effective.md) concerns a separate set of sufficient inequalities.

## Orbit factorization and center span

Use the [Bressoud–Goulden last-occurrence expansion](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15), writing last-occurrence orders from earliest to latest. Fix singleton labels in their order slots. Write t_x for the number of doubled letters placed before singleton x. Pair the doubled positions i and r+1−i, with a fixed middle letter for odd r, and fix the unordered two labels for each pair. This partitions all last-occurrence orders into independent-flip orbits.

In every order of a given orbit the Gaussian factor for the jth doubled letter is the interval polynomial [w_j]_q, where w_j=2j−1 plus the number of singleton slots before it. Singleton factors are 1. A backward arc contributes the multiplicity of the earlier-ending letter. For two nested doubled pairs the contribution of their four mutual edges depends only on the outer flip (each inner label lies between the outer positions). Edges to fixed singleton slots, the middle and edges internal to pairs are also additive over flips. Therefore each orbit polynomial is a translate of K times ∏(1+q^g_i), with K=∏[w_j]_q. Flipping pair i changes the doubled-edge part by at most 4(r−2i)+2, and each singleton can contribute an additional change of at most 3. Thus g_i≤4(r−2i)+2+3s.

Write p_(x,v) for the flip probability that doubled letter v ends before singleton x, and ε_(x,v)=+1 for x→v, −1 otherwise. Write I_x={v doubled: v→x} and B_S for the backward edges within the fixed singleton order. Reversing all doubled positions stays in the orbit and complements the doubled backward count. Its mean contribution to the exponent is binom(r,2), including the factor 2. The singleton–doubled contribution for x averages to |I_x|+t_x/2+(3/2)∑_v ε_(x,v)p_(x,v): the increment for v preceding x is 2 if x→v and −1 otherwise. The degree of K is r(r−1)+sr−∑_x t_x. Together the orbit center is
    r(r−1)+sr/2+B_S+∑_x |I_x|+(3/2)∑_(x,v) ε_(x,v)p_(x,v).
Across all orbits the span is at most (3/2)sr+binom(s,2), since each p_(x,v) belongs to [0,1] and the arc signs are fixed. Both that span and every g_i/2 are at most M=2sr.

## Uniform curvature of every partial orbit product

Normalize K times any subset of gaps to a probability mass, centered at c. Its characteristic function is φ(θ)=U(θ)∏cos(g_i θ/2), where U is the product of the interval characteristic functions. For integer k with z=|k−c|≤M, the sign of the negative second difference is the sign of
    ∫_0^π (1−cos θ) φ(θ) cos(zθ) dθ.
We show it is positive. The proof repeats the one-singleton method but uses the larger radius M.

The variance is <r³. The interval part, divided by r³, is bounded by
    (1+1/r)(2+1/r)/18 + (s/r)(1+1/r)/6 + (s/r)²/12 < 1/8.
For gaps set d=1+3s/2≤5s/2. Their variance is bounded by ∑_i [2(r−2i)+d]². Use ∑(r−2i)²≤r(r+1)(r+2)/6, ∑(r−2i)≤r²/4 and at most r/2 terms. The normalized bound is (2/3)(1+1/r)(1+2/r)+d/r+(d/r)²/2. With 1/r and s/r at most 1/64, the two bounds sum to <1.

Let θ*=2π/(2r+s), b=π/(2M)=π/(4sr), and α=r³/19. Up to θ*, all interval numerators are strictly positive in the open range. As in the one-singleton note, Euler's sine product gives U(θ)/U(η)≤exp(−α(θ²−η²)) for 0≤η≤θ<θ*: the log derivative with respect to θ² is ≤−∑(w_j²−1)/24≤−r(r²−1)/18≤−α, since w_j≥2j−1. This gives the same nonnegative paired integral over [b/4,7b/4]. In detail, pair θ=b(1+u) with η=b(1−u) for 0≤u≤3/4. Each cosine frequency a is in [0,M]; cos(aη)≥0 and cos²(aη)−cos²(aθ)=sin(2ab)sin(2abu)≥0. The ratio of the positive weights (1−cos θ)U(θ) and (1−cos η)U(η) is ≤(θ/η)²exp(−α(θ²−η²))≤1, since αb²≥4/3 and arctanh(u)/u≤(2/3)log 7<4/3.

The integral over [0,b/4] is nonnegative and on its subinterval 0≤θ≤5/(4r^(3/2)) we use φ≥1−r³θ²/2, cos(zθ)≥9/10 (zθ≤5/16), and 1−cos θ≥9θ²/20. After scaling by r^(9/2) the lower bound is (81/200)∫_0^(5/4) v²(1−v²/2)dv >1/8.

On [7b/4,θ*] the original Gaussian bound, scaled by r^(9/2), is at most (19^(3/2)/2)(y/2+1/(4y))e^(−y²) <23/200, where y=(7b/4)√α≥5/2 by r≥64s². This follows from U≤e^(−αθ²), integration by parts, and the elementary Gaussian tail bound (the resulting expression decreases in y).

On [θ*,π/2], use at least r/2 widths ≥r, |sin(w_j θ/2)|≤1 and sin(θ/2)≥√2 θ/π. The scaled bound is π³r^(3/2)/(r−6) · 2^(−r/4) · (1+s/(2r))^(r/2−3). Since s/r≤1/64, this is at most 64√r (5/7)^(r/2): (129/128)/√2<5/7. On [π/2,π] the scaled bound is at most 2π r^(9/2)(√2/r)^(r/2)≤7r^(9/2)32^(−r/2). Both upper bounds decrease for r≥256 and are <1/1000 at that endpoint. Thus all possible negative contributions total less than 1/8.

## Finish by the lab's two center comparisons

K is a convolution of symmetric unimodal intervals. Induct when adding a gap g: the signs outside the centers of the old product and its translate by g follow from its unimodality; between those centers the new first differences cannot increase, by the curvature bound within g/2 of the new center. Thus every orbit product is unimodal. Sum across the orbit products. To the left of their center interval all first differences are nonnegative and to the right all are nonpositive (use lattice comparison midpoints); within it the differences cannot increase, since every center is at distance at most M. This proves unimodality.

[The exact checker](check-many-singletons-doubled.mjs) verifies the numerical bounds with exact integer fractions and checks 612 flip orbits against independent literal scoring of 277,380 words of four small profiles. Small cases validate the factorization and bounds, not the theorem's range.
