# A sharp closure rule for Dunkl matching saturation

Let \(G\) be a simple graph on \(n\) vertices. Over a characteristic-zero field, let \(P_k(G)\) be the span of the products
\[
p_M=\prod_{uv\in M}(x_u-x_v),
\]
as \(M\) ranges over the \(k\)-edge matchings; the signs of the factors do not affect the span. In the notation of [Grinberg, Kirillov and Shapiro, *Matching algebras and their Dunkl subalgebras*](https://arxiv.org/html/2609.34260v3), the Hilbert function of the Dunkl matching algebra is \(h_k(G)=\dim P_k(G)\). A graph is \(k\)-saturated when \(P_k(G)=P_k(K_n)\).

**Closure theorem.** Adding a nonedge \(uv\) with at least \(k\) common neighbors leaves \(P_k(G)\) unchanged. In particular, if repeatedly adding such edges makes the graph complete, then \(G\) is \(k\)-saturated. The bound \(k\) cannot be lowered to \(k-1\) as a uniform addition or saturation criterion, for any \(k\ge2\).

**Proof.** The exchanges are the triangle and Garnir relations used by the authors in Theorem 5.13. Here the supply of common neighbors makes the exchanges work for one edge at a time. A new matching product must contain \(uv\), and the other \(k-1\) edges are already in \(G\). If a common neighbor \(w\) of \(u,v\) is unmatched, expand \(x_u-x_v=(x_u-x_w)+(x_w-x_v)\). Each term is an old matching product. Otherwise at least \(k\) common neighbors are covered by the other \(k-1\) edges. Some old matching edge \(ab\) has both ends among them. Then
\[
(x_u-x_v)(x_a-x_b)=(x_u-x_a)(x_v-x_b)-(x_u-x_b)(x_v-x_a).
\]
Every term again uses old edges, and its endpoints are disjoint from the rest of the matching. Thus every new generator lies in the old span, and the reverse inclusion is immediate. Eligibility only increases under edge additions, so the final saturated closure does not depend on the order of the additions.

For sharpness take two disjoint cliques \(A,B\) of size \(k\) and join both to a third clique \(S\) of size \(k-1\), with no edges between \(A\) and \(B\). Each nonedge has exactly \(k-1\) common neighbors. Set \(x=1\) on \(A\) and \(x=0\) on \(B\cup S\). An edge that contributes a nonzero difference must use a vertex in \(S\); therefore every \(k\)-matching product of \(G\) vanishes. But the product of \(k\) disjoint cross edges between \(A\) and \(B\) in \(K_n\) does not. Moreover adding just one cross edge changes the span: combine it with \(k-1\) edges from the remaining vertices of \(A\) to \(S\). The resulting matching product is nonzero under the same evaluation. The original graph has a \(k\)-matching: if \(k\) is even match internally in both cliques, and if \(k\) is odd this gives \(k-1\) edges and a leftover vertex can be matched to \(S\).

## Ultra-log-concavity for an infinite class

Let \(\nu\) be the matching number. If the closure rule at threshold \(\nu\) produces \(K_n\), then the Hilbert sequence is ultra-log-concave with the normalization of the authors' [Conjecture 6.2](https://arxiv.org/html/2609.34260v3#S6). Indeed, each addition also preserves \(P_k\) for every \(k\le\nu\). For \(\nu\ge1\) the graph must be connected (nonedges between components have zero common neighbors and cannot become eligible until a first intercomponent edge is added). Hence the normalization order is \(r=n-1\). By the complete-graph Hilbert formula in Theorem 4.1 of the cited paper,
\[
h_k(G)=\binom nk-\binom n{k-1}\quad(0\le k\le\nu),
\qquad
\frac{h_k(G)}{\binom{n-1}{k}}=\frac{n(n+1-2k)}{(n-k)(n-k+1)} .
\]
For \(n\ge4\) and real \(0\le x\le\nu\le n/2\), the second derivative of the log of the expression on the right is
\[
-\frac4{(n+1-2x)^2}+\frac1{(n-x)^2}+\frac1{(n-x+1)^2}<0 .
\]
To verify the strict sign, put \(y=n-x\ge2\) and use \(n+1-2x\le y+1\) and \(1/y^2<3/(y+1)^2\). Thus the normalized sequence is strictly log-concave at each interior index. If \(\nu\le1\) the inequalities are vacuous.

In particular, this proves Conjecture 6.2 for **every complete multipartite graph**: the common neighbors of two vertices in a part \(A\) are all \(n-|A|\) vertices outside the part, and every matching has size at most \(n-|A|\). The closure condition can also hold when not all nonedges are initially eligible. For instance, in a \(2\times3\) ladder, adding both diagonals of the two squares is allowed at threshold two. Pairs from the two outer rungs then share both vertices of the middle rung, and the threshold-two closure is complete, although initial opposite outer corners have no common neighbor. This example illustrates the closure theorem, not the threshold-\(\nu\) hypothesis. The full ultra-log-concavity conjecture remains open here.
