# Four generating-series identities for Chapoton's corollas

**Result.** All four conjectural generating-series identities at the end of [Frédéric Chapoton, *On posets and polytopes attached to arbors*, §9](https://arxiv.org/pdf/2503.04247#page=35) hold. The proofs below concern these identities, not the distinct Conjecture 9.2 or the general real-rootedness conjecture for all arbor polytopes. 

**Prior work.** [Feihu Liu and Jinlong Tang, *Proofs of four generating function conjectures for arbor polytopes*](https://arxiv.org/html/2605.08968v1) (May 2026) already proved all four identities: zeta in Theorem 2.2, the $M$-triangle in Theorem 2.6, Ehrhart in Theorem 3.1, and Laplace in Theorem 3.3. The derivations below independently recover the published results and are not a new resolution.

For an ordinary corolla on $n$ vertices, the root has $n-1$ singleton leaves, and each vertex carries just one coordinate. By the arbor inequalities the polytope is
$$Q_n=\{(x,y_1,\dots,y_{n-1}): x\ge0,\ 0\le y_i\le1,\ x+\textstyle\sum_i y_i\le n\}.$$
Its integer points, ordered coordinatewise, form $P_n$; height is the sum of the coordinates. Write $s$ for the series variable. An empty corolla contributes just the constant 1.

## Ehrhart series

For a dilation by a nonnegative integer $u$, the leaf coordinates independently range through $0,\dots,u$. Given them, the number of root choices is $1+nu-\sum_i y_i$. Since the mean of each leaf coordinate is $u/2$,
$$\operatorname{Ehr}_n(u)=(u+1)^{n-1}\left(1+\frac{(n+1)u}{2}\right).$$
The equality for all nonnegative integers is a polynomial identity. With $D=1-(u+1)s$, the geometric series and its derivative give
$$1+\sum_{n\ge1}\operatorname{Ehr}_n(u)s^n
=1+\frac{s}{D}+\frac{us}{2}\left(\frac{1}{D^2}+\frac{1}{D}\right)
=\frac12\left(1+\frac{s}{D}+\frac{1-s}{D^2}\right).$$

## Zeta series

For an integer $u\ge2$, $Z_n(u,1)$ counts weak chains of $u-1$ elements of $P_n$. If $\ell$ of the leaf coordinates end at 1, each such coordinate has $u-1$ choices of the first position at which it becomes 1. For the root coordinate, the weakly increasing sequence takes values in $0,\dots,n-\ell$, giving $\binom{n-\ell+u-1}{u-1}$ choices. The entire sequence is legal exactly when the last point is legal. Hence
$$Z_n(u,1)=\sum_{\ell=0}^{n-1}\binom{n-1}{\ell}(u-1)^\ell
\binom{n-\ell+u-1}{u-1}.$$
Put $q=s/(1-(u-1)s)$ and $j=n-\ell$. The sum over $\ell\ge0$ of $\binom{j+\ell-1}{\ell}s^{j+\ell}(u-1)^\ell$ is $q^j$. Therefore
$$1+\sum_{n\ge1} Z_n(u,1)s^n
=(1-q)^{-u}=\left(\frac{1-(u-1)s}{1-us}\right)^u.$$
Its constant term is 1 and its logarithmic derivative is $u/[(1-us)(1+s-us)]$. This proves the stated exponential-integral formula. Coefficientwise polynomial identity extends the integer specializations to formal $u$.

## M-triangle series

Each interval inside $P_n$ is the full coordinate box between its endpoints, since the inequalities only impose upper bounds on nonnegative coordinate sums. Thus its Möbius function is zero when any coordinate increases by more than one, and otherwise is $(-1)$ to the number of increasing coordinates.

Write $z=XY$ and $w=Y(X-1)$. A leaf whose upper coordinate is 1 contributes $w$, recording lower coordinate 1 or 0 and the corresponding sign. An upper leaf coordinate of 0 contributes 1. For $\ell$ upper leaves equal to 1, the maximum upper root value is $j=n-\ell$. Summing over root bounds and lower choices gives $z^j+(1-Y)\sum_{a=0}^{j-1} z^a$. With $q=s/(1-ws)$, summing over $\ell$ again gives
$$1+\sum_{n\ge1}M_n(X,Y)s^n
=1+\sum_{j\ge1}q^j\left(z^j+(1-Y)\sum_{a=0}^{j-1} z^a\right)
=\frac{1-Yq}{(1-q)(1-zq)}
=\frac{(1-zs)(1-ws)}{(1-(w+1)s)(1-(w+z)s)}.$$
This is the proposed rational formula.

## Laplace series

The volume-slice Laplace transform at $v>0$ is the integral of $e^{-v(x+\sum y_i)}$ over $Q_n$, by disintegrating volume by height as in the paper. Put $E=e^{-v}$ and $V=1/v$. Integrating first in $x$ from $0$ to $n-\sum_i y_i$ gives $V(e^{-v\sum_i y_i}-E^n)$. Integrating on the leaf cube gives
$$L_n(E,V)=V^n(1-E)^{n-1}-VE^n.$$
The two geometric series now give exactly the proposed expression:
$$\sum_{n\ge1}L_n(E,V)s^n
=\frac{Vs}{1-V(1-E)s}-\frac{VEs}{1-Es}.$$

*Verification:* written proofs. Direct coordinate enumeration also matched the Ehrhart, zeta and M-triangle coefficient formulas through six vertices on selected parameter values. AI-assisted; not Lean-formalized or independently refereed.
