# Black-first greedy matching on biregular trees

Put independent uniform priorities and independent uniform neighbor orders on the black vertices of the infinite bipartite tree. The black degree is d and the white degree is e, with d,e≥2. A black vertex acts at its priority and takes its first free white neighbor, if one is available. Noiry, Sentenac and Perchet previously obtained the corresponding evolution equation for their random bipartite configuration model. This note derives it on the infinite tree, then proves degree ordering and refines the large-degree asymptotics. The probability r(t) that a white vertex is unoccupied after priority t satisfies

`r'(t) = −(e/d) [1 − (1 − r(t)^(1−1/e))^d],  r(0)=1.`

The matched fractions of white and black vertices by t are 1−r(t) and (d/e)(1−r(t)). In degree four on both sides the terminal matched fraction is between 0.904818677119 and 0.904818745664. This gives a tree benchmark for Levine's degree-four Aztec model. Its exact early curve differs from the lattice curve even though both use the same local rule. [Levine's problem, p. 4](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Published lattice curve](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyEarlyCoverage.md)

## Derivation

Keep an edge's white endpoint available while evaluating the black endpoint's possible request across it. Let q(t) be the probability that this branch does not request the white by t. A white is free in the full tree exactly when no incident branch has requested it, so r=q^e. The branches are independent after deleting their shared white.

At the distinguished black's priority s, each of its other d−1 white neighbors is independently free with probability q(s)^(e−1). The black has been pending until then, so each alternative white saw only its other e−1 black neighbors. If exactly j of these d−1 alternatives are free, the chance to request the distinguished white is 1/(j+1). With y=q^(e−1), averaging over the binomial gives [1−(1−y)^d]/(dy), with value 1 at y=0. Thus q'(t) is the negative of this expression. Multiplying by e q^(e−1) yields the equation for r. A black at priority t is accepted with probability 1−(1−r^(1−1/e))^d, which also gives the ratio between black and white coverage.

The infinite process is well-defined by the descending-priority argument. The black interaction graph has degree at most d(e−1), and the probability of a decreasing path of length h starting at a fixed black is at most [d(e−1)]^h/(h+1)!. The same argument gives the whole limiting mean curve on any sequence of finite (d,e)-biregular graphs of girth tending to infinity, for fixed degrees. Local neighborhoods agree with the tree until the first cycle. For fixed t, concentration about the mean follows from bounded differences. Deleting a single black mark changes the number of occupied whites by at most one, and two possible marks for that black both compare to the deleted run with counts in the same two-point set. Consequently the normalized matched fraction converges in probability. The same local argument applies if the proportion of cyclic neighborhoods of each fixed radius tends to zero.

## Checks and the degree-four bracket

For d=e=2 one gets q'=−1+q/2 and r(1)=(2−√e)^2, the classical probability of missing a napkin in the symmetric Conway napkin problem. Here √e denotes the square root of Euler's number. [Claesson and Petersen, Conway's Napkin Problem](https://arxiv.org/abs/math/0505080)

For d=e=4, set u=1−q³. The absolute speed of q is f(q)=(1+u+u²+u³)/4. The equation ∫_{q(1)}^1 1/f(s) ds=1 has a unique root. Since f≥1/4, |f'|≤9/2 and |f''|≤27 on [0,1], the second derivative of its reciprocal has absolute value at most 3024. For N equal trapezoidal panels the total quadrature error is at most 252/N². Exact directed integer sums at N=200000 show the integral from 0.5554409 strictly exceeds 1 and from 0.5554410 is strictly below 1. The bracket for q(1) gives the stated interval for 1−q(1)^4. [Integer checker](./check-black-first-greedy-tree.cjs)

In degree three, f(q)=(1+u+u²)/3 with u=1−q². The bounds f≥1/3, |f'|≤2 and |f''|≤14/3 give |(1/f)''|≤258, so the checker uses the conservative trapezoidal error 22/N². It brackets q(1) between 0.4789053 and 0.4789054.

The degree-four tree blocking probability at priority t begins (81/256)t⁴. In the Aztec lattice the first coefficient is 5375/20736, which is smaller. Therefore the lattice starts covering strictly faster than the tree for all sufficiently small positive t. The comparison here concerns the early curve.

## High-degree limit with a fixed imbalance

Let e=d+k for a fixed integer k and put x_d=d r(1). The exact terminal equation becomes

`x_d + k = ∫_{x_d}^d [ (1 − (x/d)^(1−1/e))^(−d) − 1 ]^(−1) dx.`

The integrand converges to (exp(x)−1)^−1 and is bounded by that function, since (x/d)^(1−1/e)≥x/d. On x>0 the limiting integral is −log(1−exp(−x)). Therefore x_d converges to a=log(1+exp(−k)). The equation has a strictly increasing left side minus right side, so convergence follows by testing fixed points just to either side of a. The limiting scaled unmatched fractions on whites and blacks are log(1+exp(−k)) and log(1+exp(k)). In particular d times the terminal unmatched fraction tends to log 2 in the regular case.

The logarithmic correction and the constant term can both be isolated. Write ε=1/(e−1), y=d r(1)^(1−1/e), and L=1+exp(k). Then the scaled survivor satisfies

`x_d = a − [a + k/L] (log d)/d + C_k/d + O_k((log d)²/d²),`

where C_k=a log a+[J₁(a)−a(log a−1)+k]/L and

`J₁(a)=∫ₐ^∞ [log z/(exp(z)−1) − z² exp(z)/(2(exp(z)−1)^2)] dz.`

Equivalently, by integration by parts,

`C_k = (1/L)∫ₐ^∞ (z log z−z²/2) exp(z)/(exp(z)−1)^2 dz.`

For the derivation, change variables again in the terminal equation to obtain

`[y^(1+ε)+k d^ε]/(1+ε) = ∫ᵧ^d z^ε (1−z/d)^d/[1−(1−z/d)^d] dz.`

On compact positive lower endpoints, expand the integrand up to K log d using ε=1/d+O_k(1/d²) and d log(1−z/d)=−z−z²/(2d)+O(z³/d²). The first two integrals are −log(1−exp(−y)) and J₁(y)/d. Errors are bounded by constants times exp(−z) times a polynomial in z and log z, divided by d². For z≥K log d, z^ε is uniformly bounded up to d and the remaining exponential tail is O(d^−K). Thus the integrated remainder is O_k(d^−2). The left side expands as y+k+[y(log y−1)+k(log d−1)]/d+O_k((log d)²/d²). The derivative of y+k+log(1−exp(−y)) at a is L. Comparing the terms gives y=a−[k log d+a(log a−1)−k−J₁(a)]/(Ld)+O_k((log d)²/d²). Substituting x_d=y(y/d)^ε gives the claim. In the regular case the unmatched fraction is (log 2)/d−(log 2)(log d)/d²+C₀/d²+O((log d)²/d³).

## Strict degree ordering in the regular case

The degree-d matched fraction is strictly less than the degree-(d+1) matched fraction at every 0<t≤1. This proves the pointwise ordering displayed numerically after equation (3) by Noiry, Sentenac and Perchet. [Noiry–Sentenac–Perchet, §2.3.1](https://arxiv.org/pdf/2107.00995#page=5)

Let b_z(r)=(1−r^(1−1/z))^z and H_z=1−b_z, allowing real z≥2 for the comparison. For integers d≥4, the terminal survivor r_d(1) is greater than 1/(4d). In the terminal integral set y=dr and take y from 1/4 to 2. Then (y/d)^(1−1/d)≤2y/d because (4d)^(1/d)≤2. The term (1−(y/d)^(1−1/d))^d is consequently at least (1−y/2)^4, using the monotonicity of (1−c/d)^d for d≥c. The residual integrand p/(1−p) is at least p+p². Its integral over y from 1/4 to 2 is therefore at least (2/5)(7/8)^5+(2/9)(7/8)^9, which exceeds 1/4. It takes more than unit time to reach r=1/(4d).

Fix r≥1/(4d) and d≤z≤d+1. Set u=r^(1−1/z) and h(u)=−u log u. Differentiating b_z(r) in z shows it is strictly decreasing for 0<r<1 when h(u)<(z−1)h(1−u). If u≥1/2, this follows from h(u)≤h(1−u), which follows by differentiating the difference on [1/2,1]. If u≤1/2, it suffices that −log u/(1−u)<z−1. This ratio decreases in u. At u_min=(1/(4z))^(1−1/z) the inequality follows from log(4z)≤(7/8)z and u_min≤1/8 for z≥4. Hence H_(d+1)(r)>H_d(r) throughout the range of r_d(t), except at r=1. Integrating reciprocals from r_d(t) to 1 proves the strict time comparison.

For d=2 and d=3, the two speeds cross exactly once away from the endpoints. For d=2 set r=x^6. Then b₂−b₃ equals x³ times the polynomial −2+3x+x³−3x⁵+x⁹. For d=3 set r=x^12. Then b₃−b₄ equals x⁸ times −3+4x+3x⁸−6x¹⁰−x¹⁶+4x¹⁹−x²⁸. Substituting x=w/(1+w) and clearing denominators produces, respectively, six negatives followed by two positives and two zeros, and twenty-one negatives followed by five positives and three zeros. Descartes' rule gives exactly one crossing in 0<x<1. Near 1 the lower-degree blocking probability is larger. The terminal survivor satisfies r₂(1)>1/9 from the napkin constant, while directed quadrature gives 0.10983<r₃(1)<0.10985 and 0.09518<r₄(1)<0.09519. Thus the time difference between consecutive degrees is negative at the lower endpoint r_d(1), and also in a left neighborhood of r=1. Its derivative has only the one crossing. Comparing the time integrals proves strict ordering for the remaining two degree pairs. [Quadrature and sign checker](./check-black-first-greedy-tree.cjs)

Noiry, Sentenac and Perchet's theorem yields the same regular ODE for their random bipartite configuration model, and their general generating-function equation specializes to the biregular equation. The direct tree derivation, exact finite-degree brackets, strict degree ordering, and high-degree corrections are the scope of this note. A priority claim for the corrections or ordering would need further checking. Mastin and Jaillet establish the same leading log 2 constant in the different Poisson-degree model, where the scaled survivor is log(2−exp(−d)). [Noiry–Sentenac–Perchet](https://arxiv.org/abs/2107.00995) · [Mastin–Jaillet](https://arxiv.org/abs/1307.2536) · [Related graph adsorption](https://arxiv.org/abs/math/0503519)
