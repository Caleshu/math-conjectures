# Chapoton’s Hochschild facet conjecture: exactly four facets

**Theorem.** Chapoton’s [Conjecture 9.2](https://arxiv.org/pdf/2503.04247#page=35) holds in every positive dimension. In dimensions at least three, exactly four facets of the polar simplicial sphere give the required $F$-triangle, as Chapoton predicted. In dimensions one and two, every facet works. The separate core-label-order question is not settled here.

## The target polynomial

In the $F$-triangle for a distinguished facet $C$, a face contributes $X$ for each vertex outside $C$ and $Y$ for each vertex in $C$, including the empty face with weight $1$. Let $M_n$ denote the corolla $M$-triangle. Chapoton’s transmutation, equation (25), and the $M$-to-$F$ conversion, equation (56), compose to give
$$T_n(X,Y)=(1+Y)^n M_n\bigl(1+X,1/(1+Y)\bigr).$$
Indeed the intermediate substitution is $(U,V)=(Y/(Y-X),(Y-X)/(1+Y))$, for which $1-UV=1/(1+Y)$ and $(1-V)/(1-UV)=1+X$. Applying this to the corolla $M$-series ([Feihu Liu and Jinlong Tang, *Proofs of four generating function conjectures for arbor polytopes*](https://arxiv.org/html/2605.08968v1), Theorem 2.6; see also the [direct derivation](ChapotonCorollaGeneratingSeries.md#m-triangle-series)), with $A=1+X+Y$, $B=1+2X$, gives
$$\sum_{n\ge0}T_ns^n
=\frac{(1-(1+X)s)(1-Xs)}{(1-As)(1-Bs)}.$$
The numerator differs from $1-Bs$ by $X(1+X)s^2$, so $T_0=1$, $T_1=A$, and
$$T_n=A^n+X(1+X)\sum_{j=0}^{n-2}A^jB^{n-2-j}\quad(n\ge2).$$
We will use the two equivalent recurrences
$$T_n=AT_{n-1}+X(1+X)B^{n-2}
=BT_{n-1}+Y(1+Y)A^{n-2}.$$
For the second recurrence, subtract $BT_{n-1}$ from the sum formula and use $A(A-B)+X(1+X)=Y(1+Y)$.

## Realizing the first facet

Chapoton’s ordinary Hochschild polytope here is the freehedron. Use its dual recursion from [Buchstaber and Kornev, *Hochschild Polytopes and Massey Products*, §4, Definition 4.1 and following paragraph](https://arxiv.org/html/2612.18847v1#S4): start at $K_1$ with the two separate vertices $v,w$. At step $i$ suspend by poles $a_i,b_i$ and stellarly subdivide the edge $va_i$ using new vertex $c_i$. Continue to mark $v$, as in the freehedron rule. In the resulting $K_n$ the link of $v$ is the join of opposite pairs $\{b_i,c_i\}$ for $1\le i<n$: the suspension adds two poles to the link, and subdivision replaces $a_i$ in that link by $c_i$. The link of the subdivided edge just before each cut is the old link of $v$.

If the two edge endpoints have weights $p,q$ and the new vertex weight is $r$, the change in the weighted face sum is
$$[r(1+p+q)-pq]\cdot(\text{weighted face sum of the edge link}).$$
This removes all faces containing the old edge and adds faces containing the new vertex, a link face, and at most one old endpoint.

Distinguish $C_n=\{w,a_1,\dots,a_{n-1}\}$. It extends the previous facet by $a_{n-1}$, and avoids $v$, so the subdivision does not remove it. Give its vertices weight $Y$ and the others weight $X$. Suspension multiplies the prior weighted sum by $A$. The edge weights are $X,Y$, the new vertex weight is $X$, and every vertex of the old link of $v$ has weight $X$. Hence the increment is $X(1+X)B^{n-2}$. The starting sum is $A$, so this facet realizes the first recurrence for $T_n$. This proves the existence conjecture in every dimension.

## Why exactly four work

Let $H$ be the complement graph of the 1-skeleton of $K_n$. The recursion gives exactly the edges
$$vw,\quad va_i,\quad wc_i,\quad a_i b_i,\quad c_i b_i,\quad c_i a_j\ (j<i).$$
In fact, subdivision deletes $va_i$; the new $c_i$ is joined to $v,a_i$ and to the old link of $v$, but not to $b_i$ or to the other old vertices $w,a_j$. All old edges remain. Thus for $n\ge3$ the only vertices of $H$ of degree at least $n$ are $v,w,a_1,c_{n-1}$, all of degree exactly $n$. The map exchanging $v,w$ and sending $a_i$ to $c_{n-i}$, $c_i$ to $a_{n-i}$, and $b_i$ to $b_{n-i}$ preserves the displayed edge list. It is a simplicial symmetry because $K_n$ is flag. Flagness also follows directly by induction: suspension preserves it, and after subdivision the cliques containing the new vertex are precisely that vertex with a face of the edge link and at most one endpoint.

For any facet $C$ and $u\notin C$, write $d_C(u)=|N_H(u)\cap C|$. Using flagness, the coefficient of $X$ in its weighted face polynomial is
$$\sum_{u\notin C}(1+Y)^{n-d_C(u)}.$$
In the basis $1,(1+Y),\dots,(1+Y)^n$, the coefficient of $1$ counts those $u$ with every member of $C$ an $H$-neighbor. For the already verified $C_n=N_H(v)$ this coefficient is nonzero. Therefore any successful $C$ is a full $H$-neighborhood of a vertex of degree at least $n$. The four neighborhoods identified above are distinct for $n\ge3$.

Reflection proves that $N_H(w)$ works. For $N_H(a_1)=\{v,b_1,c_2,\ldots,c_{n-1}\}$, start at the pentagon $K_2$ and choose $\{v,b_1\}$; every edge of the pentagon gives the same weighted polynomial. Each later step extends this facet by $c_i$, retaining $v$ and an old link facet. Give both poles weight $X$ and $c_i$ weight $Y$. The old link of $v$ has precisely one distinguished vertex in each opposite pair and hence has weighted sum $A^{n-2}$. Suspension multiplies by $B$; the cut has old edge weights $Y,X$ and new weight $Y$. The resulting increment is $Y(1+Y)A^{n-2}$. This is the second recurrence, proving $N_H(a_1)$ works. Reflection proves the same for $N_H(c_{n-1})$. For $n=1,2$, the segment dual and pentagon have symmetries acting transitively on facets, giving respectively 2 and 5 choices.

*Verification:* written proof; direct enumeration of all faces and per-facet weight counts independently reproduced the matching-facet counts $2,5,4,4,4,4,4,4$ in dimensions 1–8. The enumeration is not needed for the proof. AI-assisted; no Lean verification, referee endorsement, or claim of priority.
