# Independent check of super Narayana coefficientwise log-convexity

**Status: previously proved.** [Jiang Zeng, Theorem 1.2 and Corollary 3.7](https://arxiv.org/html/2610.19548v3#S3.SS5) already established the stronger result of coefficientwise Hankel total positivity. This note records a short independent derivation of the order-two implication only. It does not count as a new resolution of [Rodelet–Causse–Tevlin Conjecture 3](https://arxiv.org/html/2505.09821v1#S6.SS4).

For fixed integer $m\ge0$, normalize $\mathcal N_{m+r}^{(m)}(1,t)$ by $\binom{2m}{m}$ and denote the polynomial by $M_r(t)$. Equation (77) of the source identifies $M_r$ with $\mathbb E[(1+t+\sqrt t X)^r]$, where $X$ has density proportional to $(4-x^2)^{m-1/2}$ on $[-2,2]$. Symmetry kills the odd moments; the beta integral gives
$$
\mathbb E X^{2s}=4^s\,\frac{B(s+1/2,m+1/2)}{B(1/2,m+1/2)}
=\frac{(2s)!\,m!}{s!\,(m+s)!}.
$$

The monic Gegenbauer recurrence rescaled to $[-2,2]$ has coefficient $\beta_i=i(i+2m-1)/((i+m)(i+m-1))$ for $m\ge1$, $i\ge1$. For $m=0$ the monic Chebyshev recurrence has $\beta_1=2$ and $\beta_i=1$ thereafter. See the [standard recurrence coefficients](https://dlmf.nist.gov/18.9). In each case $0<\beta_i\le2$. As in the standard Jacobi-matrix representation of moments, for $t>0$ the monic orthogonal polynomials of $1+t+\sqrt t X$ yield $M_r=(J^r)_{00}$, where $J$ has diagonal $1+t$, superdiagonal $1$, and subdiagonal $\beta_i t$ in row $i$. This is a polynomial identity and hence does not require division at $t=0$.

All two-by-two minors of $J$ are coefficientwise nonnegative. The cross product in any such determinant can be nonzero only if the row and column sets coincide and are consecutive, by tridiagonality. Such a minor is $(1+t)^2-\beta_i t=1+(2-\beta_i)t+t^2$. For fixed $r\ge1$, use a finite leading block of order at least $r+2$ so that all entries from the first two indices used below agree with their infinite-matrix versions. Cauchy–Binet shows all two-by-two minors of its $(r-1)$st power are coefficientwise nonnegative; for $r=1$ the power is the identity.

Let $A$ have rows $e_0^\mathsf{T}$ and $e_0^\mathsf{T}J$, and $B$ have columns $e_0$ and $Je_0$. The product $A J^{r-1} B$ is the two-by-two Hankel matrix with entries $M_{r-1},M_r,M_r,M_{r+1}$. Both outer matrices are supported on the first two indices, with determinants $1$ and $\beta_1t$. Consequently
$$
M_{r-1}M_{r+1}-M_r^2
=\beta_1 t \det\big((J^{r-1})_{\{0,1\},\{0,1\}}\big)
\in \mathbb R_{\ge0}[t].
$$
Multiplying by the square of the normalization constant yields the original coefficientwise log-convexity assertion.

An independent Neon audit also identified Zeng's prior result. The determinant factorization above avoids a separate detailed-balance calculation. No priority or Lean claim.
