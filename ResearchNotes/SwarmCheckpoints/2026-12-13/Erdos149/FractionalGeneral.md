# The sharp fractional strong chromatic index bound

Working draft, 13 December 2026. Computer-assisted argument. No claim of priority. The original [Erdős problem 149](https://www.erdosproblems.com/149) concerns ordinary colorings. This result concerns fractional colorings. It excludes counterexamples obtained from the fractional chromatic number, including the weighted template construction below. It leaves open the possibility of an ordinary coloring obstruction due to integrality.

## Statement

Let \(G\) be a finite simple graph of maximum degree at most \(D\), with \(D>0\). Give the edges arbitrary prices \(\lambda_e\ge0\). There is an induced matching \(M\) with
\[
 \sum_{e\in M}\lambda_e\ \ge\ \frac{4}{5D^2}\sum_{e\in E(G)}\lambda_e.       \tag{1}
\]
In fact the following random greedy matching has at least this expected price. While any positive price remains, choose an edge \(f=uv\) proportionally to its price, include \(f\), and delete every vertex of \(N(u)\cup N(v)\), including \(u,v\). Continue on the induced remainder. This deletion leaves exactly the edges compatible with \(f\).

Throughout, a strong coloring partitions the edges into induced matchings. A fractional strong coloring assigns nonnegative weights to induced matchings so that every edge is covered with total weight at least one. Its cost is the sum of the weights.

By finite linear programming duality, (1) is equivalent to \(\chi_f(L(G)^2)\le5D^2/4\). Indeed the dual prices are nonnegative with sum at most one on each induced matching. Substitution into (1) bounds their total. Equality holds on the balanced independent blowups of a five-cycle at even degree. The bipartite case has the stronger product bound of [Luo, Yu and Zhou](https://arxiv.org/abs/2611.10883).

A consequence applies directly to weighted template searches. If \(T\) is any finite simple graph, \(a_v\ge0\) satisfy \(\sum_{v\sim u} a_v\le1\) at every vertex, and every induced matching has total price at most one, then
\[
 \sum_{uv\in E(T)} a_u a_v\lambda_{uv}\le5/4.
\]
For rational weights, clear denominators with an integer \(B\), replace every vertex by \(B a_v\) independent copies, and give each resulting edge its original price. Every induced matching projects injectively to an induced matching of the template. Apply (1) with \(D=B\). Approximation from below handles real weights. This conclusion has no limit on template size.

## A potential for the deletion process

Keep \(D\) fixed during the process. Write \(G_f=G-(N(u)\cup N(v))\) for \(f=uv\), and \(Z=\sum_e\lambda_e^2\). If \(Z=0\) the statement is immediate. For a graph \(U\) on labeled positions \(0,\ldots,t-1\) with edge \(01\), put
\[
 P_U(G)=\frac{1}{2D^{t-2}}\sum_{\phi:U\to G}^{\rm ind}\lambda_{\phi(01)} .
\]
Our induced maps preserve both edges and nonedges. They need not be injective, and a repeated image counts as a nonedge between the two corresponding positions. The factor two averages the orientations of \(01\). In particular \(P_{K_2}=\sum_e\lambda_e\).

For a position \(u\) of \(U\), write \(\mathcal E(U,u)\) for all graphs on one extra position inducing \(U\) on the old positions, with the added position adjacent to \(u\). Define
\[
 R_{U,u}=P_U-\sum_{V\in\mathcal E(U,u)}P_V.
\]
This amounts to weighting every term of \(P_U\) by \(1-d_G(\phi(u))/D\). It vanishes on \(D\)-regular graphs.

The certificate supplies rational coefficients \(t_{U,u}\) for connected \(U\) with two to four positions. For the potential
\[
 W=P_{K_2}+2\sum_{U,u} t_{U,u} R_{U,u}
\]
it verifies the following inequality on every simple graph of maximum degree at most \(D\) with nonnegative prices.
\[
 \sum_f\lambda_f\big(W(G)-W(G_f)\big)
       \le \frac54D^2\sum_f\lambda_f^2.                                \tag{2}
\]
The prices on a remainder are their original restrictions. No separate sign assumption on \(W\) is necessary.

Write \(Y(G)\) for the expected price of the algorithm. By induction on the number of vertices,
\[
 \begin{aligned}
 \tfrac54D^2Y(G)\sum_f\lambda_f
 &=\sum_f\lambda_f\left(\tfrac54D^2\lambda_f+\tfrac54D^2Y(G_f)\right)\\
 &\ge\sum_f\lambda_f\left(\tfrac54D^2\lambda_f+W(G_f)\right)\\
 &\ge W(G)\sum_f\lambda_f.
 \end{aligned}
\]
If all prices vanish, both \(W\) and \(Y\) vanish. On a regular graph the desired conclusion follows. To reduce a general host to the regular case, take two disjoint copies and add a matching between corresponding vertices of degree below \(D\). Repeat until regular. This preserves an induced original copy and reduces each positive degree deficit by one per round. Give all edges outside that original copy price zero. The algorithm on positive-price edges has exactly its original distribution, proving (1).

## The finite identity behind (2)

For connected labeled \(F\) of order \(s\le7\), and two marked edges \(e,g\) in \(F\) which may coincide, define the nonnegative moment
\[
 X(F;e,g)=
 \frac{\sum_{\phi:F\to G}^{\rm ind}\lambda_{\phi(e)}\lambda_{\phi(g)}}
      {2ZD^{s-2}}.
\]
The moment of the two-position graph with its edge marked twice is \(X_0=1\). Isomorphic patterns preserving the unordered marked pair have identical moments. There are 34,148 moment coordinates.

For connected \(U\) with edge \(01\), let \(S(U)\) be the sum of moments \(X(F;01,23)\) over all connected graphs on \(t+2\) positions inducing \(U\) on \(0,1,4,5,\ldots,t+1\), with edge \(23\). Sum over labeled possible cross edges. Then
\[
 \frac1{D^2 Z}\sum_f\lambda_f\big(P_U(G)-P_U(G_f)\big)=\tfrac12 S(U).
\]
Indeed a mapped copy contributes to the difference exactly if a vertex of its image is adjacent to an endpoint of \(f\). This is exactly connectedness of the joint pattern since \(U\) is connected and \(23\) is present. It includes maps overlapping an endpoint of \(f\). The two orientations of \(f\) explain the final factor.

Set \(A=S(K_2)/2\) and \(B_{U,u}=S(U)-\sum_{V\in\mathcal E(U,u)}S(V)\). Thus (2) after division by \(D^2Z\) is equivalent to
\[
  \tfrac54 X_0-A-\sum_{U,u}t_{U,u} B_{U,u}\ \ge0.                      \tag{3}
\]
Pairs with identical \(B\) may be represented by any one of them, since (3) only uses their values. Zero expressions are omitted.

### Positive forms

The certificate uses three kinds of nonnegative forms, all linear in the moments.

1. Individual moments are nonnegative. So are the moments weighted by one factor \(1-d_G(\phi(u))/D\) at a prescribed position. The function `raw` expands them by adding a free neighboring position for each degree term and summing over all induced completions.
2. Fix a labeled base \(B\) on \(b\ge1\) positions, possibly disconnected. A flag here is a connected pattern \(F_i\) extending \(B\) by \(r_i\) positions, together with a marked edge \(e_i\). For a fixed induced map \(\psi\) of \(B\), define
\[
 y_i(\psi)=D^{-r_i}\sum_{\phi|_B=\psi}^{\rm ind}\lambda_{\phi(e_i)} .
\]
The matrix of sums of \(y_i y_j/(2ZD^{b-2})\) over \(\psi\) is positive semidefinite. It remains so with a weight \(1-d_G(\psi(u))/D\) on the base. The function `cell` computes these entries as sums of moments. The two extensions are put on separate new labels, with all choices of cross edges between them. Coincident images are allowed, precisely as required when multiplying the two sums. The united pattern is connected since both flags are connected and share at least one base label. Only blocks with total size, including the optional degree position, at most seven are used. At the larger cutoff we only select flags that are themselves triangle-free. **All** their joint patterns are included in the products, even those containing triangles. Selecting a subfamily of flags preserves the Gram property.
3. If \(M(X)\) is such a matrix then \(L^\top M(X)L\) is positive semidefinite for any rational \(L\). Function `face` uses a basis of the kernel of the matrix at the balanced five-cycle. This makes the desired equality case easier to enforce. Validity needs only that a congruence is performed. Zero-dimensional blocks are dropped.

### Certificate verification

The first 70 scalar blocks are the two signed copies \(+B_{U,u},-B_{U,u}\) for 35 distinct terms, in the order generated by `conditional_vars`. These are free coefficient choices for (3). In particular, no positivity of the signed copies is assumed. Their two multipliers in the certificate give \(t_{U,u}\) by subtraction after division by the common denominator. The remaining blocks \(M_i(X)\) are the positive forms above, after congruence. For these the file supplies positive definite matrices \(Q_i\). The checked linear identity is
\[
 \tfrac54 X_0 - A-\sum t_{U,u} B_{U,u}
     =\sum_i \operatorname{tr}(Q_i M_i(X)).
\]
Each summand on the right is nonnegative, proving (3). The identity is coefficientwise, so it needs no numerical convergence assumption.

Put [general7.cert](general7.cert) beside [check_general.py](check_general.py) and run `python3 -B check_general.py`. Only the Python standard library is required. The checker uses integer and rational arithmetic. The first line of the data file is the common denominator \(10{,}133{,}099{,}161{,}583{,}616\). Each later line gives a dimension and the packed lower triangle of an integer symmetric matrix in row order. The checker confirms positive definiteness by producing an integer lower-triangular factor whose Gram matrix, subtracted from \(2^{40}\) times the integer matrix, leaves a symmetric strictly diagonally dominant matrix with positive diagonal. It then includes both copies of every off-diagonal trace term. A successful run verifies 45,481 blocks, including the 70 scalar multipliers, 137,095 entries and 34,148 moment identities. The data SHA-256 is `1acc349c5ca1f9d605e1bc18b4a67dfed3fbe7a4c9fa0d956fff11da97542e7a`.

The verification is a finite weighted pattern calculation, related in spirit to the local flag techniques of [Davey and coauthors](https://arxiv.org/abs/2607.17421) and the weighted clique method of [Lu and coauthors](https://arxiv.org/abs/2611.38638). The argument here uses arbitrary edge prices, an induced matching process and a potential that changes under deletion. No assumption that the priced edges form a clique is made.
