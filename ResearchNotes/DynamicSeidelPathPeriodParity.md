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


## Extension to every even path order

For every even \(n\ge4\), put \(d=n/2-1\), \(z=1+(n/2\bmod2)\in\mathbb F_2\), and \(Y=X+z\). Let \(F_j\) be the Fibonacci polynomials used above. Write \(d=2j\) or \(d=2j+1\) as appropriate. The cyclic characteristic polynomial of the affine recurrence is now

\[
f_n(X)=
\begin{cases}
F_{j+1}(Y)^2+Y F_j(Y)^2,&d=2j,\\
Y F_{j+1}(Y)^2+F_j(Y)^2,&d=2j+1.
\end{cases}
\]

It is squarefree for every even order. The transient length is exactly

\[
\tau_n=[\,n\equiv6\pmod8\text{ or }n\equiv8\pmod{12}\,].
\]

Put \(g_n=f_n/X^{\tau_n}\). The exact eventual period is the least positive \(p\) for which \((X+1)g_n\mid X^p+1\). In particular, \(p\ge n/2-\tau_n\), and the complete power of two is

\[
v_2(p)=
\begin{cases}1,&n\equiv6\pmod{12}\text{ or }n\equiv4\pmod8,\\
0,&\text{otherwise}.
\end{cases}
\]

These statements concern labeled orbits for every even \(n\ge4\); both the transient and period also agree with the isomorphism orbit for \(n\ge10\) (the transient agreement itself holds without an order restriction by the source's Proposition 2.3). This extends the isolated one-step transient at order 22 in the source and the earlier parity formula.

**Proof.** Keep a cumulative switching set relative to the original path. Reflection commutes with the degree rule; reflection-symmetric sets have even size at even order. In a switch between two even-sized sides degrees retain their parity, so the two original odd-degree endpoints are never selected. With both endpoint bits zero, use \(d\) independent interior pair bits \(x\), set \(x_0=0,\ x_{d+1}=x_d\), and write \(s=\sum_i x_i\). For a vertex in pair \(i\), half the number of vertices on its opposite cut side is \(s+(n/2\bmod2)x_i\) modulo two: there are \(s\) selected pairs modulo two if \(x_i=0\), and the complementary number of pairs otherwise. The parity of crossing edges of the original path is \(x_{i-1}+x_{i+1}\). The current degree is the original degree two, plus the size of the opposite cut side, minus twice the crossing degree. Thus the next selection bit for the degree condition \(2\bmod4\) equals \(1+s+(n/2\bmod2)x_i+x_{i-1}+x_{i+1}\). Adding this bit to the cumulative bit yields the affine update
\[
x'=Ax+\mathbf1,\qquad A=B+J+zI,
\]
where \(B\) is the symmetric path tridiagonal matrix with additional last diagonal entry one, \(J=\mathbf1\mathbf1^\mathsf T\). This extends the source's affine calculation. The cumulative switching sets give distinct labeled graphs since they all omit the endpoints. By the source's Lemma 6.1, for order at least nine an isomorphism between path switches preserves the original path. Its only choices are identity and reflection, which fix the present states, so equal isomorphism types imply equal labeled graphs.

The vector \(\mathbf1\) is cyclic. Indeed \(B\mathbf1=e_1\) (including \(d=1\)), \(d\bmod2=z\) and therefore \(A\mathbf1=e_1\). For \(i<d\), \((A+zI)e_i=e_{i-1}+e_{i+1}+\mathbf1\), with \(e_0=0\). Induction puts every \(e_i\) in the span of powers of \(A\) on \(\mathbf1\). Alternatively a determinant-free expression is \(f_n=1+\sum_{i=1}^d P_i\), where \(P_0=0,P_1=X,P_{i+1}=(X+z)P_i+P_{i-1}+1\): the relations show \(P_i(A)\mathbf1=e_i\), and the displayed monic degree-\(d\) polynomial annihilates the cyclic vector.

For the closed form, the determinant rank-one update used above gives \(f_n(X)=h(Y)+h'(Y)\), \(h(Y)=F_{d+1}(Y)+F_d(Y)\). For \(d=2j\), insert \(F_{2j}=YF_j^2,\ F_{2j+1}=F_{j+1}^2+F_j^2\), giving \(h=F_{j+1}^2+(Y+1)F_j^2\). For \(d=2j+1\), these identities give \(h=(Y+1)F_{j+1}^2+F_j^2\). Differentiation in characteristic two yields the two claimed forms. Their derivatives are \(F_j(Y)^2\) and \(F_{j+1}(Y)^2\), respectively, coprime to the original expressions because consecutive Fibonacci polynomials are coprime. In particular all roots are simple.

If \(d\) is even, \(z=0\) and \(f_n(0)=F_{j+1}(0)^2\), vanishing exactly when \(j\) is odd, or \(n=4j+2\equiv6\pmod8\). If \(d\) is odd, \(z=1\), \(f_n(0)=F_{j+2}(1)^2\); the values at one repeat \(0,1,1\), giving \(j\equiv1\pmod3\), or \(n=4j+4\equiv8\pmod{12}\). Therefore the multiplicity of zero is exactly \(\tau_n\).

The difference between affine iterates at steps \(a\) and \(a+p\) is \(A^a(I+\cdots+A^{p-1})\mathbf1\). By cyclicity, it vanishes precisely when \(f_n\mid X^a(1+\cdots+X^{p-1})\). The sum has constant coefficient one, so the first possible repeat starts at \(a=\tau_n\). The least positive period satisfies the displayed criterion; it exists because \(X\) is a unit modulo \((X+1)g_n\) over the finite field. Degree gives \(p\ge d+1-\tau_n\). The nonzero roots of \(g_n\) have odd orders, and are all simple. Consequently \(v_2(p)=1\) exactly when \(f_n(1)=0\) (the extra factor \(X+1\) then doubles its multiplicity). For even \(d\), \(f_n(1)=F_{j+2}(1)^2\), which vanishes when \(j\equiv1\pmod3\), i.e. \(n\equiv6\pmod{12}\). For odd \(d\), \(f_n(1)=F_j(0)^2\), vanishing when \(j\) is even, i.e. \(n\equiv4\pmod8\). This proves the extension. \(\square\)

**Checks.** [Direct adjacency and polynomial checker](check-even-path-seidel.js) verifies all even orders from 4 to 36, replays the source's reported periods, and tests each proper divisor of the observed period. It also independently compares the closed Fibonacci form with the cyclic recurrence and checks the two congruence laws. Illustrative triples \((n,\tau_n,p)\): \((16,0,127),(20,1,254),(24,0,1785),(28,0,630),(30,1,234),(32,1,127),(36,0,42966)\). The odd part of the period still has no simple direct formula here; odd-order paths are not covered. No new full-conjecture closure is claimed.


## Odd orders: nonlinear recurrence and the advancing frontier

Let \(n=2m+1\ge3\), and use the same switching rule. Every initial segment of the orbit through step \(m\) consists of distinct states. Thus the sum of the transient length and eventual period is at least \(m+1=(n+1)/2\); for \(n\ge9\) the same bound holds up to isomorphism. We also classify all fixed states in the reflection-symmetric switching class. Neither statement asserts that all fixed states are reached from the initial path.

Reflection is preserved by the switching rule. Represent a cumulative switching set by the side omitting the central vertex, so its size is \(2w\) and its bits \(x_0,\ldots,x_{m-1}\) correspond to pairs from the two endpoints toward the center. Write \(x_m=0\), \(g=\sum_{i=0}^{m-1}x_i=w\bmod2\); all formulas below are in \(\mathbb F_2\).

The center is selected exactly when \(g=0\): its current degree is \(2+2w\) minus twice its original crossing degree, and the latter is even by symmetry. Normalizing back to the representative excluding the center therefore adds \(1+g\) to each pair bit. If an interior pair bit is one, its current degree is odd (the opposite cut side has odd size), so it cannot be selected. If it is zero, its original degree is two and its current degree is \(2+2w-2c\), where \(c\) is the original crossing degree. Its selection bit is \(1+g+x_{i-1}+x_{i+1}\). At an endpoint with \(x_0=0\) the degree is odd; with \(x_0=1\) its degree is \(2(m-w+x_1)\), giving selection bit \(m+g+x_1\). Adding the pair selections and normalization gives the exact update
\[
\begin{aligned}
y_0&=x_0+x_0(m+g+x_1)+1+g,\\
y_i&=g x_i+(1+x_i)(x_{i-1}+x_{i+1}),\qquad 1\le i<m .
\end{aligned}
\]
For \(m=1\) the endpoint formula uses \(x_1=x_m=0\).

Starting from all zero, the first state has just \(x_0=1\). If the rightmost one is at index \(j<m-1\), the update gives \(y_{j+1}=1\) and \(y_i=0\) for every \(i>j+1\). Induction proves that at step \(t=1,\ldots,m\) the rightmost one is at index \(t-1\), so all \(m+1\) states including the initial zero state are distinct. Because cumulative sets omit the center, their labeled graphs are distinct. The original path lemma (source Lemma 6.1) says any isomorphism between two path switches at order at least nine preserves the original path. Identity and reflection both fix these states, hence labeled equality is necessary for isomorphism. This proves the joint bound.

The fixed-state criterion for these bits is exactly:
- odd weight \(g=1\);
- last pair bit \(x_{m-1}=1\), and no two consecutive zero bits among the \(m\) bits;
- \(x_0=0\) or \(x_1=1+(m\bmod2)\).

Indeed for \(g=0\) every occupied interior pair goes to zero, so a fixed state would have all interior bits zero and parity zero would make the endpoint pair zero too; the zero state moves. For \(g=1\) every one in an interior position stays one, and a zero interior position is fixed if and only if its two neighbors are equal. The rightmost-one argument forces the last bit to be one; any zero run then ends immediately before a one, so must have length one. The endpoint equation is exactly the last stated condition. These requirements conversely make all coordinates fixed.

The [odd-order checker](check-odd-path-seidel.js) independently replays the entire orbit of each of the 45 odd paths \(3\le n\le91\) using full adjacency matrices, compares the nonlinear map and verifies the frontier. It also checks the fixed-state criterion on all 32766 bit vectors for pair counts 1 through 14. For example, the even path \(P_{66}\) has transient at most one, whereas \(P_{67}\) has transient 163 and period 1. Other exact examples: \(P_{19}\) has transient 9 and period 1 (sharp joint bound), \(P_{73}\) has transient 10 and period 48, \(P_{81}\) has transient 1 and period 164, and \(P_{91}\) has transient 1 and period 135. These are illustrations of the general theorem, not a classification of odd-order periods or transients individually. The source's simpler explicit-period question remains open.
