# Gaussian fluctuations for Levine's greedy Aztec matchings

In an order-n Aztec diamond, place independent priorities and independent uniform direction permutations at its black cells. Process in priority order and match each black cell to its first available white neighbor, as in Lionel Levine's conference problem. Let B_n be the number of black cells and let C_n be the vector of the four oriented match counts, with directions measured from black to white. Then

(C_n−E C_n)/√B_n converges in law to N₄(0,Γ),

where Γ is a positive definite 4×4 matrix given by an absolutely convergent sum of bulk covariances. In particular the number of edges in the greedy maximal matching has variance asymptotic to σ²B_n for some σ²>0 and has a nondegenerate normal limit after centering and scaling. This uses the exact expectation for centering. The theorem does not identify the limiting density or replace the separate exact density bounds.

The local-dependence argument is in the earlier bulk note. Penrose's work gives general spatial limit theorems for stabilization and deposition. The proof here applies elementary blocking directly to Levine's black-first rule and includes an explicit variance certificate for all directions. [Conference question](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Bulk limit and model](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecRandomMaximalMatching.md) · [Related spatial CLTs](https://doi.org/10.1214/009117905000000206) · [Related sequential deposition](https://doi.org/10.1016/S0304-4149(01)00152-1)

## Absolutely convergent covariance and limiting variance

On the infinite square lattice let X_v ∈ {0, e_E,e_N,e_W,e_S} mark the direction of the edge selected at a black site v, with 0 if it is skipped. Fix a black origin. Define Γ as Σ_v Cov(X₀,X_v), summing over every black site, including the origin. The infinite process exists by the decreasing-priority construction. In finite or infinite volume one can determine a truncated X_v using only black marks within 2r lattice steps. The probability it differs from X_v is at most b_r=min(1, 8^r/(r+1)!). Indeed a changing ancestor must be reached by a strictly decreasing r-step path, and the black dependency graph has degree at most eight. Use the same marks when coupling the truncation and the original process.

For sites sufficiently separated that their truncation neighborhoods are disjoint, their truncated indicators are independent. Taking r proportional to the pair distance gives an absolutely summable uniform bound on the absolute covariance of each pair of coordinates. This works also for sites near the boundary of the finite diamond, because truncation is performed in the given graph and requires no boundary marks. For any fixed displacement v and fixed truncation radius, the fraction of starting sites whose paired neighborhoods lie inside the diamond tends to one. Their truncated covariances equal the corresponding bulk truncated covariance. Let the truncation radius then tend to infinity for each fixed displacement. Dominated convergence over displacement now gives Cov(C_n)/B_n → Γ.

By the square lattice symmetries, Γ has diagonal a, opposite-direction covariance b, and perpendicular-direction covariance c. Its eigenvalues are a+b+2c, a+b−2c and a−b twice. The gadget below shows each is strictly positive.

## Independent blocks give the Gaussian limit

For large n take r_n=ceil(12 log n/log log n), so b_(r_n)=n^(−12+o(1)). A union bound gives discrepancy between original and truncated vectors at any of B_n=O(n²) sites with probability at most B_n b_(r_n). The norm difference of the sums is bounded by 2B_n, so the squared L² error after normalization is at most 4B_n² b_(r_n)=o(1), including after centering.

Partition the plane by square blocks of side floor(n^(1/3)) separated by corridors of width 5r_n+5. Retain the intersection of each block with the diamond. The sums of truncated variables over different retained blocks are independent. The total number of corridor sites is O(B_n r_n/n^(1/3)+n r_n). A truncated indicator has dependence degree O(r_n²), so the variance of any fixed linear combination of the discarded corridor sums is O(r_n²) times the discarded site count. This is o(B_n). Thus deleting the corridors changes every centered normalized linear combination by o(1) in L². Its variance limit remains the corresponding quadratic form of Γ.

Every centered block term in a fixed projection is bounded by O(n^(2/3)), which is o(√B_n). The independent triangular-array Lindeberg theorem gives the normal limit for that projection once its variance is positive. The Cramér–Wold theorem gives the joint assertion.

## A shielded local configuration makes the covariance positive

Use ordinary square lattice coordinates and two interior black cells A=(0,0) and B=(2,0). The two white cells to leave available initially are x=(−1,0) and y=(1,0). Require these ten black protectors to rank the ten indicated distinct white targets first:

| Early black | First white |
|---|---|
| (0,2), (0,−2) | (0,1), (0,−1), respectively |
| (2,2), (2,−2) | (2,1), (2,−1), respectively |
| (4,0) | (3,0) |
| (−2,0) | (−3,0) |
| (−1,1), (−1,−1) | (−1,2), (−1,−2), respectively |
| (1,1), (1,−1) | (1,2), (1,−2), respectively |

Give the early protectors priorities in (0,1/3), require A and B priorities in (1/3,2/3), and give all other black neighbors of the ten prescribed white targets priorities in (2/3,1). There are eleven such late sites. The probability of this event is γ=3^(−23)4^(−10). The early protectors claim their targets because the targets are distinct and all nonprotecting competitors arrive later. Every black neighbor of x or y outside {A,B} has already acted. Thus A has exactly x and y free, and B has only y free. Either both choose their west edges, or A chooses y first and B skips. The count contributions are 2e_W with probability 3/4 and e_E with probability 1/4. Changing the internal marks cannot affect any outside decisions, since no outside black still needs x or y and the events fill all other candidate whites regardless.

Place this gadget and its three rotations on a fixed sufficiently spaced even grid in the diamond, using each rotation at positive density and keeping the entire gadget in the board. For example, spacing 16 and cycling the rotation by grid column works. Reveal all marks except the two central black marks at each copy. Reveal whether each central pair is in the required middle interval. For any copy which is now known not to satisfy the shield conditions, reveal its central marks too. Conditional on this data the remaining internal marks at good copies are independent, with the two outcomes and probabilities above. The shield ensures that the outside contribution is fixed, including contributions from bad copies. The law of total variance thus gives, for every real projection vector w, a lower bound c B_n Σ_d (2w_d−w_(−d))² on the variance for large n, where c>0 includes γ and the fixed gadget density. Since each opposite-direction pair has singular values 1 and 3 for this transformation, the sum is at least ||w||². In the spacing-16 example, each rotation has asymptotically B_n/512 copies: the diamond has area asymptotic to 2B_n in lattice units, with one copy per 256 units of area, and one quarter of the copies in each rotation. The conditional variance factor is (3/4)(1/4)=3/16, so the smallest eigenvalue of Γ is at least 3γ/8192.

The checker verifies the shield geometry and exhausts the 1,152 combinations of central priorities' relative order and the two preference permutations. It gives 864 two-west outcomes and 288 one-east outcomes. Replay with `node ResearchNotes/check-propp-aztec-greedy-fluctuations.cjs`. [Exact checker](./check-propp-aztec-greedy-fluctuations.cjs)

The [boundary-mean companion](./ProppAztecGreedyBoundaryMean.md) derives the linear and constant terms of the expectation, so the Gaussian theorem can instead use the bulk mean and an explicit linear correction.

The [local-limit companion](./ProppAztecGreedyLocalLimit.md) gives uniform Gaussian approximations for exact integer counts, including when conditioning on a fixed total.

The [time-process companion](./ProppAztecGreedyTimeProcess.md) proves a Gaussian process limit throughout the matching, with an explicit correction for the random arrival clock.

The [variance companion](./ProppAztecGreedyBoundaryVariance.md) derives the side and corner corrections to the variance of the total matched count.
