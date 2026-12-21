# Exact Aldous eigenvalue transition (Lv–Zhou Problem 7.2)

**Full asymptotic answer, including the exclusion of ties.** [Source: Lv–Zhou, arXiv:2612.27624v1, Problem 7.2](https://arxiv.org/html/2612.27624v1#S7). See [four-page article](AldousTransition.tex) for the complete proof and [exact integer checker](check-aldous-transition.js) for reproducible examples. Problem 7.1 is not addressed.

Put $N=n(n-5)$, $(t-1)!\le N/2<t!$, $r=N-2(t-1)!$, and $q(c)=c^3-6c^2+8c-1$. In the exceptional regime
$$t^2-5t+5<r<\frac{2(t-1)!+q(t)}{t-1},$$
the family in source Theorem 1.4(c)(iii) consists of support-size sets $I=\{n-1,n-t\}\cup\{n-c:t<c\le n-2,\ \varepsilon_c=1\}$, lexicographically ordered in the bits $\varepsilon_{t+1},\ldots,\varepsilon_{n-2}$.

Define $P_j=N-j^2+3j-1$, $L_j=(j-1)N-q(j)$, $A=2(t-1)!+q(t)-(t-1)r$, and $B=t(r-t^2+5t-5)$. Start $(X,Y)=(A,B)$ and $w$ empty. At each $j=t+1,t+2,\ldots$, put $R=jX$.
- If $R<P_j$, append $0$ and update $(X,Y)=(R,P_j-R)$.
- If $R>L_j$, append $1$ and update $(X,Y)=(R-L_j,jY)$.
- If $P_j<R<L_j$, stop.

For all sufficiently large $n$ under the exceptional inequalities, there are no boundary equalities. The recurrence stops by $K=\lceil6N^{1/3}\rceil+4$. The last word whose second eigenvalue is uniquely attained by $(n-3,3)$ is $w0\,1^{n-2-j}$; its immediate successor $w1\,0^{n-2-j}$ is the first uniquely attained by $(n-1,1)$. **No tie occurs anywhere in this family.** Thus the compressed transition words are obtained in $O(n^{2/3})$ arithmetic steps on $O(\log n)$-bit integers.

## Proof outline

The exact difference $\Delta$ is the sum of the source Lemma 6.4 weights for $c=1,t$ and selected suffix $c$. With $D_m$ the derangement count, the weight is
$$w_n(c)=\frac{\binom nc}{n(n-1)(n-5)}\bigl[L_cD_{n-c}-(-1)^{n-c}(n-c-1)(5c-2n-1)\bigr].$$
Using $|D_m-m!/e|\le1/(m+1)$, the scaled exact difference $E=e n(n-1)(n-5)\Delta/n!$ differs from
$$F=-2+L_t/t!+\sum_{c=t+1}^{n-2}\varepsilon_c L_c/c!$$
by $O(n^3 2^n/n!)<1/K!$ uniformly in the word. The identity $L_c=cP_{c-1}-P_c$ telescopes. After a prefix ending at $j$, let $X_j=j!(2-L_t/t!-\sum_{c=t+1}^j\varepsilon_cL_c/c!)$, $Y_j=P_j-X_j$. Thus $X_t=A,Y_t=B$ and the two possible updates are $(jX,P_j-jX)$ and $(P_j-jY,jY)$. Every completion satisfies $-X_j\le j!F<Y_j$. Negative $X_j$ or $Y_j$ gives the strict positive or negative sign of $\Delta$, respectively, for $j\le K$.

No first zero can occur from a positive pair: some previous coordinate is divisible by $j-1$; $ju=P_j$ would force $j,u$ odd because $N$ is even and $P_j$ odd. The other previous coordinate is then divisible by $j-1$, and so is $L_j=jP_{j-1}-P_j$. But $L_j\equiv-2\bmod(j-1)$, impossible for $t>2$.

To rule out a surviving positive path through $K$, take $x$ in $[5N^{1/3},6N^{1/3}]$ with $N/x^2$ half-integral, and $k=\lceil x\rceil$. For the five steps $k,\ldots,k+4$ let $u_i$ be the positive coordinate immediately before multiplication at step $i$. At any change of multiplied coordinate, $P_i=i u_i+u_{i+1}$. For $h$ in the five-step block,
$$\left|u_i/h-(N/x^2-1)\right|\le11N/x^3+7/x+1/x^2<1/4.$$
Indeed the bounds use $u_{i+1}<N/(i+1)$ and $i,h\in[x,x+5]$. Thus such quotients are more than $1/4$ from integers. Three consecutive multiplications of one coordinate have product at least $x^3>N$ and are impossible; a repeated pair followed by a change would give integer $u_i/(i-1)$. The first four steps must alternate. Subtract the equations at $k,k+1$ to see $u_{k+2}\equiv2\pmod k$. Its quotient by $k$ is then within $2/k$ of an integer, contradicting the estimate at the change from $k+2$ to $k+3$.

At a positive prefix, $L_j>P_j$ and the two child pairs are $(R,P_j-R)$ and $(R-L_j,jY)$. The only positive child, if any, is exactly the recurrence choice. All words diverging left have negative sign and all diverging right have positive sign. The forced split by $K$ and absence of zero coordinates establish the asserted adjacent words and strict signs.

## Reproducibility and scope

For $n=900$, $t=10$ and the split is at $j=12$ with common prefix $0$. The words $00\,1^{886}$ and $01\,0^{886}$ have strict opposite signs by direct exact weight replay. The checker tests 602 exceptional prefix recurrences for $6\le n\le10000$, and exact derangement/binomial weight sums for 73 exceptional instances with $19\le n\le1000$ (including the source superincreasing inequalities). All passed. The algebraic proof is for sufficiently large $n$, as in the source, not an explicit representation-theory threshold at these illustrative values.

AI-assisted written proof, with independent mathematical audit; not Lean-formalized or human-refereed. The exact weight formula and competing-representation theorem are from Lv and Zhou. No priority claim.
