# Directions of split cubics over finite fields

**Scope.** An infinite family in the direction problem associated with [Alderson, Conjecture 8.1](https://arxiv.org/html/2607.22297v1#S8), not a proof of the general conjecture.

**Theorem.** Let $F$ have odd order $q\ge17$ and characteristic greater than 3. Let $\ell_1,\ell_2$ be independent linear forms on $F^2$, $L:F^2\to F^2$ invertible and linear, and $P=P_2+P_1+P_0$ a polynomial map of degree at most two, decomposed by degree. The graph of $f(x)=\ell_1(x)\ell_2(x)L(x)+P(x)$ determines the full projective line $\{[v,P_1(v)]:v\ne0\}$.

**Proof.** Subtract the affine part and use the two forms as input coordinates; apply the inverse of the resulting map $L$ to the output. It suffices to find a zero-slope secant in every input direction for $f(x,y)=xy(x,y)+P_2(x,y)$. On a coordinate axis take endpoints $v,-v$: the cubic vanishes and the quadratic takes equal values.

For a non-axis direction put $v=(1,m)$ and $w=(1,-m)$, with $m\ne0$. The slope between the endpoints $z\pm tv$, where $z=xv+yw$ and $t\ne0$, is
$$m(3x^2-y^2+t^2)v+2mxy\,w+D_vP_2(z).$$
Indeed the coordinate product has value $m(x^2-y^2)$ at $z$, derivative $2mx$ in direction $v$, and value $m$ at $v$. Express the linear correction in the basis $v,w$ and divide by $m$. Zero slope is equivalent to
$$2xy+b_0x+b_1y=0,\qquad t^2=y^2-3x^2-a_0x-a_1y.$$
Set $X=x+b_1/2$, $Y=y+b_0/2$. The first equation is $XY=d=b_0b_1/4$.

If $d=0$, set $X=0$ and let $y$ vary. The second equation becomes $t^2-(y-a_1/2)^2=c$ for some $c\in F$. For $c=0$ use $t=y-a_1/2=1$. For $c\ne0$ choose $r\in F^\times$ with $r^2\ne-c$ and use $t=(r+c/r)/2$, $y-a_1/2=(c/r-r)/2$.

If $d\ne0$, substitute $y=d/X-b_0/2$, $x=X-b_1/2$ and multiply the second equation by $X^2$. This gives $(Xt)^2=R(X)$, where $R$ is a polynomial of degree at most four with $R(0)=d^2\ne0$. A solution must avoid $X=0$ and $R(X)=0$. Write $R=S^2 W$ where $W$ is squarefree, including its nonzero scalar. If $W$ is constant, it is a square because $R(0)=d^2$; take any nonzero $X$ with $R(X)\ne0$. Otherwise the smooth projective double cover $U^2=W(X)$ has genus at most one. It has at least $q+1-2\sqrt q$ points by [Hasse–Weil](https://www.ias.edu/sites/default/files/David%20Harvey%20pointcounting.pdf#page=14) (the genus-zero conic has a point above $X=0$ and hence $q+1$ points). At most two points lie over infinity and at most two over $X=0$. At most four more lie over roots of $R$: an odd multiplicity contributes at most one point, and an even multiplicity at most two, in each case bounded by the multiplicity. Since $q+1-2\sqrt q>8$ for $q\ge17$, a remaining point gives $t=S(X)U/X\ne0$. Restoring the affine part yields slope $P_1(v)$.

**Attribution.** Gemini Neon derived the split-coordinate midpoint equations over $F_5$. The argument above uses the square constant term of the quartic to remove the nonsquare-square exception, then applies the point count. See [the separate exhaustive result over $F_5$](AldersonCubicGraphsF5.md).
