# The rainbow-partition anti-Ramsey formula for all orders at least 20, and order 16

**Scope.** Janjić, Kamčev and Tukara, [Anti-Ramsey problems for matchings, partitions and linear equations](https://arxiv.org/html/2612.30376v1#S6), Question 6.1. This AI-assisted proof establishes the proposed formula for **every \(n\ge20\), as well as \(n=16\)** (the uniform proof covers \(n\ge32\), and Section 7 supplies exact finite certificates for order 16 and orders 20–31). Other orders below 20 not already covered by the source remain to be settled; the original all-orders question is not marked solved. No human review, formal verification or priority claim is made.

Let \(a^*(n)\) be the maximum number of colors used on nonempty proper subsets of \([n]\) with no rainbow partition. Put \(m=\lceil n/2\rceil\), and let \(c(m)\) denote the maximum number of colors on nonzero residues mod \(m\) avoiding any rainbow zero-sum sequence. The source proves the lower bound and evaluates \(c(m)\) (Theorem 4.3 and Proposition 4.6), so it suffices to show
\[
a^*(n)\le \binom{n-1}{m}+c(m).
\]
Sections 1–6 treat \(n\ge32\); Section 7 handles the additional finite orders.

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

## 7. Finite improvement: all orders 20–31 and order 16

The following exact verification extends the formula to all \(n\ge20\) and also proves the case \(n=16\), leaving only orders \(7\le n\le19\), other than 16, where not already resolved. It combines a finite weighted circular-order calculation with two sharper counting arguments. It does not enumerate arbitrary colourings.

### 7.1 A finite circular-order certificate

For each \(n\) in the table below put \(k=\lfloor n/2\rfloor\), \(m=\lceil n/2\rceil\), \(h=\lfloor m/2\rfloor\), \(Z=\binom nk\). Take all cyclic intervals of lengths \(h+1,\ldots,k\) on the \(n\) points. Two intervals are compatible unless one contains the other, or they are disjoint of lengths \(s\le t\) with \(2s+t>n\). Section 1 proves that the large representatives appearing in any circular order form a clique in this compatibility graph.

Choose the positive rational gap \(g=G/1000\) listed in the table. Assign integer weight \(1000\binom nj\) to a length-\(j\) interval for \(j<k\), and weight \((1000-G)Z\) to a length-\(k\) interval. We certify that every clique containing no three intervals that partition all \(n\) points has total weight at most \(k(1000-G)Z\). Equivalently its original normalized weight is at most \(k(1-g)+gl\) where \(l\) is its number of top intervals. Taking expectations, as in Section 1, proves
\[
M\le B-g(B-a),\qquad B=\binom{n-1}{k-1}.
\]

Here is the exhaustive algorithm used in the [standalone exact checker](check-rainbow-partition-finite.js). By rotation, any nonempty clique can be rotated so that one of its longest intervals begins at 0. For each possible longest length, include that interval and take as candidates its compatible intervals of no greater length. Recursively branch by including a candidate and intersecting the remaining candidates with its compatibility neighbors, then deleting that candidate before continuing. If a newly included interval and an earlier included one are disjoint, remove their union-complement from the candidates if that complement is itself a listed interval: the three would form a forbidden rainbow partition. For a pruning bound, greedily partition the remaining candidates into independent sets in the compatibility graph. A clique can take at most one per independent set, so its additional weight is at most the sum of the largest weights in those sets. Store candidates grouped by these independent sets in order, with the cumulative weight of full groups as a valid bound for each prefix. Traverse the grouped list backwards, deleting each processed candidate; prune if its prefix bound plus the already included weight is at most the claimed budget. Check the included weight at every node. These operations cover every allowed clique (the empty one is trivial) and each weight prune is justified solely by an upper bound. The checker uses BigInt masks and integer weights exactly. No optimization solver or external data is used. The optional reverse-greedy ordering was independently replayed for every instance, reaching the same bounds and charge conclusions with a different search tree.

### 7.2 Improved failure charge by nested chains

As in Sections 2–4, assume \(M+q>B+c(m)\). Set \(\eta=1-a/B\). The finite circular bound and integrality imply
\[
q\ge c(m)+1,\qquad
0\le\eta\le\frac{q-c(m)-1}{gB}.
\]
Use the exact partner ratios instead of \(6R\):
\[
P=\sum_{s=2}^h\begin{cases}
\binom ns/\binom{k+s}s,&n\text{ even},\\
\binom ns/\binom{k+1+s}s+2\binom ns/\binom{k+s}s,&n\text{ odd}.
\end{cases}
\]
These follow from the marginal uniformity in Section 2, with partner lengths \(k-s\) and (for the odd case) \(k+1-s\).

For a fixed \(k\)-set \(W\), let \(r_s(W)\) be the number of chosen size-\(s\) representatives contained in \(W\). For nested chosen representatives \(A\subsetneq D\), necessarily \(|D|\ge2|A|\): their colours are distinct, the split \(A,D\setminus A\) must be monochromatic since \(D\) is a minimum-size representative, and hence \(|D\setminus A|\ge |A|\) by minimality of \(A\).

On a uniform maximal chain inside \(W\), sizes of any chosen representatives thus at least double. Define \(F(0)=0\) and \(F(j)=\binom nj+F(\lfloor j/2\rfloor)\) for \(j\ge1\). Among chains with selected sizes at most \(j\le h\), the sum of the weights \(\binom ns\) is at most \(F(j)\) by induction on the largest chosen size (these binomial coefficients and \(F\) are increasing throughout this range). Taking expectations over chains, we obtain
\[
\sum_{s=1}^h\binom ns\,\frac{r_s(W)}{\binom ks}\le F(h).
\]
If \(2h=k\), refine this bound: at most one complementary pair of \(h\)-sets in \(W\) can have both members chosen, since the colour of \(W\) would have to equal one of their colours by the union rule, and chosen representative colours are distinct. Hence \(r_h(W)\le\tfrac12\binom kh+1\). The probability that the chain contains a chosen \(h\)-set is at most \(p=\tfrac12+1/\binom kh\); otherwise its total weight is at most \(F(h-1)\). Thus the preceding inequality holds with right side
\[
T_*=\begin{cases}pF(h)+(1-p)F(h-1),&2h=k,\\F(h),&2h\ne k.\end{cases}
\]
For any given size \(s\), the sum of conditional failure probabilities over chosen representatives of that size is
\(\binom ns\mathbb E[1_{\mathrm{failure}}r_s(W)]/\binom ks\).
This is exactly the conditioning argument of Section 2, even if the odd-case failure also depends on neighboring vertices. The pointwise bound on the weighted sum inside \(W\) shows that the initial charge improves to \(q\le n+\eta T_*+P\). Likewise it applies to any subset of representatives in the second charge.

### 7.3 The predominant palette already obeys the cyclic colour bound

Write \(u=1\) for even \(n\) and \(u=1+3k/2\) for odd \(n\). As before, \(\mu\le u\eta\), where \(\mu\) bounds the bad fraction of good candidate sets. When \(2\mu<1\), the collision argument of Section 4 gives a predominant colour of fraction at least \(1-2\mu\) on every inside/outside layer of sizes \(1,\ldots,k-1\) (only outside layers in the even case). Let \(\mathcal P\) denote their palette, of size at most \(k-1\) even and \(2(k-1)\) odd.

In fact, if \(9\mu<1\), then \(|\mathcal P|\le c(m)\) without requiring exact layer constancy. To see this, choose random good-set candidates and random splits, with each part uniform in its own layer by permutation symmetry. A candidate is bad with probability at most \(\mu\), and any particular part fails to have its predominant colour with probability at most \(2\mu\). By the union bound, we can force a candidate to be good and up to four indicated parts to have their predominant colours simultaneously.

In the even case a good \(m\)-set split into sizes \(s,m-s\) forces the two predominant outside colours to agree. In the odd case use good outside \(m\)-sets to obtain this for \(2\le s\le k-1\), and use selected \(k\)-sets through \(x\) split into inside size \(s\) and outside size \(k-s\), \(1\le s\le k-1\), to identify all inside colours with outside colours. Thus all predominant colours are among \(\beta_j\), \(1\le j<m\), with \(\beta_j=\beta_{m-j}\). (For odd \(n\), define the colour at the unused outside index \(k\) by this symmetry.)

For positive \(a,b,c\) summing to \(m\), these three colours cannot be distinct. If \(c>h\), choose uniformly random disjoint outside sets of sizes \(a,b\); their union has size \(m-c\le h\). The three sets can all have their predominant colours because \(6\mu<1\), contradicting the union rule if the colours are distinct. Otherwise choose one part \(c\ge2\), which is possible since \(m>3\) here, and choose a random outside \(m\)-set and its split into the three sizes. The candidate \(m\)-set can be good and the three parts and the union of the \(a,b\) parts can all have their predominant colours (failure probability at most \(9\mu<1\)). The union and the \(c\)-part must have equal colours by minimality of the selected top representative, as both sizes are less than \(k\) in the odd case. The union rule again precludes three distinct colours. As in Section 5, sign symmetry and the no-rainbow-zero-sum triple rule imply absence of longer rainbow zero-sums. Hence Proposition 4.6 of the source proves \(|\mathcal P|\le c(m)\).

A singleton representative outside \(\mathcal P\) is necessarily nonpredominant. So at most \(\lfloor 2\mu n\rfloor\) singleton representatives in the even case and \(\lfloor 2\mu (n-1)\rfloor\) in the odd case are outside the palette: the singleton through \(x\) is included. Repeating the partner charge just for colours outside the palette, every partner layer (of sizes \(1,\ldots,k-1\)) has at most fraction \(2\mu\) outside it. Combining these observations gives
\[
q\le|\mathcal P|+\lfloor 2\mu v\rfloor+\eta T_*+2\mu P,
\quad v=\begin{cases}n&n\text{ even},\\n-1&n\text{ odd}.\end{cases}
\]
The charge to \(T_*\) is still valid because its bound is for all selected representatives, so also for the subfamily outside the palette.

### 7.4 Exact contraction to a contradiction

Put \(d_0=T_* /(gB)\), \(d_1=(T_*+2uP)/(gB)\). In each row of the table both are strictly below one. The initial count gives
\[
q\le Q_0=\left\lfloor\frac{n+P-(c(m)+1)d_0}{1-d_0}\right\rfloor.
\]
At any current upper bound \(Q\ge c(m)+1\), put
\(\mu_Q=u(Q-c(m)-1)/(gB)\). If \(Q\le c(m)\), we already have a contradiction. Otherwise \(2\mu_{Q_0}<1\) in every row, and later bounds are decreasing, so the palette exists. Set \(J_Q=c(m)\) if \(9\mu_Q<1\); otherwise take \(J_Q=k-1\) even or \(2(k-1)\) odd. The preceding second count then implies a new bound
\[
Q'=\left\lfloor\frac{J_Q+\lfloor2\mu_Q v\rfloor-(c(m)+1)d_1}{1-d_1}\right\rfloor.
\]
Iterate this inequality as long as \(Q>c(m)\). All of these calculations are rational; the checker produces the following exact outputs.

| \(n\) | \(1000g\) | Circular recursion nodes | \(c(m)\) | Successive upper bounds on \(q\) |
|---:|---:|---:|---:|---|
| 16 | 222 | 244 | 3 | 221, 85, 4, -8 |
| 20 | 116 | 531 | 3 | 1222, 381, 4, -38 |
| 21 | 111 | 1134 | 2 | 270, 135, 107, 14, -3 |
| 22 | 77 | 1426 | 2 | 1786, 53, -48 |
| 23 | 228 | 93 | 3 | 341, 4, 0 |
| 24 | 68 | 33 | 3 | 2065, 4, -41 |
| 25 | 68 | 1512 | 2 | 366, 3, -1 |
| 26 | 50 | 1653 | 2 | 512, -7 |
| 27 | 130 | 39 | 3 | 533, 0 |
| 28 | 60 | 50 | 3 | 196, 1 |
| 29 | 60 | 728 | 3 | 313, 2 |
| 30 | 35 | 4495 | 3 | 298, -1 |
| 31 | 110 | 56 | 4 | 452, 3 |

A terminal bound \(q\le c(m)\) contradicts the original assumption. Negative bounds simply indicate an even stronger contradiction. This completes the finite verification at order 16 and every order 20–31; the uniform argument of Sections 1–6 covers all larger orders.

Consequently in the notation of Janjić–Kamčev–Tukara's Theorem 1.1 the exact rainbow perfect-matching threshold is known for every uniformity \(r\ge19\), for sufficiently large numbers of matching edges \(s\):
\[
\operatorname{ar}(rs,r,M_s)=\binom{rs-r-1}{r}+
\binom{r}{\lceil(r+1)/2\rceil}+c(\lceil(r+1)/2\rceil)+1.
\]
This is a full infinite-range result, not a resolution of Question 6.1 at every order.

**Remaining work:** orders \(7\le n\le19\), excluding 16, not already established in the source (the source discusses \(n=5,6\)). No new solved-problem tally entry.

