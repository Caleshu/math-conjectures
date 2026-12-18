# Nonnegative coefficients for rational q-FiboCatalan numbers

**Theorem.** Let m,n≥1 and gcd(m,n)∈{1,2}. The rational q-FiboCatalan number
`[F_(m+n−1)]_q! / ([F_m]_q! [F_n]_q!)`
has nonnegative integer coefficients, where `[d]_q=(1−q^d)/(1−q)`, `[F_s]_q! = ∏_(i=1)^s [F_i]_q`, and F_0=0, F_1=1. This proves the coefficient-nonnegativity assertion discussed in [Bergeron–Ceballos–Küstner, §4](https://sigma-journal.com/2020/076/) and [Connelly–Ito–Martinez–Shevchenko–Yang, §5.3](https://arxiv.org/html/2605.12822v1#S5.SS3). It does not settle q-Fibonomial unimodality or give a combinatorial interpretation of the coefficients.

### 1. Find enough monomial degrees

The case n=1 is immediate. For n≥2 set
`P(z)=1+x_2 z²+⋯+x_n z^n` and let `Y(z)=P(z)^(m/n)=Σ y_k z^k` be the formal series with constant term one. With deg(x_i)=i, each y_k is homogeneous of degree k. Comparing coefficients in `nP Y′=mP′Y` gives
`n k y_k = Σ_(i=2)^n ((m+n)i−n k) x_i y_(k−i)`,
with y_j=0 at negative indices.

If y_(m+1),…,y_(m+n−1) vanish at a point, then y_(m+n) vanishes too: its potentially nonzero term with index i=n has coefficient zero, and the other terms use the given vanishings. The same recurrence then makes every y_k with k>m vanish by induction. Thus Y is a polynomial of degree at most m, and Y^n=P^m. Put d=gcd(m,n). Unique factorization, with constant terms normalized to one, yields P=R^(n/d) for a polynomial R of degree at most d. Since P has no linear term, neither does R. If x_2=0 then R has no quadratic term either. Because d≤2, in this case R=1 and all x_i vanish.

For each nonempty set S⊆{3,…,n}, restrict the n−1 forms y_(m+1),…,y_(m+n−1) to the variables with indices in S. Their only common zero is the origin; Krull’s height theorem implies that at least |S| of the restricted forms are nonzero. Each nonzero form has an actual monomial, so at least |S| of the integers m+1,…,m+n−1 are nonnegative combinations of indices in S.

Now assign a variable X_i weight F_i for 2≤i≤n. Every nonnegative index sum supported on S transfers to a nonnegative sum of Fibonacci weights: iterate `F_(u+v)=F_(v+1)F_u+F_(u−1)F_v`. Thus for any nonempty S⊆{3,…,n}, at least |S| of the target weights `F_(m+1),…,F_(m+n−1)` occur as monomial weights on S, counting separate slots even if weights agree. When 2∈S, every target weight occurs on S because F_2=1, and there are n−1≥|S| target slots. This yields the same condition for all nonempty supports of the variables.

### 2. Construct a graded complete intersection

Let V_j be the finite-dimensional space of forms of weight F_(m+j) in `A=ℂ[X_2,…,X_n]`, and let V=∏V_j for j=1,…,n−1. Fix a nonempty support S. Its coordinate stratum T_S (the points with precisely those nonzero coordinates) has dimension |S|. Let J_S be the slots admitting a monomial supported on S. At any point of T_S, each j∈J_S imposes one nontrivial linear condition on its own form, since a monomial supported on S evaluates nonzero there. For other slots evaluation vanishes identically. The incidence set of points in T_S and tuples of forms vanishing there has dimension `|S|+dim(V)−|J_S| ≤ dim(V)`. Every nonempty fibre over a tuple of forms contains a one-dimensional orbit of weighted scaling: a nonzero coordinate has positive weight, so the stabilizer is finite. By the dimension-of-fibres theorem the image has dimension at most dim(V)−1. There are finitely many supports. Hence a tuple outside the union of their image closures has no common nonzero zero.

The n−1 homogeneous forms in such a tuple are a system of parameters of the polynomial ring in n−1 variables. The ring is Cohen–Macaulay, so they form a regular sequence. Its quotient is finite-dimensional and graded, with Hilbert series
`∏_(j=1)^(n−1) (1−q^F_(m+j)) / ∏_(i=2)^n (1−q^F_i)`.
Cancelling the Fibonacci factorials in the stated q-FiboCatalan quotient gives exactly this product (F_1=1 cancels against the imbalance of the ordinary q-integer denominators). The Hilbert series has nonnegative integer coefficients by definition. ∎

The proof was independently reviewed. It is a written argument, not a Lean formalization.

For completeness, if d=gcd(m,n)≥3, take a primitive F_d-th root of unity. Fibonacci strong divisibility and strict increase from index 2 imply F_d divides F_i exactly when d divides i. Each such factor contributes one zero, and the order of vanishing of the ratio is floor((m+n−1)/d)−m/d−n/d=−1. Thus outside the stated range the ratio is not even a polynomial.
