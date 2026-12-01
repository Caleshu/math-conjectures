# Counting nonaffine full queen placements with the minimum quotient direction count

Fix d≥2. On the prime side-p torus (p≥5), consider full placements whose translation stabilizer has dimension d−2 and whose quotient point set determines exactly (p+3)/2 directions. That is the smallest direction count for a nonlinear quotient of p points. Let M=(3^d−3)/2. As p ranges over primes tending to infinity, the exact asymptotic number of labeled placements in this class is

    p^(2d) / 2^M + O_d(p^(2d−1)).

This counts a specified class in the [published full-placement problem](https://arxiv.org/html/2611.14754v1#S4). In particular it gives a lower bound of order p^(2d) for nonaffine full queen placements in every fixed dimension. It strengthens the earlier order-p⁴ construction that used a fixed period space.

## Exact formula for a prescribed period space

Let K be a (d−2)-dimensional subspace of F_p^d. If K contains an attack direction, it cannot preserve a nonempty nonattacking placement. Otherwise project to F_p^d/K. A full K-invariant placement projects to exactly p points, since each K-orbit has size p^(d−2). Those points may not determine any direction in the image of an attack direction. This condition suffices: a pair upstairs on a forbidden line would either project to forbidden distinct points or have difference in K, and the latter case was excluded. Conversely, a forbidden pair in the quotient can be lifted to a forbidden pair upstairs by translating one of its lifts by an appropriate element of K.

Use a projected attack direction as vertical. The projected point set is then a graph g over F_p. Let F be the set of finite forbidden slopes, with m=|F|. By the supplement to Theorem 1 of Lovász and Schrijver, a p-point graph attaining the minimum nonlinear direction count is affinely equivalent as a point set to the graph of yχ(y), where χ is the quadratic character. After an affine map the two carrier lines meet at some (t,k) and are nonvertical, since each contains multiple graph points. On the two carriers the horizontal displacements from the intersection run through the nonzero squares and nonsquares, possibly interchanged. Each set is a nonzero scalar multiple of the corresponding original sign class, and they must partition F_p minus zero to give a single-valued graph. For the converse affine equivalence, the two slopes give the invertible map (u,v) ↦ (t+u,k+(A+B)u/2+(A−B)v/2). Thus in the chosen coordinates every such graph has the form

    g(t)=k,
    g(t+u)=k+A u if χ(u)=1,
    g(t+u)=k+B u if χ(u)=−1,

with A≠B. Equivalently g(t+u)=k+(A+B)u/2+(A−B)uχ(u)/2. Conversely such a graph is affinely equivalent to yχ(y), and so determines (p+3)/2 directions. In the model graph there are the two within-carrier slopes ±1 and (p−1)/2 distinct cross-carrier slopes from (1+r)/(1−r), with r ranging over nonsquares.

For a finite slope s, the graph avoids s exactly when g(y)−s y is a permutation. Its restrictions to the two nonzero sign classes have image cosets determined by A−s and B−s. The criterion is χ(A−s)=χ(B−s)≠0. For every θ outside F define its signature (χ(θ−s):s∈F), and let n_σ count the θ of signature σ. The exact count for this K is

    p² ∑_σ n_σ(n_σ−1).

The two ordered slopes are distinct and have matching signatures. The p² choices of (t,k) give distinct graph functions. Indeed the representing polynomial has degree (p+1)/2 below p. Its two leading coefficients determine the nonzero difference (A−B)/2 and t. The remaining affine term determines A+B and k. The lifted placement has no larger period space. A nonzero period in its planar quotient would make the p-point set a full affine line, contradicting its direction count. The exact counts for different K can therefore be added without double counting. [Original direction classification](https://ir.cwi.nl/pub/10047/10047D.pdf#page=2)

## Sum over period spaces

For each signature, the complete Weil bound applied to products of distinct factors (θ−s) gives n_σ=(p−m)/2^m+O_m(√p). One can see this by expanding the product of the m indicators (1+σ_sχ(θ−s))/2 over θ outside F. The empty term gives (p−m)/2^m. Each nonempty subset gives a squarefree polynomial character sum, with at most m terms removed for θ in F. In the sum of n_σ² the linear deviations from the mean cancel, since ∑_σ n_σ=p−m. The remaining squares total O_m(p). Subtracting ∑_σ n_σ shows that the fixed-K count is

    p⁴ / 2^m + O_m(p³).

[Weil’s bound](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

There are (3^d−1)/2 distinct attack directions for p odd, represented by one sign from each opposite pair of nonzero ternary vectors. On all but O_d(p^(2d−5)) period spaces when d≥3 their images are nonzero and pairwise nonparallel. To see this, first use the chart consisting of kernels of the maps

    (x,y,z) ↦ (y−b·x, z−a·x),  with x∈F_p^(d−2).

The chart has p^(2d−4) members. The total number of codimension-two subspaces is the Gaussian binomial [d choose 2]_p=p^(2d−4)+O_d(p^(2d−5)), so the chart misses only the asserted error term. For each pair of distinct attack directions the determinant of the projected vectors is a nonzero polynomial of degree at most two in a,b. Its constant, linear and bilinear coefficients contain the two-coordinate minors of the original direction pair, at least one of which is nonzero. Thus a determinant vanishes on O_d(p^(2d−5)) chart parameters. The union bound over the fixed number of pairs gives the claim. A zero image also causes pairwise dependence and is excluded at the same time. In d=2 the chart is the single kernel {0}, and all attack directions are already distinct.

On these generic period spaces there are exactly M finite forbidden slopes, since one direction is vertical. Each omitted or exceptional period space contributes at most p⁴ model graphs by the formula. Summing the fixed-K formula over all spaces yields the stated leading coefficient and error.

## Finite checks in dimension three

The checker enumerates all period lines and uses the exact signature formula. It reproduces the 181,656 nonaffine boards at side 29 and zero at sides 23 and 31, agreeing with the independently exhaustive quotient searches. Beyond those primes, the table counts the class defined in this note and gives lower bounds for the full nonaffine count.

| p | Full placements in this class |
| ---: | ---: |
| 37 | 558,552 |
| 41 | 1,048,944 |
| 43 | 710,016 |
| 47 | 1,060,320 |
| 101 | 211,283,112 |

[Exact signature checker](./check-toroidal-queens-minimum-directions.cjs) · [Earlier exhaustive classification for p=23, 29 and 31](./ToroidalQueensAllPeriods.md)

Side 43 is the first prime side with a placement in this class whose 13 attack directions remain distinct after projection. The checker verifies zero such placements at each prime from 5 to 41 and 88,752 at side 43. At sides 2 and 3 no full placement exists by the source paper’s Theorem 1.1.

For a compact example at side 43, put s=y−2x and z=8x+g(s), with g(0)=0, g(s)=10s for nonzero squares and g(s)=15s for nonsquares. Its period is (1,2,8). The twelve forbidden finite slopes are 0, 1, 3, 4, 7, 8, 9, 17, 25, 26, 31 and 42. This example has no collision among the thirteen projected attack directions. A separate direct check tested all 621,264 nonzero steps in the eight horizontal signed directions at every one of the 1,849 graph points. Every height change avoided 0 and ± the step.
