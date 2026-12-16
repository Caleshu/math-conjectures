# Sinclair's radial log-concavity for separated rank-five matroids

This is a partial result on [Sinclair's Conjecture B](https://arxiv.org/html/2608.18519v2), not a solution in rank five or a statement about Conjecture C. Use the flat basis and dimension bounds of the [rank-four note](SinclairRadialLogConcavityRankFour.md#A-checkable-sufficient-condition-in-rank-five). The argument was proposed in a GPT‑6.3 Astra grant-funded run and audited before posting. No priority or Lean verification claim is made.

## A complementary-flat minor

Let \(b\) be the rational rank of the matrix of planes versus lines with entry 1 when their union spans. For any plane \(P\), let \(p=|P|\) and let \(s\ge2\) count the parallel classes of \(M/P\). Then \(b\ge p(s+1)+1\).

Indeed, write \(A_{\ell,x}=\mathbf1[x\notin\ell]\) for the nonincidence matrix of internal lines and points of \(P\). If \(Az=0\) and \(S=\sum_x z_x\), every line has weight \(S\). Summing the \(d_x>1\) lines through \(x\) gives \(d_xS=S+(d_x-1)z_x\), hence \(z_x=S\); summing over \(P\) gives \(S=0\). Select \(p\) lines giving an invertible square minor \(A_0\), and representatives \(e_1,\ldots,e_s\) of the contraction classes. Select columns \(\operatorname{cl}(x,e_i)\), those \(p\) internal lines, and \(\operatorname{cl}(e_1,e_2)\). Select rows \(\operatorname{cl}(\ell,e_i)\) for the selected lines, \(\operatorname{cl}(x,e_1,e_2)\) for \(x\in P\), and \(P\). The crossing block in the first row group is \((J_s-I_s)\otimes A_0\): spanning there requires different contraction classes and \(x\notin\ell\). Internal columns vanish on that group and restrict to \(A_0^{\mathsf T}\) on the second group. The final row is zero except for a 1 on the last column. This block-triangular submatrix is invertible.

## The separated family

Let \(M=T_5(N\oplus Q)\), where \(T_5\) truncates to rank five, \(N\) is simple of rank three on \(p\) points, and \(Q\) is simple of rank at least two on \(t\) points. **If \(p\ge4\) and \(2\le t\le p^2\), then the radial-completion Hilbert sequence is log-concave.** In particular the direct sum of a simple rank-three matroid with two coloops is log-concave, including the free case \(p=3\).

Write \(n=p+t\), and \(P=E(N)\). The contraction classes over \(P\) are the \(t\) outside points, so \(b\ge B=p(t+1)+1\). To bound \(h_3\), project the degree-three radial-completion space to the internal lines \(\ell\subseteq P\). Put \(u=|\ell|\) and \(V=\operatorname{span}\{1,\mathbf1[x\notin\ell]:x\in P\}\) on these coordinates. The projection lies in
\[
V+(n-1-u)^{-1}V+(n-u)^{-1}V.
\]
To verify this, list the only chains ending in \(\ell\) by their rank-four and rank-three flats:
\[
(P\oplus e,P),\quad(P\oplus e,\ell\oplus e),\quad
(\ell\oplus F,\ell\oplus e)
\]
where \(e\) is a point and \(F\) is a line in \(Q\) through \(e\). Truncation preserves all flats of rank less than five. The top radial coefficient is always 5; the next and final radial coefficients in these three cases are respectively
\[
\left(\frac4{n-p},\frac{3(p-u)}{n-u}\right),\quad
\left(\frac{4(p-u)}{n-1-u},\frac3{n-u}\right),\quad
\left(\frac{4(|F|-1)}{n-1-u},\frac3{n-u}\right).
\]
An atom step checks whether adjoining the atom to the lower flat gives the indicated upper flat. Only the single loss of rank in \(N\) can introduce an \(\ell\)-dependent indicator \(\mathbf1[x\notin\ell]\). All other atom coefficients are independent of \(\ell\) along the indicated chain type; the indexing over outside flats is also independent of \(\ell\). Products of the two denominators are decomposed by partial fractions, and the displayed linear numerators add no other rational-function basis element. Consequently the internal coordinates contribute at most \(3(p+1)\). With \(pt\) crossing lines and at most \(\binom t2\) outside lines,
\[
h_3\le U=pt+\binom t2+3(p+1).
\]

The rank-four note gives \(h_1\le n+1\), \(b\le h_2\le b+2n+1\), \(h_3\ge b\), \(h_4=n\), and the endpoint inequalities. For the first interior inequality, direct expansion yields
\[
2(B^2-(n+1)U)=t^2(2p^2-3p-t)+(2p^2-3p-5)t-4(p+1)^2.
\]
At \(t=2,3\) this becomes respectively \(8p^2-26p-22\) and \(20p^2-44p-46\), both positive for \(p\ge4\). For \(4\le t\le p^2\), lower bound the first factor by \(p^2-3p\), and put \(t=4\) in both positive terms; the result is \(20p^2-68p-24>0\). Hence \(h_2^2\ge B^2\ge h_1h_3\). The other interior inequality follows from \(b\ge B\ge2n+1\), since \(B-(2n+1)=p(t-1)-2t\ge0\). Thus \(h_3^2\ge b^2\ge n(b+2n+1)\ge h_2 h_4\).

For \(M=U_{3,p}\oplus U_{2,2}\) the original criterion using the number of lines cannot replace this bound. Here \(b=3p+1\) exactly: the internal columns contribute at most \(p\) via point-line nonincidence, and there are only \(2p+1\) other columns. At \(p=30\) this gives \(b^2=8281<33\cdot496\), but \(h_3\le154\), so \(h_1h_3\le5082<8281\). For general planes the outside trace of a mixed flat can depend on \(\ell\); the projected-space argument does not cover that case.
