# Unbounded fan periods under a single modular rule

Source: [Gervacio–Detablan, *Dynamic Seidel Switching*, §8](https://arxiv.org/html/2612.27647v1#S8). The full paper is [here](MultipartiteSwitchingPeriods.tex).

The same authors ask about fan periods under fixed modular rules. We establish a second result, for the single rule $T_{3,4}$. This does not classify all fan periods, but shows they are unbounded even when the rule is held fixed.

**Theorem.**
Write $F_k=K_1\vee P_k$ and let $k=8t+7$, $t\ge0$. Under $T_{3,4}$ this fan is periodic from the start, with equal labeled and isomorphism periods $p_t\ge4t+5$. Put $d=4t+3$ and define polynomials over $\mathbb F_2$ by
$
R_0=1,\quad R_1=X,\quad R_2=X^2+1,\qquad
R_j=XR_{j-1}+R_{j-2}+1\quad(j\ge3).
$
Then $p_t$ is the least positive $p$ with $(X+1)R_d\mid X^p+1$. It is odd exactly when $t\equiv1\pmod3$; otherwise $v_2(p_t)=1$ and $p_t\ge8t+6$.


**Proof.**
Normalize the cumulative switching set to exclude the hub $h$. Reflection of the path preserves each iterate, so its bits have the form $(x_1,\dots,x_d,z,x_d,\dots,x_1)$. Initially all bits are zero. Suppose $z=0$, put $a=\sum_j x_j$ as an integer and $A=a\bmod2$. The cumulative set has size $w=2a$. A path vertex of bit $s$, path degree $b$, and $c$ opposite-bit path neighbors has current degree
$
\begin{cases}
b-2c+1+w,&s=0,\\
b-2c+k-w,&s=1.
\end{cases}
$
Indeed the original degree is $b+1$; switching toggles all pairs across the cut, including any edge to the hub. The hub has degree $k-w$, so its indicator of selection is $H=1+A$ in $\mathbb F_2$. Endpoints have even degree and are not selected. An interior vertex has degree congruent to $3+2(A+s+c)$ modulo four, so its selection bit is $1+A+s+c$. After XOR with the hub's selection bit (normalizing the next group), its new bit is $c=s_{i-1}+s_{i+1}$ in $\mathbb F_2$. This keeps the center at zero since its two neighbors agree. The endpoint becomes $x_1+H=1+\sum_{j=2}^d x_j$. Hence the recurrence is $x'=Bx+e_1$ where
$
(Bx)_1=\sum_{j=2}^d x_j,\qquad (Bx)_i=x_{i-1}+x_{i+1}
\quad(2\le i\le d),\qquad x_{d+1}=0.
$

The columns give $Be_1=e_2$, $Be_2=e_1+e_3$, and $Be_j=e_1+e_{j-1}+e_{j+1}$ for $3\le j\le d$, with $e_{d+1}=0$. Induction gives $R_j(B)e_1=e_{j+1}$ for $0\le j\le d$. Since the polynomials are monic of degree $j$, the first $d$ form a polynomial basis for degrees less than $d$, whose evaluations on $e_1$ form the standard vector basis. Thus division by $R_d$ shows $g(B)e_1=0$ if and only if $R_d\mid g$. The iterate from zero at time $p$ is $(I+B+\cdots+B^{p-1})e_1$. It is zero exactly when $(X+1)R_d\mid X^p+1$. The constant term recurrence yields $R_d(0)=1$, so $X$ is a unit modulo $(X+1)R_d$ and has finite order. The hub adjacencies determine the bits, proving the exact labeled criterion and zero transient. Its degree gives $p_t\ge d+1$. The coefficient of $X^{d-1}$ in $R_d$ is zero by induction; consequently the coefficient of $X^d$ in $(X+1)R_d$ is one, excluding equality with $X^{d+1}+1$. Thus $p_t\ge d+2$.

For isomorphisms, define the link of a vertex $v$ to have the other vertices as its vertex set, with an edge $ab$ when the triple $v,a,b$ has an odd number of edges. The links are invariant on labels under every Seidel switch, since a triple changes zero or two edges. In the original fan the hub's link is $P_k$. For a path vertex $i$ choose a path neighbor $u$; in the link of $i$, vertex $u$ is adjacent to the hub and to every path vertex outside $N_{P_k}(i)\cup\{i\}$ except possibly its other path neighbor. So its degree in the link is at least $k-1-|N_{P_k}(i)|\ge k-3>2$. The hub is the unique vertex whose link has maximum degree two. An isomorphism between orbit states therefore fixes the hub and acts on its link as the identity or path reversal. Both preserve the symmetric switching bits, so the states must be equal from their hub adjacencies. This proves the equality of periods.

For the parity assertion, define $f_0=0,f_1=1$ and $f_{j+1}=Xf_j+f_{j-1}$. The recurrence and initial cases $j=1,2$ imply
$
XR_j+1=(X^2+1)f_j+f_{j-1}.
$
Also $f_j^2+f_{j-1}f_{j+1}=1$: substituting the recurrence shows this expression is constant, with initial value one. All monomials of $f_j$ have degree congruent to $j-1$ modulo two. As $d$ is odd, differentiating the displayed identity gives $X(XR_d)'=f_{d-1}$. If $\alpha$ were a repeated root of $R_d$, then $f_{d-1}(\alpha)=0$ and the invariant identity forces $f_d(\alpha)=1$. The displayed identity then implies $\alpha^2=0$, contradicting $R_d(0)=1$. Therefore $R_d$ is squarefree. Since the values $f_j(1)$ cycle $0,1,1$, we have $R_d(1)=1+f_{d-1}(1)=1$ precisely for $t\equiv1\pmod3$. In that case $(X+1)R_d$ is squarefree and its order is odd (every nonzero element of a finite field of characteristic two has odd multiplicative order). Otherwise the only repeated factor is $X+1$ with multiplicity two; all other factors have odd order, giving an order exactly twice an odd number. If $p_t=2s$, then $R_d\mid (X^s+1)^2$, so squarefreeness implies $R_d\mid X^s+1$ and $s\ge d$. The claimed stronger bound follows.


Direct adjacency iteration agrees with the affine criterion on the first five examples:
$
\begin{array}{c|rrrrr}
k&7&15&23&31&39\\\hline
p_t&6&35&62&510&15841
\end{array}
$
These checks are supplemental to the proof.

The Lab run supplied the affine reduction and annihilator; its reviewer supplied repairs for the omitted isomorphism and parity arguments, independently verified by direct mathematical review. Full adjacency replays confirm the first five periods. AI-assisted, not Lean-formalized or human peer-reviewed.
