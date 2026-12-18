# Strict Ehrhart positivity of whirl independence polytopes

For every whirl of rank $r\ge3$, all coefficients of its independence-polytope Ehrhart polynomial are strictly positive. In particular, the rank-four whirl is not a counterexample to the question in [Ruian Zeng, §8.3(2)](https://hexagonmath.org/pdf/2612.00312v2#page=16). This settles an infinite family, not the question for all positroids, and makes no claim about positivity of the quotient by $t+1$.

## 1. A positroid representation of the whirl

Take the $2r$ columns in the order
$
e_1,v_1,e_2,v_2,\ldots,e_r,v_r,
$
where
$
v_i=e_i+e_{i+1}\quad(1\le i<r),
\qquad
v_r=e_r+(-1)^{r-1}e_1.
$

This matrix represents $W^r$ and has nonnegative maximal minors. Indeed, in a maximal minor, each nonzero determinant term is a matching of the selected columns to their incident rows. In the displayed cyclic ordering, such a matching preserves order except possibly for the wrap from the last column to row $1$. The sign of that cyclic permutation is precisely canceled by the sign in $v_r$. Thus all nonzero determinant terms are positive.

To identify the matroid, compare with the hub-row-deleted incidence matrix of the wheel, using spokes $e_i$ and rim columns $e_i-e_{i+1}$, cyclically. The support graph of nonzero entries is a single bipartite cycle on the rim columns and rows, with pendant spoke columns. If the chosen columns are not the complete rim, there is at most one matching onto the rows, since the symmetric difference of two such matchings would contain a cycle. Hence the wheel matrix and the displayed matrix have exactly the same nonsingular maximal minors except for the full rim. The wheel matrix has dependent rim, while the displayed matrix has two positive terms in that minor. Adding the full rim to the bases is the circuit-hyperplane relaxation defining the whirl.

Equivalently, the independent sets are the partial matchings in the following transversal presentation:

- the spoke $e_i$ can be assigned only to site $i$;
- the rim element $v_i$ can be assigned to either site $i$ or site $i+1$, cyclically;
- each site has capacity one.

The matching description holds for independent sets of every cardinality: any partial matching can be extended to a full matching by adding the spokes at unused sites.

Write $P_r=I(W^r)$ for the **independence** polytope, and put
$
L_r(t)=\#(tP_r\cap\mathbb Z^{2r}).
$

A lattice point is described by spoke and rim multiplicities
$
s_i,b_i\in\{0,\ldots,t\}.
$
It is feasible exactly when the rim multiplicities can be split integrally between their incident sites so that every site has total load at most $t$.

Indeed, a convex combination of incidence vectors of partial matchings gives a fractional assignment for every point of $tP_r$. With integral demands and capacities a feasible fractional network flow can be made integral. In the reverse direction, an integral assignment is a bipartite multigraph with maximum degree at most $t$, so a proper edge coloring by $t$ colors decomposes it into $t$ matchings.

## 2. Resolving the cyclic slack ambiguity

Let $f_i$ denote the amount of the preceding rim element assigned to site $i$. The greedy assignment at site $i$ gives the recurrence
$
f_{i+1}=\max(0,f_i+s_i+b_i-t),
\qquad
f_i+s_i\le t.
\tag{1}
$

Indices are cyclic. A feasible multiplicity vector admits a periodic solution to (1).

To see this, start from any feasible assignment. Its incoming loads are a periodic supersolution of (1). Iterate the greedy recurrence from incoming load zero around successive circuits. Monotonicity and the supersolution bound give an eventually stationary integer initial load, hence a periodic greedy solution. The converse is immediate.

The subtlety is that the periodic greedy solution need not be unique. Counting periodic trajectories without a correction would therefore overcount lattice points.

For fixed multiplicities, let $F$ be the composite of the $r$ maps in (1). Each of these maps is monotone and $1$-Lipschitz. Consequently, the feasible integer fixed points of $F$ form an interval of integers. Moreover, two trajectories whose initial loads differ by one must differ by one at every step: their difference cannot increase, and periodicity forces it to return to one.

Thus
$
\#\{\text{multiplicity vectors}\}
=
\#\{\text{periodic trajectories}\}
-
\#\{\text{adjacent pairs of periodic trajectories}\}.
\tag{2}
$

This is the cyclic-boundary correction.

### The two transfer matrices

The matrix for individual trajectories is indexed by $i,j\in\{0,\ldots,t\}$. Its entries count the choices of $(s,b)$ producing the transition $i\to j$:
$
A^{\mathrm{old}}_{ij}=
\begin{cases}
\displaystyle\binom{t-i+2}{2},&j=0,\$4pt]
t-\max(i,j)+1,&j>0.
\end{cases}
$

For adjacent pairs of trajectories, index the lower member of the pair by $i,j\in\{0,\ldots,t-1\}$. Both trajectories must remain admissible and differ by one. The corresponding matrix is
$
B^{\mathrm{old}}_{ij}=t-\max(i,j).
$

Reversing the order of indices in both matrices makes the structure particularly simple. Set
$
B_t=(\min(p,q))_{1\le p,q\le t},
$
and define the column vectors
$
p=(1,2,\ldots,t)^{\mathsf T},
\qquad
h=\left(\binom{2}{2},\binom{3}{2},\ldots,\binom{t+1}{2}\right)^{\mathsf T}.
$
Then the reversed first matrix is
$
A_t=
\begin{pmatrix}
 B_t&h\\
 p^{\mathsf T}&\binom{t+2}{2}
\end{pmatrix}.
$

Equation (2) becomes the exact counting identity
$
\boxed{
L_r(t)=\operatorname{tr}(A_t^r)-\operatorname{tr}(B_t^r).
}
\tag{3}
$

In particular, the subtraction here is not an inclusion-exclusion approximation. It removes exactly the excess multiplicity of the cyclic assignments.

## 3. Reducing positivity to a generating function

Introduce the formal series
$
E(t,z)
=
z\binom{t+2}{2}
+z^2p^{\mathsf T}(I-zB_t)^{-1}h.
\tag{4}
$

The Schur-complement formula yields
$
\frac{\det(I-zA_t)}{\det(I-zB_t)}=1-E(t,z).
$
Together with the trace-log identity and (3), this gives
$
\boxed{
L_r(t)=r[z^r]\bigl(-\log(1-E(t,z))\bigr).
}
\tag{5}
$

Here and below, the auxiliary coefficients of the trace-log series for powers $1$ and $2$ can simply be understood as matrix expressions; no matroid interpretation for those powers is necessary.

It now suffices to prove
$
E(t,z)\in\mathbb Q_{\ge0}[t][[z]].
\tag{6}
$

In fact, this gives **strict** positivity of every required coefficient of $L_r$. In the expansion
$
-\log(1-E)=\sum_{m\ge1}\frac{E^m}{m},
$
the contribution to (5) from $m=r$ alone is
$
\left(\binom{t+2}{2}\right)^r
=
\left(1+\frac32t+\frac12t^2\right)^r,
$
which is strictly positive in every degree from $0$ through $2r$.

The remaining task is therefore entirely about (6).

## 4. Evaluating the resolvent

Use formal trigonometric substitutions
$
z=2-2\cos\theta,\qquad
\theta=2\arcsin\left(\frac{\sqrt z}{2}\right).
$
Let
$
D=\sin((t+1)\theta)-\sin(t\theta).
$

For
$
S=(\sin\theta,\sin(2\theta),\ldots,\sin(t\theta))^{\mathsf T},
$
the elementary second-difference identity for sine gives
$
(I-zB_t)S=Dp.
$
Thus
$
(I-zB_t)^{-1}p=\frac{S}{D}.
$

Write $h_q=q(q+1)/2$. Summation by parts gives
$
z\sum_{q=1}^{t}h_q\sin(q\theta)
=
-\sum_{q=1}^{t}\sin(q\theta)
+h_{t+1}\sin(t\theta)-h_t\sin((t+1)\theta).
$
Substituting this into (4) produces
$
E(t,z)
=
\frac{z}{D}
\left(
(t+1)\sin((t+1)\theta)
-\sum_{q=1}^{t}\sin(q\theta)
\right).
\tag{7}
$

Put
$
w=\frac{\theta}{2},
\qquad u=(2t+1)w.
$
Using
$
D=2\sin w\cos u,
\qquad
\sum_{q=1}^{t}\sin(q\theta)
=\frac{\cos w-\cos u}{2\sin w},
$
we obtain
$
\boxed{
E(t,z)=
1-\cos w\,\sec(w+t\theta)
+(t+1)\bigl(\sin\theta\,\tan(w+t\theta)+2\sin^2w\bigr).
}
\tag{8}
$

Although this expression has a negative secant term, its Taylor coefficients in $t$ are all coefficientwise nonnegative in $z$.

## 5. The positivity lemma

Set $x=\tan w$. Define the derivative polynomials $P_k,Q_k$ by
$
\frac{d^k}{dw^k}\tan w=P_k(x),
\qquad
\frac{d^k}{dw^k}\sec w=\sec w\,Q_k(x).
$
Their recurrences are
$
P_{k+1}(x)=(1+x^2)P_k'(x),
$
$
Q_{k+1}(x)=(1+x^2)Q_k'(x)+xQ_k(x),
$
starting from $P_0=x$ and $Q_0=1$.

In particular, $P_k,Q_k$ have nonnegative coefficients. For $k\ge1$, define
$
R_k(x)=\frac{P_k(x)}{1+x^2}.
$
These too are polynomials with nonnegative coefficients.

The key inequality is
$
\boxed{
2xR_k(x)+kR_{k-1}(x)-Q_k(x)
\in\mathbb Q_{\ge0}[x]\qquad(k\ge2).
}
\tag{9}
$

### Proof of (9)

Temporarily put $R_0=0$. The tangent and secant addition formulas give
$
\sum_{k\ge1}R_k(x)\frac{v^k}{k!}
=\frac{\tan v}{1-x\tan v},
$
and
$
\sum_{k\ge0}Q_k(x)\frac{v^k}{k!}
=\frac{\sec v}{1-x\tan v}.
$

Consequently,
$
\begin{aligned}
&\sum_{k\ge1}
\left(2xR_k+kR_{k-1}-Q_k\right)\frac{v^k}{k!}\\
&\qquad=
1+\frac{(2x+v)\tan v-\sec v}{1-x\tan v}\\
&\qquad=
1+v\tan v-\sec v\\
&\qquad\quad+
\sum_{j\ge1}x^j
\bigl(2+v\tan v-\sec v\bigr)\tan^jv.
\end{aligned}
\tag{10}
$

It remains to observe that
$
1+v\tan v-\sec v
$
is coefficientwise nonnegative.

Indeed, let $a_n$ be the Euler zigzag numbers, with
$
\sec v=\sum_{m\ge0}a_{2m}\frac{v^{2m}}{(2m)!},
\qquad
\tan v=\sum_{m\ge1}a_{2m-1}\frac{v^{2m-1}}{(2m-1)!}.
$
Deleting the last entry of an alternating permutation of length $2m$, then standardizing and recording the deleted entry's rank, gives an injection proving
$
a_{2m}\le 2m\,a_{2m-1}.
$
This is exactly the coefficient inequality required.

Since $\tan v$ itself has nonnegative coefficients, every term on the last two lines of (10) is coefficientwise nonnegative. This proves (9).

## 6. Positivity of $E(t,z)$

For $k\ge2$, Taylor expansion of (8) in $t$ gives
$
[t^k]E(t,z)
=
\frac{\theta^k}{k!}
\left(
\sin\theta\,P_k(x)-Q_k(x)
+\frac{k\sin\theta}{\theta}P_{k-1}(x)
\right).
$
Because
$
\sin\theta=\frac{2x}{1+x^2},
$
we can rewrite this as
$
\begin{aligned}
[t^k]E(t,z)
=\frac{\theta^k}{k!}\Bigg[
&\underbrace{2xR_k(x)+kR_{k-1}(x)-Q_k(x)}_{\text{nonnegative by (9)}}\\
&+k\left(\frac{2x}{\theta}-1\right)R_{k-1}(x)
\Bigg].
\end{aligned}
\tag{11}
$

Now each of
$
\theta=2\arcsin\left(\frac{\sqrt z}{2}\right),
\qquad
x=\frac{\sqrt z}{\sqrt{4-z}},
$
is coefficientwise nonnegative as a series in $\sqrt z$. Furthermore,
$
\frac{2x}{\theta}-1
=
\frac{\tan w}{w}-1
$
is coefficientwise nonnegative as well.

Thus (11) is coefficientwise nonnegative.

The two remaining Taylor coefficients follow directly from (8):
$
[t^0]E(t,z)=z,
$
and
$
[t^1]E(t,z)=\theta x+z,
$
which are again coefficientwise nonnegative.

This proves (6). There is no issue with the intermediate use of $\sqrt z$: the original series (4), or the parity in (8), shows that only integral powers of $z$ occur. Also, for fixed $m$, the coefficient of $z^m$ is a polynomial in $t$, since the $t$-Taylor terms of (8) have increasingly large $z$-adic order.

Combining (5) and (6) proves
$
\boxed{
[t^j]L_{I(W^r)}(t)>0
\quad\text{for every }0\le j\le 2r.
}
$

All $2r$ elements are nonloops, so the independence polytope contains the origin and every coordinate unit vector. Its dimension is indeed $2r$, not $2r-1$ or $r$.

## 7. What this does and does not settle

The useful feature of the argument is that the cyclic obstruction is handled by an exact correction:
$
\operatorname{tr}(A_t^r)-\operatorname{tr}(B_t^r).
$
The correction initially has a negative sign, but the Schur complement turns the difference of traces into a logarithm of a series with nonnegative coefficients. This avoids needing a cut that makes all connected flats linear intervals.

For a general positroid, however, I have not established an analogue of the one-dimensional slack recurrence (1) with a correction of the same form. More complicated overlapping cyclic rank inequalities could require a multidimensional slack state. In that situation, the interval-of-fixed-points argument and the scalar Schur complement would both need replacements.

So the precise status of this argument is:

- **Every whirl, including the 4-whirl:** strict ordinary Ehrhart positivity of the independence polytope, proved above.
- **Arbitrary positroids:** unresolved by this argument.
- **The separate $(t+1)^k$-quotient positivity assertion:** no claim. The coefficientwise-positive logarithmic expansion establishes ordinary positivity but does not by itself establish positivity after polynomial division.

The whirl calculation provides a cyclic family beyond the linear-interval method, but it is not a resolution of §8.3(2) for all positroids.

## Independent checks and provenance

Enumerating all spoke and rim multiplicity vectors and testing the capacitated Hall inequalities on every subset of sites gives the following values for $t=0,1,2,3$:
- Rank 3: $1,39,396,2119$.
- Rank 4: $1,135,3022,28646$.

They agree with the trace formula. This is a check only; the written proof applies to every rank. The transfer-matrix approach came from a GPT‑6.3 Astra research run. The proof was independently audited, and the linear term in the auxiliary trigonometric series was corrected.
