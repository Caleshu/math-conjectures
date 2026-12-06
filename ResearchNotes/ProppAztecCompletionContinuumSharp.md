# The one-third Aztec replacement bound is sharp under continuum flux constraints

Consider the deterministic continuum relaxation of the overlap problem. A black vertex has one of the four step directions with probability 1/4 each before repair. At every point in the rotated square [-1,1]², couple that initial direction to a final direction. The cost is the spatial mean probability that the direction changes. Impose all continuum scalar-potential flux identities of a perfect Aztec tiling on the final directional marginals. The minimum cost is exactly 1/3.

This is sharpness for the relaxation. It gives neither a matching on the random input nor an upper bound on the actual repair distance. It identifies a limitation of arguments using only one-point direction frequencies and macroscopic flux conservation. [One-third lower bound](./ProppAztecCompletionOneThird.md) · [Background on continuum domino height and boundary constraints](https://arxiv.org/abs/math/0008220)

## Flux constraint

Write x=s/n and y=t/n. If m(x,y) is the final mean of the signed unit steps, the required identity for every smooth test function φ is

```
∫ m · ∇φ dμ = ∫ (x,−y) · ∇φ dμ,
```

where μ is uniform probability measure on the square. To verify this necessary condition, use the exact product fractional perfect matching. In black row (i,j), choose a=i with probability i/(n+1) and b=j+1 with probability (n−j)/n, independently. Every white vertex has total load one, since the two coordinate loads are n/(n+1) and (n+1)/n, including boundary rows. Its mean signed step converges uniformly to (x,−y). The test sum Σ_edges[φ(w)−φ(b)] is equal for a perfect matching and this fractional perfect matching, since both have black and white loads one. Multiply by n/N and Taylor expand to get the identity.

For the lower bound in the relaxation, one can test with the piecewise-linear potential whose s derivative points away from x=0 on |x|>1/3 and whose t derivative points toward y=0 on |y|>1/3. Smooth approximation preserves the integral. With direction scores in {0,1,2}, the score gain is 4/9 per vertex. At most 1/9 of incoming directions can gain two. Thus the mean probability of a changed direction is at least 1/3, by the same pointwise charging inequality as for a finite board.

## Coupling with cost exactly one third

Use symmetry to describe the first quadrant, with a=1/3. Call a positive x step and a negative y step good. Let u and v be the respective increases in good-direction probabilities above 1/2, so the final mean signed step is (2u,−2v).

- In [0,a]² leave all directions unchanged, so u=v=0.
- In [a,1]² let u=(1+3x)/8 and v=(1+3y)/8. Move the entire 1/4 of mass with two bad directions to two good directions. Move another u−1/4 of mass from bad x, good y to two good directions, and another v−1/4 from good x, bad y to two good directions. Both masses are between 0 and 1/4. Cost is u+v−1/4.
- In x≥a, y≤a, put X=(x−a)/a and Y=y/a. If X<1−Y, do nothing. If 1−Y<X<1+Y, move the bad-bad mass to good-good, so (u,v)=(1/4,1/4) and cost is 1/4. If X>1+Y, flip x for every direction with bad x and keep its y component, so (u,v)=(1/2,0) and cost is 1/2.
- In y≥a, x≤a exchange x and y in the previous instruction. Reflect across the axes so that the preferred directions everywhere are outward in x and inward in y.

The field (u,−v) has zero divergence in each polygon. On the interface X+Y=1 the jump is proportional to (1,−1), tangent to the interface. On X−Y=1 the jump is proportional to (1,1), also tangent. At x=a bordering the central square, u=0 on both sides. At y=a bordering the outer square, v=1/4 on both sides. The exchanged strip is symmetric. At x=0 and y=0 the respective normal components vanish, so reflections preserve divergence. On x=1, u=1/2, and on y=1, v=1/2, with reflected values on the negative sides. Thus m=(2u,−2v) after reflection has the same normal boundary component as (x,−y) everywhere away from the finitely many corners. Integration by parts yields the full flux identity.

The outer square has relative area 4/9 in the first quadrant and mean cost 1/2. Each side strip has area 2/9 and mean cost 1/4, since at fixed Y the three regions have X-lengths 1−Y, 2Y and 1−Y. The central square has zero cost. The sum is 1/3. The exact checker validates the fluxes on 18 polygon edges and integrates the cost with integer arithmetic. [Checker](./check-propp-aztec-completion-continuum-sharp.cjs)

## A specific local statistic could improve the actual bound

The finite charging argument has a nonnegative slack at each black vertex. Use exactly the score, W count, and hole count of the one-third proof, with E=|M \\ P|+W+2u_holes−(S(P)−S(M)). For an initially matched vertex the slack is its replacement indicator plus its indicator for initial bad-bad in a two-band intersection, minus its score increase. An initially unmatched vertex has slack two minus its new score.

Fix a thin black strip B with 1/3<|x|<1/3+δ. Let W_B count bad-bad starts in its two-band intersections. Let T_B count bad-bad vertices b in those intersections whose unique good-good target white vertex is initially occupied by a vertex c in the same strip which has bad x and good y. The candidate pairs (b,c) are disjoint. The target map is a translation within each quadrant, and it sends sites in different quadrants to distinct quadrants: the signed coordinates of active sites each have magnitude strictly greater than n/3 ≥ 1. Thus targets are distinct. They also use disjoint starting types.

At each counted b, if its slack is zero it changes to good-good. Then c must replace its edge. If c's slack is zero too, it must improve its x direction. Write G_B for the actual change in the number of good-x edges from B. Every bad-bad vertex contributes its baseline +1 unless its own slack is positive. A counted pair contributes another +1 at c unless at least one of its two slacks is positive. Any negative x contribution at another vertex costs at least one slack because its total score increase is at most zero. Charging these failures to the integer slacks gives

```
G_B ≥ W_B + T_B − 2E.
```

Under the four-direction window law, the exact row profile gives (G_B−W_B)/N → δ²/4. Indeed, G_B/N tends to the integral of x/2 from 1/3 to 1/3+δ over absolute x, while W_B/N tends to δ/6. Therefore, a positive limiting density per unit strip width for this specific neighboring pair would imply a strict improvement above 1/3. It suffices to show T_B/N ≥ cδ with high probability for all sufficiently small fixed δ and some c>0. The existing one-point window law does not supply this pair estimate. A proof of local convergence for these neighboring directions under the growing shortest-path cutoff, with a positive lower bound on this cylinder event, would address the missing input directly.

The candidate-target injectivity applies for n≥3. The active bands then keep the unit steps within their original signs. A separate seeded finite checker verified the pair inequality in 960 comparisons, including 1,259 counted patterns across the tested strips. Those checks concern the deterministic inequality and do not estimate the cylinder event at the growing cutoff. [Exact checks](./check-propp-aztec-completion-continuum-sharp.cjs)


### Reduction to a single lattice probability

Concentration of this pair count is already available from the proof of the [uniform cutoff theorem](./ProppAztecUniformShortestPhases.md). In the first quadrant, the pair tests just an edge direction at a black site and an edge direction at the black site displaced by (2,0) in the unscaled rotated coordinates. Apply the existing radius-R truncation to both sites and use a union bound for their errors. The enlarged sets of input marks are independent at distances greater than 2R+4, so the average over any fixed positive-area interior rectangle has variance O(R²/N) after truncation. The same discarded boundary strip estimate applies. Therefore the finite-board pair density in such a rectangle differs by o_P(1) from its probability in the infinite-lattice process at length L_n. If the latter probabilities have positive liminf, even just using first-quadrant rectangles yields T_B ≥ cδN with high probability for fixed small δ. Sites within two lattice units of the strip endpoints account for only O(n) sites. Positivity of this lattice probability as the phase length increases, not concentration, is the remaining estimate.

[Reduction from neighboring turns to local axis disagreement](./ProppAztecCompletionAxisDisagreement.md)
