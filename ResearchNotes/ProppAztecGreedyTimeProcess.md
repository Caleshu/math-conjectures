# Time-process Gaussian limits for Levine's greedy Aztec matching

Let C_n(t) count the four matching directions accumulated at priority times at most t, with independent uniform priorities at the B_n black cells. Write μ_n(t)=E C_n(t), let A_n(t) be the number of priorities at most t, and define

Z_n(t) = (C_n(t)−μ_n(t))/√B_n, and G_n(t)=(A_n(t)−B_n t)/√B_n.

Then (Z_n,G_n) converges on 0≤t≤1 in the Skorokhod path space to a continuous centered Gaussian process (Z,G). If X_v(t) records the infinite-volume direction at black v when its priority is at most t, and is zero otherwise, the covariance kernel for Z is

Γ(s,t) = Σ_v Cov(X₀(s),X_v(t)),

with an absolutely convergent sum over black v. At t=1 this agrees with the published terminal covariance.

Let R_n(t) count directions after the first floor(B_n t) black cells examined in the uniform random permutation. Write m(t)=E X₀(t) and g(t)=m′(t), a continuous vector. Then

(R_n(t)−μ_n(t))/√B_n converges to Z_rank(t)=Z(t)−g(t)G(t).

The empirical clock limit G is a standard Brownian bridge and is independent of Z_rank. Consequently the rank-time covariance is

Γ_rank(s,t)=Γ(s,t)−g(s)g(t)ᵀ[min(s,t)−st].

By rotation symmetry the entries of g(t) agree, so the clock correction affects only the total count, not any orientation contrast whose coefficients sum to zero.

One may center the rank-time process by its own exact expectation instead of μ_n(t), since the two expectations differ uniformly by O(1). Both direction-count processes have nondegenerate joint Gaussian increments at any fixed partition into positive-length time intervals. This extends the terminal result without deciding the limiting coverage or its 90% threshold. [Published terminal CLT](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyFluctuations.md) · [Published boundary mean](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecGreedyBoundaryMean.md) · [Related stabilization limits](https://arxiv.org/abs/math/0703072) · [Standard cumulant methods](https://arxiv.org/abs/1605.03836)

## Finite-dimensional convergence

The terminal direction at a site is determined when that site acts. Its value at any time t is simply its terminal direction multiplied by the indicator of arrival by t. The decreasing-path truncation, pair covariance domination and independent-block proof from the terminal CLT therefore apply to every linear combination of directions at finitely many times, jointly with the arrival-count indicators. The pair covariance estimates are uniform over time and the kernel sums converge absolutely. The empirical count covariance is min(s,t)−st at every n after normalization. If a projected variance limit vanishes, convergence to zero follows directly from the second moment. This proves finite-dimensional Gaussian convergence, with the stated clock law.

## A fourth-moment bound gives time tightness

Let I=(s,t] have length h≤1. For a fixed linear combination of the five process coordinates, let Y_v be its centered one-site increment. Boundedness gives |Y_v|≤C(1_{U_v∈I}+h), uniformly in the finite board. If a tuple of sites has d distinct elements, each product of moments appearing in its joint cumulant of order 2 or 4 is O(h^d). Indeed the bounding indicators at distinct sites are independent and have mean h. Repeated powers at the same site still contribute at most a constant times h.

At large diameter the same joint cumulant is O(b_floor(R/20)), where R is the diameter of the distinct sites in the lattice max norm, and b is the decreasing-path bound. For positive large R, take a minimum spanning tree on the distinct sites and remove a longest edge. Its length is at least R/3 and all cross distances between the resulting groups are at least that length by the cut property. Truncate every direction variable at radius floor(R/20) in the black dependency graph. Each truncation inspects a lattice neighborhood of radius at most 2 floor(R/20), so the two groups depend on disjoint marks. Their mixed cumulant is zero. Comparing the finitely many bounded moments in the cumulant formula with the original variables incurs O(b_floor(R/20)). The clock indicators already use only their own marks. At bounded R the same bound holds by enlarging the constant.

For d≥2, interpolate the two bounds to get O(h·sqrt(b_floor(R/20))). For d=1 use O(h) directly. Summation over tuples with an anchored first site is finite because the number within diameter R is O((1+R)^6), while b decays faster than exponentially. Both the variance and the absolute fourth cumulant of the total centered increment are thus O(B_n h). Using the fourth moment identity for a centered variable gives

E|B_n^(−1/2) Σ_v Y_v|⁴ ≤ C(h² + h/B_n).

On the grid with mesh 1/B_n, every nonzero increment length is at least 1/B_n. The bound is therefore C h² for grid increments, and also for linear interpolations by separating partial grid cells from the intervening whole cells and applying the L⁴ triangle inequality. Kolmogorov tightness applies to the interpolation. The original step process differs from it in the uniform norm by at most a constant times (one plus the largest number of arrivals in one grid cell)/√B_n. A factorial-moment bound and union bound put the probability that the largest count is at least j below B_n/j!, which tends to zero for j=ceil(3 log B_n). This proves tightness with continuous limits.

## Removing random clock fluctuations

Condition the priority at one black site v to be u and run the process with v omitted up to u. Its direction upon insertion depends only on the availability of its adjacent white sites in this omission process. If u changes by h, the availability of those sites cannot change unless one of the at most eight other black competitors has priority in the intervening interval. Thus the conditional one-site expected direction is Lipschitz in u, uniformly in v and in finite volume. Integrating this conditional expectation gives the derivative μ′_n(u)/B_n as its board average. The bulk analogue is g(u)=m′(u). The local coupling works uniformly when the starting priority is fixed, because a given decreasing path of r steps then has conditional probability at most 1/r!. Away from the boundary the conditional direction expectations therefore converge uniformly to their infinite-volume counterparts. The boundary fraction for any fixed cutoff tends to zero. Consequently μ′_n/B_n → g uniformly, with one-sided derivatives at endpoints.

Let τ_n(t) be the order statistic at rank floor(B_n t), with τ_n(t)=0 at rank zero. Then R_n(t)=C_n(τ_n(t)) and |A_n(τ_n(t))/B_n−t|≤1/B_n. The clock convergence and continuity first give τ_n(t)→t uniformly in probability, and then

√B_n(τ_n−id) = −G_n + o_P(1)

uniformly. This last step follows by evaluating G_n at τ_n and using stochastic equicontinuity. The same equicontinuity for Z_n and the uniform derivative approximation give the displayed rank-time limit via

(R_n(t)−μ_n(t))/√B_n = Z_n(τ_n(t)) + [μ_n(τ_n(t))−μ_n(t)]/√B_n.

For finite n the rank process is determined by the permutation of the priorities and the independent preferences, while the clock process is determined by the sorted values alone. They are independent. Joint convergence preserves independence, so Z_rank and G are independent. The covariance identity follows from Z=Z_rank+gG.

To compare the two means, let a_j be the expected direction contribution from the j-th black site in a permutation. Couple the j-th and (j+1)-st decisions by selecting the same uniform target black site and the same random order of all other sites, then inserting the target after j−1 or j others. Its available choices can change only if that intervening black shares a white neighbor with the target, an event of probability at most 8/(B_n−1). Thus consecutive a_j differ by O(1/B_n), uniformly. For the cumulative rank mean H(k)=Σ_(j≤k)a_j, this gives a discrete Taylor bound
||H(l)−H(k)−a_(k+1)(l−k)|| ≤ C((l−k)²+|l−k|)/B_n.
At k=B_n take a_(k+1)=a_k. The count of priorities by time t is binomial K with parameters B_n,t, independent of the permutation. Therefore μ_n(t)=E H(K). With k=floor(B_n t), |E(K−k)|≤1 and E(K−k)²=O(B_n), yielding the uniform O(1) comparison.

## Nondegeneracy at fixed times

Use the published shield with two central black cells A,B, together with its four rotations. For a fixed observation interval, put all its early marks in the first third of that interval, all late protectors in the last third, and both central arrivals in the middle third with A before B. The event has positive probability. Condition on all priorities, all outside preferences, and the marks of any unsuccessful copies. The remaining preference at A still picks between the two available directions with probability 1/2 each. The two possible matching contributions differ by 2e_W−e_E, affect only the chosen observation interval, and change no outside matches. Each rotated copy gives the corresponding rotated difference.

For any fixed partition of [0,1] into nonempty intervals, allocate a positive density of disjoint interior copies to each interval and each rotation. The conditional variance argument for the terminal CLT now yields a positive multiple of B_n times the squared norm of any nonzero projection on direction increments. This holds after subtracting any linear combination of the clocks, because those are fixed under the conditioning. The covariance limit for the original counts jointly with the clocks applies to the fixed linear combinations Z_n−gG_n. The same shield lower bound applies to those combinations because the clocks are held fixed. This proves positive definiteness both for priority time and for rank time.

The small exhaustive checker verifies permutation/clock independence over 15,120 assignments of distinct grid priorities and the two equally likely preference outcomes of the published gadget when its central order is fixed. Replay with `node ResearchNotes/check-propp-aztec-greedy-time-process.cjs`. [Checker](./check-propp-aztec-greedy-time-process.cjs)

The [coverage-curve companion](./ProppAztecGreedyEarlyCoverage.md) proves strict concavity and evaluates the first four loss coefficients exactly.
