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

## All field sizes for two pure-square perturbations

**Theorem (Gemini Neon).** If the field has characteristic greater than three, every map $f(x,y)=(x^2y+b y^2,xy^2+a x^2)$ admits a zero-slope secant in every direction, with no size restriction. By the preceding theorem it is enough to treat the prime fields of order $5,7,11,13$.

Axes use symmetric endpoints as before. For a non-axis direction $v=(1,m)$, define $\alpha=a/m$, $\beta=bm^2$, $u=\alpha+\beta$, and $d=\alpha-\beta$. For midpoint $(x,y)$ put $r=(mx-\alpha)+(y-\beta)$ and $s=(mx-\alpha)-(y-\beta)$. Multiplying the first component of the slope by $m$ and subtracting the second, then taking twice their sum, gives the equivalent equations
$$rs=ud,\qquad (2mt)^2=s^2-3r^2-8ur-5u^2-d^2.$$
If $ud=0$, set $r=0$ and use the difference-of-squares argument above. Otherwise set $r=uz$ and substitute $s=ud/r$. The equation is equivalent to asking for a nonzero $z$ at which
$$p_c(z)=-3z^4-8z^3-(5+c)z^2+c=-(z+1)(3z^3+5z^2+cz-c)$$
is a nonzero square, with $c=(d/u)^2$ a nonzero square.

- For $q=5,13$, $p_c(1)=-16$ works for every $c$ since $-1$ is a square.
- For $q=7$, the pairs $(c,z)=(1,4),(2,2),(4,4)$ give residues $4,2,1$, respectively.
- For $q=11$, the pairs $(c,z)=(1,3),(3,4),(4,3),(5,5),(9,4)$ give residues $5,3,3,4,1$, respectively.

All occurrences of squares must be nonzero, so each choice above gives $t\ne0$.
An independent direct secant check also passed all 4,360 field/parameter/direction combinations for these four fields.

## Completing the arbitrary-quadratic case over the four smaller fields

The projective-line conclusion (existence of a linear slope map, not necessarily the original $P_1$) holds for **every finite field of characteristic greater than three**. The preceding analytic argument gives $q\ge17$. For the remaining fields $\mathbb F_5,\mathbb F_7,\mathbb F_{11},\mathbb F_{13}$, first normalize the cubic to $(x^2y,xy^2)$. If the first quadratic coordinate has coefficient $r_1$ at $x^2$ and the second coefficient $s_3$ at $y^2$, substitute $(x-s_3,y-r_1)$ and subtract the resulting affine part. The remaining maps are exactly
$$(x^2y+cxy+dy^2,\ xy^2+ex^2+fxy).$$
An input translation preserves secant directions, and subtracting or restoring affine output is a projective shear. So it suffices to test all $q^4$ tuples $(c,d,e,f)$.

The [exact checker](check_alderson_split_cubics_small.js) uses differences at each actual pair of endpoints over the prime field. For each direction $v=(1,m)$ or $(0,1)$ it enumerates the allowed slopes $(g(z+tv)-g(z))/t$ for all $z$ and all nonzero $t$. It tests $A=0$ first; if necessary it tries all pairs $A(1,0),A(0,1)$ of allowed axis slopes and checks the other directions by linearity. This criterion is exhaustive for a line projecting isomorphically onto the input. It finds one for every tuple.

| field size | tuples checked | tuples that needed nonzero $A$ |
|---:|---:|---:|
| 5 | 625 | 208 |
| 7 | 2401 | 720 |
| 11 | 14641 | 0 |
| 13 | 28561 | 288 |

Here “needed nonzero” refers to the centered four-parameter form, not the unnormalized input. This verifies the entire split-cubic family with invertible $L$; it does not assume that an arbitrary 25-point set is such a graph.
