# From weighted greedy matchings to ordinary strong edge colorings

Working draft, 13 December 2026. This argument uses the exact potential inequality in [FractionalGeneral.md](FractionalGeneral.md). No claim of priority.

**Claim.** Uniformly over finite simple graphs \(G\) of maximum degree at most \(D\),
\[
 \chi(L(G)^2)\le (5/4+o(1))D^2,\qquad D\to\infty.
\]
The error term in this argument is ineffective for small degrees. The upper bound in the exact [Erdős problem 149](https://www.erdosproblems.com/149) has no error term. Compare [Wang, Theorem 1.2](https://arxiv.org/pdf/2612.02357) and the bipartite theorem of [Luo, Yu and Zhou](https://arxiv.org/abs/2611.10883).

Put \(d=D^2,\ c=5/4\) and \(H=L(G)^2\). The closed neighborhoods of \(H\) have size at most \(2d\). We can assume \(G\) is \(D\)-regular by taking the regular extension described in the fractional proof. Empty graphs need no colors. All limits below are uniform in the number of vertices. The constants may depend on the desired additive error in the leading coefficient.

## 1. Weighted greedy selection with a cap

The potential \(W(F,x)\) of the fractional proof is linear in the nonnegative prices \(x_i\) on \(E(F)\), for every induced subgraph \(F\) of \(G\). The coefficient of each price has absolute value at most a constant \(K\) independent of \(D\). Indeed each rooted summand of a connected pattern extends one oriented edge along a spanning tree in at most \(D^{|U|-2}\) ways, and a deficiency factor belongs to \([0,1]\). Thus \(K=1+2\sum|t_{U,u}|\) suffices. We use
\[
 W(G,x)=\sum_i x_i,\qquad
 \sum_{i\in E(F)} x_i\big(W(F,x)-W(F_i,x)\big)\le cd\sum_i x_i^2.       \tag{1}
\]
Here \(F_i\) deletes the neighborhoods of both ends of \(i\), and prices are restricted to surviving edges.

Give each positive-price edge \(i\) an independent exponential clock of rate \(x_i/d\). Fix \(T>0\). Its proposal is valid if its ringing time is at most \(T/x_i\), so proposals occur independently with probability \(q=1-\exp(-T/d)\le T/d\). Process valid proposals by increasing ringing time, accepting an edge if still present and deleting its conflicting edges by the operation \(F\mapsto F_i\). At its deadline a surviving edge that has never rung has its price set to zero. Leave this edge in the graph, where it can still cause a conflict.

If \(M\) is the accepted matching, then
\[
 cd\,\mathbb E\sum_{i\in M}x_i\ \ge\ (1-K e^{-T})\sum_i x_i.          \tag{2}
\]
To see this, use the current, unexpired prices in (1). Away from deadlines the expected loss rate of \(W\) conditional on the state is at most \(c\sum_i x_i^2\), since the ringing rates are \(x_i/d\). This is \(cd\) times the conditional rate of earned price. We can integrate over each interval of constant deadlines by the finite-state jump process formula, or by conditioning on the first ring in a small time interval. At a deadline the loss is at most \(K x_i\) for the relevant edge if still present. The probability of this is at most \(e^{-T}\), since its own clock must have missed the deadline. Add over simultaneous deadlines by linearity in the prices. Initially \(W=\sum_i x_i\) and finally it is zero. This proves (2), including when some initial prices are zero.

## 2. A finite collection of local sampling rules

For each fixed \(0<\beta<1/c\) we construct a constant number \(m\) of rules on \(H\), with marginal selection probabilities \(\pi_{ij}\) for vertex \(i\) in rule \(j\), satisfying
\[
 \frac{1}{m}\sum_{j=0}^{m-1}\pi_{ij}=\beta/d\quad\text{for every }i.   \tag{3}
\]
Each execution uses independent random inputs at the vertices. Each vertex has a primary mark with probability \(q\le T/d\) and additional random data, independent across vertices, including all needed tie breaking. A selected vertex must be marked. Selection of a marked vertex is determined by inspecting marks and data reachable through paths of marked vertices of length at most \(R\) starting there. To find these paths one can inspect all immediate neighbors of marked vertices at smaller distances. Unmarked vertices require no further queries. The output is an independent set for every mark configuration, using a fixed tie order if necessary. The constants \(m,T,R\) depend only on \(\beta\) and \(K\).

First construct rules with a weighted guarantee, for arbitrary strictly positive \(x\). Fix \(T\) large and an integer \(m\ge4\) large. Fix \(g>0\) and set \(L=mg\). For rule \(j\) divide the real line into intervals of length \(L\) starting at \(jg+kL\), \(k\in\mathbb Z\). Put \(u_i=\log x_i\), and let \(v_i\in[0,L)\) be its offset within the interval. Independently retain \(i\) with probability
\[
 r(v_i)=\max\{0,\min\{1,v_i/g,(L-g-v_i)/g\}\}.
\]
The average retention over the \(m\) rules is at least \(1-3/m\) since the offsets are spaced by \(g\) and retention is one on \([g,L-2g]\). Retained vertices in the same interval have price ratio at most \(B=\exp(L)\). Between distinct intervals the lower price is at most \(e^{-g}\) times the higher.

Within each interval run the procedure of Section 1 on the full host with prices set to zero for all vertices outside its retained set. Use the primary marks as the proposals. Generate times of marked vertices conditionally on proposal, using an independent uniform input. Different intervals use disjoint sets of random inputs. Conditional on the retained sets, (2) applies to each interval separately.

To make the rule local, discard a selected vertex \(i\) whenever a strictly decreasing path of proposal times of length \(R\) starts there within the retained proposals of its own interval. If there is no such path, recursively testing earlier neighbors to decide acceptance uses only paths of length at most \(R\). This is a subset of the actual greedy output. For any specified simple path starting at \(i\) with all prices within a factor \(B\) of \(x_i\), the probability of proposals decreasing along the path is at most
\[
 \left(\frac{T}{d}\right)^{R+1}\frac{B^R}{(R+1)!}.
\]
Indeed integrate the product of the upper bounds \(x_h/d\) on the exponential densities over the ordered times in \([0,T/x_i]\). There are at most \((2d)^R\) paths. Thus the cost in expected price is at most
\[
 \frac{T(2TB)^R}{(R+1)!\,d}\sum_i x_i .
\]

Finally discard every retained proposal having a retained neighboring proposal in a higher interval. This ensures independence between intervals and requires inspecting only immediate neighbors of a marked vertex. For each high vertex \(i\) and lower neighbor \(h\), the discarded price charged to this ordered pair has expectation at most \(e^{-g}x_i q^2\), by independence of the primary marks. The total loss is at most \(2e^{-g}T^2\sum_i x_i/d\).

Write \(\overline\pi_i(x)\) for the resulting average marginal. For any \(\gamma\) strictly between \(\beta\) and \(1/c\), choosing \(T,m,g,R\) sufficiently large in that order gives
\[
 d\sum_i x_i\overline\pi_i(x)\ \ge\
 \left(\frac{(1-Ke^{-T})(1-3/m)}{c}
 -\frac{T(2TB)^R}{(R+1)!}-2e^{-g}T^2\right)\sum_i x_i
 \ \ge\ \gamma\sum_i x_i.                                           \tag{4}
\]
The marginals are continuous for positive \(x\). Couple nearby prices using the same independent uniforms. Interval membership changes only across boundaries where retention tends to zero. Proposal times conditional on marking vary continuously and ties have probability zero. For a fixed finite graph bounded convergence applies.

To obtain (3), let \(n=|V(H)|\) and take \(x_i=\lambda_i+\zeta/n\) on the probability simplex of \(\lambda\), with \(\zeta>0\) small. Since \(d\overline\pi_i(x)\le T\), (4) implies \(d\sum_i\lambda_i\overline\pi_i(x)\ge\beta\). Define \(b_i=\max\{0,\beta-d\overline\pi_i(x)\}\). The continuous map \(\lambda\mapsto (\lambda+b)/(1+\sum b_i)\) has a fixed point by Brouwer. At a fixed point, \(\sum b_i>0\) would imply that every positive coordinate of \(\lambda\) has \(d\overline\pi_i<\beta\), a contradiction. Fix the resulting prices, and independently keep each selected vertex with probability \(\beta/(d\overline\pi_i)\). These final rules satisfy (3).

## 3. The batch construction

Fix an integer \(J\ge2\). Define deterministic numbers \(p_0=1\) and
\[
 p_{a+1}=p_a\exp(-1/(Jp_a)),\qquad 0\le a<J.
\]
There are \(J\) batches, each with \(\lceil d/(J\beta m)\rceil\) fresh colors of each rule. The total number of colors is \(d/\beta+O(1)\). The recurrence gives \(p_a\ge1-a/J\) and
\[
 p_J\le\sum_{a=0}^{J-1}\frac1{2J^2p_a}\le\frac{1+\log J}{2J},           \tag{5}
\]
by the two elementary bounds \(1-z\le e^{-z}\le 1-z+z^2/2\) for \(z\ge0\).

At the start all vertices of \(H\) are uncolored. In batch \(a+1\), with \(0\le a<J\), use independent input at each site \((i,h)\), where \(i\) is a vertex and \(h\) a color in the batch. Give it a preliminary mark with probability \(q/p_a\), at most \(JT/d\) and less than one for large \(d\). The actual primary mark for this execution is the preliminary mark **and** the condition that \(i\) was uncolored at the start of the batch. Use the usual independent additional data at the site. Run all the rules simultaneously on these marks. If a vertex is selected by more than one color in this batch, keep any one of them. No coloring conflict is introduced. Write \(Y_{i,a}\in\{0,1\}\) for the indicator that \(i\) is still uncolored after \(a\) batches.

Two estimates are needed. First \(\mathbb E Y_{i,a}=p_a+o(1)\) uniformly. Second, for every fixed \(\eta>0\), with positive probability all closed neighborhoods contain at most \((2p_J+\eta)d\) uncolored vertices. We prove these below. Constants in the probability arguments may depend on the rules and \(J\), which are fixed before taking \(d\) large.

## 4. A dependence estimate by exposing marked paths

All sites \((i,h)\) for the whole construction have independent random inputs. Regard a site as having two labels, its vertex and its color. There are \(O(d)\) colors. Exploration from a vertex label starts by querying sites with that label. From a preliminarily marked site, one may query sites with the same vertex label and any color, or the same color and any neighboring vertex label. There are \(O(d)\) such sites per step. Stop each branch at an unmarked site. The value of \(Y_{i,a}\) can be computed by such queries from \(i\) with bounded depth, for instance depth \(s=J(R+2)+2\). Indeed, deciding selection in one batch uses at most \(R\) horizontal marked steps in that color, and at any preliminarily marked vertex it may also require the status at the previous batch. Testing this earlier status starts with a change of color at the same vertex. A recursive call decreases the batch number. All data at unmarked sites can be ignored. One may explore the entire indicated neighborhood first, then compute the value.

Here is a coupling for \(r\) distinct specified roots \(i_1,\ldots,i_r\), where \(r\) is any fixed integer. Take \(r\) independent copies of the full input, one private copy per root. For each subset of roots that is to be evaluated jointly, process them in increasing index order. Within this joint evaluation, reuse a site's value if queried earlier, and otherwise take it from the current root's private copy. This has the correct joint distribution by deferred decisions. Evaluate any roots outside the subset on their private copies alone. They are then independent of one another and of the joint part. Use the same private copies for all subsets, with a fresh record of earlier queries for each evaluation.

To control every such evaluation at once, declare a site marked in a larger field if any private copy marks it preliminarily. These larger marks are independent between sites and have probability at most \(rJT/d\). Explore to depth \(s\) from every root in this larger field. Form a bipartite graph of labels with all root vertices initially present. For every explored marked site join its two labels. No unmarked site contributes an edge.

A root in a component containing no other root cannot interact with any other root in any joint evaluation. In fact each actual query is among the larger-field queries from its root, and every queried site that is marked in any copy joins two labels in that root's component. If two roots query the same site and it is marked in any copy, their components therefore agree. All other shared sites are unmarked in every copy and their additional data are ignored. Inserting or removing an isolated root from the joint part changes neither its output nor any other output.

For any fixed \(l\ge1\), the probability that the exploration has at least \(l\) discoveries of marked sites with **both** labels already present is at most \(d^{-l+o(1)}\). Here a discovery always refers to the first query of that site. To prove this, explore breadth first from the \(r\) starting labels, querying sites one at a time. Every first query has at least one known label. In a group of queries from a root or a marked site, the number of newly found marks is dominated by a binomial variable with \(O(d)\) trials and success probability at most \(rJT/d\), conditional on earlier groups. The probability it exceeds \(\lceil\log d\rceil\) is smaller than any fixed inverse power of \(d\), by the binomial tail bound. There are at most polynomially many groups even without truncation, because the depth is fixed. Thus with the same tail estimate all explored labels number at most \(A=(1+r)(2+\lceil\log d\rceil)^{s+3}\). Stop if this cap is exceeded. At most \(A^2\) first queries can have both labels already present before the stop. They are identified before seeing their marks, each with conditional success probability at most \(rJT/d\). The probability of \(l\) or more successes is at most \(\binom{A^2}{l}(rJT/d)^l\), proving the assertion along with the cap failure bound.

The exploration discovers no new component without a root. Discovering a new label attaches it to a previous one. Only a discovery with both labels known can merge components. This gives two consequences.

* With probability \(1-o(1)\), all roots are in separate components. Consequently their indicators have joint distribution within \(o(1)\) in total variation of the product of their marginal distributions. This estimate is uniform for any fixed number of distinct roots.
* Fix a batch \(a\) and write \(Z_i=Y_{i,a}-\mathbb E Y_{i,a}\). For fixed positive integers \(m_1,\ldots,m_r\), let \(t\) of them equal one. Then
\[
 \left|\mathbb E\prod_{b=1}^r Z_{i_b}^{m_b}\right|
 \ \le\ d^{-\lceil t/2\rceil+o(1)}.                              \tag{6}
\]
Indeed, expand the \(t\) single factors as differences. Keep the nonsingle factors in the joint part. For each single factor use either its joint value \(Y_{i_b,a}\) or minus its independent private value, whose expectation is the subtracted mean. The coupled sum cancels pointwise in pairs whenever any single root is in its own component. Otherwise each component containing a single root has at least two roots, so at least \(\lceil t/2\rceil\) mergers have occurred. The sum is bounded absolutely by \(2^t\). The case \(t=0\) needs only the bound by one.

## 5. Survival probabilities

We prove the first estimate by induction on \(a\), the case zero being immediate. For a fixed vertex \(i\), expose the fresh preliminary marks of batch \(a+1\). Only the colors with a preliminary mark at \(i\) can select it. For each such color expose all other preliminary marks reached from \(i\) by preliminarily marked paths in that color of length at most \(R\). Denote this set of other vertices by \(S_h\), taking \(S_h=\varnothing\) when \(i\) has no preliminary mark for \(h\).

These sets use no earlier history. Their total expected size is bounded by a constant. In fact, given a preliminary mark at \(i\), the expected size for one color is bounded by \(\sum_{l=1}^R(2JT)^l\) by counting simple paths, and there are \(O(d)\) colors each with probability at most \(JT/d\) of this starting mark. Also with probability \(1-O(1/d)\) all the \(S_h\) are disjoint. Conditional on two starting marks, the sets of the two colors are independent and the probability that any specified other vertex occurs in the second set is at most \(JT/d\). Thus their expected intersection is \(O(1/d)\) under this conditioning. Summing over pairs, with the starting probabilities included, proves the assertion.

By Section 4 and the induction hypothesis, on any bounded number of distinct queried vertices, their previous survival indicators have joint law within \(o(1)\) of independent Bernoulli variables of parameter \(p_a\). The bound is uniform in their identities. Since the query sets use only fresh randomness and their total size is tight, this applies with \(o(1)\) overall error. Formally, truncate the total size at a fixed large constant, use the uniform estimate and then let that constant tend to infinity. Disjointness allows a fresh independent copy of the previous status for each other vertex in each color, with a single shared status for \(i\). The exceptional intersection event also costs \(o(1)\).

In this replacement model, conditional on survival of \(i\), every other vertex has actual primary mark probability \((q/p_a)p_a=q\), independently within and between colors. Equivalently one may generate the independent survival coins for all sites and then restrict attention to the exposed sets, since actual marked paths are subsets of preliminary ones. Vertex \(i\) has primary mark probability \(q/p_a\). It can be selected only when marked, so its selection probability in color \(h\) is exactly \(\pi_{i,j(h)}/p_a\), where \(j(h)\) is the rule for that color. These trials are independent conditional on the shared survival coin. Hence
\[
 \mathbb E Y_{i,a+1}
 =p_a\prod_{h\text{ in batch }a+1}(1-\pi_{i,j(h)}/p_a)+o(1)
 =p_a e^{-1/(Jp_a)}+o(1)=p_{a+1}+o(1).
\]
The middle equality uses (3), the number of repetitions, and \(\pi_{ij}\le T/d\). The sum of the squared probabilities in this product is \(O(1/d)\).

## 6. Uniform cleanup by the local lemma

For a closed neighborhood \(U\) of \(H\) and each fixed even \(k\), apply (6) at \(a=J\) to obtain
\[
 \mathbb E\left(\sum_{i\in U} Z_i\right)^k\le d^{k/2+o(1)}.
\]
Indeed in the expansion, terms with \(r\) distinct vertices and \(t\) single occurrences have \(2r-t\le k\). There are \(O_k(d^r)\) such terms, each bounded in absolute value by (6). Markov's inequality gives
\[
 \Pr\left(\sum_{i\in U}Y_{i,J}>(2p_J+\eta)d\right)
 \le d^{-k/2+o(1)}
\]
for every fixed \(\eta>0\), by Section 5 and \(|U|\le2d\). Each bad event depends only on inputs within \(H\)-distance \(s+1\) from its center. Its dependency degree is at most \((2d+1)^{2s+2}\). Choose fixed even \(k\) with \(k/2>2s+3\). The symmetric Lovász local lemma now gives a simultaneous avoidance of all bad events for sufficiently large \(d\).

Greedily color the residual graph with at most \(\lceil(2p_J+\eta)d\rceil\) extra colors. Thus
\[
 \chi(H)\le (1/\beta+2p_J+\eta)d+O(1).
\]
Choose \(\beta\) sufficiently close to \(1/c\), then \(J\) large using (5), and \(\eta\) small. This proves the claim.
