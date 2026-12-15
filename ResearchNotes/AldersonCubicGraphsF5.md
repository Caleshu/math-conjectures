# Alderson 8.1(i): the cubic graph case over the field of five elements

**Finite result.** If $f:\mathbb F_5^2\to\mathbb F_5^2$ has coordinate polynomials of total degree at most three, its graph determines every point on some projective line. This checks a restricted family in [Alderson's Conjecture 8.1(i)](https://arxiv.org/pdf/2607.22297), not all 25-point sets or even all graph functions over $\mathbb F_5$.

**Reductions.** Discard constants, which translate the graph, and linear terms, which shear it by an invertible linear map. The coefficients of the four homogeneous cubic monomials form a $2\times4$ matrix. Change coordinates in the target to put this matrix in reduced row-echelon form. This loses no cases: invertible row operations are invertible geometric transformations on the whole graph, and after each reduction we still enumerate all $5^6$ quadratic coefficient choices. There are 1, 156 and 806 reduced matrices of ranks 0, 1 and 2, respectively. The checker obtains those counts directly.

**Exact test.** For each function, use the six representatives $(1,u)$ for $u\in\mathbb F_5$ and $(0,1)$. For each representative $v$, form the set of slopes $t^{-1}(f(x+tv)-f(x))$ for all 25 points $x$ and $t\ne0$. It suffices to use $t=1,2$: replacing $t$ by $-t$ gives the same slope set after reindexing the starting point. Then test the linear maps $A$ specified by all possible images of the two coordinate basis vectors, accepting exactly when $Av$ is an available slope for all six directions. This is precisely the graph-of-$A$ line test in Remark 8.2 of the paper. In particular, the test allows different steps $t$ for different directions.

**Replay.** The [C checker](check_alderson_cubic_f5.c) used exact field arithmetic and found a line in all 15,046,875 normalized functions: 15,625 of cubic rank 0, 2,437,500 of rank 1, and 12,593,750 of rank 2. Compile with a standard C compiler with optimization enabled, for example with cc -O3.

Independent computation by Andrew Caleshu's research project, December 15, 2026, following a finite-geometry target developed for the Neon research chat. No claim of priority is made.

## Smaller independent replay

A separate GPT-6.3 Astra derivation reduced the nonquadratic tests to 15,625 representatives. The [independently implemented JavaScript replay](check_alderson_cubic_f5_orbits.js) passed all of them.

- Input substitutions swapping the coordinates, scaling the first by 2, and adding the second to the first generate the input linear group. The replay acts on cubic row spaces and row-reduces after each operation. It finds 5 rank-one and 16 rank-two orbits.
- After fixing a cubic representative $C$, translating the input by $h$ changes the quadratic part by $D_h C$. Reduce quadratic coefficients modulo the span of the two directional derivatives along the basis vectors. That span has dimension two except for a rank-one cube of a linear form, when its dimension is one: a vanishing directional derivative, in coordinates adapted to that direction and characteristic five, makes both cubics depend on only one variable.
- Thus one rank-one orbit has $5^5$ quadratic choices, the other four have $5^4$ each, and each rank-two orbit has $5^4$. The replay checks 5,625 rank-one and 10,000 rank-two maps. The rank-zero case also has a direct proof: a quadratic map has secant slope $Df(z)v$ for all directions at a fixed midpoint $z$.

## An odd-field class beyond bounded degree

Over an odd finite field $K$, suppose $f(x)=Lx+E(x)+g(\ell(x))$ on $K^2$, with $L$ linear, $E(-x)=E(x)$, $\ell:K^2\to K$ linear, and $g:K\to K^2$ arbitrary. There is no degree hypothesis. The graph determines the projective line of
$A(v)=Lv+(g(1)-g(-1))\ell(v)/2$.
Indeed the secant between $tv$ and $-tv$ has slope $Lv+[g(t\ell(v))-g(-t\ell(v))]/(2t)$. If $\ell(v)=0$, take any $t\ne0$; otherwise take $t=1/\ell(v)$. The even part cancels. Translation allows the common midpoint to be arbitrary. This handles a structural class, not vector-valued functions with general odd part.
