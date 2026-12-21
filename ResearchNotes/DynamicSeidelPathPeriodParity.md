# The exact 2-part of the dynamic Seidel path period

**Scope:** An all-order partial result for the first further question in Gervacio–Detablan, [Dynamic Seidel Switching, §6.3 and §8](https://arxiv.org/html/2612.27647v1#S8). A simple direct formula for the odd part remains open. AI-assisted derivation and review.

Let $p_t$ be the common labeled and isomorphism period of the path $P_{8t+2}$ under $T_{2,4}$, $t\ge1$. Then

$$v_2(p_t)=\begin{cases}1&t\equiv2\pmod 3,\\0&\text{otherwise}.\end{cases}$$

In addition, writing $F_0=0,F_1=1,F_{j+1}=XF_j+F_{j-1}$ over $\mathbb F_2$, the polynomial $f_t$ of Proposition 6.3 has the explicit form

$$f_t=F_{2t+1}^2+XF_{2t}^2=F_{t+1}^4+(1+X^3)F_t^4,$$

and is squarefree.

## Proof

Use the affine reduction of Theorem 6.2: the linear part is $A=B+J$, where $d=4t$, $B$ is the symmetric path tridiagonal matrix with a single additional diagonal entry 1 in its last position, and $J=uu^T$, $u=\mathbf1$. Put $g_t=\det(XI-B)$. Over characteristic two the determinant rank-one update gives

$$f_t=g_t+u^T\operatorname{adj}(XI-B)u=g_t+g_t'.$$

Indeed the adjugate of the symmetric matrix is symmetric, so the off-diagonal terms of the quadratic form cancel in pairs. The diagonal cofactor sum is the derivative with respect to $X$.

The tridiagonal determinant recurrence yields $g_t=(X+1)F_d+F_{d-1}=F_{d+1}+F_d$. The identities $F_{2j}=XF_j^2$ and $F_{2j+1}=F_{j+1}^2+F_j^2$ follow from the Fibonacci polynomial addition identity (or by induction on $j$ using the recurrence). Hence

$$g_t=F_{2t+1}^2+(1+X)F_{2t}^2,\qquad g_t'=F_{2t}^2,$$

giving the first expression for $f_t$; applying the doubling identities again gives the second.

Now $f_t'=F_{2t}^2$, which is coprime to $f_t$ because consecutive Fibonacci polynomials are coprime (Euclidean algorithm using the recurrence, ending at $F_1=1$). The specialization $F_j(0)$ alternates 0 and 1, so $f_t(0)=1$. At $X=1$, $F_j(1)$ repeats 0,1,1 with period three, and

$$f_t(1)=F_{2t+1}(1)+F_{2t}(1)=F_{2t+2}(1).$$

Thus 1 is a simple root exactly when $t\equiv2\pmod3$.

By the source's Proposition 6.3, the return period is the least positive $p$ satisfying $(X+1)f_t\mid X^p-1$. Every root is nonzero and has odd multiplicative order in the algebraic closure of $\mathbb F_2$. For $p=2^ab$ with $b$ odd, $X^p-1=(X^b-1)^{2^a}$, and $X^b-1$ is squarefree by its derivative. Consequently if $R_t$ is the root set of $f_t$, then

$$p_t=2^{[t\equiv2\pmod3]}\operatorname{lcm}_{\alpha\in R_t}\operatorname{ord}(\alpha).$$

The odd-order least common multiple is necessarily odd, establishing the parity law. The source already proves the two notions of period coincide. The first four reported periods 15, 254, 455, 16383 agree with the law.

## Remaining gap

This determines the complete power of two and gives a compact recurrence for the characteristic polynomial, not a simple direct arithmetic expression for the odd period in terms of $t$ alone. The attempted signed-digit formula in the Lab output lacked its central definitions and derivation, so it is not asserted here. No new conjecture closure is claimed.
