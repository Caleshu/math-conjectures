# A Hamiltonian-path expression with arbitrary multiplicities

Let \(T\) be a tournament on \(r\) letters with positive counts \(a_i\), \(N=\sum a_i\), and let \(\mathcal M\) denote the ordinary Gaussian multinomial on those counts. For an ordered directed Hamiltonian path \(P=(v_1,\ldots,v_r)\), call \(u<v\) backward if \(v_v\to v_u\). For such a pair write \(B_{uv}=\sum_{u<j<v}a_{v_j}\) and \(L_{uv}=a_{v_u}+B_{uv}+a_{v_v}\). Write \([m]=(1-q^m)/(1-q)\).

**Identity.** The tournamented major-index polynomial satisfies
\[
 F_T(q)=\mathcal M(q)\sum_{P}\prod_{u<v\ {\rm backward}}
              q^{a_{v_u}}\frac{[B_{uv}]}{[L_{uv}]}.
\]
The right side is computed in the rational function field. In general even an individual path's contribution including \(\mathcal M\) need not be a polynomial.

## Proof

Use \((z)_a=\prod_{j=0}^{a-1}(1-q^j z)\). The constant term of
\[
 \prod_{i\to j}(x_i/x_j)_{a_i}(q x_j/x_i)_{a_j}
\]
is \(F_T\). Indeed remove the last factor \(1-q^{a_j}x_j/x_i\) of each second product and expand all the removed factors. Choosing the second term flips the corresponding arc in the remaining product and multiplies by \(q^{a_j}\), since \((1-x_j/x_i)/(1-x_i/x_j)=-x_j/x_i\). By [Bressoud and Goulden, Theorems 1.3 and 2.2](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf) only transitive flipped tournaments survive. The winner-first transitive order \(P\) contributes the factor \(\mathcal M\prod_{k=1}^r [a_{v_k}]/[\sum_{j\le k}a_{v_j}]\). This is exactly their Theorem 3.2 with the order reversed, including the monomial above.

Now apply the [Károlyi–Nagy interpolation method](https://arxiv.org/abs/1211.6484) to this full constant term. Clear denominators by multiplying by \(\prod x_i^{N-a_i}\). The target monomial has total degree equal to the polynomial's degree. Hence its coefficient is the sum of grid values divided by the products of the grid derivative factors, using \(x_i\in\{1,q,\ldots,q^{N-a_i}\}\). This follows from one-variable Lagrange interpolation on monomials and the total degree condition. At \(x_i=q^{s_i}\), two intervals \([s_i,s_i+a_i)\) and \([s_j,s_j+a_j)\) cannot overlap in a surviving term. The factors on \(i\to j\) forbid \(-a_j\le s_j-s_i\le a_i-1\), so a touching pair must point forward. They therefore tile \([0,N)\) in a directed Hamiltonian path. In the transitive tournament aligned with that path there is only one surviving grid point, so its term is \(\mathcal M\). Reversing an arc at distance \(s_j-s_i=a_i+B\) changes that term by
\[
 \frac{(1-q^{a_i}x_i/x_j)(1-x_j/x_i)}
 {(1-x_i/x_j)(1-q^{a_j}x_j/x_i)}
 =q^{a_i}\frac{[B]}{[a_i+B+a_j]}.
\]
This proves the identity.

## Phase, dispersion and skew

At \(q=1\) the paths have probabilities \(p_P=\prod B_{uv}/L_{uv}\). Define
\[
 b_P=\tfrac12\sum_{\rm back}(a_{v_u}-a_{v_v})
     =\tfrac12\sum_{k=1}^r a_{v_k}(\deg^-_T(v_k)-k+1),
 \qquad U_P=\sum_{\rm back}(L_{uv}^2-B_{uv}^2).
\]
The second formula for \(b_P\) follows by counting incoming backward edges minus outgoing backward edges. On the open angular interval \(|t|<2\pi/N\) the centered characteristic function at \(q=e^{it}\) is the ordinary centered Gaussian-multinomial characteristic function times
\[
 \mathbb E_{P}\left[e^{it b_P}\prod_{\rm back}
 \frac{\operatorname{sinc}(B_{uv} t/2)}{\operatorname{sinc}(L_{uv} t/2)}\right].
\]
All the real factors here are positive. In particular the real part is positive if also \(|t|\sum_{i<j}|a_i-a_j|<\pi\). For general counts the shifts are present even in this angular range. Expanding the logarithm of each amplitude to second order gives
\[
 \mathbb E b_P=0,\quad
 V-\operatorname{Var}(\mathrm{MAJ}_T)=\mathbb E(U_P/12-b_P^2),\quad
 \mathbb E[(\mathrm{MAJ}_T-D/2)^3]=\mathbb E(b_P^3-b_P U_P/4).
\]
Here \(D=\sum_{i<j}a_i a_j\), and \(V\) is the transitive variance. These identities provide a check on the asymmetry correction in the deletion formulation.

## A limitation of a path-by-path proof

In the singleton case write \(b_d\) for the number of backward pairs of distance \(d\). Every vector \(0\le b_d\le r-d\) for \(2\le d<r\) is realized by a tournament on a fixed directed path. Its contribution is
\[
 q^{\sum b_d}[r]!\prod_{d=2}^{r-1}([d-1]/[d+1])^{b_d}.
\]
Even the formal Taylor coefficients through the center need not be increasing. The first failure in this test occurs at five letters. For \(b_2=3,\ b_3=b_4=0\), the first differences from the initial monomial through degree 5 are \(1,0,-1\). At six letters, start from the natural transitive order and reverse the three pairs at distance 3. The natural order minimizes the number of backward pairs over all orders, and still has first differences \(1,4,6,3,-1\). Cancellation between paths matters.

Run **check_hamilton.py** (Python 3.10 or later, no optimization). It compares the rational identity with the complete coefficient polynomial evaluated at a base exceeding its coefficient sum, and verifies the three moment formulas exactly in 440 cases. It also enumerates all distance vectors at two through five vertices and verifies the optimal-order example. These are proof-method obstructions, with no counterexample to the [full conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263). No priority claim.
