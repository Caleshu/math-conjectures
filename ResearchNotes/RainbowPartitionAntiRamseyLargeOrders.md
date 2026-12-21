# The rainbow-partition anti-Ramsey formula for all orders at least 32

**Scope.** Janjić, Kamčev and Tukara, [Anti-Ramsey problems for matchings, partitions and linear equations](https://arxiv.org/html/2612.30376v1#S6), Question 6.1. This AI-assisted proof establishes the proposed formula for **every \(n\ge32\)**. Orders below 32 not already covered by the source remain to be settled; the original all-orders question is not marked solved. No human review, formal verification or priority claim is made.

Let \(a^*(n)\) be the maximum number of colors used on nonempty proper subsets of \([n]\) with no rainbow partition. Put \(m=\lceil n/2\rceil\), and let \(c(m)\) denote the maximum number of colors on nonzero residues mod \(m\) avoiding any rainbow zero-sum sequence. The source proves the lower bound and evaluates \(c(m)\) (Theorem 4.3 and Proposition 4.6), so it suffices to show
\[
a^*(n)\le \binom{n-1}{m}+c(m),\qquad n\ge32.
\]

## 1. A weighted circular-order bound

Write \(n=2k+\epsilon\), \(\epsilon\in\{0,1\}\), \(k\ge16\), \(m=k+\epsilon\), \(h=\lfloor m/2\rfloor\), and \(B=\binom{n-1}{k-1}=\binom{n-1}{m}\). Select exactly one minimum-size representative of each color. Complementary sets have equal colors, so representative sizes are at most \(k\). For disjoint nonempty \(A,D\) with proper union, if their colors differ then the color of \(A\cup D\) is one of those two colors: otherwise \(A,D,(A\cup D)^c\) is a rainbow partition. In particular a set of minimum size for its color has any nontrivial split into two parts with the same color.

Let \(M,q\) count representatives of sizes respectively \(>h,\le h\), and let \(a\) count representatives of size \(k\). Distinct large representatives of sizes \(s\le t\) cannot be nested, since the smaller set and the difference in a split of the larger set would have equal colors, but \(t-s<s\). If they are disjoint then \(2s+t\le n\), since otherwise their nonempty union-complement is smaller than either, and hence a third color. A full union is excluded by complement symmetry.

Put \(w_j=\binom nj/\binom nk\), \(T=\sum_{j=1}^h\binom nj\), \(R=\binom nh/\binom kh\), \(p=\lfloor n/3\rfloor\). Define \(C\) by the four cases \((\epsilon,k\bmod2)=(0,0),(0,1),(1,0),(1,1)\), respectively:
\[
C=k+1,\quad 2(k+1),\quad k+2,\quad (k+2)/2.
\]
We will establish in Section 6 that
\[
w_s+w_t\le1-1/C\quad(h<s\le t\le k,\ 2s+t\le n),\tag{1}
\]
\[
CT/B\le\begin{cases}9/10&\epsilon=0\\2/3&\epsilon=1,\end{cases}\qquad
k^2(k+2)R/B\le\begin{cases}1/50&\epsilon=0\\1/100&\epsilon=1.\end{cases}\tag{2}
\]

In a circular order, large representatives appearing as intervals have distinct starts by the antichain property. Arrange their lengths \(d_1\ge\cdots\ge d_L\). If \(L\le2k\), pair positions \(i\) and \(2k+1-i\), \(1\le i\le k\), whenever both occur. For any paired lengths \(t=d_i,s=d_{2k+1-i}\) we have \(2s+t\le n\). Otherwise every one of the first \(i\) intervals forbids as a start for intervals of length at least \(s\) its opposite start at distance \(k\) (even case), or both at distances \(k,k+1\) (odd case). Intervals starting at those distances are disjoint, since all lengths are at most \(k\). The forbidden starts have union of size at least \(i+\epsilon\): in the odd case the union of a nonempty proper set of starts with its translate by one has at least one more element. As there are \(2k+1-i\) starts of intervals of length at least \(s\), this is impossible. Thus paired weights sum to at most \(1-1/C\) by (1). Each unpaired non-top interval has weight at most \(w_{k-1}\le1-1/C\). No top interval is paired since \(2(h+1)+k>n\). Padding missing positions by zero weights, the \(k\) slots therefore have total weight at most \(k-(k-l)/C\), with \(l\) the number of top intervals. If \(L=2k+1\) (odd case), every start is present and the antichain property implies consecutive lengths are nondecreasing, hence all equal. Their common length is at most \(p\), since opposite intervals are disjoint. The bound \(w_p\le4/(k+1)\) proved below gives total weight at most \((2k+1)4/(k+1)<k(1-1/C)\) for \(k\ge16\).

A fixed \(j\)-set occurs as an interval with probability \(n/\binom nj\) in a uniform circular order, so taking expectations gives
\[
M\le B-(B-a)/C. \tag{3}
\]
Assume toward contradiction \(M+q>B+c(m)\), and put \(\eta=1-a/B\). In particular \(0\le\eta<Cq/B\). To justify \(a\le B\) and this nonnegativity, the top intervals are pairwise intersecting; the graph of opposite starts is either a perfect matching or an odd cycle, so at most \(k\) are selected, and expectation yields \(a\le B\).

## 2. Initial charge to top sets

Write \(\mathcal F\) for the chosen top representatives. For a uniform \(k\)-set \(W\), in the even case with probability \(1-\eta\) it or its complement is selected, so its splits have equal colors. In the odd case choose \(W\) as a uniformly random length-\(k\) window in a uniform circular order, with neighboring vertices \(z_1,z_2\). The three candidate selected windows are \(W,(W\cup\{z_1\})^c,(W\cup\{z_2\})^c\). The disjointness graph of the length-\(k\) windows is a cycle of length \(2k+1\) (step \(k\) modulo \(2k+1\)); selected top windows are independent. If \(l>0\) are selected in the cycle, the gap lengths \(g_i\), counted as unselected vertices between consecutive selected vertices, satisfy \(g_i\ge1\), \(\sum_i(g_i-1)=2(k-l)+1\). Thus at most \(\sum_i\max(g_i-2,0)\le2(k-l)\) windows have neither themselves nor either neighbor selected. For \(l=0\) every window fails. In each case the uncovered fraction is at most \((k-l)/k\). Since \(\mathbb E l=ka/B\), the unconditional failure probability is at most \(\eta\).

For \(A\subset W\), \(2\le s=|A|\le h\), except on this failure event, the color of \(A\) equals a color among \(W\setminus A\) and (odd case) \((W\setminus A)\cup\{z_i\}\). Indeed the split of a selected top \(k\)-set or its \(k+1\) complement has both parts of size \(<k\) in the latter case, so the representative's own color cannot occur there. Condition on \(A\subset W\) for representatives \(A\) of size \(s\). By permutations fixing \(A\), potential partners are marginally uniform on the \(t\)-sets disjoint from \(A\), with \(t=k-s\) or \(k+1-s\). The sum of matching-color probabilities across representatives is at most
\[
\frac{\binom nt}{\binom{n-s}t}=\frac{\binom ns}{\binom{n-t}s}\le R_s:=\frac{\binom ns}{\binom ks},
\]
since they have distinct colors and \(n-t\ge k\) for these partner sizes. The sum of conditional failure probabilities is bounded by \(\eta\binom ns\), summing first over all \(s\)-sets (the probability of inclusion in \(W\) is constant). Also \(R_{s-1}/R_s=(k-s+1)/(n-s+1)\le1/2\). There are at most \(n\) singleton representatives. Summing gives
\[
q\le n+\eta T+6R. \tag{4}
\]
The probability bound here is unconditional before summing over sets; we do not assume that conditioning on one particular \(A\) preserves it.

## 3. Odd top layer stability

For odd \(n=2k+1\), the selected family is intersecting. Let \(g=1_{\mathcal F}\) on uniform \(k\)-sets, \(\alpha=\mathbb E g=k(1-\eta)/n\), and let \(G\) be its affine orthogonal projection onto the span of the coordinate indicators \(X_i(K)=1_{i\in K}\) (which contains constants). Put \(e=\|g-G\|_2^2\). The Kneser adjacency operator has eigenvalue \((-1)^j(k+1-j)\) on the orthogonal difference of the spans of \(j\)-subset and \((j-1)\)-subset indicators: it sends the indicator that \(D\subset K\) for \(|D|=j\) to \((k+1-j)1_{D\cap K=\varnothing}\), and inclusion-exclusion gives the claimed scalar modulo lower-degree spans. The spans are nested by summing over one-point extensions, and the final span is the full space. Self-adjointness proves the orthogonal decomposition. Intersectingness therefore gives
\[
0\ge (k+1)\alpha^2-k(\alpha-\alpha^2-e)-(k-2)e
=\alpha(n\alpha-k)+2e,\quad e\le k\alpha\eta/2.
\]

For each \(i\) write \(q_i=\mathbb E[g\mid i\notin K]\), \(d_i=\mathbb E[g\mid i\in K]\), \(b_i=1-2q_i\). Complementary pairs of \(k\)-sets on the other \(2k\) points show \(q_i\le1/2\), hence \(b_i\ge0\). Since \(\sum_iq_i=n\alpha\), \(\sum_i b_i=1+2k\eta\). The projection is explicitly
\[
G=\sum_i b_i X_i-k\eta.
\]
Indeed the displayed affine expression has conditional mean \((1-b_i)/2=q_i\) given \(i\notin K\), because every other coordinate has conditional inclusion probability \(1/2\). The residual is thus orthogonal to all \(1-X_i\), which span the affine space. If \(D=\max_i d_i\), then by orthogonality and nonnegative coefficients,
\[
(k/n)D(1+2k\eta)\ge\langle g,G\rangle+k\eta\alpha
=\alpha(1+k\eta)-e\ge\alpha(1+k\eta/2).
\]
Consequently some point \(x\) has missing star fraction \(\mu=1-d_x\le(1+3k/2)\eta\le4k\eta\).

From (2), (3), (4), \(q<3(n+6R)\le21R\) in the odd case, since \(R\ge2^h\ge n\). Hence \(\eta<Cq/B\le21/(100k^2)<1/(4k^2)\), and \(2\mu<1\).

## 4. Second count, then exact layer uniformity

In the even case take \(V=[n]\), \(\mu=\eta\); a size-\(m\) subset of \(V\) is good if it or its complement is selected. In the odd case take \(V=[n]\setminus\{x\}\); an \(m\)-set in \(V\) is good if its complement is selected. In both cases \(|V|=2k\) and the bad fraction is at most \(\mu\). Also in the odd case the \(k\)-sets through \(x\) have missing selected fraction \(\mu\).

For every layer of \(s\)-sets in \(V\), \(1\le s\le k-1\), some color occupies at least fraction \(1-2\mu\). Take two independent uniform \(s\)-sets and a uniform common padding of size \(m-s\) disjoint from both. This is possible since \(m+s\le2k\), and both padded sets are marginally uniform by permutation symmetry. If both are good, the two original sets have the same color as their common padding. This proves collision probability at least \(1-2\mu\), which is no greater than the largest color fraction. Exception: odd \(s=1\) uses common padding of size \(k-2\) and \(x\) to form two \(k\)-sets through \(x\), so the same argument works. For the odd case consider also the \(s\)-sets containing \(x\), \(1\le s\le k-1\): choose two independent uniform \((s-1)\)-sets in \(V\), adjoin \(x\) to each, and use common padding of size \(k-s\) to form top candidates through \(x\), giving the same collision argument. Singleton layer through \(x\) is trivially constant.

Let \(\mathcal P\) contain a predominant color from each of these layers (\(\le2k\) colors). Every unrestricted layer of sizes \(1,\dots,k-1\) has fraction at most \(2\mu\) outside \(\mathcal P\). Repeat (4) just for representatives of colors outside \(\mathcal P\). All partner sizes lie in \(1,\dots,k-1\), so the partner numerator is now at most \(2\mu\binom nt\), giving
\[
q\le n+2k+\eta T+12\mu R.
\]
Using (2) and \(\eta<Cq/B\), the coefficient of \(q\) contributed by the last terms is at most \(2/3+48/(100k)<3/4\) in the odd case, at most \(9/10+12/(50k^2)<19/20\) in the even case. Thus \(q<17k\) odd, \(q<80k\) even. If \(L\) counts missing top sets through \(x\) or bad complementary pairs in the odd/even case respectively, then
\[
L<68k^2(k+2).
\]
Indeed in the odd case \(L=\mu B\le4k\eta B<4kCq\), with \(C\le k+2\); in the even case \(L=\eta B<Cq\), with \(C\le2(k+1)\).

Let \(E=\binom{2k-h-1}{k-h}\). We have \(E\ge\binom{k-1+\lfloor k/2\rfloor}{\lfloor k/2\rfloor}>68k^2(k+2)\): the latter binomial at \(k=16\) is 490314 and increases per step by at least \((k+\lfloor k/2\rfloor)/k\), greater than the growth factor of \(k^2(k+2)\) for \(k\ge16\).

Two outside \(s\)-sets differing in one point for \(1\le s\le h\) have \(\binom{2k-s-1}{k-s}\ge E\) common paddings in the even case. Candidate sets are distinct across paddings, and for \(s\ge2\) all share the common \((s-1)\)-set, so no two are complements. For \(s=1\) each complementary pair can obstruct at most two paddings, but the number \(\binom{2k-2}{k-1}\) is at least \(2E\) (use \(h\ge2\) and \(\binom{2k-2}{k-1}=2\binom{2k-3}{k-2}\)). In the odd case the outside layers \(s\ge2\) have \(\binom{2k-s-1}{m-s}\ge E\) paddings; the outside singleton layer uses \(x\) and \(\binom{2k-2}{k-2}\ge E\) choices; inside layers \(s\ge2\) have \(\binom{2k-s}{k-s}\ge E\) paddings. These inequalities follow by monotonicity of the binomial with fixed difference of its arguments, using \(s\le h\); for the odd outside case at \(s=h\), the lower argument is one greater than for \(E\), still at most half of the upper argument for \(h\ge2\). In the odd cases the two lists of candidates are disjoint because the exchanged vertices are excluded from the padding. In every case some padding avoids all \(L\) bad selections for both sets, forcing equal colors. Connectivity under single-element exchanges proves exact constancy of each such layer.

Write \(\beta_s\) for the outside color of size \(s\le h\), extend by \(\beta_j=\beta_{m-j}\) for \(h<j<m\). In the odd case we must connect the inside colors: for \(1\le s\le h\), select a uniform candidate \(K\) through \(x\), split it by choosing \(A\) uniformly among its inside \(s\)-subsets and \(D=K\setminus A\), then extend \(D\) uniformly to an outside \(m\)-set \(U\). By permutation equivariance under permutations fixing \(x\), \(U\) is uniform. Since \(2\mu<1\), there is a choice where \(K\) is selected and \(U\) is good. The splits imply \(f(A)=f(D)=f(U\setminus D)\); the latter two outside sizes \(k-s,s+1\) sum to \(m\) and at least one is \(\le h\). Thus the inside color is \(\beta_{s+1}\). Every small representative color now lies among the \(\beta_j\).

## 5. Cyclic color bound

For positive \(a,b,c\) summing to \(m\), the three \(\beta\)-colors cannot be distinct. If one index \(c>h\), use disjoint outside sets of sizes \(a,b\) with union size \(m-c\le h\), and the union rule. Otherwise choose \(c\ge2\) (possible since \(m\ge16\)), and partition a good \(m\)-set into parts of these sizes. Its split into the \(c\)-part and the union of the other two forces equal colors (both sizes are less than \(k\) in the odd case); the union rule completes the argument. By symmetry \(\beta_j=\beta_{m-j}\), no pair of nonzero residues summing to zero is rainbow. Every rainbow zero-sum triple would give one summing to \(m\) by replacing all residues by their negatives if necessary. As in source Remark 4.5, absence of rainbow zero-sum pairs and triples precludes longer rainbow zero-sums: for a minimal longer one, replace two terms by their sum, which is nonzero or else gives a rainbow pair; its color must be one of the two by the no-rainbow-triple rule and sign symmetry, shortening the rainbow sequence. Thus the \(\beta\)-coloring of nonzero residues has at most \(c(m)\) colors by source Proposition 4.6. In particular \(q\le c(m)\), contradicting (3) and \(M+q>B+c(m)\). This proves the theorem subject to the numerical estimates below.

## 6. Numerical inequalities, uniformly in all four parities

For \(k=16,17\) and \(\epsilon=0,1\) in order \((16,0),(16,1),(17,0),(17,1)\), the exact factorial product for \(w_h\) bounds it respectively by \(3/170,1/84,1/128,1/64\); also \(\binom kh\ge12000\) when \(k=16\), \(\ge24000\) when \(k=17\). Since \(h/(n-h+1)\le1/3\), \(T\le(3/2)\binom nh\), while \(B=(k/n)\binom nk\). These four rational bounds give \(C(n/k)w_h\le3/5\) even, \(\le4/9\) odd; substituting into (2) and \(R/B=(n/k)w_h/\binom kh\) verifies both initial estimates.

In each fixed parity increment \(k\) by two, so \(n\) increases by four and \(h\) by one. For \(j=0,1\) the ratio of new to old \(w_{h+j}\) is
\[
\frac{(k+1)(k+2)(m+1)(m+2)}{(h+j+1)(n-h-j+1)(n-h-j+2)(n-h-j+3)}
\le \frac{2(k+2)^2(k+3)}{(3k/2)(3k/2+1)(3k/2+2)}<4/5.
\]
The bound uses \(h+j+1\ge(k+1)/2\), \(m+2\le k+3\), and \(n-h-j+1\ge3k/2\); all three linear-factor ratios of the final function decrease, and the bound holds at 16. Meanwhile \(C\) grows by a factor at most \((k+3)/(k+1)\), \(n/k\) does not increase, and \(\binom{k+2}{h+1}/\binom kh\ge4(k+1)/(k+2)\) by its product formula. Both right-hand-side bounds in (2) therefore persist by induction (even ignoring the latter binomial growth, the factor for \(CT/B\) is \(<1\); for the \(R\) estimate the latter growth dominates the polynomial factor).

For (1), the same four initial estimates, multiplied by \((n-h)/(h+1)\), give \(w_{h+1}\le1/(k+2)\), and the stronger \(w_{h+1}\le1/[2(k+1)]\) when \(n\) even and \(k\) odd. The step ratio bound above preserves them. With \(d=k-p\) the product formula and \(\log((1-z)/(1+z))\le-2z\) give \(w_p\le\exp[-d(d+\epsilon)/(k+(1+\epsilon)/2)]\le \exp[-(k-1)/9]\le4/(k+1)\). For the middle inequality use \(d\ge k/3\) even and \(d\ge(k-1)/3\) odd. The last holds at \(k=16\) by the exponential series and \((k+1)e^{-(k-1)/9}\) decreases thereafter.

If \(t\le k-3\), then \(s\le p\); hence \(w_t\le k(k-1)(k-2)/[(k+1)(k+2)(k+3)]\le1-6/(k+1)\). Adding the bound on \(w_p\) proves (1). If \(t=k-2\), necessarily \(s\le h+1\), and \(1-w_t\ge(4k+2)/[(k+1)(k+2)]\ge3/(k+2)\); the \(w_{h+1}\) bound suffices. If \(t=k-1\), a compatible \(s>h\) exists only if \(m\) is odd, and then \(s=h+1\); for even \(n\), \(1-w_{k-1}=1/(k+1)\) and use the stronger \(w_{h+1}\) bound; odd \(n\) has \(1-w_{k-1}=2/(k+2)\). Finally \(t=k\) is impossible. These prove (1).

The weighted-pair, capacity and common-padding inequalities were also independently replayed with exact integer binomials for both parities, \(16\le k\le120\), covering 48,488 compatible size pairs. This is a check, not the reason for the all-orders result.

**Remaining work:** the small orders \(5\le n<32\) where not already established in the source. A finite range is left, rather than an unbounded asymptotic gap.
